#!/usr/bin/env python3
"""Round112: restore the captured UnlockActivity constructor for its click listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/c2.java")
OLD = """    public final /* synthetic */ UnlockActivity f4773b;

    @Override // android.view.View.OnClickListener"""
NEW = """    public final /* synthetic */ UnlockActivity f4773b;

    public /* synthetic */ c2(UnlockActivity unlockActivity) {
        this.f4773b = unlockActivity;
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
        raise SystemExit(f"Expected exactly one UnlockActivity listener field/override anchor in {path}")
    if args.check_only:
        print(f"Round112 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round112.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round112 applied: {path}")
    else:
        print(f"Round112 already applied: {path}")

if __name__ == "__main__":
    main()
