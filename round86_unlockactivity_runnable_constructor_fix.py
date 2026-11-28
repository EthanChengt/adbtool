#!/usr/bin/env python3
"""Round86: restore UnlockActivity capture constructor for RunnableC0918h2."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/RunnableC0918h2.java")
FIELD = "public final /* synthetic */ UnlockActivity f4810b;"
CTOR = """    public RunnableC0918h2(UnlockActivity unlockActivity) {
        this.f4810b = unlockActivity;
    }"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    source = path.read_text(encoding="utf-8")
    if "RunnableC0918h2(UnlockActivity" in source:
        print("Round86: already applied")
        return
    if source.count(FIELD) != 1:
        raise SystemExit(f"Expected one UnlockActivity field, found {source.count(FIELD)}")
    if args.check_only:
        print("Round86 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round86.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    path.write_text(source.replace(FIELD, FIELD + "\n\n" + CTOR, 1), encoding="utf-8")
    verify = path.read_text(encoding="utf-8")
    if verify.count("RunnableC0918h2(UnlockActivity") != 1 or "this.f4810b = unlockActivity;" not in verify:
        raise SystemExit("Round86 post-write verification failed")
    print("Round86: UnlockActivity capture constructor restored")

if __name__ == "__main__":
    main()
