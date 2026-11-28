#!/usr/bin/env python3
"""Round134: restore the captured ConnectActivity constructor for the Handler callback."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/r.java")
OLD = """    public final /* synthetic */ ConnectActivity f4889a;

    @Override // android.os.Handler.Callback"""
NEW = """    public final /* synthetic */ ConnectActivity f4889a;

    public /* synthetic */ r(ConnectActivity connectActivity) {
        this.f4889a = connectActivity;
    }

    @Override // android.os.Handler.Callback"""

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
        raise SystemExit(f"Expected exactly one ConnectActivity Handler callback anchor in {path}")
    if args.check_only:
        print(f"Round134 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round134.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round134 applied: {path}")
    else:
        print(f"Round134 already applied: {path}")

if __name__ == "__main__":
    main()
