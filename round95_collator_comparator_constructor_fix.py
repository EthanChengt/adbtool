#!/usr/bin/env python3
"""Round95: restore Collator capture constructor for comparator lambda class."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/v3/i0/C1012g.java")
FIELD = "public final /* synthetic */ Collator f5011b;"
CTOR = """    public C1012g(Collator collator) {
        this.f5011b = collator;
    }"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    if "C1012g(Collator" in source:
        print("Round95: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one Collator field, found {count}")
    if args.check_only:
        print("Round95 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round95.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("C1012g(Collator") != 1 or "this.f5011b = collator;" not in updated:
        raise SystemExit("Round95 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round95: Collator capture constructor restored")

if __name__ == "__main__":
    main()
