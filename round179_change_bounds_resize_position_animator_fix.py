#!/usr/bin/env python3
"""Round179: create the position animator in ChangeBounds' equal-size path."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p073w/C0574b.java")
OLD = """                property = f3526F;
            } else {"""
NEW = """                property = f3526F;
                animatorM1948D = m.m1948D(view, property, pathMo2103a);
            } else {"""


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
            raise SystemExit(f"Expected one ChangeBounds equal-size animator anchor, found {count}")
        updated = original.replace(OLD, NEW, 1)

    if NEW not in updated:
        raise SystemExit("Round179 post-validation failed: animator creation missing")
    if updated.count("animatorM1948D = m.m1948D(view, property, pathMo2103a);") != 2:
        raise SystemExit("Round179 post-validation failed: expected both resize and position animator assignments")

    if args.check_only:
        print(f"Round179 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round179.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round179 applied: {path}")
    else:
        print(f"Round179 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round179-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
