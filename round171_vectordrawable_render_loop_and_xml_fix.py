#!/usr/bin/env python3
"""Round171: repair VectorDrawableCompat render-loop fallback and XML inflation exception handling."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p074x/p075a/p076a/C0608g.java")

def patch_method(source, signature, old, new, label):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing {label} method")
    end = source.find("\n    /* JADX", start + 1)
    if end < 0:
        end = source.find("\n}", start + 1)
    if end < 0:
        raise SystemExit(f"Missing {label} method end")
    method = source[start:end]
    if new in method:
        return source
    if method.count(old) != 1:
        raise SystemExit(f"Expected one {label} anchor, found {method.count(old)}")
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

    source = patch_method(source, "public final void m2160a(",
        """                e eVar = dVar.f3691b.get(i3);
                if (eVar instanceof d) {""",
        """                e eVar = dVar.f3691b.get(i3);
                gVar = gVar2;
                if (eVar instanceof d) {""",
        "m2160a render loop fallback")

    source = patch_method(source, "public static C0608g m2154a(",
        """        c0608g.inflate(resources, xmlPullParser, attributeSet, theme);
        return c0608g;""",
        """        try {
            c0608g.inflate(resources, xmlPullParser, attributeSet, theme);
        } catch (XmlPullParserException | IOException e) {
            throw new RuntimeException(e);
        }
        return c0608g;""",
        "m2154a XML exception bridge")

    if "gVar = gVar2;" not in source or "catch (XmlPullParserException | IOException e)" not in source:
        raise SystemExit("Round171 post-validation failed")
    if args.check_only:
        print(f"Round171 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round171.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round171 applied: {path}")
    else:
        print(f"Round171 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round171-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
