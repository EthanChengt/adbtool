#!/usr/bin/env python3
"""Round184: allow the DiskLruCache maintenance Callable to propagate I/O failures."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p086k/C0625a.java")
OLD = "        public Void call() {"
NEW = "        public Void call() throws Exception {"


def main() -> None:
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
    else:
        count = original.count(OLD)
        if count != 1:
            raise SystemExit(f"Expected one DiskLruCache Callable.call anchor, found {count}")
        updated = original.replace(OLD, NEW, 1)
    if NEW not in updated:
        raise SystemExit("Round184 post-validation failed: Callable exception bridge missing")
    if updated.count(NEW) != 1:
        raise SystemExit("Round184 post-validation failed: duplicate Callable exception bridge")
    if args.check_only:
        print(f"Round184 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round184.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round184 applied: {path}")
    else:
        print(f"Round184 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round184-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
