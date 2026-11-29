#!/usr/bin/env python3
"""Round168: declare NavUtils component parent lookup's PackageManager exception contract."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p033b/C0360f.java")
OLD = "public static Intent m1463w(Context context, ComponentName componentName) {"
NEW = "public static Intent m1463w(Context context, ComponentName componentName) throws PackageManager.NameNotFoundException {"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    if NEW in original:
        updated = original
    elif original.count(OLD) == 1:
        updated = original.replace(OLD, NEW, 1)
    else:
        raise SystemExit("Expected one C0360f.m1463w signature")
    if NEW not in updated:
        raise SystemExit("Round168 post-validation failed")
    if args.check_only:
        print(f"Round168 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round168.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round168 applied: {path}")
    else:
        print(f"Round168 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round168-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
