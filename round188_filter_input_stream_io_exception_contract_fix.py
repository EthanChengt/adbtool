#!/usr/bin/env python3
"""Round188: restore FilterInputStream IOException override contracts."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p111s/C0873h.java")
REPLACEMENTS = [
    ("    public int available() {", "    public int available() throws IOException {"),
    ("    public synchronized void reset() {", "    public synchronized void reset() throws IOException {"),
]

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    check_only = "--check-only" in sys.argv[2:]
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round188 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    pending = []
    for old, new in REPLACEMENTS:
        old_count, new_count = source.count(old), source.count(new)
        if old_count == 1 and new_count == 0:
            pending.append((old, new))
        elif old_count == 0 and new_count == 1:
            continue
        else:
            raise SystemExit(
                f"Round188 stopped safely for {old.strip()}: "
                f"original={old_count}, patched={new_count}; expected exactly one state."
            )
    if check_only:
        print(f"Round188 validation passed: {len(pending)} signature(s) require repair.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    if pending:
        path.write_text(source, encoding="utf-8")
        print(f"Round188 applied {len(pending)} IOException signature repair(s) to {TARGET}")
    else:
        print("Round188 already applied: both IOException contracts are present.")

if __name__ == "__main__":
    main()
