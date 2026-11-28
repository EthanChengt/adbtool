#!/usr/bin/env python3
"""Round102: remove only compiler-confirmed unreachable duplicate break statements."""
from pathlib import Path
import argparse
import re

REL = Path("app/src/main/java/androidx/constraintlayout/widget/ConstraintLayout.java")
CONTINUE_BREAK = re.compile(r"(?m)^([ \t]*)continue;\r?\n\1break;[ \t]*$")
BREAK_BREAK = re.compile(r"(?m)^([ \t]*)break;\r?\n\1break;[ \t]*$")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    a = len(CONTINUE_BREAK.findall(source))
    b = len(BREAK_BREAK.findall(source))
    if a == 0 and b == 0:
        print("Round102: no duplicate unreachable break statements remain")
        return
    if a != 17 or b != 3:
        raise SystemExit(f"Unexpected unreachable-break anchors: continue/break={a}, break/break={b}")
    if args.check_only:
        print(f"Round102 check: {a} continue/break and {b} break/break pairs")
        return
    backup = path.with_suffix(path.suffix + ".round102.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = CONTINUE_BREAK.sub(lambda m: m.group(1) + "continue;", source)
    updated = BREAK_BREAK.sub(lambda m: m.group(1) + "break;", updated)
    if CONTINUE_BREAK.search(updated) or BREAK_BREAK.search(updated):
        raise SystemExit("Round102 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print(f"Round102: removed {a + b} unreachable duplicate break statements")

if __name__ == "__main__":
    main()
