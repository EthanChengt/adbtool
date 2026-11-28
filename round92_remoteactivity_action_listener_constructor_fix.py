#!/usr/bin/env python3
"""Round92: restore RemoteActivity capture constructor for remote action listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0897d1.java")
FIELD = "public final /* synthetic */ RemoteActivity f4779b;"
CTOR = """    public ViewOnClickListenerC0897d1(RemoteActivity remoteActivity) {
        this.f4779b = remoteActivity;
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
    if "ViewOnClickListenerC0897d1(RemoteActivity" in source:
        print("Round92: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one RemoteActivity field, found {count}")
    if args.check_only:
        print("Round92 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round92.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("ViewOnClickListenerC0897d1(RemoteActivity") != 1 or "this.f4779b = remoteActivity;" not in updated:
        raise SystemExit("Round92 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round92: RemoteActivity capture constructor restored")

if __name__ == "__main__":
    main()
