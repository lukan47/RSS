"""The CI Overwatch dashboard's widget board: data collection (collect) and page fragments (render).

The dashboard page no longer lists articles (the All articles page does). It shows widgets instead, each of which can be
switched off from the gear button; the choice is kept in the browser (localStorage key ciWidgets).

Everything collect() returns is public except the two private counts, which exist only when CI_PRIVATE_DB is set
(the VM). The page shows those two counts and a per-deal battlecard status word (pending / applied / deferred), never
notes, owners or card names.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit

import ci_deals
import ci_events
import ci_private

esc = html.escape

WIDGETS = [  # (id, title, shown by default, wide)
    ("kpi", "KPI Strip", True, True),
    ("trending", "Top 10 Topics", True, True),
    ("acquisitions", "Latest Acquisitions Feed", True, True),
    ("themes", "Consolidation Theme Breakdown", True, False),
    ("counter", "Tracked vs. Untracked M&A Counter", True, False),
    ("watchlist", "Integration & Overlap Watchlist", True, True),
    ("events", "Upcoming Vendor Seminars & Conferences", True, True),
    ("movers", "Vendor Movers", True, True),
    ("health", "Source Health & Block Log", True, True),
]

ERROR_LABELS = {
    "HTTP 403": "403 Forbidden", "HTTP 401": "401 Unauthorized", "HTTP 406": "406 Not Acceptable", "HTTP 429": "429 Rate limited",
    "challenge": "Bot challenge (Cloudflare-style)", "browser HTTP 403": "403 in headless browser", "timeout": "Timeouts",
    "ssl": "SSL certificate errors", "connection": "Connection errors", "thin": "Page empty without JavaScript",
    "not a web page": "Not a web page (PDF, video)",
}


# ── Data ────────────────────────────────────────────────────────────────────────────────────────────────────────────

def _parse(iso):
    try:
        d = datetime.fromisoformat(iso)
    except (TypeError, ValueError):
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _domain(url: str) -> str:
    host = urlsplit(url or "").netloc.lower()
    return host[4:] if host.startswith("www.") else host


def _kpis(entries, recent, window_days, text_quality_fn, now):
    prev_from, cur_from = now - timedelta(days=window_days * 2), now - timedelta(days=window_days)
    cur = prev = 0
    for e in entries:
        d = _parse(e.get("date"))
        if d is None:
            continue
        if d >= cur_from:
            cur += 1
        elif d >= prev_from:
            prev += 1
    eligible = [a for a in recent if "news.google.com" not in (a.get("link") or "")]
    full = sum(1 for a in eligible if text_quality_fn(a.get("text_source", "")) == "full")
    return {"signals": len(recent), "signals_prev": prev, "signals_cur_all": cur, "window_days": window_days,
            "extract_full": full, "extract_eligible": len(eligible),
            "extract_rate": (round(100 * full / len(eligible)) if eligible else None)}


def _block_log(recent, cache):
    """Why full text is missing for window articles: counts by failure class and by site, from the download cache."""
    by_class, by_domain = Counter(), {}
    for a in recent:
        if "news.google.com" in (a.get("link") or ""):
            continue
        entry = cache.get(a.get("id") or "", {})
        err = entry.get("error")
        if not err or entry.get("text"):
            continue
        by_class[err] += 1
        dom = _domain(a.get("link"))
        d = by_domain.setdefault(dom, Counter())
        d[err] += 1
    classes = [{"key": k, "label": ERROR_LABELS.get(k, k if k.startswith(("HTTP", "browser")) else "Other: " + k), "count": n}
               for k, n in by_class.most_common()]
    domains = sorted(({"domain": d, "count": sum(c.values()), "main": c.most_common(1)[0][0]} for d, c in by_domain.items()),
                     key=lambda r: -r["count"])[:6]
    for r in domains:
        r["main_label"] = ERROR_LABELS.get(r["main"], r["main"])
    return {"classes": classes, "domains": domains, "total": sum(by_class.values())}


def _source_health(path):
    try:
        with open(path, encoding="utf-8") as f:
            rows = json.load(f)["sources"]
    except (OSError, ValueError, KeyError):
        return None
    counts = Counter(r.get("status", "") for r in rows)
    bad = [r for r in rows if r.get("status") == "Failing"]
    bad.sort(key=lambda r: -r.get("failures", 0))
    stale = [r for r in rows if r.get("status") == "Stale"]
    return {"counts": {k: counts.get(k, 0) for k in ("OK", "Failing", "Stale", "Retired")},
            "failing": [{"name": r["name"], "error": r.get("error", ""), "failures": r.get("failures", 0)} for r in bad[:5]],
            "stale": [r["name"] for r in stale[:5]], "total": len(rows)}


def collect(*, entries, recent, window_days, vendors, article_id_fn, text_quality_fn, load_cache_fn, fetch_feed,
            data_dir, source_health_file, events_seed, now=None) -> dict:
    """Gather every widget's data. Each part fails on its own: a missing part becomes None and its widget says so."""
    now = now or datetime.now(timezone.utc)
    out: dict = {"now": now.isoformat(timespec="seconds"), "window_days": window_days}
    index = ci_deals.VendorIndex(vendors)

    def part(name, fn):
        try:
            return fn()
        except Exception as exc:  # one broken widget must not take the dashboard down
            print(f"  [WARN] dashboard widget '{name}' unavailable: {type(exc).__name__}: {exc}", file=sys.stderr)
            return None

    out["kpis"] = part("kpis", lambda: _kpis(entries, recent, window_days, text_quality_fn, now))

    deals = part("deals", lambda: ci_deals.detect_deals(entries, vendors, article_id_fn, now=now, days=180))
    out["deals"] = deals
    if deals is not None:
        def write_deals():
            os.makedirs(data_dir, exist_ok=True)
            public = [{k: v for k, v in d.items()} for d in deals]
            with open(os.path.join(data_dir, "deals.json"), "w", encoding="utf-8") as f:
                json.dump({"generated": now.isoformat(timespec="seconds"), "count": len(public), "deals": public}, f, ensure_ascii=False, indent=1)
        part("deals.json", write_deals)

    # private triage overlay: VM only
    out["private"] = None
    out["deal_sync"] = {}
    path = ci_private.configured_path()
    if path and deals is not None:
        def private_part():
            problems = ci_private.location_problems(path)
            for p in problems:
                print(f"  [WARN] private triage database: {p}", file=sys.stderr)
            ci_private.migrate(path)
            if os.environ.get("CI_TRIAGE_AUTOQUEUE", "1") != "0":
                cutoff = (now - timedelta(days=30)).isoformat()
                queue = [{"article_id": d["article_id"], "url": d["url"]} for d in deals
                         if d["tracked"] and d["security_relevant"] and d["date"] >= cutoff and d["deal_status"] != "terminated"]
                added = ci_private.enqueue(path, queue)
                if added:
                    print(f"  Private triage: {added} tracked-vendor deal(s) added to the review queue.", file=sys.stderr)
            out["deal_sync"] = ci_private.sync_states(path, [d["article_id"] for d in deals])
            return ci_private.counts(path)
        out["private"] = part("private triage", private_part)

    # events
    def events_part():
        db = ci_events.db_path(data_dir)
        force = os.environ.get("CI_EVENTS_REFRESH", "").lower()
        summary = ci_events.refresh(db, events_seed, fetch_feed=fetch_feed, tracked_vendor=lambda s: index.match(s) or "",
                                    now=now, force=(force == "force"), offline=(force == "off"))
        if summary["ran_weekly"]:
            print(f"  Events weekly refresh: directory +{summary['directory']}, news +{summary['news']}, archived {summary['archived']}", file=sys.stderr)
        out["events_db"] = db
        return ci_events.visible_events(db, tracked_vendor=lambda s: index.match(s) or "", today=now.date())
    out["events"] = part("events", events_part)

    out["health"] = part("source health", lambda: _source_health(source_health_file))
    out["blocks"] = part("block log", lambda: _block_log(recent, load_cache_fn()))
    return out


