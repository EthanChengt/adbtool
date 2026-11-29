#!/usr/bin/env python3
"""Round165: keep FontFamily API26 temporary-file cleanup failures unchecked."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p036d/C0374e.java")
OLD = "                    throw th4;"
NEW = "                    throw new RuntimeException(th4);"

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
        raise SystemExit("Expected one C0374e outer cleanup rethrow")
    if NEW not in updated:
        raise SystemExit("Round165 post-validation failed")
    if args.check_only:
        print(f"Round165 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round165.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round165 applied: {path}")
    else:
        print(f"Round165 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round165-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
