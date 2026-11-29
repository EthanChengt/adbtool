#!/usr/bin/env python3
"""Round202: propagate IOException from EXIF segment reads to Glide's parser API."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p097w/p098c/C0767k.java")
REPLACEMENTS = (
    (
        "    public final int m2460f(c cVar, byte[] bArr, int i) {",
        "    public final int m2460f(c cVar, byte[] bArr, int i) throws IOException {",
    ),
    (
        "    public int mo2456b(InputStream inputStream, InterfaceC0676b interfaceC0676b) {",
        "    public int mo2456b(InputStream inputStream, InterfaceC0676b interfaceC0676b) throws IOException {",
    ),
)

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round202 target not found: {TARGET}")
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
                "Round202 stopped safely: expected old=1/new=0 or old=0/new=1; "
                f"found old={old_count}, new={new_count} for {old!r}"
            )
    if check_only:
        print(f"Round202 validation passed: {len(pending)} signatures to update.")
        return
    for old, new in pending:
        source = source.replace(old, new, 1)
    path.write_text(source, encoding="utf-8")
    print(f"Round202 updated {len(pending)} IOException signatures in {TARGET}")

if __name__ == "__main__":
    main()
