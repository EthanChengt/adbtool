#!/usr/bin/env python3
"""Round128: repair the decompiled shortcut-label branch in ListMenuItemView."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/appcompat/view/menu/ListMenuItemView.java")
OLD = """                if (cM969e == '\\b') {
                    i = R.string.k;
                } else if (cM969e != '\\n') {
                    if (cM969e != ' ') {
                        sb.append(cM969e);
                    } else {
                        i = R.string.p;
                    }
                    string = sb.toString();
                } else {
                    i = R.string.l;
                }
                sb.append(resources.getString(i));
                string = sb.toString();"""
NEW = """                if (cM969e == '\\b') {
                    sb.append(resources.getString(R.string.k));
                } else if (cM969e == '\\n') {
                    sb.append(resources.getString(R.string.l));
                } else if (cM969e == ' ') {
                    sb.append(resources.getString(R.string.p));
                } else {
                    sb.append(cM969e);
                }
                string = sb.toString();"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    if source.count(NEW) == 1:
        updated = source
    elif source.count(OLD) == 1:
        updated = source.replace(OLD, NEW, 1)
    else:
        raise SystemExit(f"Expected exactly one shortcut-label branch anchor in {path}")
    if args.check_only:
        print(f"Round128 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round128.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round128 applied: {path}")
    else:
        print(f"Round128 already applied: {path}")

if __name__ == "__main__":
    main()
