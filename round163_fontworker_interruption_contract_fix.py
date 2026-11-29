#!/usr/bin/env python3
"""Round163: expose the documented timeout/interruption contract of the font worker wait method."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p041g/C0394f.java")
OLD = "public <T> T m1527b(Callable<T> callable, int i) {"
NEW = "public <T> T m1527b(Callable<T> callable, int i) throws InterruptedException {"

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
        raise SystemExit("Expected one C0394f.m1527b signature")
    if NEW not in updated:
        raise SystemExit("Round163 post-validation failed")
    if args.check_only:
        print(f"Round163 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round163.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round163 applied: {path}")
    else:
        print(f"Round163 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round163-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
