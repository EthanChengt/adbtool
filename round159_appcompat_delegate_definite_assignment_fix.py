#!/usr/bin/env python3
"""Round159: repair AppCompat delegate control-flow defaults and reflection exception contract."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p008b/p009c/LayoutInflaterFactory2C0197m.java")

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

    source = patch_method(source, "public final boolean m823B(",
        [
            ("public final boolean m823B(boolean z) throws IllegalAccessException {",
             "public final boolean m823B(boolean z) {", "checked exception contract"),
            ("        g gVarM834M;",
             "        g gVarM834M = null;", "night mode delegate default"),
            ("                iMo852c = gVarM834M.mo852c();",
             "                if (gVarM834M != null) {\n                    iMo852c = gVarM834M.mo852c();\n                }",
             "optional night mode delegate")
        ], "m823B")

    source = patch_method(source, "public boolean m828G(",
        [
            ("        boolean z;\n", "        boolean z = false;\n", "back dispatch result"),
            ("            if (abstractC0215a != null) {\n                abstractC0215a.mo869c();",
             "            if (abstractC0215a != null) {\n                abstractC0215a.mo869c();\n                z = true;",
             "action mode back handling")
        ], "m828G")

    source = patch_method(source, "public final void m839R(",
        [
            ("        int i2;", "        int i2 = -2;", "menu window width"),
            ("                    if (expandedMenuView != null) {\n                    }",
             "                    z = expandedMenuView != null;",
             "expanded menu view availability")
        ], "m839R")

    source = patch_method(source, "public final View onCreateView(",
        [
            ("                    this.f1280Y = (AppCompatViewInflater) Class.forName(string).getDeclaredConstructor(new Class[0]).newInstance(new Object[0]);",
             "                    this.f1280Y = (AppCompatViewInflater) Class.forName(string).getDeclaredConstructor(new Class[0]).newInstance(new Object[0]);\n                    appCompatViewInflater = this.f1280Y;",
             "custom inflater reflection result")
        ], "onCreateView")

    checks = [
        "public final boolean m823B(boolean z) {",
        "g gVarM834M = null;",
        "if (gVarM834M != null)",
        "boolean z = false;",
        "z = true;",
        "int i2 = -2;",
        "z = expandedMenuView != null;",
        "appCompatViewInflater = this.f1280Y;"
    ]
    for expected in checks:
        if expected not in source:
            raise SystemExit(f"Round159 post-validation failed: {expected}")

    if args.check_only:
        print(f"Round159 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round159.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round159 applied: {path}")
    else:
        print(f"Round159 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round159-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
