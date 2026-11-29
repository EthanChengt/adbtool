#!/usr/bin/env python3
"""Round194: restore IOException contracts on Glide's pooled buffered stream overrides."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0779w.java")
REPLACEMENTS = {
    "public synchronized int available() {": "public synchronized int available() throws IOException {",
    "public synchronized int read() {": "public synchronized int read() throws IOException {",
    "public synchronized int read(byte[] bArr, int i, int i2) {": "public synchronized int read(byte[] bArr, int i, int i2) throws IOException {",
    "public synchronized void reset() {": "public synchronized void reset() throws IOException {",
    "public synchronized long skip(long j) {": "public synchronized long skip(long j) throws IOException {",
}

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round194 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    pending = []
    for old, new in REPLACEMENTS.items():
        a, b = source.count(old), source.count(new)
        if a == 1 and b == 0:
            pending.append((old, new))
        elif a == 0 and b == 1:
            continue
        else:
            raise SystemExit(f"Round194 stopped safely: {old!r} count={a}, patched count={b}")
    if check_only:
        print(f"Round194 validation passed: {len(pending)} IOException contracts remain to apply.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    path.write_text(source, encoding="utf-8")
    print(f"Round194 restored {len(pending)} IOException contracts in {TARGET}")

if __name__ == "__main__":
    main()
