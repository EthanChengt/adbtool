#!/usr/bin/env python3
"""Round156: restore valid fallbacks in ConstraintWidget's helper dependency traversal."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p026f/p027a/p028h/C0329a.java")

def patch_method(source, signature, edits, label):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing {label} method")
    end = source.find("\n    /* JADX", start + len(signature))
    if end < 0:
        end = len(source)
    method = source[start:end]
    for old, new, detail in edits:
        if new in method:
            continue
        if method.count(old) != 1:
            raise SystemExit(f"Expected one {label} {detail} anchor, found {method.count(old)}")
        method = method.replace(old, new, 1)
    return source[:start] + method + source[end:]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    source = original

    source = patch_method(source, "public void mo1332c(",
        [
            ("        C0331c c0331c3;",
             "        C0331c c0331c3 = this.f2348s;",
             "dependent anchor fallback"),
            ("        C0338j c0338j;",
             "        C0338j c0338j = null;",
             "optional dependency node")
        ], "mo1332c")

    source = patch_method(source, "public void mo1334u(",
        [
            ("        C0331c c0331c3;",
             "        C0331c c0331c3 = this.f2348s;",
             "dependent anchor fallback"),
            ("        int i;",
             "        int i = 0;",
             "dependency iteration index"),
            ("                c0331c = this.f2349t;",
             "                c0331c3 = this.f2349t;",
             "vertical anchor selection")
        ], "mo1334u")

    checks = [
        "C0331c c0331c3 = this.f2348s;",
        "C0338j c0338j = null;",
        "int i = 0;",
        "c0331c3 = this.f2349t;"
    ]
    for expected in checks:
        if expected not in source:
            raise SystemExit(f"Round156 post-validation failed: {expected}")

    if args.check_only:
        print(f"Round156 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round156.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round156 applied: {path}")
    else:
        print(f"Round156 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round156-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
