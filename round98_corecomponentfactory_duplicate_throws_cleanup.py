#!/usr/bin/env python3
"""Round98: normalize duplicate ClassNotFoundException clauses after Round97."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/androidx/core/app/CoreComponentFactory.java")
BAD = " throws ClassNotFoundException, InstantiationException, IllegalAccessException throws ClassNotFoundException"
GOOD = " throws ClassNotFoundException, InstantiationException, IllegalAccessException"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    count = source.count(BAD)
    if count == 0 and source.count(GOOD) == 5:
        print("Round98: exception signatures already normalized")
        return
    if count != 5:
        raise SystemExit(f"Expected exactly five duplicate exception clauses, found {count}")
    if args.check_only:
        print("Round98 check: five duplicate clauses ready to normalize")
        return
    backup = path.with_suffix(path.suffix + ".round98.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(BAD, GOOD)
    if updated.count(GOOD) != 5 or BAD in updated:
        raise SystemExit("Round98 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round98: normalized five AppComponentFactory override signatures")

if __name__ == "__main__":
    main()
