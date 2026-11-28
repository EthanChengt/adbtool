#!/usr/bin/env python3
"""Round101: preserve Search shell-output handler fall-through with safe local defaults."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/v3/C1000f0.java")
OLD = """                final C1000f0 c1000f0 = this.f5105a;
                c1000f0.f4964i0.append((String) message.obj);"""
NEW = """                final C1000f0 c1000f0 = this.f5105a;
                editText = c1000f0.f4954Y;
                string = "";
                c1000f0.f4964i0.append((String) message.obj);"""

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
        print("Round101: handler locals already initialized")
        return
    count = source.count(OLD)
    if count != 1:
        raise SystemExit(f"Expected exactly one shell-output handler anchor, found {count}")
    if args.check_only:
        print("Round101 check: shell-output handler anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round101.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(OLD, NEW, 1)
    if updated.count(NEW) != 1:
        raise SystemExit("Round101 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round101: initialized handler target and empty fallback output")

if __name__ == "__main__":
    main()
