#!/usr/bin/env python3
"""Round138: restore single-pass horizontal gravity handling in AlertDialogLayout.onLayout."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/appcompat/widget/AlertDialogLayout.java")
OLD = """    /* JADX WARN: Code duplicated, block: B:31:0x009d  */
    @Override // p006b.p008b.p018i.C0264i0, android.view.ViewGroup, android.view.View
    public void onLayout(boolean z, int i, int i2, int i3, int i4) {
        int i5;
        int i6;
        int paddingLeft = getPaddingLeft();
        int i7 = i3 - i;
        int paddingRight = i7 - getPaddingRight();
        int paddingRight2 = (i7 - paddingLeft) - getPaddingRight();
        int measuredHeight = getMeasuredHeight();
        int childCount = getChildCount();
        int gravity = getGravity();
        int i8 = gravity & 112;
        int i9 = gravity & 8388615;
        int paddingTop = i8 != 16 ? i8 != 80 ? getPaddingTop() : ((getPaddingTop() + i4) - i2) - measuredHeight : (((i4 - i2) - measuredHeight) / 2) + getPaddingTop();
        Drawable dividerDrawable = getDividerDrawable();
        int intrinsicHeight = dividerDrawable == null ? 0 : dividerDrawable.getIntrinsicHeight();
        for (int i10 = 0; i10 < childCount; i10++) {
            View childAt = getChildAt(i10);
            if (childAt != null && childAt.getVisibility() != 8) {
                int measuredWidth = childAt.getMeasuredWidth();
                int measuredHeight2 = childAt.getMeasuredHeight();
                C0264i0.a aVar = (C0264i0.a) childAt.getLayoutParams();
                int i11 = aVar.f1881b;
                if (i11 < 0) {
                    i11 = i9;
                }
                WeakHashMap<View, String> weakHashMap = C0418m.f2718a;
                int absoluteGravity = Gravity.getAbsoluteGravity(i11, getLayoutDirection()) & 7;
                if (absoluteGravity != 1) {
                    if (absoluteGravity != 5) {
                        i6 = ((ViewGroup.MarginLayoutParams) aVar).leftMargin + paddingLeft;
                    } else {
                        i5 = paddingRight - measuredWidth;
                    }
                    if (m1076n(i10)) {
                        paddingTop += intrinsicHeight;
                    }
                    int i12 = paddingTop + ((ViewGroup.MarginLayoutParams) aVar).topMargin;
                    childAt.layout(i6, i12, measuredWidth + i6, measuredHeight2 + i12);
                    paddingTop = measuredHeight2 + ((ViewGroup.MarginLayoutParams) aVar).bottomMargin + i12;
                } else {
                    i5 = ((paddingRight2 - measuredWidth) / 2) + paddingLeft + ((ViewGroup.MarginLayoutParams) aVar).leftMargin;
                }
                i6 = i5 - ((ViewGroup.MarginLayoutParams) aVar).rightMargin;
                if (m1076n(i10)) {
                    paddingTop += intrinsicHeight;
                }
                int i13 = paddingTop + ((ViewGroup.MarginLayoutParams) aVar).topMargin;
                childAt.layout(i6, i13, measuredWidth + i6, measuredHeight2 + i13);
                paddingTop = measuredHeight2 + ((ViewGroup.MarginLayoutParams) aVar).bottomMargin + i13;
            }
        }
    }"""

NEW = """    @Override // p006b.p008b.p018i.C0264i0, android.view.ViewGroup, android.view.View
    public void onLayout(boolean changed, int left, int top, int right, int bottom) {
        int paddingLeft = getPaddingLeft();
        int width = right - left;
        int contentRight = width - getPaddingRight();
        int contentWidth = width - paddingLeft - getPaddingRight();
        int measuredHeight = getMeasuredHeight();
        int childCount = getChildCount();
        int gravity = getGravity();
        int verticalGravity = gravity & 112;
        int horizontalGravity = gravity & 8388615;
        int childTop;
        if (verticalGravity == 16) {
            childTop = ((bottom - top - measuredHeight) / 2) + getPaddingTop();
        } else if (verticalGravity == 80) {
            childTop = (getPaddingTop() + bottom - top) - measuredHeight;
        } else {
            childTop = getPaddingTop();
        }
        Drawable dividerDrawable = getDividerDrawable();
        int dividerHeight = dividerDrawable == null ? 0 : dividerDrawable.getIntrinsicHeight();
        for (int index = 0; index < childCount; index++) {
            View child = getChildAt(index);
            if (child == null || child.getVisibility() == 8) {
                continue;
            }
            int childWidth = child.getMeasuredWidth();
            int childHeight = child.getMeasuredHeight();
            C0264i0.a params = (C0264i0.a) child.getLayoutParams();
            ViewGroup.MarginLayoutParams margins = (ViewGroup.MarginLayoutParams) params;
            int childGravity = params.f1881b;
            if (childGravity < 0) {
                childGravity = horizontalGravity;
            }
            int absoluteGravity = Gravity.getAbsoluteGravity(childGravity, getLayoutDirection()) & 7;
            int childLeft;
            if (absoluteGravity == 1) {
                childLeft = paddingLeft + ((contentWidth - childWidth) / 2)
                        + margins.leftMargin - margins.rightMargin;
            } else if (absoluteGravity == 5) {
                childLeft = contentRight - childWidth - margins.rightMargin;
            } else {
                childLeft = paddingLeft + margins.leftMargin;
            }
            if (m1076n(index)) {
                childTop += dividerHeight;
            }
            childTop += margins.topMargin;
            child.layout(childLeft, childTop, childLeft + childWidth, childTop + childHeight);
            childTop += childHeight + margins.bottomMargin;
        }
    }"""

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
        raise SystemExit(f"Expected exactly one AlertDialogLayout onLayout anchor in {path}")
    if args.check_only:
        print(f"Round138 validation passed: {path}")
        return
    if updated != source:
        backup = path.with_suffix(path.suffix + ".round138.bak")
        if not backup.exists():
            backup.write_text(source, encoding="utf-8")
        path.write_text(updated, encoding="utf-8")
        print(f"Round138 applied: {path}")
    else:
        print(f"Round138 already applied: {path}")

if __name__ == "__main__":
    main()
