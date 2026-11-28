#!/usr/bin/env python3
"""Round99: initialize decompiler-hoisted boolean locals in SearchView."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/androidx/appcompat/widget/SearchView.java")
TOUCH_OLD = """        public boolean onTouchEvent(MotionEvent motionEvent) {
            boolean z;
            float width;
            int height;
            boolean z2;"""
TOUCH_NEW = """        public boolean onTouchEvent(MotionEvent motionEvent) {
            boolean z;
            float width;
            int height;
            boolean z2 = false;"""
SEARCH_OLD = """    public void setSearchableInfo(SearchableInfo searchableInfo) {
        boolean z;"""
SEARCH_NEW = """    public void setSearchableInfo(SearchableInfo searchableInfo) {
        boolean z = false;"""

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
    for old, new, label in (
        (TOUCH_OLD, TOUCH_NEW, "onTouchEvent z2"),
        (SEARCH_OLD, SEARCH_NEW, "setSearchableInfo z"),
    ):
        if new in source:
            continue
        count = source.count(old)
        if count != 1:
            raise SystemExit(f"Expected exactly one {label} anchor, found {count}")
        pending.append((old, new, label))
    if not pending:
        print("Round99: both boolean locals already initialized")
        return
    if args.check_only:
        print(f"Round99 check: {len(pending)} SearchView local initializers ready")
        return
    backup = path.with_suffix(path.suffix + ".round99.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source
    for old, new, _ in pending:
        updated = updated.replace(old, new, 1)
    if TOUCH_NEW not in updated or SEARCH_NEW not in updated:
        raise SystemExit("Round99 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print(f"Round99: initialized {len(pending)} SearchView boolean locals")

if __name__ == "__main__":
    main()
