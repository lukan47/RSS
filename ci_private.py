"""Private triage storage for CI Overwatch (SQLite) and the guard that keeps it out of public files.

What lives here is analyst-only: review status, notes, owners and battlecard mappings. It is kept in a database
OUTSIDE the repository and the web root, switched on only where the environment variable CI_PRIVATE_DB is set
(the VM). On GitHub Actions the variable is not set, and this module refuses to open a database there even if it is.

    python ci_private.py migrate  [--db PATH] [--dry-run]    create or upgrade the database (backs it up first)
    python ci_private.py verify   [--db PATH]                integrity, schema and location checks
    python ci_private.py set ARTICLE_ID [--status ..] [--action ..] [--sync ..] [--note ..] [--owner ..] ...
    python ci_private.py link ARTICLE_ID BATTLECARD_SLUG [--section ..]
    python ci_private.py status [--db PATH]                  row counts and the two dashboard numbers
"""
from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timezone

import ci_db

ENV_DB = "CI_PRIVATE_DB"
SCHEMA_VERSION = 1

REVIEW_STATUS = ("new", "needs_review", "verified", "archived")
BATTLECARD_ACTION = ("none", "update_battlecard", "new_card", "field_check")
SYNC_STATUS = ("pending", "deferred", "applied", "not_applicable")


def _in(values) -> str:
    return "(" + ", ".join(f"'{v}'" for v in values) + ")"


TABLES = {
    "triage_state": {
        "columns": [
            ("article_id", "TEXT PRIMARY KEY"),
            ("url", "TEXT"),
            ("review_status", f"TEXT NOT NULL DEFAULT 'new' CHECK (review_status IN {_in(REVIEW_STATUS)})"),
            ("analyst_note", "TEXT"),
            ("battlecard_action", f"TEXT NOT NULL DEFAULT 'none' CHECK (battlecard_action IN {_in(BATTLECARD_ACTION)})"),
            ("target_battlecard", "TEXT"),
            ("battlecard_section", "TEXT"),
            ("battlecard_sync_status",
             f"TEXT NOT NULL DEFAULT 'not_applicable' CHECK (battlecard_sync_status IN {_in(SYNC_STATUS)})"),
            ("owner", "TEXT"),
            ("verified_by", "TEXT"),
            ("verified_at", "TEXT"),
            ("change_summary", "TEXT"),
            ("created_at", "TEXT NOT NULL DEFAULT ''"),
            ("updated_at", "TEXT NOT NULL DEFAULT ''"),
        ],
    },
    "battlecard_links": {
        "columns": [
            ("id", "INTEGER PRIMARY KEY AUTOINCREMENT"),
            ("article_id", "TEXT"),
            ("analysis_id", "TEXT"),
            ("battlecard_slug", "TEXT NOT NULL DEFAULT ''"),
            ("section", "TEXT"),
            ("updated_at", "TEXT NOT NULL DEFAULT ''"),
        ],
        "constraints": ["CHECK (article_id IS NOT NULL OR analysis_id IS NOT NULL)"],
    },
}
INDEXES = [
    ("idx_triage_url", "CREATE INDEX IF NOT EXISTS idx_triage_url ON triage_state(url)"),
    ("idx_triage_status", "CREATE INDEX IF NOT EXISTS idx_triage_status ON triage_state(review_status)"),
    ("idx_triage_sync", "CREATE INDEX IF NOT EXISTS idx_triage_sync ON triage_state(battlecard_action, battlecard_sync_status)"),
    ("idx_links_article", "CREATE INDEX IF NOT EXISTS idx_links_article ON battlecard_links(article_id)"),
    ("idx_links_analysis", "CREATE INDEX IF NOT EXISTS idx_links_analysis ON battlecard_links(analysis_id)"),
    ("idx_links_slug", "CREATE INDEX IF NOT EXISTS idx_links_slug ON battlecard_links(battlecard_slug)"),
    ("uq_links_mapping", "CREATE UNIQUE INDEX IF NOT EXISTS uq_links_mapping ON battlecard_links("
                         "COALESCE(article_id, ''), COALESCE(analysis_id, ''), battlecard_slug, COALESCE(section, ''))"),
]

