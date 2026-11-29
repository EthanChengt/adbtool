#!/usr/bin/env python3
"""Round183: restore DiskLruCache checked IOException contracts lost during decompilation."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p080c/p084b/p085a/p086k/C0625a.java")
SIGNATURES = (
    ("public void m2255a() {", "public void m2255a() throws IOException {"),
    ("public static void m2240a(C0625a c0625a, c cVar, boolean z) {",
     "public static void m2240a(C0625a c0625a, c cVar, boolean z) throws IOException {"),
    ("public synchronized void close() {", "public synchronized void close() throws IOException {"),
    ("public c m2247e(String str) {", "public c m2247e(String str) throws IOException {"),
    ("public synchronized e m2248g(String str) {",
     "public synchronized e m2248g(String str) throws IOException {"),
    ("public final void m2251k() {", "public final void m2251k() throws IOException {"),
    ("public final synchronized void m2253m() {",
     "public final synchronized void m2253m() throws IOException {"),
    ("public final void m2254o() {", "public final void m2254o() throws IOException {"),
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    updated = original
    for old, new in SIGNATURES:
        if new in updated:
            continue
        count = updated.count(old)
        if count != 1:
            raise SystemExit(f"Expected one signature anchor {old!r}, found {count}")
        updated = updated.replace(old, new, 1)

    for _, new in SIGNATURES:
        if new not in updated:
            raise SystemExit(f"Round183 post-validation missing signature: {new}")
    for old, _ in SIGNATURES:
        if old in updated:
            raise SystemExit(f"Round183 post-validation found stale signature: {old}")

    if args.check_only:
        print(f"Round183 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round183.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round183 applied: {path}")
    else:
        print(f"Round183 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round183-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