# ── Rendering helpers ───────────────────────────────────────────────────────────────────────────────────────────────

def _day(iso: str, with_year=False) -> str:
    d = _parse(iso)
    if not d:
        return ""
    return d.strftime("%b ") + str(d.day) + (d.strftime(", %Y") if with_year else "")


def _range(start: str, end: str) -> str:
    try:
        s, e = datetime.fromisoformat(start), datetime.fromisoformat(end or start)
    except ValueError:
        return start
    if s.date() == e.date():
        return f"{s.strftime('%b')} {s.day}, {s.year}"
    if s.year == e.year and s.month == e.month:
        return f"{s.strftime('%b')} {s.day}\u2013{e.day}, {s.year}"
    if s.year == e.year:
        return f"{s.strftime('%b')} {s.day} \u2013 {e.strftime('%b')} {e.day}, {s.year}"
    return f"{s.strftime('%b')} {s.day}, {s.year} \u2013 {e.strftime('%b')} {e.day}, {e.year}"


def _widget(wid: str, title: str, body: str, note: str = "", link: str = "") -> str:
    meta = next((w for w in WIDGETS if w[0] == wid), None)
    wide = " bd-wide" if meta and meta[3] else ""
    more = f'<a class="bd-more" href="{esc(link)}">{esc(link_text(wid))}</a>' if link else ""
    sub = f'<p class="bd-note">{note}</p>' if note else ""
    return (f'<section class="bd-w{wide}" data-widget="{wid}" data-title="{esc(title)}" aria-label="{esc(title)}" id="w-{wid}">'
            f'<header class="bd-wh"><h2>{esc(title)}</h2>{more}</header>{sub}{body}</section>')


def link_text(wid: str) -> str:
    return {"acquisitions": "All deals (JSON)", "health": "Full source health \u2192", "movers": "Full baseline \u2192"}.get(wid, "")


def _empty(text: str) -> str:
    return f'<p class="bd-empty">{esc(text)}</p>'


def _unavailable(name: str) -> str:
    return _empty(f"{name} could not be built in this run. The rest of the dashboard is unaffected; see the run log.")


def _chip(text: str, kind: str = "", title: str = "") -> str:
    t = f' title="{esc(title)}"' if title else ""
    return f'<span class="bd-chip {kind}"{t}>{esc(text)}</span>'


# ── Widgets ─────────────────────────────────────────────────────────────────────────────────────────────────────────

def _kpi_html(data: dict) -> str:
    k = data.get("kpis")
    if not k:
        return _unavailable("The KPI strip")
    tiles = []
    delta = ""
    if k["signals_prev"]:
        pct = round(100 * (k["signals_cur_all"] - k["signals_prev"]) / k["signals_prev"])
        delta = f'{pct:+d}% vs the previous {k["window_days"]} days'
    tiles.append(("Signals in Window", f'{k["signals"]:,}', f'articles in the last {k["window_days"]} days' + (f' \u00b7 {delta}' if delta else ""), ""))
    priv = data.get("private")
    if priv is not None:
        tiles.append(("Needs Review Queue", f'{priv["needs_review"]:,}', "articles waiting for an analyst", "bd-priv"))
        tiles.append(("Battlecard Updates Pending", f'{priv["battlecard_pending"]:,}', "battlecard edits not yet applied", "bd-priv"))
    if k["extract_rate"] is not None:
        blocked = (data.get("blocks") or {}).get("total")
        sub = f'{k["extract_full"]:,} of {k["extract_eligible"]:,} articles have full text' + (f' \u00b7 {blocked:,} blocked' if blocked else "")
        tiles.append(("Extraction Health Rate", f'{k["extract_rate"]}%', sub, "bd-good" if k["extract_rate"] >= 85 else ("bd-warn" if k["extract_rate"] >= 65 else "bd-bad")))
    else:
        tiles.append(("Extraction Health Rate", "\u2013", "no downloadable articles in the window", ""))
    cells = "".join(f'<div class="bd-kpi {cls}"><span class="bd-kl">{esc(label)}</span><b>{esc(val)}</b><span class="bd-ks">{esc(sub)}</span></div>'
                    for label, val, sub, cls in tiles)
    return f'<div class="bd-kpis">{cells}</div>'


