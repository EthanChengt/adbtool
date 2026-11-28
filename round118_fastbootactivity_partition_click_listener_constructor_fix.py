#!/usr/bin/env python3
"""Round118: restore the captured FastbootActivity constructor for the partition-name click listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0921i0.java")
OLD = """    public final /* synthetic */ FastbootActivity f4814b;

    @Override // android.view.View.OnClickListener"""
NEW = """    public final /* synthetic */ FastbootActivity f4814b;

    public /* synthetic */ ViewOnClickListenerC0921i0(FastbootActivity fastbootActivity) {
        this.f4814b = fastbootActivity;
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
        raise SystemExit(f"Expected exactly one FastbootActivity click-listener field/override anchor in {path}")
    if args.check_only:
        print(f"Round118 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round118.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round118 applied: {path}")
    else:
        print(f"Round118 already applied: {path}")

if __name__ == "__main__":
    main()
