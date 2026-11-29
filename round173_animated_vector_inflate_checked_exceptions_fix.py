#!/usr/bin/env python3
"""Round173: preserve Drawable.inflate checked-exception contract in C0603b."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p074x/p075a/p076a/C0603b.java")
OLD_THREE = "public void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet) {"
NEW_THREE = "public void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet) throws XmlPullParserException, IOException {"
OLD_FOUR = "public void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet, Resources.Theme theme) {"
NEW_FOUR = "public void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet, Resources.Theme theme) throws XmlPullParserException, IOException {"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    source = original

    if NEW_THREE not in source:
        count = source.count(OLD_THREE)
        if count != 1:
            raise SystemExit(f"Expected one C0603b three-argument inflate signature, found {count}")
        source = source.replace(OLD_THREE, NEW_THREE, 1)

    if NEW_FOUR not in source:
        count = source.count(OLD_FOUR)
        if count != 1:
            raise SystemExit(f"Expected one C0603b four-argument inflate signature, found {count}")
        source = source.replace(OLD_FOUR, NEW_FOUR, 1)

    if NEW_THREE not in source or NEW_FOUR not in source:
        raise SystemExit("Round173 post-validation failed")

    if args.check_only:
        print(f"Round173 validation passed: {path}")
        return

    if source != original:
        backup = path.with_suffix(path.suffix + ".round173.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round173 applied: {path}")
    else:
        print(f"Round173 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round173-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
