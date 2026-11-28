#!/usr/bin/env python3
"""Round155: repair decompiler-lost defaults in ConstraintLayout's chain and group solver."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p023d/C0304a.java")

def replace_once(source, old, new, label):
    if source.count(new) == 1:
        return source
    if source.count(old) != 1:
        raise SystemExit(f"Expected exactly one {label} anchor")
    return source.replace(old, new, 1)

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

    # Chain discovery: retain MATCH_CONSTRAINT as the safe initial chain style.
    source = replace_once(source, "        C0332d.a aVar;\n        int i5;",
                          "        C0332d.a aVar = C0332d.a.MATCH_CONSTRAINT;\n        int i5;",
                          "m1193a chain style")

    # Chain constraint equations: use the row's own coefficient array and the
    # conventional -1.0 coefficient as the fallback in zero-weight branches.
    source = source.replace("                c0323bM1315m.f2214b = 0.0f;",
                            "                c0323bM1315m.f2214b = 0.0f;\n                c0322a = c0323bM1315m.f2215c;\n                f = -1.0f;")
    source = replace_once(source, "        C0322a c0322a;\n        float f;",
                          "        C0322a c0322a = null;\n        float f = -1.0f;",
                          "m1194b equation defaults")

    # The previous visible widget's trailing anchor is the fallback when the
    # chain head branch does not select a special predecessor.
    source = replace_once(source, "                        C0331c c0331c17 = c0332d16.f2296A[i2];",
                          "                        c0331c2 = c0332d17.f2296A[i2 + 1];\n                        C0331c c0331c17 = c0332d16.f2296A[i2];",
                          "m1194b previous trailing anchor")
    source = replace_once(source, "        C0328g c0328g5;",
                          "        C0328g c0328g5 = null;",
                          "m1194b optional end target")

    # Group dimension resolution: a non-applicable group contributes zero.
    source = replace_once(source, "        int iM1336b;\n        int size = list.size();",
                          "        int iM1336b = 0;\n        int size = list.size();",
                          "m1200h dimension fallback")

    # Recursive group traversal starts at the first helper/anchor.
    source = replace_once(source, "        int length;\n        int i;\n        C0331c c0331c5;",
                          "        int length;\n        int i = 0;\n        C0331c c0331c5;",
                          "m1201i anchor index")
    source = replace_once(source, "        C0336h c0336h;\n        int i2;",
                          "        C0336h c0336h;\n        int i2 = 0;",
                          "m1201i helper index")

    if source.count("C0332d.a aVar = C0332d.a.MATCH_CONSTRAINT;") != 1:
        raise SystemExit("Round155 chain style post-validation failed")
    if source.count("int iM1336b = 0;\n        int size = list.size();") != 1:
        raise SystemExit("Round155 dimension fallback post-validation failed")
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
    main()
