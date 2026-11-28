#!/usr/bin/env python3
"""Round153: preserve Preference inflation error handling for reflection and nested XML parsing."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p067s/C0531i.java")
OLD_SIG = "public final Preference m1936a(String str, String[] strArr, AttributeSet attributeSet) throws ClassNotFoundException {"
NEW_SIG = "public final Preference m1936a(String str, String[] strArr, AttributeSet attributeSet) throws Exception {"
OLD_CALL = "            m1939d(xmlPullParser, preferenceGroup, attributeSetAsAttributeSet);"
NEW_CALL = """            try {
                m1939d(xmlPullParser, preferenceGroup, attributeSetAsAttributeSet);
            } catch (XmlPullParserException | IOException e4) {
                InflateException inflateException3 = new InflateException(
                        xmlPullParser.getPositionDescription() + ": " + e4.getMessage());
                inflateException3.initCause(e4);
                throw inflateException3;
            }"""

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
    source = replace_once(original, OLD_SIG, NEW_SIG, "Preference reflection signature")
    source = replace_once(source, OLD_CALL, NEW_CALL, "nested XML parser exception bridge")
    if args.check_only:
        print(f"Round153 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round153.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round153 applied: {path}")
    else:
        print(f"Round153 already applied: {path}")

if __name__ == "__main__":
    main()
