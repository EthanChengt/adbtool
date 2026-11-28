#!/usr/bin/env python3
"""Round103: initialize decompiler-hoisted ConstraintLayout locals to safe sentinels."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/androidx/constraintlayout/widget/ConstraintLayout.java")
EDITS = (
    ("String str;", "String str = null;", 2),
    ("int childMeasureSpec2;", "int childMeasureSpec2 = 0;", 2),
    ("int childMeasureSpec3;", "int childMeasureSpec3 = 0;", 2),
    ("boolean z2;", "boolean z2 = false;", 3),
    ("int baseline;", "int baseline = -1;", 3),
    ("boolean z4;", "boolean z4 = false;", 2),
    ("boolean z5;", "boolean z5 = false;", 2),
    ("int i14;", "int i14 = 0;", 1),
    ("int i21;", "int i21 = 0;", 1),
    ("boolean z6;", "boolean z6 = false;", 1),
    ("int i36;", "int i36 = 0;", 1),
    ("int i37;", "int i37 = 0;", 1),
    ("float fAbs;", "float fAbs = 0.0f;", 1),
    ("int i44;", "int i44 = 0;", 1),
)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    pending = []
    for old, new, expected in EDITS:
        if source.count(new) == expected:
            continue
        count = source.count(old)
        if count != expected:
            raise SystemExit(f"Expected {expected} {old!r} declarations or already-fixed equivalents, found {count}")
        pending.append((old, new, expected))
    if not pending:
        print("Round103: all targeted ConstraintLayout locals already initialized")
        return
    if args.check_only:
        print(f"Round103 check: {len(pending)} declaration groups ready")
        return
    backup = path.with_suffix(path.suffix + ".round103.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source
    for old, new, expected in pending:
        updated = updated.replace(old, new)
        if updated.count(new) != expected:
            raise SystemExit(f"Round103 post-edit count failed for {new!r}")
    path.write_text(updated, encoding="utf-8")
    print(f"Round103: initialized {sum(x[2] for x in pending)} ConstraintLayout locals")

if __name__ == "__main__":
    main()
