#!/usr/bin/env python3
"""Round132: restore the captured FeedbackActivity constructor for the export-dialog listener."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/c/c/a/DialogInterfaceOnClickListenerC0961q0.java")
OLD = """    public final /* synthetic */ FeedbackActivity f4877b;

    @Override // android.content.DialogInterface.OnClickListener"""
NEW = """    public final /* synthetic */ FeedbackActivity f4877b;

    public /* synthetic */ DialogInterfaceOnClickListenerC0961q0(FeedbackActivity feedbackActivity) {
        this.f4877b = feedbackActivity;
    }

    @Override // android.content.DialogInterface.OnClickListener"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    if source.count(NEW) == 1:
        updated = source
    elif source.count(OLD) == 1:
        updated = source.replace(OLD, NEW, 1)
    else:
        raise SystemExit(f"Expected exactly one FeedbackActivity export-listener anchor in {path}")
    if args.check_only:
        print(f"Round132 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round132.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round132 applied: {path}")
    else:
        print(f"Round132 already applied: {path}")

if __name__ == "__main__":
    main()
