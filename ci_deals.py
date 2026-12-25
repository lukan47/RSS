"""Rules-based M&A detection for the CI Overwatch dashboard.

detect_deals() reads article headlines (and the first lines of each summary) and returns one record per deal:
acquirer, target, deal_status, disclosed_value, capability_overlap, consolidation_theme, plus whether either side is a
vendor we track. No model is involved; the same input always gives the same output. Every record carries the article it
came from so a reader can check it. The records are public: they only restate what public headlines say.
"""
from __future__ import annotations

import hashlib
import re
from datetime import datetime, timedelta, timezone

MODULE_IGNORE = {"Other/General", "N/A"}

# ── Headline grammar ────────────────────────────────────────────────────────────────────────────────────────────────
_MID = ("agrees?|agreed|to|plans?|planning|set|poised|moves?|completes?|completed|closes?|closed|finali[sz]es?|announces?|announced|"
        "confirms?|signs?|inks?|seals?|has|have|will|now|officially|formally|reportedly|finally|quietly|is|in|talks|deal|definitive|"
        "agreement|the|a|an|its|up|wraps|nears|looks|aims|expected|expects|says|it|would|could|may|might|advances|expands|bets|"
        "unveils|lands|nabs|gets|wins|seals|doubles|down|on|buy|acquire")
_STOP = (_MID + "|for|of|at|by|with|and|or|his|her|their|after|from|into|amid|over|via|are|was|were|"
         "has|have|had|that|this|it|but|while|than|then|also|acquisition|acquisitions|deal|deals|takeover|merger|buyout|"
         "purchase|bid|offer|stake|report|reports|says|said|following|boost|expand|expands|bring|fill|strengthen|build|"
         "accelerate|extend|add|adds|enhance|deepen")
_W = rf"(?!(?i:{_STOP})\b)"
_TOK = rf"(?-i:{_W}(?:[A-Z][\w&.'’\-]*|[a-z]+[A-Z][\w&.'’\-]*))"
_TOK2 = rf"(?-i:{_W}(?:[A-Z0-9][\w&.'’\-]*|[a-z]+[A-Z][\w&.'’\-]*))"
ENT = rf"{_TOK}(?:\s+{_TOK2}){{0,3}}"
ENT5 = rf"{_TOK}(?:\s+{_TOK2}){{0,4}}"
TGT = rf"{ENT5}(?:\s*(?:,|,?\s+(?i:and)\s+|\s+&\s+){ENT5}){{0,2}}"

_VERB = (r"(?i:acquires?|acquired|acquiring|buys|bought|buying|snaps up|scoops up|picks up|swallows|takes over|"
         r"purchases|to purchase|acquisition of|takeover of|buyout of|purchase of)")

