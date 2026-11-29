#!/usr/bin/env python3
"""Round195: declare DiskLruCache opening IOException on the lazy cache accessor."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p091u/p093d0/C0693e.java")
OLD = "    public final synchronized C0625a m2358c() {"
NEW = "    public final synchronized C0625a m2358c() throws IOException {"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round195 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    a, b = source.count(OLD), source.count(NEW)
    if a == 1 and b == 0:
        pass
    elif a == 0 and b == 1:
        print("Round195 already applied.")
        return
    else:
        raise SystemExit(f"Round195 stopped safely: original signature count={a}, patched count={b}")
    if check_only:
        print("Round195 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round195 restored IOException contract in {TARGET}")

if __name__ == "__main__":
    main()
