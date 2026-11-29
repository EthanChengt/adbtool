#!/usr/bin/env python3
"""Round200: propagate IOException from AssetManager.open in the stream fetcher."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p089t/C0664m.java")
OLD = "    public InputStream mo2298f(AssetManager assetManager, String str) {"
NEW = "    public InputStream mo2298f(AssetManager assetManager, String str) throws IOException {"

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round200 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count, new_count = source.count(OLD), source.count(NEW)
    if old_count == 1 and new_count == 0:
        pass
    elif old_count == 0 and new_count == 1:
        print("Round200 already applied.")
        return
    else:
        raise SystemExit(
            "Round200 stopped safely: expected old=1/new=0 or old=0/new=1; "
            f"found old={old_count}, new={new_count}"
        )
    if check_only:
        print("Round200 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round200 updated {TARGET}")

if __name__ == "__main__":
    main()
