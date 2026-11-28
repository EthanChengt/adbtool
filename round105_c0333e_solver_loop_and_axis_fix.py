#!/usr/bin/env python3
"""Round105: repair C0333e solver loop and axis-local definite assignment."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p026f/p027a/p028h/C0333e.java")

def method_span(source, signature):
    start = source.find(signature)
    if start < 0:
        raise SystemExit(f"Missing method signature: {signature}")
    brace = source.find("{", start)
    depth = 0
    for pos in range(brace, len(source)):
        if source[pos] == "{":
            depth += 1
        elif source[pos] == "}":
            depth -= 1
            if depth == 0:
                return start, pos + 1
    raise SystemExit("Unbalanced method braces")

def transform(source):
    start, end = method_span(source, "public void mo1366F()")
    method = source[start:end]

    old = "        boolean z3;\n"
    new = "        boolean z3 = false;\n"
    if method.count(old) != 1:
        if method.count(new) == 1:
            pass
        else:
            raise SystemExit(f"Expected one z3 declaration, found {method.count(old)}")
    else:
        method = method.replace(old, new, 1)

    # The decompiler emitted while(true) around a size-bounded scan but
    # omitted the terminating branch. Make the intended bound explicit;
    # the existing inner guard remains harmless and preserves body structure.
    old_loop = "                                    while (true) {\n                                        if (i4 < size6) {"
    new_loop = "                                    while (i4 < size6) {\n                                        if (i4 < size6) {"
    if method.count(old_loop) != 1:
        if method.count(new_loop) != 1:
            raise SystemExit(f"Expected one malformed size scan loop, found {method.count(old_loop)}")
    else:
        method = method.replace(old_loop, new_loop, 1)

    return source[:start] + method + source[end:]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    old = path.read_text(encoding="utf-8")
    new = transform(old)
    if args.check_only:
        print("Round105 validation passed")
        return
    if new != old:
        backup = path.with_suffix(path.suffix + ".round105.bak")
        if not backup.exists():
            backup.write_text(old, encoding="utf-8")
        path.write_text(new, encoding="utf-8")
    print("Round105 C0333e solver repair applied")

if __name__ == "__main__":
    main()
