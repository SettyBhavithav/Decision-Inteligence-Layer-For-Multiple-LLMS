"""Unpack the gzip-compressed call logs so data collection can reuse its cache.

The raw call logs (every prompt and response, about 200 MB) are stored compressed in the
repository as logs/calls/*.jsonl.gz and logs/attempts.jsonl.gz. The analysis scripts do not
need them (they read logs/items/), but src/collect.py and src/collect_hetero.py read the cache
from logs/calls/*.jsonl. Run this once from the study folder:

    python scripts/unpack_logs.py
"""
import gzip
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
for gz in sorted((ROOT / "logs").rglob("*.jsonl.gz")):
    out = gz.with_suffix("")  # drop .gz
    if out.exists():
        print(f"exists   {out.relative_to(ROOT)}")
        continue
    with gzip.open(gz, "rb") as src, open(out, "wb") as dst:
        shutil.copyfileobj(src, dst)
    print(f"unpacked {out.relative_to(ROOT)}  ({out.stat().st_size / 1e6:.1f} MB)")
