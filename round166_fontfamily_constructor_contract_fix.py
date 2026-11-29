#!/usr/bin/env python3
"""Round166: make FontFamily API26/28 implementations constructible from the static selector."""
from pathlib import Path
import argparse

FILES = {
    "app/src/main/java/p006b/p032h/p036d/C0375f.java": [
        ("public C0375f() throws NoSuchMethodException {", "public C0375f() {")
    ],
    "app/src/main/java/p006b/p032h/p036d/C0376g.java": [
        ("public C0376g() throws NoSuchMethodException {", "public C0376g() {")
    ]
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    updates = []
    for relative, pairs in FILES.items():
        path = Path(args.root) / relative
        if not path.is_file():
            raise SystemExit(f"Missing target: {path}")
        original = path.read_text(encoding="utf-8")
        updated = original
        for old, new in pairs:
            if new in updated:
                continue
            if updated.count(old) != 1:
                raise SystemExit(f"Expected one constructor signature in {relative}: {old}")
            updated = updated.replace(old, new, 1)
        updates.append((path, original, updated))
    if args.check_only:
        print("Round166 validation passed: FontFamily constructors have no checked exception")
        return
    for path, original, updated in updates:
        if updated != original:
            backup = path.with_suffix(path.suffix + ".round166.bak")
            if not backup.exists():
                backup.write_text(original, encoding="utf-8")
            path.write_text(updated, encoding="utf-8")
            print(f"Round166 applied: {path}")
        else:
            print(f"Round166 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round166-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
