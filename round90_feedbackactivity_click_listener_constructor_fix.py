#!/usr/bin/env python3
"""Round90: restore FeedbackActivity capture constructor for synthetic click listener."""
from pathlib import Path
import argparse

REL = Path("app/src/main/java/c/c/a/r0.java")
FIELD = "public final /* synthetic */ FeedbackActivity f4890b;"
CTOR = """    public r0(FeedbackActivity feedbackActivity) {
        this.f4890b = feedbackActivity;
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
    if "r0(FeedbackActivity" in source:
        print("Round90: already applied")
        return
    count = source.count(FIELD)
    if count != 1:
        raise SystemExit(f"Expected exactly one FeedbackActivity field, found {count}")
    if args.check_only:
        print("Round90 check: constructor anchor valid")
        return
    backup = path.with_suffix(path.suffix + ".round90.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    updated = source.replace(FIELD, FIELD + "\n\n" + CTOR, 1)
    if updated.count("r0(FeedbackActivity") != 1 or "this.f4890b = feedbackActivity;" not in updated:
        raise SystemExit("Round90 post-edit validation failed")
    path.write_text(updated, encoding="utf-8")
    print("Round90: FeedbackActivity capture constructor restored")

if __name__ == "__main__":
    main()
