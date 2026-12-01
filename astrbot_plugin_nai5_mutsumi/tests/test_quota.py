"""Unit & concurrency tests for GroupQuotaStore (SQLite persistence, migration, daily rollover)."""
from __future__ import annotations

import sqlite3
import threading
from pathlib import Path

from astrbot_plugin_nai5_mutsumi.quota import GroupQuotaStore


def test_quota_basic_lifecycle(tmp_path: Path) -> None:
    store = GroupQuotaStore(tmp_path / "q.sqlite", limit=5)
    assert store.get_count("g1") == 0
    assert store.remaining("g1") == 5

    assert store.increment("g1") == 1
    assert store.increment("g1", by=2) == 3
    assert store.remaining("g1") == 2

    store.reset("g1")
    assert store.get_count("g1") == 0
    assert store.remaining("g1") == 5


def test_quota_empty_group_id_is_noop(tmp_path: Path) -> None:
    store = GroupQuotaStore(tmp_path / "q.sqlite", limit=5)
    assert store.get_count("") == 0
    assert store.get_count(None) == 0
    assert store.increment("") == 0
    assert store.increment("   ") == 0
    store.reset(None)


def test_quota_daily_rollover_resets_count(tmp_path: Path, monkeypatch) -> None:
    store = GroupQuotaStore(tmp_path / "q.sqlite", limit=10)
    monkeypatch.setattr(GroupQuotaStore, "_today", staticmethod(lambda: "2026-11-30"))
    assert store.increment("g_day", by=4) == 4
    assert store.get_count("g_day") == 4

    monkeypatch.setattr(GroupQuotaStore, "_today", staticmethod(lambda: "2026-12-01"))
    assert store.get_count("g_day") == 0
    assert store.remaining("g_day") == 10
    assert store.increment("g_day") == 1


def test_quota_legacy_schema_migration(tmp_path: Path) -> None:
    db = tmp_path / "legacy.sqlite"
    conn = sqlite3.connect(str(db))
    conn.execute(
        "CREATE TABLE group_nai5_quota (group_id TEXT PRIMARY KEY, used_count INTEGER NOT NULL, updated_at REAL NOT NULL)"
    )
    conn.execute("INSERT INTO group_nai5_quota VALUES ('old_g', 3, 1700000000.0)")
    conn.commit()
    conn.close()

    store = GroupQuotaStore(db, limit=10)
    assert store.get_count("old_g") == 3
    assert store.increment("old_g") == 1  # legacy empty used_date rolls over on new-day increment


def test_quota_multithreaded_increment_atomicity(tmp_path: Path) -> None:
    store = GroupQuotaStore(tmp_path / "mt.sqlite", limit=100)
    errors: list[Exception] = []

    def worker() -> None:
        try:
            for _ in range(10):
                store.increment("g_concurrent")
        except Exception as exc:
            errors.append(exc)

    threads = [threading.Thread(target=worker) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert not errors
    assert store.get_count("g_concurrent") == 50
    assert store.remaining("g_concurrent") == 50
