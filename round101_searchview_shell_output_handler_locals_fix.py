#!/usr/bin/env python3
"""Round101: preserve Search shell-output handler fall-through with safe local defaults."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/v3/C1000f0.java")
ANCHOR = "final C1000f0 c1000f0 = this.f5105a;"
INSERT = ('editText = c1000f0.f4954Y;', 'string = "";')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines(keepends=True)
    matches = [i for i, line in enumerate(lines) if line.strip() == ANCHOR]
    if len(matches) != 1:
        if sum("editText = c1000f0.f4954Y;" in line for line in lines) == 1 and sum('string = "";' in line for line in lines) == 1:
            print("Round101: handler locals already initialized")
            return
        raise SystemExit(f"Expected exactly one handler anchor, found {len(matches)}")
    index = matches[0]
    indent = lines[index][:len(lines[index]) - len(lines[index].lstrip())]
    if index + 2 < len(lines) and INSERT[0] in lines[index + 1] and INSERT[1] in lines[index + 2]:
        print("Round101: handler locals already initialized")
        return
    if args.check_only:
        print("Round101 check: shell-output handler anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round101.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    lines[index + 1:index + 1] = [
        indent + INSERT[0] + "\n",
        indent + INSERT[1] + "\n",
    ]
    updated = "".join(lines)
    if updated.count(INSERT[0]) != 1 or updated.count(INSERT[1]) != 1:
        raise SystemExit("Round101 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round101: initialized handler target and empty fallback output")

if __name__ == "__main__":
    main()
