"""Upcoming vendor seminars and conferences for the CI Overwatch dashboard.

Storage: a public SQLite table, events, in archive/data/events.db (override the path with CI_EVENTS_DB).
Three sources feed it:
  seed       events_seed.json in the repository root: major annual anchors you maintain by hand (always applied).
  directory  one request to https://infosec-conferences.com/country/philippines/ (robots.txt checked first, at most once
             a week, a generic user agent, conditional GET when the site supports it).
  news       targeted Google News RSS searches for flagship vendor events and APAC conferences. A headline only becomes
             an event when it carries a date in the future; those rows are marked 'unconfirmed'.
The two network sources run at most once every REFRESH_DAYS days (or when forced); the seed is synced on every run and
changes the database only when an entry is new or edited. Past events (end date before today) are hidden when the
page is built and again in the browser, and marked 'archived' during the weekly refresh.

    python ci_events.py refresh [--force] [--offline]    run the weekly refresh now
    python ci_events.py migrate [--dry-run]              create or upgrade the database
    python ci_events.py list                             upcoming events as the dashboard sees them
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import date, datetime, timedelta, timezone

import ci_db

SCHEMA_VERSION = 1
REFRESH_DAYS = 7
DIRECTORY_URL = "https://infosec-conferences.com/country/philippines/"
USER_AGENT = "CI-Overwatch-events/1.0 (weekly dashboard refresh)"
SOURCE_PRIORITY = {"seed": 3, "directory": 2, "news": 1}
STATUSES = ("confirmed", "tentative", "unconfirmed", "archived", "cancelled")

TABLES = {
    "events": {
        "columns": [
            ("id", "INTEGER PRIMARY KEY AUTOINCREMENT"),
            ("title", "TEXT NOT NULL DEFAULT ''"),
            ("vendor", "TEXT"),
            ("organizer", "TEXT"),
            ("event_date_start", "TEXT NOT NULL DEFAULT ''"),
            ("event_date_end", "TEXT"),
            ("format", "TEXT"),
            ("location", "TEXT"),
            ("url", "TEXT"),
            ("source_type", "TEXT NOT NULL DEFAULT 'seed'"),
            ("status", "TEXT NOT NULL DEFAULT 'confirmed'"),
            ("last_checked_at", "TEXT"),
            ("dedupe_key", "TEXT NOT NULL DEFAULT ''"),
        ],
    },
    "events_meta": {"columns": [("key", "TEXT PRIMARY KEY"), ("value", "TEXT")]},
}
INDEXES = [
    ("uq_events_dedupe", "CREATE UNIQUE INDEX IF NOT EXISTS uq_events_dedupe ON events(dedupe_key) WHERE dedupe_key <> ''"),
    ("idx_events_start", "CREATE INDEX IF NOT EXISTS idx_events_start ON events(event_date_start)"),
    ("idx_events_status", "CREATE INDEX IF NOT EXISTS idx_events_status ON events(status)"),
]

# Flagship vendor events and APAC conferences searched in Google News (vendor is filled in when the query names one).
NEWS_QUERIES = [
    ("CrowdStrike", '"Fal.Con" CrowdStrike {y}'),
    ("Palo Alto Networks", '"Palo Alto Networks" Ignite {y} event'),
    ("Microsoft", 'Microsoft Ignite {y} security'),
    ("Zscaler", 'Zscaler "Zenith Live" {y}'),
    ("SentinelOne", 'SentinelOne OneCon {y}'),
    ("Fortinet", 'Fortinet Accelerate {y}'),
    ("Cisco", 'Cisco Live {y} security'),
    ("Okta", 'Okta Oktane {y}'),
    ("Check Point", 'Check Point CPX {y}'),
    ("", 'cybersecurity conference Philippines {y}'),
    ("", 'Manila cybersecurity summit {y}'),
    ("", 'APAC cybersecurity conference {y} Singapore OR Tokyo OR Sydney'),
    ("", 'cybersecurity vendor webinar {y} register'),
]

_PH = ("philippines", "manila", "makati", "taguig", "pasay", "cebu", "davao", "quezon city", "bgc", "pasig", "mandaluyong")
_APAC = ("singapore", "tokyo", "japan", "osaka", "sydney", "melbourne", "australia", "canberra", "brisbane", "seoul", "korea", "india", "mumbai",
         "bangalore", "bengaluru", "delhi", "hyderabad", "chennai", "hong kong", "taipei", "taiwan", "jakarta", "indonesia", "bangkok", "thailand",
         "kuala lumpur", "malaysia", "vietnam", "hanoi", "ho chi minh", "new zealand", "auckland", "china", "shanghai", "beijing", "shenzhen",
         "apac", "asia pacific", "asia-pacific", "asia")

_MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
_MON = r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
_DASH = r"\s*[-–—]\s*"
_D_MDY = re.compile(rf"\b{_MON}\.?\s+(\d{{1,2}})(?:{_DASH}(?:{_MON}\.?\s+)?(\d{{1,2}}))?,?\s+(20\d\d)\b", re.I)
_D_DMY = re.compile(rf"\b(\d{{1,2}})(?:{_DASH}(\d{{1,2}}))?\s+{_MON}\.?,?\s+(20\d\d)\b", re.I)
_EVENT_WORDS = re.compile(r"\b(conference|summit|webinar|expo|event|keynote|symposium|congress|forum|workshop|\.conf|fal\.con|ignite|oktane|"
                          r"zenith live|onecon|cpx|accelerate|cisco live|black hat|def ?con|rsac)\b", re.I)
_REGISTER_WORDS = re.compile(r"\b(register|registration|save the date|dates? announced|agenda|speakers?|call for papers|cfp|tickets?|returns? to|will (?:be )?held|kicks? off)\b", re.I)


# ── Pure helpers ────────────────────────────────────────────────────────────────────────────────────────────────────

def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def dedupe_key(title: str, start: str, location: str) -> str:
    """(title, start date, location) as one comparable string; the location is reduced to its first part."""
    first = (location or "").split(",")[0]
    return f"{norm(title)}|{start}|{norm(first)}"


def region_of(location: str) -> str:
    """'ph' for the Philippines, 'apac' for the rest of Asia-Pacific, else 'other'."""
    low = (location or "").lower()
    if any(re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low) for w in _PH):
        return "ph"
    if any(re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low) for w in _APAC):
        return "apac"
    return "other"


def is_virtual(fmt: str, title: str) -> bool:
    return (fmt or "").lower() in ("virtual", "hybrid", "online") or bool(re.search(r"\b(webinar|virtual|online)\b", title or "", re.I))


def _iso(y: int, m: int, d: int) -> str | None:
    try:
        return date(y, m, d).isoformat()
    except ValueError:
        return None


def find_dates(text: str) -> tuple[str, str] | None:
    """The first (start, end) date range in a headline, as ISO strings, or None."""
    m = _D_MDY.search(text or "")
    if m:
        m1, d1, m2, d2, year = m.group(1), int(m.group(2)), m.group(3), m.group(4), int(m.group(5))
        mon1 = _MONTHS[m1[:3].lower()]
        mon2 = _MONTHS[m2[:3].lower()] if m2 else mon1
        start = _iso(year, mon1, d1)
        end = _iso(year, mon2, int(d2)) if d2 else start
        if start and end:
            return start, end
    m = _D_DMY.search(text or "")
    if m:
        d1, d2, mon, year = int(m.group(1)), m.group(2), _MONTHS[m.group(3)[:3].lower()], int(m.group(4))
        start = _iso(year, mon, d1)
        end = _iso(year, mon, int(d2)) if d2 else start
        if start and end:
            return start, end
    return None


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


# ── Database ────────────────────────────────────────────────────────────────────────────────────────────────────────

def db_path(data_dir: str) -> str:
    return (os.environ.get("CI_EVENTS_DB") or "").strip() or os.path.join(data_dir, "events.db")


def migrate(path: str, dry_run: bool = False) -> dict:
    return ci_db.ensure_schema(path, TABLES, INDEXES, SCHEMA_VERSION,
                               backup_dir=os.environ.get("CI_DB_BACKUP_DIR") or os.path.join(os.getcwd(), ".ci_backups"),
                               dry_run=dry_run)


def _meta(conn, key: str, default: str = "") -> str:
    row = conn.execute("SELECT value FROM events_meta WHERE key = ?", (key,)).fetchone()
    return row[0] if row else default


def _set_meta(conn, key: str, value: str) -> None:
    conn.execute("INSERT INTO events_meta (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value", (key, value))


_FIELDS = ("title", "vendor", "organizer", "event_date_start", "event_date_end", "format", "location", "url", "status")


def upsert(conn, ev: dict, source_type: str, now_iso: str, touch: bool = False) -> str:
    """Add an event or refresh an existing one. Returns 'added', 'updated' or 'same'.

    The same event from two sources is one row (same title, start and location); the source with the higher
    priority (seed > directory > news) decides the fields. last_checked_at moves only when touch=True or a field changed.
    """
    start = (ev.get("event_date_start") or "").strip()
    title = _clean(ev.get("title", ""))
    if not title or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", start):
        return "same"
    row = {k: str(ev.get(k) or "").strip() for k in _FIELDS}
    row["title"] = title
    row["event_date_end"] = row["event_date_end"] or None
    row["format"] = (row["format"] or "unknown").lower()
    status = row["status"] if row["status"] in STATUSES else "confirmed"
    row["status"] = status
    key = dedupe_key(title, start, row["location"] or "")
    old = conn.execute("SELECT * FROM events WHERE dedupe_key = ?", (key,)).fetchone()
    if old is None:
        conn.execute(
            "INSERT INTO events (title, vendor, organizer, event_date_start, event_date_end, format, location, url, source_type, "
            "status, last_checked_at, dedupe_key) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (row["title"], row["vendor"], row["organizer"], start, row["event_date_end"], row["format"], row["location"], row["url"],
             source_type, status, now_iso, key))
        return "added"
    if SOURCE_PRIORITY.get(source_type, 0) < SOURCE_PRIORITY.get(old["source_type"], 0):
        if touch:
            conn.execute("UPDATE events SET last_checked_at = ? WHERE id = ?", (now_iso, old["id"]))
        return "same"
    new_vals = {k: row[k] for k in ("title", "vendor", "organizer", "event_date_end", "format", "url")}
    new_vals["source_type"] = source_type
    # an archived or cancelled row stays so unless a stronger source says otherwise
    new_vals["status"] = status if old["status"] not in ("archived",) or source_type == "seed" else old["status"]
    changed = {k: v for k, v in new_vals.items() if (old[k] or None) != (v or None)}
    if source_type != "seed":  # a weaker source never blanks what is already known; the seed is authoritative and may
        changed = {k: v for k, v in changed.items() if v}
    if changed:
        sets = ", ".join(f"{k} = ?" for k in changed) + ", last_checked_at = ?"
        conn.execute(f"UPDATE events SET {sets} WHERE id = ?", list(changed.values()) + [now_iso, old["id"]])
        return "updated"
    if touch:
        conn.execute("UPDATE events SET last_checked_at = ? WHERE id = ?", (now_iso, old["id"]))
    return "same"


def load_seed(path: str) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as exc:
        if os.path.exists(path):
            print(f"  [WARN] events seed unreadable ({exc}); skipped.", file=sys.stderr)
        return []
    items = data.get("events", []) if isinstance(data, dict) else data
    return [e for e in items if isinstance(e, dict)]


def sync_seed(conn, seed: list[dict], now_iso: str, touch: bool = False) -> dict:
    counts = {"added": 0, "updated": 0, "same": 0}
    for ev in seed:
        counts[upsert(conn, ev, "seed", now_iso, touch=touch)] += 1
    return counts


# ── Network sources ─────────────────────────────────────────────────────────────────────────────────────────────────

def _read_directory(html_text: str) -> list[dict]:
    """Events from the infosec-conferences.com country page: the JSON-LD list gives title and link, the date is in the
    link (/event/YYYYMMDD-...), and each card gives organizer, location and format."""
    items: list[dict] = []
    for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html_text, re.S):
        try:
            data = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(data, dict) and data.get("@type") == "ItemList":
            for el in data.get("itemListElement", []):
                items.append({"title": el.get("name", ""), "url": el.get("url", "")})
    cards = {}
    for card in re.finditer(r'<details class="ic-ev".*?</details>', html_text, re.S):
        block = card.group(0)
        link = re.search(r'<a href="([^"]+/event/[^"]+)">([^<]+)</a>\s*<small>([^<]*)</small>', block)
        if not link:
            continue
        organizer, _, place = link.group(3).partition("·")
        info = dict(re.findall(r"<dt>([^<]+)</dt><dd>([^<]*)</dd>", block))
        cards[link.group(1)] = {"organizer": _clean(organizer), "location": _clean(info.get("Location") or place),
                                "format": _clean(info.get("Format", "")).lower().replace("physical", "in-person")}
    events = []
    for it in items:
        m = re.search(r"/event/(\d{4})(\d{2})(\d{2})-", it["url"])
        if not m:
            continue
        start = _iso(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if not start:
            continue
        extra = cards.get(it["url"], {})
        loc = extra.get("location", "")
        events.append({"title": it["title"], "vendor": "", "organizer": extra.get("organizer", ""), "event_date_start": start,
                       "event_date_end": "", "format": extra.get("format", "in-person"),
                       "location": (loc + ", Philippines") if loc and "philippines" not in loc.lower() else (loc or "Philippines"),
                       "url": it["url"], "status": "confirmed"})
    return events


def fetch_directory(meta_get=None, meta_set=None) -> list[dict]:
    """One polite request: robots.txt first, conditional GET when the site gave a validator last time."""
    parts = urllib.parse.urlsplit(DIRECTORY_URL)
    robots = urllib.robotparser.RobotFileParser()
    robots.set_url(f"{parts.scheme}://{parts.netloc}/robots.txt")
    try:
        req = urllib.request.Request(robots.url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as resp:
            robots.parse(resp.read().decode("utf-8", "replace").splitlines())
    except Exception as exc:
        print(f"  [WARN] events: could not read robots.txt ({exc}); directory skipped.", file=sys.stderr)
        return []
    if not robots.can_fetch(USER_AGENT, DIRECTORY_URL):
        print("  [INFO] events: robots.txt does not allow the directory page; skipped.", file=sys.stderr)
        return []
    headers = {"User-Agent": USER_AGENT, "Accept": "text/html"}
    if meta_get:
        if meta_get("dir_etag"):
            headers["If-None-Match"] = meta_get("dir_etag")
        if meta_get("dir_modified"):
            headers["If-Modified-Since"] = meta_get("dir_modified")
    try:
        with urllib.request.urlopen(urllib.request.Request(DIRECTORY_URL, headers=headers), timeout=30) as resp:
            body = resp.read(3_000_000).decode("utf-8", "replace")
            if meta_set:
                meta_set("dir_etag", resp.headers.get("ETag", ""))
                meta_set("dir_modified", resp.headers.get("Last-Modified", ""))
    except urllib.error.HTTPError as exc:
        if exc.code != 304:
            print(f"  [WARN] events: directory answered HTTP {exc.code}; skipped.", file=sys.stderr)
        return []
    except Exception as exc:
        print(f"  [WARN] events: directory unreachable ({exc}); skipped.", file=sys.stderr)
        return []
    return _read_directory(body)


def events_from_news(fetch_feed, tracked_vendor, today: date, years=None) -> list[dict]:
    """Google News search headlines that announce a future-dated event. fetch_feed(name, url) is the digest's own RSS reader."""
    years = years or [today.year, today.year + 1]
    found: dict[str, dict] = {}
    for vendor, template in NEWS_QUERIES:
        for y in years:
            query = template.format(y=y)
            url = "https://news.google.com/rss/search?q=" + urllib.parse.quote_plus(query) + "&hl=en-US&gl=US&ceid=US:en"
            time.sleep(0.4)  # a gentle pace: about 26 searches once a week
            try:
                articles = fetch_feed("Events: " + query, url)
            except Exception as exc:
                print(f"  [WARN] events: news query failed ({exc})", file=sys.stderr)
                continue
            for a in articles:
                title = _clean(a.get("title", ""))
                text = title + " " + _clean(a.get("feed_text", ""))[:300]
                if not _EVENT_WORDS.search(title) or not _REGISTER_WORDS.search(text) and not find_dates(title):
                    continue
                rng = find_dates(title)
                if not rng or rng[0] < today.isoformat():
                    continue
                low = title.lower()
                loc = ""
                for place in ("Philippines", "Manila", "Singapore", "Tokyo", "Sydney", "Las Vegas", "San Francisco", "London", "Bangkok", "Mumbai"):
                    if place.lower() in low:
                        loc = place
                        break
                who = vendor or tracked_vendor(title) or ""
                ev = {"title": title, "vendor": who, "organizer": who, "event_date_start": rng[0], "event_date_end": rng[1],
                      "format": "virtual" if re.search(r"\b(webinar|virtual|online)\b", low) else "unknown",
                      "location": loc, "url": a.get("link", ""), "status": "unconfirmed"}
                found.setdefault(dedupe_key(title, rng[0], loc), ev)
    return list(found.values())


