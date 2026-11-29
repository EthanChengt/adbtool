#!/usr/bin/env python3
"""Round199: propagate IOException on the asset file-descriptor fetcher override."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p089t/C0659h.java")
OLD = "    public ParcelFileDescriptor mo2298f(AssetManager assetManager, String str) {"
NEW = "    public ParcelFileDescriptor mo2298f(AssetManager assetManager, String str) throws IOException {"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round199 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    a, b = source.count(OLD), source.count(NEW)
    if a == 1 and b == 0:
        pass
    elif a == 0 and b == 1:
        print("Round199 already applied.")
        return
    else:
        raise SystemExit(f"Round199 stopped safely: expected old=1/new=0 or old=0/new=1; found old={a}, new={b}")
    if check_only:
        print("Round199 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round199 updated {TARGET}")

if __name__ == "__main__":
    main()
