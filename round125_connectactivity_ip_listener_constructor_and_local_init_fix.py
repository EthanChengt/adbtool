#!/usr/bin/env python3
"""Round125: restore ConnectActivity capture constructor and initialize the IP fallback local."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/ViewOnClickListenerC0900e.java")
OLD_FIELD = """    public final /* synthetic */ ConnectActivity f4781b;

    @Override // android.view.View.OnClickListener"""
NEW_FIELD = """    public final /* synthetic */ ConnectActivity f4781b;

    public /* synthetic */ ViewOnClickListenerC0900e(ConnectActivity connectActivity) {
        this.f4781b = connectActivity;
    }

    @Override // android.view.View.OnClickListener"""
OLD_LOCAL = "        String hostAddress;\n"
NEW_LOCAL = "        String hostAddress = \"\";\n"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    if source.count(NEW_FIELD) == 1:
        updated = source
    elif source.count(OLD_FIELD) == 1:
        updated = source.replace(OLD_FIELD, NEW_FIELD, 1)
    else:
        raise SystemExit(f"Expected exactly one ConnectActivity listener field anchor in {path}")
    if updated.count(NEW_LOCAL) == 1:
        pass
    elif updated.count(OLD_LOCAL) == 1:
        updated = updated.replace(OLD_LOCAL, NEW_LOCAL, 1)
    else:
        raise SystemExit(f"Expected exactly one hostAddress declaration anchor in {path}")
    if args.check_only:
        print(f"Round125 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round125.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round125 applied: {path}")
    else:
        print(f"Round125 already applied: {path}")

if __name__ == "__main__":
    main()