_PATTERNS = [
    # Acme (agrees to) acquire(s) Beta
    ("acquisition", re.compile(rf"^(?P<acq>{ENT})\s+(?P<mid>(?:(?i:{_MID})\s+){{0,5}}){_VERB}\s+(?P<tgt>{TGT})")),
    # Beta to be acquired by Acme
    ("acquisition", re.compile(rf"^(?P<tgt>{TGT})\s+(?i:(?:agrees\s+to\s+be|to\s+be|is\s+being|being|gets|has\s+been|was|will\s+be|set\s+to\s+be)\s+"
                               rf"(?:acquired|bought|purchased|taken\s+over|snapped\s+up))\s+(?i:by)\s+(?P<acq>{ENT})")),
    # Acme's acquisition of Beta
    ("acquisition", re.compile(rf"^(?P<acq>{ENT})['’]s\s+(?i:acquisition|takeover|purchase|buyout|bid)\s+(?i:of)\s+(?P<tgt>{TGT})")),
    # the acquisition of Beta by Acme
    ("acquisition", re.compile(rf"(?i:acquisition|takeover|purchase|buyout)\s+(?i:of)\s+(?P<tgt>{TGT})\s+(?i:by)\s+(?P<acq>{ENT})")),
    # Acme CEO on acquiring Beta
    ("acquisition", re.compile(rf"^(?P<acq>{ENT})\s+(?-i:CEO|CFO|CTO|Chief|Chairman|President|Founder)\b[^:]{{0,70}}?"
                               rf"(?i:acquiring|acquisition of|buying|bid for)\s+(?P<tgt>{TGT})")),
    # Acme CEO ... $6.3 Billion Beta Acquisition
    ("acquisition", re.compile(rf"^(?P<acq>{ENT})\s+(?-i:CEO|CFO|CTO|Chairman|President)\b.{{0,70}}?(?:US\$|\$|€|£)\s?[\d.,]+\s?(?i:billion|million|bn|b|m)\s+"
                               rf"(?P<tgt>{TGT})\s+(?-i:Acquisition|Deal|Takeover|Buyout)")),
    # Acme bets $4.5B on X with Beta acquisition
    ("acquisition", re.compile(rf"^(?P<acq>{ENT})\s+(?i:bets|spends|invests|pays|doubles\s+down|goes\s+big|makes|expands|strengthens|bolsters|accelerates|extends|steps\s+up)\b.{{0,90}}?\b(?i:with|via|through)\s+(?P<tgt>{TGT})\s+(?i:acquisition|takeover|purchase)\b")),
    # Acme merges with Beta
    ("merger", re.compile(rf"^(?P<acq>{ENT})\s+(?i:(?:agrees\s+to\s+|to\s+|plans\s+to\s+)?(?:merges?|combines?)\s+with)\s+(?P<tgt>{ENT})")),
    # Acme and Beta (to) merge
    ("merger", re.compile(rf"^(?P<acq>{ENT})\s+(?i:and|&)\s+(?P<tgt>{ENT})\s+(?i:(?:agree\s+to\s+|to\s+|plan\s+to\s+)?merge\b|(?:announce|complete)\s+merger)")),
]

_SKIP = re.compile(r"\b(roundup|round-up|recap|factbox|biggest|ranked|top \d+|deals? (?:announced|of the|so far)|m&a (?:report|review|trends|outlook|activity)|"
                   r"shares?|stock|stake|shareholder|insider|rebrands?|rebrand)\b", re.I)
_ROLE = re.compile(r"\b(ceo|cfo|cto|ciso|chief|director|executive|insider|president|founder|chairman|board|vp|head of)\b", re.I)
_LEAD = re.compile(r"^(?:(?:exclusive|breaking|report|update|analysis|news|just in)\s*[:\-–]\s*)", re.I)
_DESCRIPTOR = re.compile(r"^(?:[A-Za-z\-]+\s+){0,3}?(?:firm|company|vendor|giant|startup|unicorn|provider|maker|leader|player|group)\s+(?=[A-Z])", re.I)
_GENERIC = {"ai", "agent", "agentic", "platform", "security", "cybersecurity", "cloud", "identity", "data", "startup", "company",
            "firm", "vendor", "provider", "maker", "leader", "endpoint", "network", "email", "saas", "software", "managed",
            "mdr", "xdr", "siem", "application", "api", "privacy", "ai-driven", "ai-powered", "cyber"}

# ── Value, status, theme ────────────────────────────────────────────────────────────────────────────────────────────
_VALUE = re.compile(r"(?P<cur>US\$|USD\s?|\$|€|£)\s?(?P<num>\d[\d,]*(?:\.\d+)?)\s?(?P<unit>billion|million|bn|mn|b|m)\b(?![a-z])", re.I)

_STATUS_RULES = [
    ("terminated", re.compile(r"\b(terminat\w+|calls? off|called off|scraps?|scrapped|abandon\w*|walks? away|blocked|rejects?|withdraws?)\b", re.I)),
    ("rumored", re.compile(r"\b(in talks|talks to|reportedly|rumou?rs?|exploring (?:a )?sale|weighs?|considering|nears deal|said to|sources say|may acquire|could buy|eyes)\b", re.I)),
    ("completed", re.compile(r"\b(completes?|completed|closes?|closed|finali[sz]es?|finali[sz]ed|wraps up|has acquired|now owns|following (?:its )?acquisition)\b", re.I)),
    ("approved", re.compile(r"\b(approv\w+|clears?|cleared|green-?lights?|regulators?)\b", re.I)),
]
_STATUS_PLANNED = re.compile(r"\b(to acquire|to buy|will acquire|agrees|agreed|plans? to|set to|definitive agreement|signs?|inks?)\b", re.I)