# Names that must never appear in a public file. Free-text values are checked separately, against the database.
PRIVATE_TOKENS = ("triage_state", "battlecard_links", "analyst_note", "battlecard_sync_status", "battlecard_action",
                  "target_battlecard", "battlecard_section", "verified_by", "change_summary", "review_status")


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def configured_path(environ=None) -> str | None:
    """The private database path, or None when this environment must not use one (variable unset, or GitHub Actions)."""
    environ = os.environ if environ is None else environ
    path = (environ.get(ENV_DB) or "").strip()
    if not path:
        return None
    if environ.get("GITHUB_ACTIONS", "").lower() == "true":
        print(f"  [WARN] {ENV_DB} is set on GitHub Actions: ignored. Private triage data must not be read there.", file=sys.stderr)
        return None
    return path


def location_problems(path: str) -> list[str]:
    """The database must not sit inside the repository or a web root, where it could be published."""
    real = os.path.realpath(path)
    problems = []
    for label, root in (("the repository", os.path.realpath(os.getcwd())), ("/var/www", "/var/www")):
        if real == root or real.startswith(root.rstrip(os.sep) + os.sep):
            problems.append(f"database is inside {label} ({root}); move it, for example to /home/<user>/ci-private/")
    return problems


def migrate(path: str, dry_run: bool = False) -> dict:
    try:
        os.makedirs(os.path.dirname(os.path.abspath(path)), mode=0o700, exist_ok=True)
    except OSError:
        pass
    result = ci_db.ensure_schema(path, TABLES, INDEXES, SCHEMA_VERSION, dry_run=dry_run)
    if not dry_run:
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass
    return result


def verify(path: str) -> dict:
    out = {"path": path, "ok": True, "problems": []}
    if not os.path.exists(path):
        out.update(ok=False, problems=["database file does not exist; run: python ci_private.py migrate"])
        return out
    out["problems"] += location_problems(path)
    conn = ci_db.connect(path)
    try:
        out["user_version"] = conn.execute("PRAGMA user_version").fetchone()[0]
        for step in ci_db.plan(conn, TABLES, INDEXES, SCHEMA_VERSION):
            out["problems"].append("needs migration: " + step)
        for table in TABLES:
            if ci_db.table_exists(conn, table):
                out.setdefault("rows", {})[table] = conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
    finally:
        conn.close()
    out["problems"] += ci_db.integrity(path)
    out["ok"] = not out["problems"]
    return out


def _check(name: str, value, allowed) -> None:
    if value is not None and value not in allowed:
        raise ValueError(f"{name} must be one of {', '.join(allowed)} (got {value!r})")


def upsert_triage(conn, article_id: str, **fields) -> None:
    """Insert or update one triage row. Only the fields given are changed."""
    allowed = {"url", "review_status", "analyst_note", "battlecard_action", "target_battlecard", "battlecard_section",
               "battlecard_sync_status", "owner", "verified_by", "verified_at", "change_summary"}
    unknown = set(fields) - allowed
    if unknown:
        raise ValueError("unknown field(s): " + ", ".join(sorted(unknown)))
    _check("review_status", fields.get("review_status"), REVIEW_STATUS)
    _check("battlecard_action", fields.get("battlecard_action"), BATTLECARD_ACTION)
    _check("battlecard_sync_status", fields.get("battlecard_sync_status"), SYNC_STATUS)
    now = _now()
    if fields.get("review_status") == "verified" and not fields.get("verified_at"):
        fields["verified_at"] = now
    row = conn.execute("SELECT 1 FROM triage_state WHERE article_id = ?", (article_id,)).fetchone()
    if row is None:
        cols = ["article_id", "created_at", "updated_at"] + list(fields)
        conn.execute(f"INSERT INTO triage_state ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))})",
                     [article_id, now, now] + list(fields.values()))
    elif fields:
        sets = ", ".join(f"{k} = ?" for k in fields) + ", updated_at = ?"
        conn.execute(f"UPDATE triage_state SET {sets} WHERE article_id = ?", list(fields.values()) + [now, article_id])
    conn.commit()