def _deal_rows(deals, sync, limit, private_on):
    rows = []
    for d in deals[:limit]:
        status = d["deal_status"]
        who = f'{esc(d["acquirer"])} <span class="bd-arrow" aria-hidden="true">\u2192</span> {esc(d["target"])}'
        if d["deal_type"] == "merger":
            who = f'{esc(d["acquirer"])} <span class="bd-arrow" aria-hidden="true">+</span> {esc(d["target"])}'
        chips = [_chip(status.capitalize(), "st-" + status)]
        if d["disclosed_value"]:
            chips.append(_chip(d["disclosed_value"], "val", "Value stated in the coverage"))
        chips.append(_chip(d["consolidation_theme"], "theme"))
        if d["capability_overlap"]:
            chips.append('<span class="bd-ovl" title="Module tags from the article: where this deal overlaps the portfolio">Overlap</span>')
        for m in d["capability_overlap"][:3]:
            chips.append(_chip(m, "mod", "Capability overlap: module tag from the article"))
        if len(d["capability_overlap"]) > 3:
            chips.append(_chip(f'+{len(d["capability_overlap"]) - 3}', "mod"))
        if d["tracked"]:
            state = sync.get(d["article_id"]) if private_on else None
            if state in ("pending", "deferred", "applied"):
                chips.append(_chip("Battlecard " + state, "bc bc-" + state, "Private status from the triage database"))
            elif state == "not_applicable":
                pass
            else:
                who_t = d["acquirer_tracked"] or d["target_tracked"]
                chips.append(_chip("Check battlecard", "bc bc-check", f"{who_t} is a tracked vendor"))
        src = f' <span class="bd-src" title="Articles reporting this deal">{d["sources"]} sources</span>' if d["sources"] > 1 else ""
        rows.append(
            f'<li class="bd-deal" data-tracked="{1 if d["tracked"] else 0}">'
            f'<span class="bd-date">{esc(_day(d["date"]))}</span>'
            f'<div class="bd-dmain"><a class="bd-dtitle" href="{esc(d["url"])}" target="_blank" rel="noopener noreferrer" title="{esc(d["title"])}">{who}</a>{src}'
            f'<div class="bd-chips">{"".join(chips)}</div></div></li>')
    return "".join(rows)


def _deal_widgets(data: dict) -> dict:
    deals = data.get("deals")
    if deals is None:
        un = _unavailable("Deal detection")
        return {k: un for k in ("acquisitions", "themes", "counter", "watchlist")}
    now = _parse(data["now"])
    shown = [d for d in deals if d["security_relevant"] and d["date"] >= (now - timedelta(days=90)).isoformat()]
    hidden = sum(1 for d in deals if not d["security_relevant"] and d["date"] >= (now - timedelta(days=90)).isoformat())
    private_on = data.get("private") is not None
    sync = data.get("deal_sync") or {}
    out = {}
    if shown:
        extra = f' {hidden} deal(s) without a security angle are left out.' if hidden else ""
        out["acquisitions"] = (f'<ul class="bd-deals" id="ma-feed" data-filter="all">{_deal_rows(shown, sync, 14, private_on)}</ul>'
                               f'<p class="bd-foot">Detected from headlines by rules, newest first, last 90 days. Open the article to check the detail.{esc(extra)}</p>')
    else:
        out["acquisitions"] = _empty("No acquisitions detected in the last 90 days.")

    themes = ci_deals.theme_counts(shown)
    if themes:
        top = themes[0][1]
        bars = "".join(f'<li><span class="bd-tn">{esc(t)}</span><span class="bd-track"><i style="width:{max(6, round(100 * n / top))}%"></i></span><b>{n}</b></li>' for t, n in themes[:8])
        out["themes"] = f'<ul class="bd-themes">{bars}</ul>'
    else:
        out["themes"] = _empty("No deals to group yet.")

    tracked = sum(1 for d in shown if d["tracked"])
    untracked = len(shown) - tracked
    out["counter"] = (f'<div class="bd-count" role="group" aria-label="Filter the acquisitions feed">'
                      f'<button type="button" class="bd-cbtn" data-ma="tracked" aria-pressed="false"><b>{tracked}</b><span>Tracked</span><small>a vendor we follow is the buyer or the target</small></button>'
                      f'<button type="button" class="bd-cbtn" data-ma="untracked" aria-pressed="false"><b>{untracked}</b><span>Untracked</span><small>neither side is in our vendor list</small></button></div>'
                      f'<p class="bd-foot">Click a count to filter the feed to it; click again to clear. Untracked buyers are candidates for the Vendors to watch page.</p>')

    watch = ci_deals.watchlist(shown, now=now)
    if watch:
        items = []
        for d in watch[:8]:
            which = []
            if d["acquirer_tracked"]:
                which.append(f'{d["acquirer_tracked"]} (buyer)')
            if d["target_tracked"]:
                which.append(f'{d["target_tracked"]} (target)')
            mods = ", ".join(d["capability_overlap"][:3])
            items.append(f'<li class="bd-wrow"><div><a href="{esc(d["url"])}" target="_blank" rel="noopener noreferrer">{esc(d["acquirer"])} \u2192 {esc(d["target"])}</a>'
                         f'<span class="bd-wsub">{esc(" and ".join(which))} \u00b7 {esc(_day(d["date"]))}</span></div>'
                         f'<div class="bd-chips">{_chip(d["deal_status"].capitalize(), "st-" + d["deal_status"])}'
                         f'{"".join(_chip(m, "mod") for m in d["capability_overlap"][:3])}</div>'
                         f'<p class="bd-watch">Watch for product overlap in {esc(mods)}: roadmap, pricing and packaging changes.</p></li>')
        out["watchlist"] = f'<ul class="bd-wlist">{"".join(items)}</ul>'
    else:
        out["watchlist"] = _empty("No tracked-vendor deals with a capability overlap in the last 120 days.")
    out["_tracked_counts"] = (tracked, untracked)
    return out