# (theme, pattern, evaluated in this order)
_THEMES = [
    ("PE take-private / financial", re.compile(r"take[- ]private|private equity|buyout|thoma bravo|vista equity|permira|advent|kkr|francisco partners|growth investment", re.I)),
    ("Platform consolidation", re.compile(r"platform consolidation|consolidat\w+|largest (?:cyber|security)|mega[- ]?deal|all-in-one|single platform|unified platform", re.I)),
    ("AI security", re.compile(r"\bai security\b|agentic|ai agents?|\bllm\b|genai|generative ai|ai[- ](?:native|governance|risk|model|runtime)|prompt (?:injection|security)|ai gap", re.I)),
    ("Identity & access", re.compile(r"\bidentity\b|\biam\b|\bpam\b|privileged access|passwordless|itdr|\bciem\b|workforce access", re.I)),
    ("Cloud / CNAPP", re.compile(r"cloud security|cnapp|cspm|cwpp|kubernetes|container|cloud[- ]native|runtime security|\bwiz\b", re.I)),
    ("Data security & governance", re.compile(r"data security|\bdspm\b|\bdlp\b|data governance|data protection|data loss|backup|privacy", re.I)),
    ("Exposure & vulnerability mgmt", re.compile(r"exposure management|vulnerabilit|attack surface|pen ?test|breach and attack|\bctem\b|remediation", re.I)),
    ("SecOps / SIEM / MDR", re.compile(r"\bsiem\b|\bsoc\b|\bmdr\b|\bxdr\b|detection and response|incident response|threat detection|security operations|managed detection|log (?:management|analytics)", re.I)),
    ("SASE / network", re.compile(r"\bsase\b|zero trust|sd-wan|firewall|network security|\bztna\b|secure access|secure web gateway", re.I)),
    ("Email & human risk", re.compile(r"email security|phishing|awareness training|human risk|collaboration security", re.I)),
    ("Services / MSSP", re.compile(r"consult\w+|managed services?|mssp|services firm|integrator|advisory|professional services|practice", re.I)),
    ("Endpoint", re.compile(r"endpoint|\bedr\b|device security|mobile security", re.I)),
]
_BIG_DEAL_USD = 5_000_000_000
_NOT_COMPANIES = {"cyber", "bank", "ice", "access", "security", "cloud", "ai", "data", "us", "uk", "eu", "government", "police", "court",
                  "hackers", "attackers", "researchers", "microsoft 365", "windows", "linux", "android", "ios"}

_SECURITY_WORDS = re.compile(r"security|cyber|threat|identity|zero trust|siem|\bxdr\b|\bedr\b|ransomware|vulnerab|phishing|firewall|\bsase\b|"
                             r"\bsoc\b|detection|encryption|malware", re.I)

THEMES = [t for t, _ in _THEMES] + ["Other / unclassified"]


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def _clean_title(title: str) -> str:
    t = re.sub(r"\s+", " ", (title or "").strip())
    t = _LEAD.sub("", t)
    m = _DESCRIPTOR.match(t)
    if m and len(t) > m.end():
        t = t[m.end():]
    return t


def _trim_name(name: str) -> str:
    name = name.strip(" .,;:'’\"-")
    return re.sub(r"['’]s$", "", name)


_DESCRIBES = {"firm", "company", "startup", "vendor", "provider", "maker", "specialist", "player", "giant", "unicorn",
              "platform", "leader", "business", "developer", "pioneer", "start-up", "outfit"}


def _strip_generic(name: str) -> str:
    """'Zero Trust Firm Elisity' -> 'Elisity'; 'AI Agent Platform Console' -> 'Console'. A name that is only a description gives ''."""
    parts = name.split()
    if parts and parts[-1].lower() in _DESCRIBES:
        return ""  # "Threat Detection Firm": the company is not named
    last = max((i for i, p in enumerate(parts[:-1]) if p.lower() in _DESCRIBES), default=-1)
    parts = parts[last + 1:]
    i = 0
    while i < len(parts) - 1 and parts[i].lower() in _GENERIC:
        i += 1
    return " ".join(parts[i:])


