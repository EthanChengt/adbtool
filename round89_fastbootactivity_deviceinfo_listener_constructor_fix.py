#!/usr/bin/env python3
"""Round89: restore FastbootActivity capture constructor for device-info click listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0931k0.java")
FIELD = "public final /* synthetic */ FastbootActivity f4834b;"
CTOR = """    public ViewOnClickListenerC0931k0(FastbootActivity fastbootActivity) {
        this.f4834b = fastbootActivity;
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
    if "ViewOnClickListenerC0931k0(FastbootActivity" in source:
        print("Round89: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one FastbootActivity field, found {count}")
    if args.check_only:
        print("Round89 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round89.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("ViewOnClickListenerC0931k0(FastbootActivity") != 1 or "this.f4834b = fastbootActivity;" not in updated:
        raise SystemExit("Round89 post-edit validation failed; original file left unchanged")
    path.write_text(updated, encoding="utf-8")
    print("Round89: FastbootActivity capture constructor restored")

if __name__ == "__main__":
    main()
