#!/usr/bin/env python3
"""Round110: initialize DrawerLayout's ACTION_UP close policy before conditional hit testing."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/drawerlayout/widget/DrawerLayout.java")
OLD = """    public boolean onTouchEvent(MotionEvent motionEvent) {
        boolean z;
        View viewM231e;"""
NEW = """    public boolean onTouchEvent(MotionEvent motionEvent) {
        // Default to closing all eligible drawers when ACTION_UP does not hit
        // the content view; the content-view branch may narrow this to peeking drawers.
        boolean z = false;
        View viewM231e;"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    if source.count(NEW) == 1:
        updated = source
    elif source.count(OLD) == 1:
        updated = source.replace(OLD, NEW, 1)
    else:
        raise SystemExit(f"Expected exactly one onTouchEvent local-variable anchor in {path}")
    if args.check_only:
        print(f"Round110 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round110.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round110 applied: {path}")
    else:
        print(f"Round110 already applied: {path}")

if __name__ == "__main__":
    main()