def _events_html(data: dict) -> str:
    events = data.get("events")
    if events is None:
        return _unavailable("The events list")
    pills = [("all", "All"), ("tracked", "Tracked Vendors Only"), ("virtual", "Virtual / Webinars"), ("apac", "Philippines / APAC")]
    bar = "".join(f'<button type="button" class="bd-pill" data-ev="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(t)}</button>' for k, t in pills)
    rows = []
    for e in events:
        fmt = {"in-person": "In person", "virtual": "Virtual", "hybrid": "Hybrid", "unknown": ""}.get(e["format"], e["format"].capitalize())
        who = e["vendor"] or e["organizer"]
        bits = [b for b in (who, e["location"]) if b]
        sep = " \u00b7 "
        chips = ""
        if fmt:
            chips += _chip(fmt, "fmt")
        if e["status"] in ("tentative", "unconfirmed"):
            chips += _chip(e["status"].capitalize(), "st-" + e["status"], "Date not confirmed by the organizer" if e["status"] == "tentative" else "Found in news headlines: check the date")
        if e["tracked"]:
            chips += _chip("Tracked vendor", "bc bc-check", e["tracked_vendor"])
        name = (f'<a href="{esc(e["url"])}" target="_blank" rel="noopener noreferrer">{esc(e["title"])}</a>' if e["url"] else esc(e["title"]))
        rows.append(
            f'<li class="bd-ev" data-start="{esc(e["start"])}" data-end="{esc(e["end"])}" data-tracked="{1 if e["tracked"] else 0}" '
            f'data-virtual="{1 if e["virtual"] else 0}" data-region="{esc(e["region"])}">'
            f'<span class="bd-evd">{esc(_range(e["start"], e["end"]))}</span>'
            f'<div class="bd-evm"><span class="bd-evt">{name}</span><span class="bd-evs">{esc(sep.join(bits))}</span>'
            f'<div class="bd-chips">{chips}</div></div></li>')
    if not rows:
        body_list = _empty("No upcoming events yet. Add some to events_seed.json.")
    else:
        body_list = f'<ul class="bd-evlist" id="ev-list">{"".join(rows)}</ul>'
    return (f'<div class="bd-pills" role="group" aria-label="Filter events">{bar}</div>{body_list}'
            f'<p class="bd-empty" id="ev-none" hidden>No events match this filter.</p>'
            f'<div class="bd-evfoot"><span id="ev-count"></span><button type="button" class="bd-link" id="ev-more" hidden>Show more</button></div>')


def _health_html(data: dict) -> str:
    h, b = data.get("health"), data.get("blocks")
    if h is None and b is None:
        return _unavailable("Source health")
    parts = []
    if h:
        c = h["counts"]
        parts.append('<div class="bd-hcount">' + "".join(
            f'<div class="bd-h {cls}"><b>{c[k]}</b><span>{k}</span></div>' for k, cls in (("OK", "ok"), ("Failing", "bad"), ("Stale", "warn"))) + "</div>")
        if h["failing"]:
            parts.append('<h3 class="bd-sub">Failing feeds</h3><ul class="bd-flist">' + "".join(
                f'<li><span>{esc(r["name"])}</span><span class="bd-err">{esc(r["error"][:70] or "error")}</span><small>{r["failures"]}\u00d7</small></li>' for r in h["failing"]) + "</ul>")
        if h["stale"]:
            parts.append(f'<p class="bd-foot">Stale (no new articles lately): {esc(", ".join(h["stale"]))}</p>')
    if b is not None:
        if b["classes"]:
            parts.append('<h3 class="bd-sub">Block log: article pages that would not download</h3><ul class="bd-flist">' + "".join(
                f'<li><span>{esc(r["label"])}</span><small>{r["count"]}</small></li>' for r in b["classes"][:6]) + "</ul>")
            if b["domains"]:
                parts.append('<h3 class="bd-sub">Sites blocking us most</h3><ul class="bd-flist">' + "".join(
                    f'<li><span>{esc(r["domain"])}</span><span class="bd-err">{esc(r["main_label"])}</span><small>{r["count"]}</small></li>' for r in b["domains"]) + "</ul>")
        else:
            parts.append(_empty("No blocked downloads recorded for articles in the window."))
    return "".join(parts)


# ── Page fragments ──────────────────────────────────────────────────────────────────────────────────────────────────

def _group_options(export_groups: dict) -> str:
    out = []
    for kind, label, fmts in (("category", "By category", ("csv", "json", "md")), ("vendor", "By vendor", ("csv", "json"))):
        opts = []
        for name in export_groups.get(kind, []):
            safe = re.sub(r"[^a-z0-9_-]", "_", name.lower())
            for fmt in fmts:
                opts.append(f'<option value="digest__{kind}__{safe}.{fmt}">{esc(name)} ({fmt.upper()})</option>')
        if opts:
            out.append(f'<optgroup label="{label}">{"".join(opts)}</optgroup>')
    return "".join(out)


