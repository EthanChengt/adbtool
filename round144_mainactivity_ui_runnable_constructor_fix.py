#!/usr/bin/env python3
"""Round144: restore the captured MainActivity constructor for the delayed UI Runnable."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/RunnableC1131x0.java")
OLD = """    public final /* synthetic */ MainActivity f5470b;

    @Override // java.lang.Runnable"""
NEW = """    public final /* synthetic */ MainActivity f5470b;

    public /* synthetic */ RunnableC1131x0(MainActivity mainActivity) {
        this.f5470b = mainActivity;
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
        raise SystemExit(f"Expected exactly one MainActivity UI Runnable anchor in {path}")
    if args.check_only:
        print(f"Round144 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round144.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round144 applied: {path}")
    else:
        print(f"Round144 already applied: {path}")

if __name__ == "__main__":
    main()