def _split_targets(chunk: str) -> list[str]:
    out = []
    for piece in re.split(r"\s*,\s*|\s+(?i:and)\s+|\s+&\s+", chunk):
        piece = _trim_name(_strip_generic(_trim_name(piece)))
        if piece and not re.fullmatch(r"(?i:the|a|an)", piece):
            out.append(piece)
    return out


def _value_usd(text: str) -> tuple[str, float]:
    m = _VALUE.search(text or "")
    if not m:
        return "", 0.0
    cur = m.group("cur").upper().replace(" ", "")
    symbol = {"US$": "$", "USD": "$", "$": "$", "€": "€", "£": "£"}[cur]
    num = float(m.group("num").replace(",", ""))
    unit = m.group("unit").lower()
    big = unit in ("billion", "bn", "b")
    shown = f"{symbol}{m.group('num').replace(',', '')}{'B' if big else 'M'}"
    usd = num * (1e9 if big else 1e6) * {"$": 1.0, "€": 1.08, "£": 1.25}[symbol]
    return shown, usd


def _status(title: str, context: str) -> str:
    for status, rx in _STATUS_RULES:
        if rx.search(title):
            return status
    return "announced"  # a bare "X acquires Y" headline does not say whether the deal has closed


def _theme(text: str, usd: float) -> str:
    if usd >= _BIG_DEAL_USD:
        return "Platform consolidation"
    for theme, rx in _THEMES:
        if rx.search(text):
            return theme
    return "Other / unclassified"


class VendorIndex:
    """Matches a company name from a headline to the vendors the dashboard tracks."""

    def __init__(self, vendors: dict):
        self.names: dict[str, str] = {}
        self.words: list[tuple[re.Pattern, str]] = []
        for vendor, keywords in vendors.items():
            self.names[_norm(vendor)] = vendor
            for kw in keywords:
                kw = kw.lstrip("~").strip()
                if not kw:
                    continue
                if " " in kw or len(kw) >= 5:
                    self.names.setdefault(_norm(kw), vendor)
                if len(kw) >= 4:
                    self.words.append((re.compile(r"(?<![a-z0-9])" + re.escape(kw.lower()) + r"(?![a-z0-9])"), vendor))

    def match(self, name: str) -> str | None:
        n = _norm(name)
        if not n:
            return None
        if n in self.names:
            return self.names[n]
        low = name.lower()
        for rx, vendor in self.words:
            if rx.search(low):
                return vendor
        return None


def parse_headline(title: str) -> dict | None:
    """{'acquirer', 'targets', 'deal_type'} or None if the headline is not a deal announcement."""
    t = _clean_title(title)
    if not t or _SKIP.search(t):
        return None
    for deal_type, rx in _PATTERNS:
        m = rx.search(t)
        if not m:
            continue
        acq = _trim_name(_strip_generic(_trim_name(m.group("acq"))))
        mid = m.groupdict().get("mid") or ""
        if _ROLE.search(acq) or _ROLE.search(mid):
            continue
        targets = _split_targets(m.group("tgt"))
        if deal_type == "merger":
            targets = targets[:1]
        if not acq or not targets or _norm(acq) in {_norm(x) for x in targets}:
            continue
        if any(_ROLE.search(x) for x in targets) or len(acq) < 2:
            continue
        if _norm(acq) in _NOT_COMPANIES or any(_norm(x) in _NOT_COMPANIES for x in targets):
            continue
        return {"acquirer": acq, "targets": targets, "deal_type": deal_type}
    return None


