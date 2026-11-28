#!/usr/bin/env python3
"""Round88: restore FastbootActivity capture constructor for file-picker listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0901e0.java")
FIELD = "public final /* synthetic */ FastbootActivity f4782b;"
CTOR = """    public ViewOnClickListenerC0901e0(FastbootActivity fastbootActivity) {
        this.f4782b = fastbootActivity;
    }"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    source = path.read_text(encoding="utf-8")
    if "ViewOnClickListenerC0901e0(FastbootActivity" in source:
        print("Round88: already applied")
        return
    if source.count(FIELD) != 1:
        raise SystemExit(f"Expected one FastbootActivity field, found {source.count(FIELD)}")
    if args.check_only:
        print("Round88 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round88.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    path.write_text(source.replace(FIELD, FIELD + "\n\n" + CTOR, 1), encoding="utf-8")
    verify = path.read_text(encoding="utf-8")
    if verify.count("ViewOnClickListenerC0901e0(FastbootActivity") != 1 or "this.f4782b = fastbootActivity;" not in verify:
        raise SystemExit("Round88 post-write verification failed")
    print("Round88: FastbootActivity capture constructor restored")

if __name__ == "__main__":
    main()
