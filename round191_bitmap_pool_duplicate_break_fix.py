#!/usr/bin/env python3
"""Round191: remove the duplicate unreachable break in pooled bitmap selection."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p091u/p092c0/C0687m.java")
OLD = "                    break;\n                    break;\n"
NEW = "                    break;\n"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round191 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1:
        pass
    elif old_count == 0 and new_count >= 1:
        print("Round191 already applied: no adjacent duplicate break remains.")
        return
    else:
        raise SystemExit(
            f"Round191 stopped safely: duplicate anchor count={old_count}, "
            f"single-break anchor count={new_count}; expected one duplicate."
        )
    if check_only:
        print("Round191 validation passed: one duplicate break will be removed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round191 removed one unreachable duplicate break from {TARGET}")

if __name__ == "__main__":
    main()
