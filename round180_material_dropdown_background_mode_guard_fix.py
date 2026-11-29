#!/usr/bin/env python3
"""Round180: set dropdown popup backgrounds only for supported TextInputLayout modes."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p080c/p126d/p127a/p128a/p130b0/C1172h.java")
OLD_DECL = "            Drawable drawable;\n"
OLD_BLOCK = """            if (z) {
                int boxBackgroundMode = c1172h.f5627a.getBoxBackgroundMode();
                if (boxBackgroundMode == 2) {
                    drawable = c1172h.f5611k;
                } else if (boxBackgroundMode == 1) {
                    drawable = c1172h.f5610j;
                }
                autoCompleteTextViewM2744d.setDropDownBackgroundDrawable(drawable);
            }"""
NEW_BLOCK = """            if (z) {
                int boxBackgroundMode = c1172h.f5627a.getBoxBackgroundMode();
                if (boxBackgroundMode == 2) {
                    autoCompleteTextViewM2744d.setDropDownBackgroundDrawable(c1172h.f5611k);
                } else if (boxBackgroundMode == 1) {
                    autoCompleteTextViewM2744d.setDropDownBackgroundDrawable(c1172h.f5610j);
                }
            }"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    if NEW_BLOCK in original:
        updated = original
    else:
        if original.count(OLD_BLOCK) != 1:
            raise SystemExit(f"Expected one dropdown background mode block, found {original.count(OLD_BLOCK)}")
        updated = original.replace(OLD_BLOCK, NEW_BLOCK, 1)
        if updated.count(OLD_DECL) != 1:
            raise SystemExit(f"Expected one drawable local declaration, found {updated.count(OLD_DECL)}")
        updated = updated.replace(OLD_DECL, "", 1)

    if NEW_BLOCK not in updated:
        raise SystemExit("Round180 post-validation failed: mode-specific dropdown setters missing")
    if "setDropDownBackgroundDrawable(drawable)" in updated:
        raise SystemExit("Round180 post-validation failed: unsafe uninitialized drawable use remains")
    if updated.count("setDropDownBackgroundDrawable(c1172h.f5611k)") != 1:
        raise SystemExit("Round180 post-validation failed: filled background setter mismatch")
    if updated.count("setDropDownBackgroundDrawable(c1172h.f5610j)") != 1:
        raise SystemExit("Round180 post-validation failed: outlined background setter mismatch")

    if args.check_only:
        print(f"Round180 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round180.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round180 applied: {path}")
    else:
        print(f"Round180 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round180-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
