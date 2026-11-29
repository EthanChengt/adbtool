#!/usr/bin/env python3
"""Round196: bridge buffered-stream reset IOException through Glide's non-throwing rewinder API."""
from pathlib import Path
import sys

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p088m/p089t/C0662k.java")
OLD = """    public InputStream mo2301a() {
        this.f3968a.reset();
        return this.f3968a;
    }"""
NEW = """    public InputStream mo2301a() {
        try {
            this.f3968a.reset();
        } catch (java.io.IOException e) {
            throw new RuntimeException(e);
        }
        return this.f3968a;
    }"""

def main():
    args = sys.argv[1:]
    root = Path(args[0]) if args and args[0] != "--check-only" else Path(".")
    check_only = "--check-only" in args
    path = root / TARGET
    if not path.is_file():
        raise SystemExit(f"Round196 target not found: {TARGET}")
    source = path.read_text(encoding="utf-8")
    a, b = source.count(OLD), source.count(NEW)
    if a == 1 and b == 0:
        pass
    elif a == 0 and b == 1:
        print("Round196 already applied.")
        return
    else:
        raise SystemExit(f"Round196 stopped safely: original block count={a}, patched block count={b}")
    if check_only:
        print("Round196 validation passed.")
        return
    path.write_text(source.replace(OLD, NEW, 1), encoding="utf-8")
    print(f"Round196 bridged reset IOException in {TARGET}")

if __name__ == "__main__":
    main()