def render(data: dict, *, trending_html: str, movers_html: str, explorer_url: str, report_url: str, sources_url: str,
           export_groups: dict) -> dict:
    """Returns {"html", "css", "js"}: the board that replaces the article list on the dashboard."""
    deal = _deal_widgets(data)
    sections = {
        "kpi": _widget("kpi", "KPI Strip", _kpi_html(data)),
        "acquisitions": _widget("acquisitions", "Latest Acquisitions Feed", deal["acquisitions"], link=report_url + "archive/data/deals.json"),
        "themes": _widget("themes", "Consolidation Theme Breakdown", deal["themes"]),
        "counter": _widget("counter", "Tracked vs. Untracked M&A Counter", deal["counter"]),
        "watchlist": _widget("watchlist", "Integration & Overlap Watchlist", deal["watchlist"],
                             note="Tracked-vendor deals from the last 120 days whose articles share a capability module with the portfolio."),
        "events": _widget("events", "Upcoming Vendor Seminars & Conferences", _events_html(data),
                          note="Past events drop off automatically. Dates marked Tentative or Unconfirmed need a check before you rely on them."),
        "movers": _widget("movers", "Vendor Movers", movers_html or _empty("Nothing is moving against its baseline right now."), link=explorer_url + "#view=baseline"),
        "health": _widget("health", "Source Health & Block Log", _health_html(data), link=sources_url),
        "trending": _widget("trending", "Top 10 Topics", trending_html or _empty("No story has enough sources this week."),
                            note="The stories covered by the most sources in the last 7 days (the former Trending this week list)."),
    }
    order = [w[0] for w in WIDGETS]
    dash = (f'<div class="bd-bar"><div class="bd-bar-main">'
            f'<label for="history-select">History</label><select id="history-select" class="bd-sel"><option value="">Select a date</option></select>'
            f'<div class="bd-exports">'
            f'<a href="{report_url}archive/exports/digest.json" download="digest.json" class="export-btn export-json" title="Download all as JSON">\u2b07 JSON</a>'
            f'<a href="{report_url}archive/exports/digest.csv" download="digest.csv" class="export-btn export-csv" title="Download all as CSV">\u2b07 CSV</a>'
            f'<a href="{report_url}archive/exports/digest.md" download="digest.md" class="export-btn export-md" title="Download all as Markdown, one short line per article, ready to paste into an LLM">\u2b07 MD</a>'
            f'<select id="category-export-select" class="export-btn" aria-label="Download one group"><option value="">\u2b07 By group</option>{_group_options(export_groups)}</select>'
            f'</div></div>'
            f'<div class="bd-bar-side"><a class="bd-browse" href="{explorer_url}#view=articles">Browse all articles \u2192</a>'
            f'<div class="bd-cw"><button type="button" class="bd-gear" id="cw-btn" aria-expanded="false" aria-controls="cw-panel">'
            f'<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="2.2"/><path d="M8 1.5v1.8M8 12.7v1.8M1.5 8h1.8M12.7 8h1.8M3.4 3.4l1.3 1.3M11.3 11.3l1.3 1.3M3.4 12.6l1.3-1.3M11.3 4.7l1.3-1.3"/></svg>'
            f'<span>Customize widgets</span></button>'
            f'<div class="bd-panel" id="cw-panel" role="dialog" aria-label="Customize widgets" hidden>'
            f'<p class="bd-ph">Show on this dashboard</p><div id="cw-list"></div>'
            f'<div class="bd-pf"><button type="button" class="bd-link" id="cw-reset">Reset to defaults</button><span>Saved in this browser</span></div></div></div>'
            f'</div></div>'
            f'<div class="bd-board" id="bd-board">{"".join(sections[i] for i in order)}'
            f'<p class="bd-allhidden" id="bd-allhidden" hidden>Every widget is switched off. Open Customize widgets to turn some on.</p></div>')
    return {"html": dash, "css": BOARD_CSS, "js": "<script>" + BOARD_JS.replace("__REPORT_URL__", json.dumps(report_url))
            .replace("__DEFAULTS__", json.dumps({w[0]: w[2] for w in WIDGETS})) + "</script>"}