def detect_deals(entries: list[dict], vendors: dict, article_id_fn, now: datetime | None = None, days: int = 180) -> list[dict]:
    """One record per deal found in the last `days` days, newest first.

    entries: the article store (dicts with title, link, date (ISO string), context, modules, vendor).
    """
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(days=days)
    index = VendorIndex(vendors)
    records: list[dict] = []
    for a in entries:
        iso = a.get("date")
        if not iso or not a.get("link"):
            continue
        try:
            when = datetime.fromisoformat(iso)
        except ValueError:
            continue
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        if when < cutoff:
            continue
        parsed = parse_headline(a.get("title", ""))
        if not parsed:
            continue
        context = a.get("context", "") or ""
        text = f"{a['title']} {context[:500]}"
        shown, usd = _value_usd(f"{a['title']} {context[:300]}")
        target_name = ", ".join(parsed["targets"])
        key = _norm(parsed["acquirer"]) + "|" + "|".join(sorted(_norm(x) for x in parsed["targets"]))  # stable id for this headline's deal
        modules = [m for m in (a.get("modules") or []) if m not in MODULE_IGNORE]
        acq_vendor = index.match(parsed["acquirer"])
        tgt_vendor = next((v for v in (index.match(x) for x in parsed["targets"]) if v), None)
        tracked = bool(acq_vendor or tgt_vendor)
        status = _status(a["title"], context)
        record = {
            "id": hashlib.sha256(key.encode()).hexdigest()[:10],
            "article_id": a.get("id") or article_id_fn(a["link"]),
            "title": a["title"], "url": a["link"], "date": when.isoformat(),
            "acquirer": parsed["acquirer"], "target": target_name, "deal_type": parsed["deal_type"],
            "deal_status": status, "disclosed_value": shown, "value_usd": round(usd),
            "capability_overlap": modules,
            "consolidation_theme": _theme(text, usd),
            "acquirer_tracked": acq_vendor or "", "target_tracked": tgt_vendor or "", "tracked": tracked,
            "security_relevant": bool(tracked or modules or _SECURITY_WORDS.search(f"{a['title']} {context[:200]}")),
            "sources": 1,
        }
        record["_targets"] = parsed["targets"]
        records.append(record)
    return _merge(records)


_STATUS_ORDER = ["rumored", "announced", "approved", "completed", "terminated"]


def _same_name(a: str, b: str) -> bool:
    a, b = _norm(a), _norm(b)
    return bool(a and b) and (a == b or a.startswith(b + " ") or b.startswith(a + " "))


def _same_deal(x: dict, y: dict) -> bool:
    if not _same_name(x["acquirer"], y["acquirer"]):
        return False
    return any(_same_name(p, q) for p in x["_targets"] for q in y["_targets"])


def _merge(records: list[dict]) -> list[dict]:
    """Several articles report the same deal: fold them into one record (the newest article is the one shown)."""
    merged: list[dict] = []
    for rec in sorted(records, key=lambda r: r["date"], reverse=True):
        home = next((m for m in merged if _same_deal(m, rec)), None)
        if home is None:
            merged.append(rec)
            continue
        home["sources"] += 1
        if _STATUS_ORDER.index(rec["deal_status"]) > _STATUS_ORDER.index(home["deal_status"]):
            home["deal_status"] = rec["deal_status"]
        if not home["disclosed_value"] and rec["disclosed_value"]:
            home["disclosed_value"], home["value_usd"] = rec["disclosed_value"], rec["value_usd"]
        if len(rec["capability_overlap"]) > len(home["capability_overlap"]):
            home["capability_overlap"] = rec["capability_overlap"]
        for name in rec["_targets"]:
            if not any(_same_name(name, have) for have in home["_targets"]):
                home["_targets"].append(name)
            else:  # keep the fuller spelling ("Fiddler AI" over "Fiddler")
                for i, have in enumerate(home["_targets"]):
                    if _same_name(name, have) and len(name) > len(have):
                        home["_targets"][i] = name
        home["tracked"] = home["tracked"] or rec["tracked"]
        home["acquirer_tracked"] = home["acquirer_tracked"] or rec["acquirer_tracked"]
        home["target_tracked"] = home["target_tracked"] or rec["target_tracked"]
        home["security_relevant"] = home["security_relevant"] or rec["security_relevant"]
        if home["consolidation_theme"] == "Other / unclassified":
            home["consolidation_theme"] = rec["consolidation_theme"]
    for rec in merged:
        rec["target"] = ", ".join(rec.pop("_targets"))
    return merged


def theme_counts(deals: list[dict]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for d in deals:
        counts[d["consolidation_theme"]] = counts.get(d["consolidation_theme"], 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def watchlist(deals: list[dict], now: datetime | None = None, days: int = 120) -> list[dict]:
    """Announced or completed deals that touch a tracked vendor and overlap at least one capability module."""
    now = now or datetime.now(timezone.utc)
    cutoff = (now - timedelta(days=days)).isoformat()
    return [d for d in deals if d["tracked"] and d["capability_overlap"] and d["deal_status"] in ("announced", "approved", "completed")
            and d["date"] >= cutoff]
