#!/usr/bin/env python3
"""Round169: contain NavUtils parent metadata lookup failures inside m1463w."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p032h/p033b/C0360f.java")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    start = original.find("public static Intent m1463w(")
    end = original.find("\n    /* JADX", start + 1)
    if start < 0 or end < 0:
        raise SystemExit("Missing C0360f.m1463w method boundaries")
    method = original[start:end]
    replacement = """public static Intent m1463w(Context context, ComponentName componentName) {
        try {
            String strM1464x = m1464x(context, componentName);
            if (strM1464x == null) {
                return null;
            }
            ComponentName componentName2 = new ComponentName(componentName.getPackageName(), strM1464x);
            return m1464x(context, componentName2) == null
                    ? Intent.makeMainActivity(componentName2)
                    : new Intent().setComponent(componentName2);
        } catch (PackageManager.NameNotFoundException e) {
            throw new IllegalArgumentException(e);
        }
    }"""
    if replacement.strip() in method:
        updated = original
    else:
        updated = original[:start] + replacement + original[end:]
    if "public static Intent m1463w(Context context, ComponentName componentName) throws" in updated:
        raise SystemExit("Round169 checked exception signature remains")
    if "catch (PackageManager.NameNotFoundException e)" not in updated[start:start+900]:
        raise SystemExit("Round169 NameNotFoundException bridge missing")
    if args.check_only:
        print(f"Round169 validation passed: {path}")
        return
    if updated != original:
        backup = path.with_suffix(path.suffix + ".round169.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round169 applied: {path}")
    else:
        print(f"Round169 already applied: {path}")

if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round169-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