BOARD_CSS = r"""
  /* ── Dashboard widget board ── */
  .bd-bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 18px; padding: 16px 24px 0; }
  .bd-bar-main, .bd-bar-side, .bd-exports { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; }
  .bd-bar label { font-size: .75rem; color: var(--th-888-x); }
  .bd-sel { background: var(--th-1e2030-bg); color: var(--th-e0e0e0-x); border: 1px solid var(--th-2a2d3e-b); border-radius: 6px; padding: 6px 10px; font-size: .75rem; min-width: 150px; }
  .bd-sel:hover, .bd-sel:focus-visible { border-color: #DA291C; outline: none; }
  .bd-exports { margin-left: 6px; }
  .bd-exports select.export-btn { padding: 5px 10px; font-size: .75rem; cursor: pointer; }
  .bd-browse { font-size: .8rem; font-weight: 600; color: var(--th-strong); text-decoration: none; padding: 6px 12px; border: 1px solid var(--th-2a2d3e-b);
               border-radius: 6px; background: var(--th-1e2030-bg); }
  .bd-browse:hover, .bd-browse:focus-visible { border-color: #DA291C; outline: none; }
  .bd-cw { position: relative; }
  .bd-gear { display: inline-flex; align-items: center; gap: 7px; font: inherit; font-size: .8rem; font-weight: 600; color: var(--th-strong); background: var(--th-1e2030-bg);
             border: 1px solid var(--th-2a2d3e-b); border-radius: 6px; padding: 6px 12px; cursor: pointer; }
  .bd-gear svg { width: 15px; height: 15px; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; }
  .bd-gear:hover, .bd-gear:focus-visible, .bd-gear[aria-expanded="true"] { border-color: #DA291C; outline: none; }
  .bd-panel { position: absolute; right: 0; top: calc(100% + 8px); z-index: 60; width: min(320px, 90vw); background: var(--th-1a1d27-bg); border: 1px solid var(--th-343850-b);
              border-radius: 10px; padding: 12px 14px; box-shadow: 0 12px 32px rgba(0,0,0,.35); }
  .bd-panel[hidden] { display: none; }
  .bd-ph { font-size: .68rem; text-transform: uppercase; letter-spacing: .07em; color: var(--th-7d8299-x); font-weight: 700; margin-bottom: 6px; }
  .bd-sw { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 7px 0; font-size: .82rem; color: var(--th-e0e0e0-x); cursor: pointer; border-top: 1px solid var(--th-222638-x); }
  .bd-sw:first-child { border-top: 0; }
  .bd-sw input { position: absolute; opacity: 0; pointer-events: none; }
  .bd-sw i { flex: none; width: 34px; height: 18px; border-radius: 999px; background: var(--th-3a3e52-bg); position: relative; transition: background .15s; }
  .bd-sw i::after { content: ""; position: absolute; top: 2px; left: 2px; width: 14px; height: 14px; border-radius: 50%; background: #fff; transition: transform .15s; }
  .bd-sw input:checked + i { background: #DA291C; }
  .bd-sw input:checked + i::after { transform: translateX(16px); }
  .bd-sw input:focus-visible + i { outline: 2px solid var(--th-7fb4ff-c); outline-offset: 2px; }
  .bd-pf { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 8px; padding-top: 8px; border-top: 1px solid var(--th-222638-x); font-size: .7rem; color: var(--th-7d8299-x); }
  .bd-link { background: none; border: 0; padding: 0; font: inherit; font-size: .76rem; color: var(--th-7fb4ff-c); cursor: pointer; text-decoration: underline; }
  .bd-board { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); grid-auto-rows: 8px; grid-auto-flow: dense; gap: 0 14px; padding: 16px 24px 0; align-items: start; }
  .bd-board > .bd-w { align-self: start; }
  .bd-w { background: var(--th-1a1d27-bg); border: 1px solid var(--th-2a2d3e-b); border-radius: 10px; padding: 14px 16px; min-width: 0; }
  .bd-w[hidden] { display: none; }
  html[data-theme="light"] .bd-w { box-shadow: 0 1px 2px rgba(20,30,50,.06); }
  #w-kpi, #w-health { grid-column: 1 / -1; }
  @media (min-width: 780px) { #w-trending { grid-column: span 2; } }
  #w-kpi { background: transparent; border: 0; padding: 0; }
  #w-kpi .bd-wh { display: none; }
  .bd-wh { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-bottom: 8px; }
  .bd-wh h2 { font-size: .92rem; color: var(--th-strong); font-weight: 700; }
  .bd-more { font-size: .72rem; color: var(--th-8a8fa3-x); text-decoration: none; white-space: nowrap; }
  .bd-more:hover, .bd-more:focus-visible { color: var(--th-strong); text-decoration: underline; outline: none; }
  .bd-note, .bd-foot { font-size: .72rem; color: var(--th-7d8299-x); line-height: 1.45; margin: 0 0 8px; }
  .bd-foot { margin: 8px 0 0; }
  .bd-empty { font-size: .8rem; color: var(--th-888-x); padding: 6px 0; }
  .bd-allhidden { grid-column: 1 / -1; text-align: center; color: var(--th-888-x); padding: 40px 0; font-size: .9rem; }
  #w-movers .movers, #w-trending .trending { padding: 0; }
  #w-movers .mv-head, #w-trending .trending-head { display: none; }
  #w-movers .mv-note { display: block; }

  .bd-kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; }
  .bd-kpi { background: var(--th-1a1d27-bg); border: 1px solid var(--th-2a2d3e-b); border-radius: 10px; padding: 12px 16px; display: flex; flex-direction: column; gap: 2px; }
  html[data-theme="light"] .bd-kpi { box-shadow: 0 1px 2px rgba(20,30,50,.06); }
  .bd-kl { font-size: .66rem; text-transform: uppercase; letter-spacing: .07em; color: var(--th-7d8299-x); font-weight: 700; }
  .bd-kpi b { font-size: 1.9rem; line-height: 1.15; color: var(--th-strong); font-variant-numeric: tabular-nums; }
  .bd-ks { font-size: .72rem; color: var(--th-8a8fa3-x); }
  .bd-good b { color: var(--th-9fd3a8-c); } .bd-warn b { color: var(--th-f0b84a-c); } .bd-bad b { color: var(--th-ff8a80-c); }
  .bd-priv { border-style: dashed; }

  .bd-deals, .bd-evlist, .bd-wlist, .bd-themes, .bd-flist { list-style: none; padding: 0; margin: 0; }
  .bd-deal, .bd-ev { display: grid; grid-template-columns: 74px 1fr; gap: 10px; padding: 8px 0; border-top: 1px solid var(--th-222638-x); }
  .bd-deal:first-child, .bd-ev:first-child { border-top: 0; }
  #w-acquisitions[data-filter="tracked"] .bd-deal[data-tracked="0"], #w-acquisitions[data-filter="untracked"] .bd-deal[data-tracked="1"] { display: none; }
  .bd-date, .bd-evd { font-size: .74rem; color: var(--th-8a8fa3-x); font-variant-numeric: tabular-nums; padding-top: 2px; }
  .bd-evd { font-size: .72rem; }
  .bd-ev { grid-template-columns: 108px 1fr; }
  .bd-dtitle { font-size: .86rem; font-weight: 600; color: var(--th-strong); text-decoration: none; }
  .bd-dtitle:hover, .bd-dtitle:focus-visible, .bd-evt a:hover, .bd-wrow a:hover { text-decoration: underline; outline: none; }
  .bd-arrow { color: #DA291C; font-weight: 700; }
  .bd-src { font-size: .68rem; color: var(--th-7d8299-x); margin-left: 6px; }
  .bd-chips { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 4px; }
  .bd-chip { font-size: .66rem; font-weight: 600; line-height: 1.5; padding: 0 7px; border-radius: 999px; border: 1px solid var(--th-343850-b); color: var(--th-aab0c4-x); background: var(--th-1e2030-bg); white-space: nowrap; }
  .st-completed { color: var(--th-9fd3a8-c); border-color: currentColor; }
  .st-announced, .st-approved { color: var(--th-7fb4ff-c); border-color: currentColor; }
  .st-rumored, .st-tentative, .st-unconfirmed { color: var(--th-f0b84a-c); border-color: currentColor; }
  .st-terminated { color: var(--th-ff8a80-c); border-color: currentColor; }
  .bd-chip.val { color: var(--th-strong); }
  .bd-chip.mod { color: var(--th-8a8fa3-x); border-style: dashed; }
  .bd-chip.theme { color: var(--th-strong); background: var(--th-1f2231-x); }
  .bd-ovl { font-size: .64rem; text-transform: uppercase; letter-spacing: .06em; color: var(--th-7d8299-x); align-self: center; margin-left: 2px; }
  .bc-check { color: var(--th-f0b84a-c); border-color: currentColor; }
  .bc-pending { color: var(--th-ff8a80-c); border-color: currentColor; }
  .bc-deferred { color: var(--th-f0b84a-c); border-color: currentColor; }
  .bc-applied { color: var(--th-9fd3a8-c); border-color: currentColor; }

  .bd-themes li { display: grid; grid-template-columns: minmax(120px, 1.1fr) 2fr 26px; align-items: center; gap: 10px; padding: 4px 0; font-size: .78rem; color: var(--th-e0e0e0-x); }
  .bd-themes .bd-track { display: block; height: 8px; border-radius: 4px; background: var(--th-1f2231-x); padding: 0; overflow: hidden; }
  .bd-themes .bd-track i { display: block; height: 100%; background: #DA291C; border-radius: 4px; }
  .bd-themes b { text-align: right; font-variant-numeric: tabular-nums; color: var(--th-strong); }
  .bd-count { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
  .bd-cbtn { font: inherit; text-align: left; background: var(--th-1e2030-bg); color: var(--th-e0e0e0-x); border: 1px solid var(--th-2a2d3e-b); border-radius: 8px; padding: 10px 12px; cursor: pointer; display: flex; flex-direction: column; gap: 1px; }
  .bd-cbtn b { font-size: 1.7rem; line-height: 1.1; color: var(--th-strong); font-variant-numeric: tabular-nums; }
  .bd-cbtn span { font-size: .78rem; font-weight: 600; }
  .bd-cbtn small { font-size: .66rem; color: var(--th-7d8299-x); line-height: 1.35; }
  .bd-cbtn:hover, .bd-cbtn:focus-visible { border-color: #DA291C; outline: none; }
  .bd-cbtn[aria-pressed="true"] { border-color: #DA291C; box-shadow: inset 0 0 0 1px #DA291C; }

  .bd-wrow { padding: 9px 0; border-top: 1px solid var(--th-222638-x); }
  .bd-wrow:first-child { border-top: 0; }
  .bd-wrow a { font-size: .85rem; font-weight: 600; color: var(--th-strong); text-decoration: none; }
  .bd-wsub { display: block; font-size: .72rem; color: var(--th-8a8fa3-x); margin-top: 1px; }
  .bd-watch { font-size: .74rem; color: var(--th-888-x); margin: 5px 0 0; }

  .bd-pills { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px; }
  .bd-pill { font: inherit; font-size: .74rem; font-weight: 600; color: var(--th-aab0c4-x); background: var(--th-1e2030-bg); border: 1px solid var(--th-2a2d3e-b); border-radius: 999px; padding: 4px 12px; cursor: pointer; }
  .bd-pill:hover, .bd-pill:focus-visible { border-color: #DA291C; outline: none; }
  .bd-pill[aria-pressed="true"] { background: #DA291C; border-color: #DA291C; color: #fff; }
  .bd-evt { display: block; font-size: .86rem; font-weight: 600; }
  .bd-evt a { color: var(--th-strong); text-decoration: none; }
  .bd-evs { display: block; font-size: .72rem; color: var(--th-8a8fa3-x); }
  .bd-ev[hidden] { display: none; }
  .bd-evfoot { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 8px; font-size: .72rem; color: var(--th-7d8299-x); }

  .bd-hcount { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 4px; }
  .bd-h { display: flex; align-items: baseline; gap: 6px; padding: 6px 12px; border: 1px solid var(--th-2a2d3e-b); border-radius: 8px; background: var(--th-1e2030-bg); }
  .bd-h b { font-size: 1.3rem; font-variant-numeric: tabular-nums; } .bd-h span { font-size: .72rem; color: var(--th-8a8fa3-x); }
  .bd-h.ok b { color: var(--th-9fd3a8-c); } .bd-h.bad b { color: var(--th-ff8a80-c); } .bd-h.warn b { color: var(--th-f0b84a-c); }
  .bd-sub { font-size: .66rem; text-transform: uppercase; letter-spacing: .07em; color: var(--th-7d8299-x); font-weight: 700; margin: 12px 0 4px; }
  .bd-flist li { display: grid; grid-template-columns: 1fr auto 40px; gap: 10px; padding: 4px 0; border-top: 1px solid var(--th-222638-x); font-size: .78rem; color: var(--th-e0e0e0-x); }
  .bd-flist li:first-child { border-top: 0; }
  .bd-flist li > span:first-child { min-width: 0; overflow-wrap: anywhere; }
  .bd-flist small { text-align: right; color: var(--th-8a8fa3-x); font-variant-numeric: tabular-nums; }
  .bd-err { color: var(--th-ff8a80-c); font-size: .72rem; }
  @media (max-width: 700px) {
    .bd-bar, .bd-board { padding-left: 16px; padding-right: 16px; }
    .bd-deal, .bd-ev { grid-template-columns: 1fr; gap: 2px; }
    .bd-flist li { grid-template-columns: 1fr 40px; } .bd-flist .bd-err { grid-column: 1 / -1; order: 3; }
  }
"""

