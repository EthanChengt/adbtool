#!/usr/bin/env python3
"""Round203: initialize the ImageDecoder target color space on every API 28+ path."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/AbstractC0752a.java")
OLD = "            ColorSpace.Named named;\n"
NEW = "            ColorSpace.Named named = ColorSpace.Named.SRGB;\n"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round203 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round203 already applied.")
        return
    else:
        raise SystemExit(
            "Round203 stopped safely: expected declaration old=1/new=0 or "
            f"old=0/new=1; found old={old_count}, new={new_count}"
        )
    if check_only:
        print("Round203 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round203 initialized ColorSpace.Named in {TARGET}")

if __name__ == "__main__":
    main()
