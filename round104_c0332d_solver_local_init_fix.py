#!/usr/bin/env python3
"""Round104: restore definite assignment in the decompiled ConstraintWidget solver."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p026f/p027a/p028h/C0332d.java")

def patch_method(source: str, signature: str, replacements: list[tuple[str, str]]) -> str:
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing method: {signature}")
    brace = source.find("{", start)
    depth = 0
    end = None
    for i in range(brace, len(source)):
        if source[i] == "{":
            depth += 1
        elif source[i] == "}":
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    if end is None:
        raise SystemExit(f"Unclosed method: {signature}")
    method = source[start:end]
    for old, new in replacements:
        if old == new:
            continue
        if new in method and old not in method:
            continue
        count = method.count(old)
        if count != 1:
            raise SystemExit(f"{signature}: expected one declaration {old!r}, found {count}")
        method = method.replace(old, new, 1)
    return source[:start] + method + source[end:]

def transform(s: str) -> str:
    s = patch_method(s, "public void mo1330a(C0326e c0326e)", [
        ("int i9;", "int i9 = 0;"),
        ("int i11;", "int i11 = 0;"),
        ("int i12;", "int i12 = 0;"),
        ("char c2;", "char c2 = 0;"),
        ("int i2;", "int i2 = 0;"),
        ("boolean z5;", "boolean z5 = false;"),
        ("C0328g c0328g;", "C0328g c0328g = c0326e.m1314l(this.f2349t);"),
        ("int i3;", "int i3 = this.f2332f;"),
        ("boolean z11;", "boolean z11 = false;"),
        ("boolean z6;", "boolean z6 = false;"),
    ])
    s = patch_method(s, "public final void m1345d(C0326e c0326e", [
        ("boolean z6;", "boolean z6 = false;"),
        ("boolean z9;", "boolean z9 = false;"),
        ("boolean z10;", "boolean z10 = false;"),
        ("boolean z11;", "boolean z11 = false;"),
        ("boolean z14;", "boolean z14 = false;"),
        ("boolean z15;", "boolean z15 = false;"),
        ("int i15;", "int i15 = 5;"),
        ("int i16;", "int i16 = 5;"),
    ])
    return s

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    old = path.read_text(encoding="utf-8")
    new = transform(old)
    if args.check_only:
        print("Round104 validation passed")
        return
    if new != old:
        backup = path.with_suffix(path.suffix + ".round104.bak")
        if not backup.exists():
            backup.write_text(old, encoding="utf-8")
        path.write_text(new, encoding="utf-8")
    print("Round104 C0332d definite-assignment repair applied")

if __name__ == "__main__":
    main()
