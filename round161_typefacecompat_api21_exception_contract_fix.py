#!/usr/bin/env python3
"""Round161: keep TypefaceCompat API21 reflection failures inside the unchecked fallback contract."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p036d/C0373d.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    start = original.find("public Typeface mo1497a(")
    end = original.find("\n    @Override", start + 1)
    if start < 0 or end < 0:
        raise SystemExit("Missing C0373d.mo1497a method boundaries")
    method = original[start:end]

    pairs = [
        ("public Typeface mo1497a(Context context, C0365c c0365c, Resources resources, int i) throws NoSuchMethodException {",
         "public Typeface mo1497a(Context context, C0365c c0365c, Resources resources, int i) {",
         "override exception contract"),
        ("                    throw th;",
         "                    throw new RuntimeException(th);",
         "temporary font file cleanup failure"),
        ("        } catch (IllegalAccessException | InstantiationException | InvocationTargetException e2) {",
         "        } catch (IllegalAccessException | InstantiationException | InvocationTargetException | NoSuchMethodException e2) {",
         "reflection lookup failure")
    ]
    for old, new, label in pairs:
        if new in method:
            continue
        if method.count(old) != 1:
            raise SystemExit(f"Expected one C0373d.mo1497a {label} anchor")
        method = method.replace(old, new, 1)

    updated = original[:start] + method + original[end:]
    if "throws NoSuchMethodException" in method or "throw th;" in method:
        raise SystemExit("Round161 post-validation failed: checked reflection exception remains")
    if "InvocationTargetException | NoSuchMethodException" not in method:
        raise SystemExit("Round161 post-validation failed: NoSuchMethodException catch missing")

    if args.check_only:
        print(f"Round161 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round161.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round161 applied: {path}")
    else:
        print(f"Round161 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round161-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
