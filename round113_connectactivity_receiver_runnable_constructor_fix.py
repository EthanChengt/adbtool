#!/usr/bin/env python3
"""Round113: restore the captured ConnectActivity constructor for its receiver-registration Runnable."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/RunnableC0970s.java")
OLD = """    public final /* synthetic */ ConnectActivity f4894b;

    @Override // java.lang.Runnable"""
NEW = """    public final /* synthetic */ ConnectActivity f4894b;

    public /* synthetic */ RunnableC0970s(ConnectActivity connectActivity) {
        this.f4894b = connectActivity;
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
        raise SystemExit(f"Expected exactly one ConnectActivity Runnable field/override anchor in {path}")
    if args.check_only:
        print(f"Round113 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round113.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round113 applied: {path}")
    else:
        print(f"Round113 already applied: {path}")

if __name__ == "__main__":
    main()
