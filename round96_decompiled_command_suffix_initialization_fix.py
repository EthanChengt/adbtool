#!/usr/bin/env python3
"""Round96: initialize the decompiled shell-command suffix on the cached-file branch."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/v3/i0/q.java")
OLD = "        String str;\n"
NEW = '        String str = "echo ";\n'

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
        print("Round96: already applied")
        return
    count = source.count(OLD)
    if count != 1:
        raise SystemExit(f"Expected exactly one uninitialized local String str declaration, found {count}")
    if args.check_only:
        print("Round96 check: local-variable anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round96.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(OLD, NEW, 1)
    if updated.count(NEW) != 1:
        raise SystemExit("Round96 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round96: initialized command suffix for existing-file branch")

if __name__ == "__main__":
    main()
