#!/usr/bin/env python3
"""Round143: restore the captured FastbootActivity constructor for the enter-key listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/ViewOnKeyListenerC0951o0.java")
OLD = """    public final /* synthetic */ FastbootActivity f4864b;

    @Override // android.view.View.OnKeyListener"""
NEW = """    public final /* synthetic */ FastbootActivity f4864b;

    public /* synthetic */ ViewOnKeyListenerC0951o0(FastbootActivity fastbootActivity) {
        this.f4864b = fastbootActivity;
    }

    @Override // android.view.View.OnKeyListener"""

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
        raise SystemExit(f"Expected exactly one FastbootActivity enter-key listener anchor in {path}")
    if args.check_only:
        print(f"Round143 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round143.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round143 applied: {path}")
    else:
        print(f"Round143 already applied: {path}")

if __name__ == "__main__":
    main()
