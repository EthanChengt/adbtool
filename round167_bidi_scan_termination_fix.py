#!/usr/bin/env python3
"""Round167: restore the scan-termination branch in the bidi heuristic."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p042h/C0396a.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    start = original.find("public static int m1528a(")
    end = original.find("\n    /* JADX", start + 1)
    if start < 0 or end < 0:
        raise SystemExit("Missing C0396a.m1528a method boundaries")
    method = original[start:end]
    old = """                i = i3;
            }
        }
        if (i == 0) {"""
    new = """                i = i3;
            } else {
                break;
            }
        }
        if (i == 0) {"""
    if new not in method:
        if method.count(old) != 1:
            raise SystemExit("Expected one C0396a bidi scan termination anchor")
        method = method.replace(old, new, 1)
    updated = original[:start] + method + original[end:]
    if new not in method:
        raise SystemExit("Round167 post-validation failed")
    if args.check_only:
        print(f"Round167 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round167.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round167 applied: {path}")
    else:
        print(f"Round167 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round167-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
