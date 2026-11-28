#!/usr/bin/env python3
"""Round154: restore captured constructor parameters for SavedStateHandleController's lifecycle observer."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/lifecycle/SavedStateHandleController.java")
OLD = """        public final /* synthetic */ C0564a f739b;

        @Override // p006b.p061o.InterfaceC0500e"""
NEW = """        public final /* synthetic */ C0564a f739b;

        public C00921(AbstractC0499d lifecycle, C0564a savedStateRegistry) {
            this.f738a = lifecycle;
            this.f739b = savedStateRegistry;
        }

        @Override // p006b.p061o.InterfaceC0500e"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    if original.count(NEW) == 1:
        updated = original
    elif original.count(OLD) == 1:
        updated = original.replace(OLD, NEW, 1)
    else:
        raise SystemExit(f"Expected exactly one SavedStateHandleController observer field anchor in {path}")
    if args.check_only:
        print(f"Round154 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round154.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round154 applied: {path}")
    else:
        print(f"Round154 already applied: {path}")

if __name__ == "__main__":
    main()
