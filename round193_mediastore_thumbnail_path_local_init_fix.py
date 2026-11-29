#!/usr/bin/env python3
"""Round193: initialize the decompiled MediaStore thumbnail path local."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p089t/p090o/C0667b.java")
OLD = "        String string;\n"
NEW = "        String string = null;\n"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round193 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round193 already applied.")
        return
    else:
        raise SystemExit(
            f"Round193 stopped safely: original declaration count={old_count}, "
            f"initialized declaration count={new_count}; expected exactly one state."
        )
    if check_only:
        print("Round193 validation passed: string local will default to null.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round193 initialized MediaStore thumbnail path local in {TARGET}")

if __name__ == "__main__":
    main()