def refresh(path: str, seed_path: str, fetch_feed=None, tracked_vendor=lambda s: "", now: datetime | None = None,
            force: bool = False, offline: bool = False) -> dict:
    """Sync the seed (always) and, when due, run the network sources and archive past events. Returns a summary."""
    now = now or datetime.now(timezone.utc)
    today = now.date()
    now_iso = now.isoformat(timespec="seconds")
    migrate(path)
    conn = ci_db.connect(path)
    summary = {"seed": {}, "directory": 0, "news": 0, "archived": 0, "ran_weekly": False}
    try:
        summary["seed"] = sync_seed(conn, load_seed(seed_path), now_iso)
        last = _meta(conn, "last_refresh")
        due = force or not last or (now - datetime.fromisoformat(last)) >= timedelta(days=REFRESH_DAYS)
        if due and not offline:
            summary["ran_weekly"] = True
            for ev in fetch_directory(lambda k: _meta(conn, k), lambda k, v: _set_meta(conn, k, v)):
                if upsert(conn, ev, "directory", now_iso, touch=True) != "same":
                    summary["directory"] += 1
            if fetch_feed is not None:
                for ev in events_from_news(fetch_feed, tracked_vendor, today):
                    if upsert(conn, ev, "news", now_iso, touch=True) != "same":
                        summary["news"] += 1
            cur = conn.execute("UPDATE events SET status = 'archived' WHERE status <> 'archived' "
                               "AND COALESCE(event_date_end, date(event_date_start, '+1 day')) < ?", (today.isoformat(),))
            summary["archived"] = cur.rowcount
            _set_meta(conn, "last_refresh", now_iso)
        conn.commit()
    finally:
        conn.close()
    return summary


