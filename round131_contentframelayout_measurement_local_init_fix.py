#!/usr/bin/env python3
"""Round131: initialize unsupported TypedValue branches in ContentFrameLayout.onMeasure."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/appcompat/widget/ContentFrameLayout.java")
REPLACEMENTS = [
    ("        int i4;\n        float fraction;", "        int i4 = 0;\n        float fraction = 0.0f;"),
    ("        int i6;\n        float fraction2;", "        int i6 = 0;\n        float fraction2 = 0.0f;"),
    ("        int i8;\n        float fraction3;", "        int i8 = 0;\n        float fraction3 = 0.0f;"),
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    updated = source
    for old, new in REPLACEMENTS:
        if updated.count(new) == 1:
            continue
        if updated.count(old) != 1:
            raise SystemExit(f"Expected exactly one declaration anchor: {old!r}")
        updated = updated.replace(old, new, 1)
    if args.check_only:
        print(f"Round131 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round131.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round131 applied: {path}")
    else:
        print(f"Round131 already applied: {path}")

if __name__ == "__main__":
    main()
