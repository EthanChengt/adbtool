#!/usr/bin/env python3
"""Round100: initialize suggestion query cursor before the guarded query."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/p006b/p047i/p048a/C0440b.java")
OLD = "        Cursor cursorM1128g;\n"
NEW = "        Cursor cursorM1128g = null;\n"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    if NEW in source:
        print("Round100: cursor already initialized")
        return
    count = source.count(OLD)
    if count != 1:
        raise SystemExit(f"Expected exactly one cursor declaration, found {count}")
    if args.check_only:
        print("Round100 check: cursor declaration anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round100.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(OLD, NEW, 1)
    if updated.count(NEW) != 1:
        raise SystemExit("Round100 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round100: initialized suggestion query cursor to null")

if __name__ == "__main__":
    main()
