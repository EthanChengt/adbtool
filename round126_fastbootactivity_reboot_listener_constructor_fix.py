#!/usr/bin/env python3
"""Round126: restore the captured FastbootActivity constructor for the reboot confirmation listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0946n0.java")
OLD = """    public final /* synthetic */ FastbootActivity f4858b;

    @Override // android.view.View.OnClickListener"""
NEW = """    public final /* synthetic */ FastbootActivity f4858b;

    public /* synthetic */ ViewOnClickListenerC0946n0(FastbootActivity fastbootActivity) {
        this.f4858b = fastbootActivity;
    }

    @Override // android.view.View.OnClickListener"""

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
        raise SystemExit(f"Expected exactly one FastbootActivity reboot-listener anchor in {path}")
    if args.check_only:
        print(f"Round126 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round126.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round126 applied: {path}")
    else:
        print(f"Round126 already applied: {path}")

if __name__ == "__main__":
    main()
