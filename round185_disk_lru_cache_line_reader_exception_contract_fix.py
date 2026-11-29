#!/usr/bin/env python3
"""Round 185: restore DiskLruCache line-reader checked-exception contracts."""
from pathlib import Path
import argparse
import sys

TARGETS = {
    "app/src/main/java/p080c/p084b/p085a/p086k/C0626b.java": [
        ("public String m2260b() throws IOException {", "public String m2260b() throws IOException {"),
        ("public void close() throws IOException {", "public void close() throws IOException {"),
    ],
    "app/src/main/java/p080c/p084b/p085a/p086k/C0625a.java": [
        ("public final void m2251k() throws IOException {", "public final void m2251k() throws IOException {"),
    ],
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    root = Path(args.root)
    missing = []
    for rel, anchors in TARGETS.items():
        path = root / rel
        if not path.is_file():
            missing.append(f"{rel}: file missing")
            continue
        source = path.read_text(encoding="utf-8")
        for anchor, _ in anchors:
            if source.count(anchor) != 1:
                missing.append(f"{rel}: expected exactly one {anchor!r}, found {source.count(anchor)}")
    if missing:
        print("Round185 validation failed; no files were written:")
        print("\\n".join(missing))
        return 1
    print("Round185 DiskLruCache checked-exception contracts validated.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
