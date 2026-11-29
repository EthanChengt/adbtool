#!/usr/bin/env python3
"""Round157: restore both signed branches of EdgeEffectCompat's drag velocity curve."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p046k/AbstractViewOnTouchListenerC0432a.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    start = original.find("public final float m1627a(")
    end = original.find("\n    /* JADX", start + 1)
    if start < 0 or end < 0:
        raise SystemExit("Missing m1627a method boundaries")
    method = original[start:end]

    old_positive = """            if (fM1628c > 0.0f) {
                interpolation = this.f2762c.getInterpolation(fM1628c);
            } else {
                fM1626b = 0.0f;
            }"""
    new_positive = """            if (fM1628c > 0.0f) {
                interpolation = this.f2762c.getInterpolation(fM1628c);
                fM1626b = m1626b(interpolation, -1.0f, 1.0f);
            } else {
                fM1626b = 0.0f;
            }"""
    if new_positive not in method:
        if method.count(old_positive) != 1:
            raise SystemExit("Expected one m1627a positive interpolation branch")
        method = method.replace(old_positive, new_positive, 1)

    old_tail = """        if (fM1626b > 0.0f) {
        }"""
    new_tail = """        return fM1626b > 0.0f ? m1626b(fM1626b * f11, f9, f10) : -m1626b((-fM1626b) * f11, f9, f10);"""
    if new_tail not in method:
        if method.count(old_tail) != 1:
            raise SystemExit("Expected one m1627a missing signed return branch")
        method = method.replace(old_tail, new_tail, 1)

    updated = original[:start] + method + original[end:]
    if "fM1626b = m1626b(interpolation, -1.0f, 1.0f);" not in method:
        raise SystemExit("Round157 positive interpolation post-validation failed")
    if new_tail not in method:
        raise SystemExit("Round157 signed return post-validation failed")

    if args.check_only:
        print(f"Round157 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round157.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round157 applied: {path}")
    else:
        print(f"Round157 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round157-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
