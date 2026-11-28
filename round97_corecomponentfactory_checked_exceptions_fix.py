#!/usr/bin/env python3
"""Round97: restore the full checked-exception contract of AppComponentFactory overrides."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/androidx/core/app/CoreComponentFactory.java")
METHODS = (
    "public Activity instantiateActivity(ClassLoader classLoader, String str, Intent intent)",
    "public Application instantiateApplication(ClassLoader classLoader, String str)",
    "public ContentProvider instantiateProvider(ClassLoader classLoader, String str)",
    "public BroadcastReceiver instantiateReceiver(ClassLoader classLoader, String str, Intent intent)",
    "public Service instantiateService(ClassLoader classLoader, String str, Intent intent)",
)
SUFFIX = " throws ClassNotFoundException, InstantiationException, IllegalAccessException"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / REL
    if not path.is_file():
        raise SystemExit(f"Missing source file: {path}")
    source = path.read_text(encoding="utf-8")
    pending = []
    for method in METHODS:
        full = method + SUFFIX
        if full in source:
            continue
        count = source.count(method)
        if count != 1:
            raise SystemExit(f"Expected exactly one method signature for {method!r}, found {count}")
        pending.append(method)
    if not pending:
        print("Round97: all five exception declarations already present")
        return
    if args.check_only:
        print(f"Round97 check: {len(pending)} method signatures ready")
        return
    backup = path.with_suffix(path.suffix + ".round97.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source
    for method in pending:
        updated = updated.replace(method, method + SUFFIX, 1)
    if any(updated.count(method + SUFFIX) != 1 for method in METHODS):
        raise SystemExit("Round97 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print(f"Round97: restored checked exceptions on {len(pending)} overrides")

if __name__ == "__main__":
    main()
