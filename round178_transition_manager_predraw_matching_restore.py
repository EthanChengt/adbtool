#!/usr/bin/env python3
"""Round178: reconstruct TransitionManager pre-draw matching and animator handoff."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/p006b/p073w/C0588m.java")
START = """        @Override // android.view.ViewTreeObserver.OnPreDrawListener
        public boolean onPreDraw() {"""
END = """
        @Override // android.view.View.OnAttachStateChangeListener
        public void onViewAttachedToWindow(View view) {"""

REPLACEMENT = """        private void addMatchedValues(
                AbstractC0584i transition,
                C0313a<View, C0592q> unmatchedStart,
                C0313a<View, C0592q> unmatchedEnd,
                View startView,
                View endView) {
            if (startView == null || endView == null
                    || !transition.m2125s(startView)
                    || !transition.m2125s(endView)) {
                return;
            }
            C0592q startValues = unmatchedStart.get(startView);
            C0592q endValues = unmatchedEnd.get(endView);
            if (startValues != null && endValues != null) {
                transition.f3587l.add(startValues);
                transition.f3588m.add(endValues);
                unmatchedStart.remove(startView);
                unmatchedEnd.remove(endView);
            }
        }

        private void matchStartAndEnd(AbstractC0584i transition) {
            C0593r startMaps = transition.f3583h;
            C0593r endMaps = transition.f3584i;
            C0313a<View, C0592q> unmatchedStart = new C0313a<>(startMaps.f3625a);
            C0313a<View, C0592q> unmatchedEnd = new C0313a<>(endMaps.f3625a);

            for (int matchType : transition.f3586k) {
                switch (matchType) {
                    case 1:
                        for (View startView : new ArrayList<>(unmatchedStart.keySet())) {
                            addMatchedValues(transition, unmatchedStart, unmatchedEnd,
                                    startView, startView);
                        }
                        break;
                    case 2:
                        C0313a<String, View> startNames = startMaps.f3628d;
                        C0313a<String, View> endNames = endMaps.f3628d;
                        for (String name : new ArrayList<>(startNames.keySet())) {
                            addMatchedValues(transition, unmatchedStart, unmatchedEnd,
                                    startNames.get(name), endNames.get(name));
                        }
                        break;
                    case 3:
                        android.util.SparseArray<View> startIds = startMaps.f3626b;
                        android.util.SparseArray<View> endIds = endMaps.f3626b;
                        for (int i = 0; i < startIds.size(); i++) {
                            int id = startIds.keyAt(i);
                            addMatchedValues(transition, unmatchedStart, unmatchedEnd,
                                    startIds.valueAt(i), endIds.get(id));
                        }
                        break;
                    case 4:
                        C0317e<View> startItemIds = startMaps.f3627c;
                        C0317e<View> endItemIds = endMaps.f3627c;
                        int itemCount = startItemIds.m1256h();
                        for (int i = 0; i < itemCount; i++) {
                            View startView = startItemIds.m1257i(i);
                            View endView = endItemIds.m1253e(startItemIds.f2166c[i]);
                            addMatchedValues(transition, unmatchedStart, unmatchedEnd,
                                    startView, endView);
                        }
                        break;
                    default:
                        break;
                }
            }

            for (C0592q startValues : new ArrayList<>(unmatchedStart.values())) {
                if (startValues != null && transition.m2125s(startValues.f3623b)) {
                    transition.f3587l.add(startValues);
                    transition.f3588m.add(null);
                }
            }
            for (C0592q endValues : new ArrayList<>(unmatchedEnd.values())) {
                if (endValues != null && transition.m2125s(endValues.f3623b)) {
                    transition.f3588m.add(endValues);
                    transition.f3587l.add(null);
                }
            }
        }

        @Override // android.view.ViewTreeObserver.OnPreDrawListener
        public boolean onPreDraw() {
            ViewGroup sceneRoot = this.f3609c;
            sceneRoot.getViewTreeObserver().removeOnPreDrawListener(this);
            sceneRoot.removeOnAttachStateChangeListener(this);

            if (!C0588m.f3607c.remove(sceneRoot)) {
                return true;
            }

            C0313a<ViewGroup, ArrayList<AbstractC0584i>> runningTransitions =
                    C0588m.m2132a();
            ArrayList<AbstractC0584i> currentTransitions = runningTransitions.get(sceneRoot);
            ArrayList<AbstractC0584i> previousRunningTransitions = null;
            if (currentTransitions == null) {
                currentTransitions = new ArrayList<>();
                runningTransitions.put(sceneRoot, currentTransitions);
            } else if (!currentTransitions.isEmpty()) {
                previousRunningTransitions = new ArrayList<>(currentTransitions);
            }

            AbstractC0584i transition = this.f3608b;
            currentTransitions.add(transition);
            transition.mo2114a(new C1393a(runningTransitions));
            transition.m2118h(sceneRoot, false);

            if (previousRunningTransitions != null) {
                for (AbstractC0584i previous : previousRunningTransitions) {
                    previous.mo2129x(sceneRoot);
                }
            }

            transition.f3587l = new ArrayList<>();
            transition.f3588m = new ArrayList<>();
            matchStartAndEnd(transition);

            C0313a<Animator, AbstractC0584i.b> runningAnimators =
                    AbstractC0584i.m2105o();
            C0577c0 windowId = new C0577c0(sceneRoot);
            for (int i = runningAnimators.f2197d - 1; i >= 0; i--) {
                Animator animator = runningAnimators.m1272h(i);
                if (animator == null) {
                    continue;
                }
                AbstractC0584i.b oldInfo = runningAnimators.get(animator);
                if (oldInfo == null || oldInfo.f3597a == null
                        || !windowId.equals(oldInfo.f3600d)) {
                    continue;
                }

                View oldView = oldInfo.f3597a;
                C0592q oldEndValues = transition.m2123n(oldView, true);
                C0592q oldStartValues = transition.m2124q(oldView, true);
                if (oldEndValues == null && oldStartValues == null) {
                    oldEndValues = transition.f3584i.f3625a.get(oldView);
                }

                AbstractC0584i oldTransition = oldInfo.f3601e;
                if (oldTransition != null
                        && (oldStartValues != null || oldEndValues != null)
                        && oldTransition.mo2097r(oldInfo.f3599c, oldEndValues)) {
                    if (animator.isRunning() || animator.isStarted()) {
                        animator.cancel();
                    } else {
                        runningAnimators.remove(animator);
                    }
                }
            }

            transition.mo2121l(sceneRoot, transition.f3583h, transition.f3584i,
                    transition.f3587l, transition.f3588m);
            transition.mo2130y();
            return true;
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
    start = original.find(START)
    end = original.find(END, start + 1) if start >= 0 else -1
    if start < 0 or end < 0:
        raise SystemExit("Expected C0588m.a.onPreDraw method boundaries")

    updated = original[:start] + REPLACEMENT + original[end:]
    for required in (
        "private void addMatchedValues(",
        "private void matchStartAndEnd(",
        "case 1:",
        "case 2:",
        "case 3:",
        "case 4:",
        "previous.mo2129x(sceneRoot);",
        "transition.mo2121l(sceneRoot",
        "transition.mo2130y();",
    ):
        if required not in updated:
            raise SystemExit(f"Round178 post-validation missing: {required}")

    method_start = updated.find(START)
    method_end = updated.find(END, method_start + 1)
    method = updated[method_start:method_end]
    if "arrayList = null" in method or "break;\\n                    break;" in method:
        raise SystemExit("Round178 post-validation found stale duplicated control flow")

    if args.check_only:
        print(f"Round178 validation passed: {path}")
        return

    if updated != original:
        backup = path.with_suffix(path.suffix + ".round178.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round178 applied: {path}")
    else:
        print(f"Round178 already applied: {path}")


if __name__ == "__main__":
    try:
        main()
    except SystemExit as error:
        diagnostics = Path("build-diagnostics")
        diagnostics.mkdir(parents=True, exist_ok=True)
        (diagnostics / "round178-validation-error.txt").write_text(str(error), encoding="utf-8")
        raise