def visible_events(path: str, tracked_vendor=lambda s: "", today: date | None = None, limit: int = 60) -> list[dict]:
    """Upcoming events for the widget: not archived or cancelled, end date (start + 1 day if unknown) not before today."""
    today = today or datetime.now(timezone.utc).date()
    if not os.path.exists(path):
        return []
    conn = ci_db.connect(path)
    try:
        rows = conn.execute(
            "SELECT * FROM events WHERE status NOT IN ('archived', 'cancelled') "
            "AND COALESCE(event_date_end, date(event_date_start, '+1 day')) >= ? ORDER BY event_date_start, title LIMIT ?",
            (today.isoformat(), limit)).fetchall()
    except Exception as exc:
        print(f"  [WARN] events table unreadable: {exc}", file=sys.stderr)
        return []
    finally:
        conn.close()
    out = []
    for r in rows:
        who = tracked_vendor(r["vendor"] or "") or tracked_vendor(r["organizer"] or "") or tracked_vendor(r["title"] or "")
        out.append({"id": r["id"], "title": r["title"], "vendor": r["vendor"] or "", "organizer": r["organizer"] or "",
                    "start": r["event_date_start"], "end": r["event_date_end"] or r["event_date_start"],
                    "format": r["format"] or "unknown", "location": r["location"] or "", "url": r["url"] or "",
                    "status": r["status"], "source": r["source_type"], "tracked": bool(who), "tracked_vendor": who or "",
                    "region": region_of(r["location"] or ""), "virtual": is_virtual(r["format"], r["title"])})
    return out


# ── Command line ────────────────────────────────────────────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["refresh", "migrate", "list"])
    ap.add_argument("--db")
    ap.add_argument("--seed", default="events_seed.json")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    path = args.db or db_path(os.path.join("archive", "data"))
    if args.cmd == "migrate":
        res = migrate(path, dry_run=args.dry_run)
        print(("Would change: " if args.dry_run else "Changed: ") + ("; ".join(res["changes"]) or "nothing, already up to date"))
        if res["backup"]:
            print("Backup of the previous database:", res["backup"])
    elif args.cmd == "refresh":
        fetch = None
        if not args.offline:
            try:
                import daily_cybersecurity_digest as digest
                fetch = digest.fetch_feed
            except Exception as exc:
                print(f"  [WARN] news search unavailable here ({exc}); seed and directory only.", file=sys.stderr)
        print(refresh(path, args.seed, fetch_feed=fetch, force=args.force, offline=args.offline))
    else:
        for e in visible_events(path):
            print(e["start"], e["end"], e["status"], e["region"], "|", e["title"], "|", e["location"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
