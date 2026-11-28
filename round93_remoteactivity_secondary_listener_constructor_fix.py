#!/usr/bin/env python3
"""Round93: restore RemoteActivity capture constructor for secondary action listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0957p1.java")
FIELD = "public final /* synthetic */ RemoteActivity f4871b;"
CTOR = """    public ViewOnClickListenerC0957p1(RemoteActivity remoteActivity) {
        this.f4871b = remoteActivity;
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
    if "ViewOnClickListenerC0957p1(RemoteActivity" in source:
        print("Round93: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one RemoteActivity field, found {count}")
    if args.check_only:
        print("Round93 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round93.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("ViewOnClickListenerC0957p1(RemoteActivity") != 1 or "this.f4871b = remoteActivity;" not in updated:
        raise SystemExit("Round93 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round93: RemoteActivity capture constructor restored")

if __name__ == "__main__":
    main()
