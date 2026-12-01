#!/usr/bin/env python3
"""Reproducible layout-solver & SQLite quota microbenchmark for astrbot-plugin-nai5-mutsumi."""
from __future__ import annotations

import json
import platform
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from astrbot_plugin_nai5_mutsumi.manga_layout import (
    assign_positions_from_slots,
    geometry_sentence,
    parse_layout_block,
)
from astrbot_plugin_nai5_mutsumi.quota import GroupQuotaStore

SAMPLE_LAYOUT = "LAYOUT: " + json.dumps({
    "kind": "asymmetric",
    "panels": [
        {"bbox": [0.02, 0.02, 0.48, 0.48], "who": ["A"], "text": "真的吗？"},
        {"bbox": [0.52, 0.02, 0.98, 0.98], "who": ["B"], "text": "当然！"},
        {"bbox": [0.02, 0.52, 0.48, 0.98], "who": ["A", "B"], "text": "走吧"},
    ],
})


def main() -> None:
    iters = 2000
    t0 = time.perf_counter()
    for _ in range(iters):
        layout = parse_layout_block(SAMPLE_LAYOUT)
        assert layout is not None
        geometry_sentence(layout)
        assign_positions_from_slots(layout.slots)
    layout_s = time.perf_counter() - t0

    with tempfile.TemporaryDirectory(prefix="nai5-bench-") as tmp:
        st = GroupQuotaStore(Path(tmp) / "quota.sqlite", limit=1000)
        q_iters = 200
        t0 = time.perf_counter()
        for i in range(q_iters):
            st.increment(f"group_{i % 10}")
        q_s = time.perf_counter() - t0

    print(json.dumps({
        "runtime": f"Python {platform.python_version()} ({platform.system()}/{platform.machine()})",
        "layout_solve": {
            "iterations": iters,
            "avg_us": round((layout_s * 1e6) / iters, 2),
            "ops_per_sec": round(iters / layout_s, 1),
        },
        "sqlite_quota_increment": {
            "iterations": q_iters,
            "ops_per_sec": round(q_iters / q_s, 1),
        },
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
