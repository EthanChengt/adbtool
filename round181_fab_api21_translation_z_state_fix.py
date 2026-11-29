#!/usr/bin/env python3
"""Round181: restore the API-21 FloatingActionButton translationZ state handling."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p080c/p126d/p127a/p128a/p147q/C1262h.java")
SIGNATURE = "public void mo2894l(int[] iArr)"
END = """
    @Override // p080c.p126d.p127a.p128a.p147q.C1259e
    /* JADX INFO: renamed from: m */
    public void mo2895m(float f, float f2, float f3) {"""

REPLACEMENT = """public void mo2894l(int[] iArr) {
        if (Build.VERSION.SDK_INT == 21) {
            float translationZ = 0.0f;
            if (this.f6037y.isEnabled()) {
                this.f6037y.setElevation(this.f6020h);
                if (this.f6037y.isPressed()) {
                    translationZ = this.f6022j;
                } else if (this.f6037y.isFocused() || this.f6037y.isHovered()) {
                    translationZ = this.f6021i;
                }
            } else {
                this.f6037y.setElevation(0.0f);
            }
            this.f6037y.setTranslationZ(translationZ);
        }
    }
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")

    original = path.read_text(encoding="utf-8")
    start = original.find(SIGNATURE)
    end = original.find(END, start + 1) if start >= 0 else -1
    if start < 0 or end < 0:
        raise SystemExit("Expected C1262h.mo2894l method boundaries")

    updated = original[:start] + REPLACEMENT + original[end:]
    method_start = updated.find(SIGNATURE)
    method_end = updated.find(END, method_start + 1)
    method = updated[method_start:method_end]

    required = (
        "if (Build.VERSION.SDK_INT == 21)",
        "float translationZ = 0.0f;",
        "translationZ = this.f6022j;",
        "translationZ = this.f6021i;",
        "this.f6037y.setTranslationZ(translationZ);",
    )
    for token in required:
        if token not in method:
            raise SystemExit(f"Round181 post-validation missing: {token}")
    if "FloatingActionButton floatingActionButton;" in method:
        raise SystemExit("Round181 post-validation found obsolete uninitialized receiver local")

    if args.check_only:
        print(f"Round181 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round181.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round181 applied: {path}")
    else:
        print(f"Round181 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round181-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
