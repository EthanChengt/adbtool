#!/usr/bin/env python3
"""Round94: restore ConnectActivity capture constructor for synthetic runnable."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/RunnableC0930k.java")
FIELD = "public final /* synthetic */ ConnectActivity f4833b;"
CTOR = """    public RunnableC0930k(ConnectActivity connectActivity) {
        this.f4833b = connectActivity;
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
    if "RunnableC0930k(ConnectActivity" in source:
        print("Round94: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one ConnectActivity field, found {count}")
    if args.check_only:
        print("Round94 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round94.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("RunnableC0930k(ConnectActivity") != 1 or "this.f4833b = connectActivity;" not in updated:
        raise SystemExit("Round94 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round94: ConnectActivity capture constructor restored")

if __name__ == "__main__":
    main()
