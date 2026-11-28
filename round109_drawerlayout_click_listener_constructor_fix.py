#!/usr/bin/env python3
"""Round109: restore the captured DrawerLayout constructor for its click listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/ViewOnClickListenerC1143y0.java")
OLD = """    public final /* synthetic */ DrawerLayout f5495b;

    @Override // android.view.View.OnClickListener"""
NEW = """    public final /* synthetic */ DrawerLayout f5495b;

    public /* synthetic */ ViewOnClickListenerC1143y0(DrawerLayout drawerLayout) {
        this.f5495b = drawerLayout;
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
    if source.count(OLD) == 1:
        updated = source.replace(OLD, NEW, 1)
    elif source.count(NEW) == 1:
        updated = source
    else:
        raise SystemExit(f"Expected exactly one listener field/override anchor in {path}")
    if args.check_only:
        print(f"Round109 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round109.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round109 applied: {path}")
    else:
        print(f"Round109 already applied: {path}")

if __name__ == "__main__":
    main()
