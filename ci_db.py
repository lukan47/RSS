"""Small SQLite helper shared by the CI Overwatch dashboard modules.

ensure_schema() creates what is missing and adds missing columns and indexes, never dropping or rewriting data.
Before it changes an existing database it saves a copy (sqlite backup API), so a failed upgrade can be undone by
putting the copy back. Running it again on an up-to-date database changes nothing, not even the file's bytes.
"""
from __future__ import annotations

import os
import sqlite3
import time


def connect(path: str) -> sqlite3.Connection:
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    conn = sqlite3.connect(path, timeout=15)
    conn.row_factory = sqlite3.Row
    return conn


def table_columns(conn: sqlite3.Connection, table: str) -> list[str]:
    return [r[1] for r in conn.execute(f'PRAGMA table_info("{table}")')]


def table_exists(conn: sqlite3.Connection, table: str) -> bool:
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone() is not None


def index_names(conn: sqlite3.Connection) -> set:
    return {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='index'")}


def plan(conn: sqlite3.Connection, tables: dict, indexes: list, version: int) -> list[str]:
    """What ensure_schema would do, as readable lines. tables = {name: {"columns": [(col, ddl)], "constraints": [sql]}}."""
    todo: list[str] = []
    have = index_names(conn)
    for name, spec in tables.items():
        if not table_exists(conn, name):
            todo.append(f"create table {name}")
            continue
        present = set(table_columns(conn, name))
        for col, ddl in spec["columns"]:
            if col not in present:
                todo.append(f"add column {name}.{col}")
    for idx_name, _sql in indexes:
        if idx_name not in have:
            todo.append(f"create index {idx_name}")
    current = conn.execute("PRAGMA user_version").fetchone()[0]
    if current < version:
        todo.append(f"set schema version {current} -> {version}")
    return todo


def backup(path: str, backup_dir: str | None = None) -> str:
    """Copy the database to <backup_dir>/<name>.bak-<timestamp> and return that path."""
    backup_dir = backup_dir or os.path.dirname(os.path.abspath(path))
    os.makedirs(backup_dir, exist_ok=True)
    dest = os.path.join(backup_dir, f"{os.path.basename(path)}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
    src = sqlite3.connect(path)
    try:
        dst = sqlite3.connect(dest)
        try:
            src.backup(dst)
        finally:
            dst.close()
    finally:
        src.close()
    return dest


def ensure_schema(path: str, tables: dict, indexes: list, version: int, backup_dir: str | None = None,
                  dry_run: bool = False) -> dict:
    """Create or upgrade the database in place. Returns {"changes": [...], "backup": path or None}."""
    existed = os.path.exists(path) and os.path.getsize(path) > 0
    conn = connect(path) if (existed or not dry_run) else None
    if conn is None:  # dry run on a database that does not exist yet
        return {"changes": [f"create database {path}"] + [f"create table {t}" for t in tables], "backup": None}
    try:
        changes = plan(conn, tables, indexes, version)
        if dry_run or not changes:
            return {"changes": changes, "backup": None}
    finally:
        conn.close()

    made_backup = None
    if existed:
        made_backup = backup(path, backup_dir)

    conn = connect(path)
    try:
        conn.execute("BEGIN")
        for name, spec in tables.items():
            if not table_exists(conn, name):
                cols = [f'"{c}" {ddl}' for c, ddl in spec["columns"]] + list(spec.get("constraints", []))
                conn.execute(f'CREATE TABLE "{name}" ({", ".join(cols)})')
                continue
            present = set(table_columns(conn, name))
            for col, ddl in spec["columns"]:
                if col not in present:
                    if "PRIMARY KEY" in ddl.upper():
                        raise RuntimeError(f"table {name} exists without its key column {col}; migrate it by hand")
                    conn.execute(f'ALTER TABLE "{name}" ADD COLUMN "{col}" {ddl}')
        for _name, sql in indexes:
            conn.execute(sql)
        conn.execute(f"PRAGMA user_version = {int(version)}")
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise
    finally:
        conn.close()
    return {"changes": changes, "backup": made_backup}


def integrity(path: str) -> list[str]:
    """Problems found by SQLite's own checks; empty when the file is sound."""
    conn = connect(path)
    try:
        problems = [r[0] for r in conn.execute("PRAGMA integrity_check") if r[0] != "ok"]
        problems += [f"foreign key violation in {r[0]}" for r in conn.execute("PRAGMA foreign_key_check")]
        return problems
    finally:
        conn.close()
