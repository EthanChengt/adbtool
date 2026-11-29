#!/usr/bin/env python3
"""Round192: restore GlideUrl's checked MalformedURLException contract."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p095v/C0729g.java")
OLD = "    public URL m2437d() {"
NEW = "    public URL m2437d() throws java.net.MalformedURLException {"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round192 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round192 already applied.")
        return
    else:
        raise SystemExit(
            f"Round192 stopped safely: original signature count={old_count}, "
            f"patched signature count={new_count}; expected exactly one state."
        )
    if check_only:
        print("Round192 validation passed: MalformedURLException will be declared.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round192 restored checked URL exception contract in {TARGET}")

if __name__ == "__main__":
    main()
