#!/usr/bin/env python3
"""Round187: restore the checked IOException contract of ByteBuffer InputStream.reset."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p111s/C0866a.java")
OLD = "        public synchronized void reset() {"
NEW = "        public synchronized void reset() throws IOException {"

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    check_only = "--check-only" in sys.argv[2:]
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round187 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    old_count = source.count(OLD)
    new_count = source.count(NEW)
    if old_count == 1 and new_count == 0:
        if check_only:
            print("Round187 validation passed: exactly one reset() signature needs IOException.")
            return
        path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
        print(f"Round187 applied: {TARGET}")
        return
    if old_count == 0 and new_count == 1:
        print("Round187 already applied: reset() declares IOException.")
        return
    raise SystemExit(
        f"Round187 stopped safely: expected one original or patched signature; "
        f"found original={old_count}, patched={new_count}."
    )

if __name__ == "__main__":
    main()
