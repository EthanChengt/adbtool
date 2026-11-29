#!/usr/bin/env python3
"""Round172: initialize AnimatorInflater's outer-loop depth local on every START_TAG."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p074x/p075a/p076a/C0604c.java")
SIGNATURE = "public static Animator m2148a("
OLD = """            if (next == 2) {
                String name = xmlPullParser.getName();"""
NEW = """            if (next == 2) {
                i2 = depth;
                String name = xmlPullParser.getName();"""


def patch_method(source: str) -> str:
    start = source.find(SIGNATURE)
    if start < 0:
        raise SystemExit("Missing C0604c.m2148a method")
    end = source.find("\n    /* JADX", start + 1)
    if end < 0:
        end = source.find("\n}", start + 1)
    if end < 0:
        raise SystemExit("Missing C0604c.m2148a method end")

    method = source[start:end]
    if NEW in method:
        return source
    count = method.count(OLD)
    if count != 1:
        raise SystemExit(f"Expected one C0604c START_TAG anchor, found {count}")
    method = method.replace(OLD, NEW, 1)
    return source[:start] + method + source[end:]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    updated = patch_method(original)
    start = updated.find(SIGNATURE)
    end = updated.find("\n    /* JADX", start + 1)
    method = updated[start:end]
    if NEW not in method:
        raise SystemExit("Round172 post-validation failed")

    if args.check_only:
        print(f"Round172 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round172.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round172 applied: {path}")
    else:
        print(f"Round172 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round172-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
