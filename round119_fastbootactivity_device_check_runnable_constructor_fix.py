#!/usr/bin/env python3
"""Round119: restore the captured FastbootActivity constructor for its device-check Runnable."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/RunnableC0956p0.java")
OLD = """    public final /* synthetic */ FastbootActivity f4870b;

    @Override // java.lang.Runnable"""
NEW = """    public final /* synthetic */ FastbootActivity f4870b;

    public /* synthetic */ RunnableC0956p0(FastbootActivity fastbootActivity) {
        this.f4870b = fastbootActivity;
    }

    @Override // java.lang.Runnable"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    if source.count(NEW) == 1:
        updated = source
    elif source.count(OLD) == 1:
        updated = source.replace(OLD, NEW, 1)
    else:
        raise SystemExit(f"Expected exactly one FastbootActivity Runnable field/override anchor in {path}")
    if args.check_only:
        print(f"Round119 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round119.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round119 applied: {path}")
    else:
        print(f"Round119 already applied: {path}")

if __name__ == "__main__":
    main()