def link_battlecard(conn, battlecard_slug: str, article_id: str | None = None, analysis_id: str | None = None,
                    section: str | None = None) -> None:
    if not (article_id or analysis_id):
        raise ValueError("give an article_id or an analysis_id")
    conn.execute(
        "INSERT INTO battlecard_links (article_id, analysis_id, battlecard_slug, section, updated_at) VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT DO UPDATE SET updated_at = excluded.updated_at",
        (article_id, analysis_id, battlecard_slug, section, _now()))
    conn.commit()


def enqueue(path: str, items: list[dict]) -> int:
    """Add triage rows for new items that need a battlecard check; rows that already exist are left alone.

    items: [{"article_id", "url"}]. Returns the number of rows added.
    """
    if not items:
        return 0
    conn = ci_db.connect(path)
    try:
        before = conn.execute("SELECT COUNT(*) FROM triage_state").fetchone()[0]
        now = _now()
        conn.executemany(
            "INSERT OR IGNORE INTO triage_state (article_id, url, review_status, battlecard_action, battlecard_sync_status, "
            "created_at, updated_at) VALUES (?, ?, 'needs_review', 'field_check', 'pending', ?, ?)",
            [(i["article_id"], i.get("url", ""), now, now) for i in items])
        conn.commit()
        return conn.execute("SELECT COUNT(*) FROM triage_state").fetchone()[0] - before
    finally:
        conn.close()


def counts(path: str) -> dict | None:
    """The two private dashboard numbers, or None if the database cannot be read."""
    try:
        conn = ci_db.connect(path)
    except Exception:
        return None
    try:
        needs = conn.execute("SELECT COUNT(*) FROM triage_state WHERE review_status IN ('new', 'needs_review')").fetchone()[0]
        pending = conn.execute(
            "SELECT COUNT(*) FROM triage_state WHERE battlecard_action IN ('update_battlecard', 'new_card', 'field_check') "
            "AND battlecard_sync_status = 'pending'").fetchone()[0]
        return {"needs_review": needs, "battlecard_pending": pending}
    except Exception as exc:
        print(f"  [WARN] private triage database unreadable: {exc}", file=sys.stderr)
        return None
    finally:
        conn.close()


def sync_states(path: str, article_ids: list[str]) -> dict:
    """{article_id: battlecard_sync_status} for the given articles. Status only: never notes, owners or card names."""
    if not article_ids:
        return {}
    conn = ci_db.connect(path)
    try:
        out = {}
        for i in range(0, len(article_ids), 500):
            chunk = article_ids[i:i + 500]
            q = "SELECT article_id, battlecard_action, battlecard_sync_status FROM triage_state WHERE article_id IN (%s)" % ",".join("?" * len(chunk))
            for r in conn.execute(q, chunk):
                out[r[0]] = r[2] if r[1] != "none" else "not_applicable"
        return out
    except Exception:
        return {}
    finally:
        conn.close()


# ── Guard: nothing private may reach a public file ──────────────────────────────────────────────────────────────────

