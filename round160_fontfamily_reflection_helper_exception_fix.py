#!/usr/bin/env python3
"""Round160: propagate reflection lookup's checked exception through FontFamily helpers."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p036d/C0375f.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    updated = original
    pairs = [
        ("public Method m1509p(Class cls) {", "public Method m1509p(Class cls) throws NoSuchMethodException {"),
        ("public Method m1510q(Class cls) {", "public Method m1510q(Class cls) throws NoSuchMethodException {")
    ]
    for old, new in pairs:
        if new in updated:
            continue
        if updated.count(old) != 1:
            raise SystemExit(f"Expected one reflection helper signature: {old}")
        updated = updated.replace(old, new, 1)
    for _, new in pairs:
        if updated.count(new) != 1:
            raise SystemExit(f"Round160 post-validation failed: {new}")
    if args.check_only:
        print(f"Round160 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round160.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round160 applied: {path}")
    else:
        print(f"Round160 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round160-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
