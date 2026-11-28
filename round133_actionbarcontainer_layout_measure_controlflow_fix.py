#!/usr/bin/env python3
"""Round133: restore ActionBarContainer layout and measurement control flow."""
from pathlib import Path
import argparse
import re

TARGET = Path("app/src/main/java/androidx/appcompat/widget/ActionBarContainer.java")

ON_LAYOUT = """    @Override // android.widget.FrameLayout, android.view.ViewGroup, android.view.View
    public void onLayout(boolean z, int i, int i2, int i3, int i4) {
        super.onLayout(z, i, i2, i3, i4);
        View tabContainer = this.f169c;
        boolean invalidate = true;
        boolean hasTabs = tabContainer != null && tabContainer.getVisibility() != 8;
        if (hasTabs) {
            int measuredHeight = getMeasuredHeight();
            FrameLayout.LayoutParams layoutParams = (FrameLayout.LayoutParams) tabContainer.getLayoutParams();
            int tabTop = measuredHeight - tabContainer.getMeasuredHeight() - layoutParams.bottomMargin;
            tabContainer.layout(i, tabTop, i3, measuredHeight - layoutParams.bottomMargin);
        }
        if (this.f175i) {
            Drawable splitBackground = this.f174h;
            if (splitBackground != null) {
                splitBackground.setBounds(0, 0, getMeasuredWidth(), getMeasuredHeight());
            } else {
                invalidate = false;
            }
        } else {
            boolean primaryBackgroundUpdated = false;
            Drawable primaryBackground = this.f172f;
            if (primaryBackground != null) {
                View primaryBar = this.f170d;
                if (primaryBar != null && primaryBar.getVisibility() == 0) {
                    primaryBackground.setBounds(primaryBar.getLeft(), primaryBar.getTop(),
                            primaryBar.getRight(), primaryBar.getBottom());
                } else {
                    View contextualBar = this.f171e;
                    if (contextualBar != null && contextualBar.getVisibility() == 0) {
                        primaryBackground.setBounds(contextualBar.getLeft(), contextualBar.getTop(),
                                contextualBar.getRight(), contextualBar.getBottom());
                    } else {
                        primaryBackground.setBounds(0, 0, 0, 0);
                    }
                }
                primaryBackgroundUpdated = true;
            }
            this.f176j = hasTabs;
            Drawable stackedBackground = this.f173g;
            if (hasTabs && stackedBackground != null) {
                stackedBackground.setBounds(tabContainer.getLeft(), tabContainer.getTop(),
                        tabContainer.getRight(), tabContainer.getBottom());
                primaryBackgroundUpdated = true;
            }
            invalidate = primaryBackgroundUpdated;
        }
        if (invalidate) {
            invalidate();
        }
    }"""

ON_MEASURE = """    @Override // android.widget.FrameLayout, android.view.View
    public void onMeasure(int i, int i2) {
        if (this.f170d == null && View.MeasureSpec.getMode(i2) == Integer.MIN_VALUE
                && this.f177k >= 0) {
            i2 = View.MeasureSpec.makeMeasureSpec(
                    Math.min(this.f177k, View.MeasureSpec.getSize(i2)),
                    RecyclerView.UNDEFINED_DURATION);
        }
        super.onMeasure(i, i2);
        if (this.f170d == null) {
            return;
        }
        int mode = View.MeasureSpec.getMode(i2);
        View tabContainer = this.f169c;
        if (tabContainer == null || tabContainer.getVisibility() == 8 || mode == 1073741824) {
            return;
        }
        int barHeight;
        if (m29b(this.f170d)) {
            if (m29b(this.f171e)) {
                barHeight = 0;
            } else {
                barHeight = m28a(this.f171e);
            }
        } else {
            barHeight = m28a(this.f170d);
        }
        int maxHeight = mode == Integer.MIN_VALUE
                ? View.MeasureSpec.getSize(i2) : Integer.MAX_VALUE;
        setMeasuredDimension(getMeasuredWidth(),
                Math.min(m28a(tabContainer) + barHeight, maxHeight));
    }"""

def replace_method(source, signature, replacement, next_marker):
    start = source.find(signature)
    if start < 0 or source.find(signature, start + 1) >= 0:
        raise SystemExit(f"Expected exactly one method signature: {signature}")
    end = source.find(next_marker, start)
    if end < 0:
        raise SystemExit(f"Missing method boundary after: {signature}")
    return source[:start] + replacement + "\n\n" + source[end:]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    source = path.read_text(encoding="utf-8")
    layout_sig = "    @Override // android.widget.FrameLayout, android.view.ViewGroup, android.view.View\n    public void onLayout("
    measure_sig = "    @Override // android.widget.FrameLayout, android.view.View\n    public void onMeasure("
    layout_new = source.count(ON_LAYOUT) == 1
    measure_new = source.count(ON_MEASURE) == 1
    if not layout_new:
        source = replace_method(source, layout_sig, ON_LAYOUT,
                                "    /* JADX WARN: Code duplicated")
    if not measure_new:
        source = replace_method(source, measure_sig, ON_MEASURE,
                                "    @Override // android.view.View\n    public boolean onTouchEvent")
    if source.count(ON_LAYOUT) != 1 or source.count(ON_MEASURE) != 1:
        raise SystemExit("Round133 post-validation failed")
    if args.check_only:
        print(f"Round133 validation passed: {path}")
        return
    original = path.read_text(encoding="utf-8")
    if source != original:
        backup = path.with_suffix(path.suffix + ".round133.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round133 applied: {path}")
    else:
        print(f"Round133 already applied: {path}")

if __name__ == "__main__":
    main()