BOARD_JS = r"""
(function () {
  var KEY = 'ciWidgets', DEFAULTS = __DEFAULTS__, REPORT = __REPORT_URL__;
  function safe(fn) { try { fn(); } catch (err) { if (window.console) console.error('dashboard board:', err); } }
  function load(k) { try { return JSON.parse(localStorage.getItem(k) || 'null') || {}; } catch (e) { return {}; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage blocked */ } }
  function $(id) { return document.getElementById(id); }

  // ── widget switches ──
  safe(function () {
    var widgets = Array.prototype.slice.call(document.querySelectorAll('.bd-w'));
    var list = $('cw-list'), panel = $('cw-panel'), btn = $('cw-btn'), none = $('bd-allhidden');
    function isOn(id, state) { return state[id] === undefined ? DEFAULTS[id] !== false : !!state[id]; }
    function apply() {
      var state = load(KEY), shown = 0;
      widgets.forEach(function (w) { var on = isOn(w.dataset.widget, state); w.hidden = !on; shown += on; });
      if (none) none.hidden = shown > 0;
      Array.prototype.forEach.call(list.querySelectorAll('input'), function (i) { i.checked = isOn(i.dataset.id, state); });
    }
    widgets.forEach(function (w) {
      var row = document.createElement('label'); row.className = 'bd-sw';
      var text = document.createElement('span'); text.textContent = w.dataset.title;
      var input = document.createElement('input'); input.type = 'checkbox'; input.setAttribute('role', 'switch'); input.dataset.id = w.dataset.widget;
      var track = document.createElement('i');
      input.addEventListener('change', function () { var s = load(KEY); s[input.dataset.id] = input.checked; save(KEY, s); apply(); });
      row.appendChild(text); row.appendChild(input); row.appendChild(track); list.appendChild(row);
    });
    function toggle(open) { panel.hidden = !open; btn.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    btn.addEventListener('click', function (e) { e.stopPropagation(); toggle(panel.hidden); });
    panel.addEventListener('click', function (e) { e.stopPropagation(); });
    document.addEventListener('click', function () { if (!panel.hidden) toggle(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { toggle(false); btn.focus(); } });
    $('cw-reset').addEventListener('click', function () { try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ } apply(); });
    apply();
  });

  // ── tracked / untracked filter for the acquisitions feed ──
  safe(function () {
    var feed = $('w-acquisitions'), buttons = document.querySelectorAll('.bd-cbtn');
    if (!buttons.length) return;
    function set(v) {
      if (feed) feed.dataset.filter = v;
      Array.prototype.forEach.call(buttons, function (b) { b.setAttribute('aria-pressed', b.dataset.ma === v ? 'true' : 'false'); });
      try { if (v === 'all') localStorage.removeItem('ciMaFilter'); else localStorage.setItem('ciMaFilter', v); } catch (e) { /* ignore */ }
    }
    Array.prototype.forEach.call(buttons, function (b) {
      b.addEventListener('click', function () { set(b.getAttribute('aria-pressed') === 'true' ? 'all' : b.dataset.ma); });
    });
    var saved = null; try { saved = localStorage.getItem('ciMaFilter'); } catch (e) { /* ignore */ }
    set(saved === 'tracked' || saved === 'untracked' ? saved : 'all');
  });

  // ── events: filter pills, hide past events (by the viewer's own date), show more ──
  safe(function () {
    var list = $('ev-list'); if (!list) return;
    var rows = Array.prototype.slice.call(list.children), pills = document.querySelectorAll('.bd-pill');
    var none = $('ev-none'), count = $('ev-count'), more = $('ev-more'), LIMIT = 10, expanded = false, mode = 'all';
    var d = new Date(), today = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    function upcoming(r) {   // an event with no known end date stays one more day
      var end = r.dataset.end || r.dataset.start;
      if (end === r.dataset.start) { var t = new Date(end + 'T00:00:00'); t.setDate(t.getDate() + 1); end = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }
      return end >= today;
    }
    function matches(r) {
      if (mode === 'tracked') return r.dataset.tracked === '1';
      if (mode === 'virtual') return r.dataset.virtual === '1';
      if (mode === 'apac') return r.dataset.region === 'ph' || r.dataset.region === 'apac';
      return true;
    }
    function draw() {
      var live = rows.filter(upcoming), hit = live.filter(matches), shown = 0;
      rows.forEach(function (r) { r.hidden = true; });
      hit.forEach(function (r, i) { if (expanded || i < LIMIT) { r.hidden = false; shown++; } });
      none.hidden = hit.length > 0;
      count.textContent = hit.length + ' upcoming event' + (hit.length === 1 ? '' : 's') + (mode === 'all' ? '' : ' in this filter') + (live.length !== hit.length ? ' of ' + live.length : '');
      more.hidden = hit.length <= LIMIT; more.textContent = expanded ? 'Show fewer' : 'Show all ' + hit.length;
    }
    Array.prototype.forEach.call(pills, function (p) {
      p.addEventListener('click', function () {
        mode = p.dataset.ev; expanded = false;
        Array.prototype.forEach.call(pills, function (q) { q.setAttribute('aria-pressed', q === p ? 'true' : 'false'); });
        draw();
      });
    });
    more.addEventListener('click', function () { expanded = !expanded; draw(); });
    draw();
  });

  // ── Masonry: each widget spans as many 8px rows as it is tall, so widgets of different heights pack into columns ──
  safe(function () {
    var board = $('bd-board'); if (!board) return;
    var ROW = 8, GAP = 14;
    function span(w) { w.style.gridRowEnd = 'span ' + Math.max(1, Math.ceil((w.getBoundingClientRect().height + GAP) / ROW)); }
    function all() { return Array.prototype.slice.call(board.querySelectorAll('.bd-w')); }
    function relayout() { all().forEach(span); }
    if (window.ResizeObserver) {
      var ro = new ResizeObserver(function (es) { es.forEach(function (e) { span(e.target); }); });
      all().forEach(function (w) { ro.observe(w); });
    }
    window.addEventListener('resize', relayout);
    window.addEventListener('load', relayout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(relayout);
    relayout();
  });

  // ── history select ──
  safe(function () {
    var sel = $('history-select'); if (!sel) return;
    sel.addEventListener('change', function () { if (sel.value) window.location.href = sel.value; });
    fetch(REPORT + 'history.json').then(function (r) { return r.json(); }).then(function (history) {
      var cur = window.location.href.split('?')[0].replace(/\/+$/, '');
      history.forEach(function (h) {
        var o = document.createElement('option'); o.value = h.url; o.textContent = h.label;
        if (cur === h.url.replace(/\/+$/, '')) o.selected = true;
        sel.appendChild(o);
      });
    }).catch(function () { /* history is optional */ });
  });

  // ── exports ──
  safe(function () {
    async function downloadFile(url, name, setBusy) {
      setBusy(true);
      try {
        var res = await fetch(url, { cache: 'no-cache' });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        var href = URL.createObjectURL(await res.blob());
        var a = document.createElement('a'); a.href = href; a.download = name; document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(href); }, 4000);
      } catch (err) {
        var b = document.createElement('a'); b.href = url; b.download = name; document.body.appendChild(b); b.click(); b.remove();
      } finally { setBusy(false); }
    }
    Array.prototype.forEach.call(document.querySelectorAll('a.export-json, a.export-csv, a.export-md'), function (link) {
      var label = link.textContent;
      link.addEventListener('click', function (e) {
        e.preventDefault();
        if (link.getAttribute('aria-busy') === 'true') return;
        downloadFile(link.href, link.getAttribute('download') || '', function (busy) { link.textContent = busy ? 'Preparing\u2026' : label; link.setAttribute('aria-busy', busy ? 'true' : 'false'); });
      });
    });
    var sel = $('category-export-select'); if (!sel) return;
    sel.addEventListener('change', function () {
      var file = sel.value; if (!file) return;
      var prefix = location.pathname.indexOf('/archive/') !== -1 ? 'exports/' : 'archive/exports/', first = sel.options[0];
      sel.value = '';
      downloadFile(prefix + file, file, function (busy) { first.textContent = busy ? 'Preparing\u2026' : '\u2b07 By group'; sel.disabled = busy; });
    });
  });
})();
"""


def export_groups_from(buckets_category: dict, buckets_vendor: dict) -> dict:
    return {"category": [c for c, items in buckets_category.items() if items],
            "vendor": sorted((v for v, items in buckets_vendor.items() if items), key=str.lower)}
