#!/usr/bin/env python3
"""Round91: restore UnlockActivity capture constructor for unlock-help listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0933k2.java")
FIELD = "public final /* synthetic */ UnlockActivity f4836b;"
CTOR = """    public ViewOnClickListenerC0933k2(UnlockActivity unlockActivity) {
        this.f4836b = unlockActivity;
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
    if "ViewOnClickListenerC0933k2(UnlockActivity" in source:
        print("Round91: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one UnlockActivity field, found {count}")
    if args.check_only:
        print("Round91 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round91.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("ViewOnClickListenerC0933k2(UnlockActivity") != 1 or "this.f4836b = unlockActivity;" not in updated:
        raise SystemExit("Round91 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round91: UnlockActivity capture constructor restored")

if __name__ == "__main__":
    main()
