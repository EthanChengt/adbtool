#!/usr/bin/env python3
"""Round164: initialize PathParser curve temporaries from the current contour point."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p036d/C0371b.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    start = original.find("public static void m1491b(")
    end = original.find("\n    /* JADX", start + 1)
    if end < 0:
        end = original.find("\n}", start + 1)
    if start < 0 or end < 0:
        raise SystemExit("Missing C0371b.m1491b method boundaries")
    method = original[start:end]
    old = """            float f23 = fArr2[4];
            float f24 = fArr2[5];
            switch (c5) {"""
    new = """            float f23 = fArr2[4];
            float f24 = fArr2[5];
            f = f27;
            f2 = f28;
            f3 = f28;
            f4 = f27;
            f5 = f28;
            f6 = f27;
            f7 = 0.0f;
            f10 = 0.0f;
            switch (c5) {"""
    if new not in method:
        if method.count(old) != 1:
            raise SystemExit("Expected one PathParser current-point initialization anchor")
        method = method.replace(old, new, 1)
    updated = original[:start] + method + original[end:]
    for expected in ["f = f27;", "f2 = f28;", "f3 = f28;", "f4 = f27;", "f5 = f28;", "f6 = f27;", "f7 = 0.0f;", "f10 = 0.0f;"]:
        if expected not in method:
            raise SystemExit(f"Round164 post-validation failed: {expected}")
    if args.check_only:
        print(f"Round164 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round164.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round164 applied: {path}")
    else:
        print(f"Round164 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round164-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
