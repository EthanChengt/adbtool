#!/usr/bin/env python3
"""Round155: repair definite-assignment gaps in ConstraintLayout's chain/group solver."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p023d/C0304a.java")

def patch_method(source, signature, edits, label):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing {label} method")
    end = source.find("\n    /* JADX", start + len(signature))
    if end < 0:
        end = len(source)
    method = source[start:end]
    for old, new, detail in edits:
        if method.count(new) == 1:
            continue
        if method.count(old) != 1:
            raise SystemExit(f"Expected exactly one {label} {detail} anchor")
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

    source = patch_method(source, "public static void m1193a(",
        [("        C0332d.a aVar;", "        C0332d.a aVar = C0332d.a.MATCH_CONSTRAINT;", "chain style local")],
        "m1193a")

    # Assign row defaults immediately after creating the row, before the
    # zero-weight branches that do not select a specialized coefficient.
    source = patch_method(source, "public static void m1194b(",
        [
            ("                        c0323bM1315m.f2214b = 0.0f;\n                        if (f5 != 0.0f || f7 == f8) {",
             "                        c0323bM1315m.f2214b = 0.0f;\n                        c0322a = c0323bM1315m.f2215c;\n                        f = -1.0f;\n                        if (f5 != 0.0f || f7 == f8) {",
             "zero-weight row coefficient defaults"),
            ("                        C0331c c0331c17 = c0332d16.f2296A[i2];",
             "                        c0331c2 = c0332d17.f2296A[i2 + 1];\n                        C0331c c0331c17 = c0332d16.f2296A[i2];",
             "previous trailing anchor"),
            ("        C0328g c0328g5;",
             "        C0328g c0328g5 = null;",
             "optional end target")
        ], "m1194b")

    source = patch_method(source, "public static void m1200h(",
        [("        int iM1336b;", "        int iM1336b = 0;", "dimension fallback")],
        "m1200h")

    source = patch_method(source, "public static boolean m1201i(",
        [
            ("        int i;\n", "        int i = 0;\n", "anchor index"),
            ("        int i2;\n", "        int i2 = 0;\n", "helper index")
        ], "m1201i")

    # Validate each method-specific change without relying on whole-file counts.
    checks = [
        ("public static void m1193a(", "C0332d.a aVar = C0332d.a.MATCH_CONSTRAINT;"),
        ("public static void m1194b(", "c0322a = c0323bM1315m.f2215c;"),
        ("public static void m1194b(", "c0331c2 = c0332d17.f2296A[i2 + 1];"),
        ("public static void m1194b(", "C0328g c0328g5 = null;"),
        ("public static void m1200h(", "int iM1336b = 0;"),
        ("public static boolean m1201i(", "int i = 0;"),
        ("public static boolean m1201i(", "int i2 = 0;")
    ]
    for signature, expected in checks:
        start = source.find(signature)
        end = source.find("\n    /* JADX", start + len(signature))
        if start < 0 or end < 0 or source[start:end].count(expected) != 1:
            raise SystemExit(f"Round155 post-validation failed: {signature} / {expected}")

    if args.check_only:
        print(f"Round155 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round155.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round155 applied: {path}")
    else:
        print(f"Round155 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round155-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
