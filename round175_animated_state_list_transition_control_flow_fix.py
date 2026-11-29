#!/usr/bin/env python3
"""Round175: restore AnimatedStateListDrawableCompat transition fallback/control flow."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p008b/p012e/p013a/C0209a.java")
START = "    /* JADX WARN: Code duplicated, block: B:26:0x0070"
END = """
    @Override // p006b.p008b.p012e.p013a.C0210b, android.graphics.drawable.Drawable
    public boolean setVisible(boolean z, boolean z2) {"""
HELPER = "private boolean selectTransitionForState(int targetIndex)"

REPLACEMENT = """    private boolean selectTransitionForState(int targetIndex) {
        int fromIndex;
        g currentTransition = this.f1411r;
        if (currentTransition != null) {
            if (targetIndex == this.f1412s) {
                return true;
            }
            if (targetIndex == this.f1413t && currentTransition.mo894a()) {
                currentTransition.mo895b();
                this.f1412s = this.f1413t;
                this.f1413t = targetIndex;
                return true;
            }
            fromIndex = this.f1412s;
            currentTransition.mo890d();
        } else {
            fromIndex = this.f1431h;
        }

        this.f1411r = null;
        this.f1413t = -1;
        this.f1412s = -1;

        int fromId = this.f1410q.m893i(fromIndex);
        int toId = this.f1410q.m893i(targetIndex);
        if (fromId == 0 || toId == 0) {
            return false;
        }

        long transitionData = this.f1410q.f1416K
                .m1254f(c.m891h(fromId, toId), -1L).longValue();
        int transitionIndex = (int) transitionData;
        if (transitionIndex < 0) {
            return false;
        }

        boolean hasReversibleFlag = (transitionData & 8589934592L) != 0;
        boolean reversed = (transitionData & 4294967296L) != 0;
        m898d(transitionIndex);

        Drawable transitionDrawable = this.f1427d;
        g transition;
        if (transitionDrawable instanceof AnimationDrawable) {
            transition = new e((AnimationDrawable) transitionDrawable,
                    reversed, hasReversibleFlag);
        } else if (transitionDrawable instanceof C0603b) {
            transition = new d((C0603b) transitionDrawable);
        } else if (transitionDrawable instanceof Animatable) {
            transition = new b((Animatable) transitionDrawable);
        } else {
            return false;
        }

        transition.mo889c();
        this.f1411r = transition;
        this.f1413t = fromIndex;
        this.f1412s = targetIndex;
        return true;
    }

    @Override // p006b.p008b.p012e.p013a.C0212d, p006b.p008b.p012e.p013a.C0210b, android.graphics.drawable.Drawable
    public boolean onStateChange(int[] stateSet) {
        int targetIndex = this.f1410q.m904g(stateSet);
        if (targetIndex < 0) {
            targetIndex = this.f1410q.m904g(StateSet.WILD_CARD);
        }

        boolean changed = targetIndex != this.f1431h
                && (selectTransitionForState(targetIndex) || m898d(targetIndex));
        Drawable current = this.f1427d;
        return current != null ? changed | current.setState(stateSet) : changed;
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
    if HELPER in original and "selectTransitionForState(targetIndex)" in original:
        updated = original
    else:
        start = original.find(START)
        end = original.find(END, start + 1) if start >= 0 else -1
        if start < 0 or end < 0:
            raise SystemExit("Expected one C0209a.onStateChange replacement boundary")
        if original.count(START) != 1:
            raise SystemExit(f"Expected one C0209a decompiled control-flow block, found {original.count(START)}")
        updated = original[:start] + REPLACEMENT + original[end:]

    if HELPER not in updated or "selectTransitionForState(targetIndex)" not in updated:
        raise SystemExit("Round175 post-validation failed")
    if "bVar.mo889c();" in updated:
        raise SystemExit("Round175 post-validation found stale unguarded transition local")
    if "transition == null" not in updated and "else {\\n            return false;" not in updated:
        raise SystemExit("Round175 post-validation found no unsupported-transition fallback")

    if args.check_only:
        print(f"Round175 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round175.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round175 applied: {path}")
    else:
        print(f"Round175 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round175-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
