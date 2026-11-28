#!/usr/bin/env python3
"""Round87: restore FastbootActivity capture constructor for Handler callback f0."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/f0.java")
FIELD = "public final /* synthetic */ FastbootActivity f4792a;"
CTOR = """    public f0(FastbootActivity fastbootActivity) {
        this.f4792a = fastbootActivity;
    }"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    source = path.read_text(encoding="utf-8")
    if "f0(FastbootActivity" in source:
        print("Round87: already applied")
        return
    if source.count(FIELD) != 1:
        raise SystemExit(f"Expected one FastbootActivity field, found {source.count(FIELD)}")
    if args.check_only:
        print("Round87 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round87.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    path.write_text(source.replace(FIELD, FIELD + "\n\n" + CTOR, 1), encoding="utf-8")
    verify = path.read_text(encoding="utf-8")
    if verify.count("f0(FastbootActivity") != 1 or "this.f4792a = fastbootActivity;" not in verify:
        raise SystemExit("Round87 post-write verification failed")
    print("Round87: FastbootActivity capture constructor restored")

if __name__ == "__main__":
    main()
