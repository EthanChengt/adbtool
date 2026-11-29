#!/usr/bin/env python3
"""Round198: declare the checked IOException contract on the asset fetcher base method."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p089t/AbstractC0653b.java")
OLD = "    public abstract T mo2298f(AssetManager assetManager, String str);"
NEW = "    public abstract T mo2298f(AssetManager assetManager, String str) throws IOException;"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round198 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round198 already applied.")
        return
    else:
        raise SystemExit(
            f"Round198 stopped safely: expected one unpatched declaration "
            f"or one patched declaration; found old={old_count}, new={new_count}"
        )
    if check_only:
        print("Round198 validation passed: exactly one IOException contract anchor found.")
        return
    source = source.replace(OLD, NEW, 1)
    path.write_text(source, encoding="utf-8")
    print(f"Round198 updated {TARGET}")

if __name__ == "__main__":
    main()