def guard_public_outputs(paths: list[str], db_path: str | None = None) -> tuple[list[str], list[str]]:
    """Scan public output files. Returns (leaks, warnings).

    leaks: a private table or field name appears in a public file. The caller should stop the run.
    warnings: a free-text value from the private database appears in a public file (may be a coincidence).
    """
    leaks, warnings = [], []
    values: list[str] = []
    if db_path and os.path.exists(db_path):
        try:
            conn = ci_db.connect(db_path)
            try:
                for col in ("analyst_note", "target_battlecard", "change_summary", "owner", "verified_by"):
                    for (v,) in conn.execute(f"SELECT DISTINCT {col} FROM triage_state WHERE {col} IS NOT NULL"):
                        if isinstance(v, str) and len(v.strip()) >= 6:
                            values.append(v.strip())
            finally:
                conn.close()
        except Exception:
            pass
    for path in paths:
        if not path or not os.path.isfile(path):
            continue
        if path.endswith(".db"):
            try:
                conn = ci_db.connect(path)
                try:
                    names = {r[0] for r in conn.execute("SELECT name FROM sqlite_master")}
                finally:
                    conn.close()
                bad = names & set(TABLES)
                if bad:
                    leaks.append(f"{path}: contains private table(s) {', '.join(sorted(bad))}")
            except Exception:
                pass
            continue
        with open(path, "rb") as f:
            data = f.read()
        low = data.lower()
        for token in PRIVATE_TOKENS:
            if token.encode() in low:
                leaks.append(f"{path}: contains private name '{token}'")
        for value in values:
            if value.encode("utf-8", "ignore") in data:
                warnings.append(f"{path}: contains a value that is also in the private triage database ({value[:24]!r}...)")
    return leaks, warnings


# ── Command line ────────────────────────────────────────────────────────────────────────────────────────────────────

def _db_arg(args) -> str:
    path = args.db or (os.environ.get(ENV_DB) or "").strip()
    if not path:
        sys.exit(f"No database: pass --db PATH or set {ENV_DB}.")
    return path


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("migrate", "verify", "status"):
        p = sub.add_parser(name)
        p.add_argument("--db")
        if name == "migrate":
            p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("set")
    p.add_argument("article_id")
    p.add_argument("--db")
    p.add_argument("--url")
    p.add_argument("--status", choices=REVIEW_STATUS)
    p.add_argument("--action", choices=BATTLECARD_ACTION)
    p.add_argument("--sync", choices=SYNC_STATUS)
    p.add_argument("--note")
    p.add_argument("--card")
    p.add_argument("--section")
    p.add_argument("--owner")
    p.add_argument("--verified-by")
    p.add_argument("--summary")
    p = sub.add_parser("link")
    p.add_argument("article_id")
    p.add_argument("battlecard_slug")
    p.add_argument("--db")
    p.add_argument("--section")
    args = ap.parse_args(argv)
    path = _db_arg(args)

    if args.cmd == "migrate":
        res = migrate(path, dry_run=args.dry_run)
        print(("Would change: " if args.dry_run else "Changed: ") + ("; ".join(res["changes"]) or "nothing, already up to date"))
        if res["backup"]:
            print("Backup of the previous database:", res["backup"])
        return 0
    if args.cmd == "verify":
        res = verify(path)
        print(f"{path}: schema version {res.get('user_version', '?')}, rows {res.get('rows', {})}")
        for p in res["problems"]:
            print("  PROBLEM:", p)
        print("OK" if res["ok"] else "NOT OK")
        return 0 if res["ok"] else 1
    if args.cmd == "status":
        print(counts(path) or "database unreadable")
        return 0
    conn = ci_db.connect(path)
    try:
        if args.cmd == "set":
            fields = {"url": args.url, "review_status": args.status, "battlecard_action": args.action,
                      "battlecard_sync_status": args.sync, "analyst_note": args.note, "target_battlecard": args.card,
                      "battlecard_section": args.section, "owner": args.owner, "verified_by": args.verified_by,
                      "change_summary": args.summary}
            upsert_triage(conn, args.article_id, **{k: v for k, v in fields.items() if v is not None})
            print("Saved", args.article_id)
        else:
            link_battlecard(conn, args.battlecard_slug, article_id=args.article_id, section=args.section)
            print("Linked", args.article_id, "->", args.battlecard_slug)
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
