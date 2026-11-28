#!/usr/bin/env python3
"""Round108: restore the solver-variable substitution loop in C0328g.m1329d."""
from pathlib import Path
import argparse

RELATIVE = Path("app/src/main/java/p006b/p026f/p027a/C0328g.java")
START = "    public final void m1329d(C0323b c0323b) {"
END = "\n    public String toString() {"

NEW_METHOD = """    public final void m1329d(C0323b c0323b) {
        C0328g definitionVariable = c0323b.f2213a;
        int clientCount = this.f2245h;

        for (int i = 0; i < clientCount; i++) {
            C0323b clientRow = this.f2244g[i];
            C0322a clientVariables = clientRow.f2215c;

            // Removing the pivot variable returns its coefficient, or zero
            // when this client row does not contain the pivot variable.
            float coefficient = clientVariables.m1295i(definitionVariable, false);
            if (coefficient == 0.0f) {
                continue;
            }

            C0322a definitionVariables = c0323b.f2215c;
            int index = definitionVariables.f2210h;
            for (int j = 0; index != -1 && j < definitionVariables.f2203a; j++) {
                C0328g variable = definitionVariables.f2205c.f2219c[definitionVariables.f2207e[index]];
                clientVariables.m1287a(
                        variable,
                        definitionVariables.f2209g[index] * coefficient,
                        false
                );
                index = definitionVariables.f2208f[index];
            }

            clientRow.f2214b += c0323b.f2214b * coefficient;
        }

        this.f2245h = 0;
    }
"""

def transform(source: str) -> str:
    if source.count(START) != 1:
        raise SystemExit(f"Expected one m1329d method, found {source.count(START)}")
    start = source.index(START)
    end = source.find(END, start)
    if end < 0:
        raise SystemExit("Could not locate m1329d method boundary")
    return source[:start] + NEW_METHOD + source[end:]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / RELATIVE
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    updated = transform(source)

    if args.check_only:
        print(f"Round108 validation passed: {path}")
        return

    if source == updated:
        print(f"Round108 already applied: {path}")
        return

    backup = path.with_suffix(path.suffix + ".round108.bak")
    if not backup.exists():
        backup.write_text(source, encoding="utf-8")
    path.write_text(updated, encoding="utf-8")
    print(f"Round108 applied: {path}")

if __name__ == "__main__":
    main()
