#!/usr/bin/env python3
"""Round146: restore C0955p's captured activity constructor and safe ADB callback fallbacks."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/C0955p.java")
OLD_FIELD = """    public final /* synthetic */ ConnectActivity f4869a;

    /* JADX WARN: Code duplicated"""
NEW_FIELD = """    public final /* synthetic */ ConnectActivity f4869a;

    public /* synthetic */ C0955p(ConnectActivity connectActivity) {
        this.f4869a = connectActivity;
    }

    /* JADX WARN: Code duplicated"""

OLD_LOCALS = """        StringBuilder sbM2191e;
        String string;
        q3 runnableC0964q3;
        StringBuilder sb;
        String string2;
        C0984a c0984a;
        q3 runnableC0964q4;
        String strM2203q;
        final ConnectActivity connectActivity = this.f4869a;"""
NEW_LOCALS = """        final ConnectActivity connectActivity = this.f4869a;
        StringBuilder sbM2191e = new StringBuilder();
        String string = "";
        q3 runnableC0964q3 = connectActivity.f6351I;
        StringBuilder sb = new StringBuilder(connectActivity.f6369w + connectActivity.f6365s);
        String string2 = connectActivity.f6369w + connectActivity.f6365s + ConnectActivity.f6340W;
        C0984a c0984a;
        q3 runnableC0964q4;
        String strM2203q;"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    source = original
    if source.count(NEW_FIELD) != 1:
        if source.count(OLD_FIELD) != 1:
            raise SystemExit("Expected exactly one C0955p field/constructor anchor")
        source = source.replace(OLD_FIELD, NEW_FIELD, 1)
    if source.count(NEW_LOCALS) != 1:
        if source.count(OLD_LOCALS) != 1:
            raise SystemExit("Expected exactly one C0955p handler local-declaration anchor")
        source = source.replace(OLD_LOCALS, NEW_LOCALS, 1)
    if source.count(NEW_FIELD) != 1 or source.count(NEW_LOCALS) != 1:
        raise SystemExit("Round146 post-validation failed")
    if args.check_only:
        print(f"Round146 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round146.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round146 applied: {path}")
    else:
        print(f"Round146 already applied: {path}")

if __name__ == "__main__":
    main()
