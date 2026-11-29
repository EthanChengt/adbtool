#!/usr/bin/env python3
"""Round189: restore IOException contracts on bounded FilterInputStream methods."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p111s/C0868c.java")
REPLACEMENTS = [
    ("    public synchronized int available() {", "    public synchronized int available() throws IOException {"),
    ("    public synchronized int read() {", "    public synchronized int read() throws IOException {"),
    ("    public int read(byte[] bArr) {", "    public int read(byte[] bArr) throws IOException {"),
    ("    public synchronized int read(byte[] bArr, int i, int i2) {", "    public synchronized int read(byte[] bArr, int i, int i2) throws IOException {"),
]

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    check_only = "--check-only" in sys.argv[2:]
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round189 target not found: {TARGET}")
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
                f"Round189 stopped safely for {old.strip()}: "
                f"original={old_count}, patched={new_count}; expected exactly one state."
            )
    if check_only:
        print(f"Round189 validation passed: {len(pending)} signature(s) require repair.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    if pending:
        path.write_text(source, encoding="utf-8")
        print(f"Round189 applied {len(pending)} IOException signature repair(s) to {TARGET}")
    else:
        print("Round189 already applied: all four IOException contracts are present.")

if __name__ == "__main__":
    main()
