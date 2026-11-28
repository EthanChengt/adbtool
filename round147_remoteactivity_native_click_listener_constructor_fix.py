#!/usr/bin/env python3
"""Round147: restore the captured RemoteActivity constructor for the native click listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/r1.java")
OLD = """    public final /* synthetic */ RemoteActivity f4891b;

    @Override // android.view.View.OnClickListener"""
NEW = """    public final /* synthetic */ RemoteActivity f4891b;

    public /* synthetic */ r1(RemoteActivity remoteActivity) {
        this.f4891b = remoteActivity;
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
        raise SystemExit(f"Expected exactly one RemoteActivity click-listener anchor in {path}")
    if args.check_only:
        print(f"Round147 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round147.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round147 applied: {path}")
    else:
        print(f"Round147 already applied: {path}")

if __name__ == "__main__":
    main()
