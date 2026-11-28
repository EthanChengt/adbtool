#!/usr/bin/env python3
"""Round135: repair SwitchCompat drawable bounds and ACTION_CANCEL state handling."""
from pathlib import Path
import argparse

TARGET = Path("app/src/main/java/androidx/appcompat/widget/SwitchCompat.java")

OLD_DRAW = """    @Override // android.view.View
    public void draw(Canvas canvas) {
        int i;
        int i2;
        Rect rect = this.f344N;
        int i3 = this.f333C;
        int i4 = this.f334D;
        int i5 = this.f335E;
        int i6 = this.f336F;
        int thumbOffset = getThumbOffset() + i3;
        Drawable drawable = this.f345b;
        Rect rectM1062c = drawable != null ? C0255e0.m1062c(drawable) : C0255e0.f1824c;
        Drawable drawable2 = this.f350g;
        if (drawable2 != null) {
            drawable2.getPadding(rect);
            int i7 = rect.left;
            thumbOffset += i7;
            if (rectM1062c != null) {
                int i8 = rectM1062c.left;
                if (i8 > i7) {
                    i3 += i8 - i7;
                }
                int i9 = rectM1062c.top;
                int i10 = rect.top;
                i = i9 > i10 ? (i9 - i10) + i4 : i4;
                int i11 = rectM1062c.right;
                int i12 = rect.right;
                if (i11 > i12) {
                    i5 -= i11 - i12;
                }
                int i13 = rectM1062c.bottom;
                int i14 = rect.bottom;
                if (i13 > i14) {
                    i2 = i6 - (i13 - i14);
                }
                this.f350g.setBounds(i3, i, i5, i2);
            } else {
                i = i4;
            }
            i2 = i6;
            this.f350g.setBounds(i3, i, i5, i2);
        }
        Drawable drawable3 = this.f345b;
        if (drawable3 != null) {
            drawable3.getPadding(rect);
            int i15 = thumbOffset - rect.left;
            int i16 = thumbOffset + this.f332B + rect.right;
            this.f345b.setBounds(i15, i4, i16, i6);
            Drawable background = getBackground();
            if (background != null) {
                C0360f.m1425Q(background, i15, i4, i16, i6);
            }
        }
        super.draw(canvas);
    }"""

NEW_DRAW = """    @Override // android.view.View
    public void draw(Canvas canvas) {
        Rect rect = this.f344N;
        int left = this.f333C;
        int top = this.f334D;
        int right = this.f335E;
        int bottom = this.f336F;
        int thumbOffset = getThumbOffset() + left;
        Drawable thumbDrawable = this.f345b;
        Rect opticalInsets = thumbDrawable != null
                ? C0255e0.m1062c(thumbDrawable) : C0255e0.f1824c;
        Drawable trackDrawable = this.f350g;
        if (trackDrawable != null) {
            trackDrawable.getPadding(rect);
            int paddingLeft = rect.left;
            thumbOffset += paddingLeft;
            if (opticalInsets != null) {
                if (opticalInsets.left > paddingLeft) {
                    left += opticalInsets.left - paddingLeft;
                }
                if (opticalInsets.top > rect.top) {
                    top += opticalInsets.top - rect.top;
                }
                if (opticalInsets.right > rect.right) {
                    right -= opticalInsets.right - rect.right;
                }
                if (opticalInsets.bottom > rect.bottom) {
                    bottom -= opticalInsets.bottom - rect.bottom;
                }
            }
            trackDrawable.setBounds(left, top, right, bottom);
        }
        if (thumbDrawable != null) {
            thumbDrawable.getPadding(rect);
            int thumbLeft = thumbOffset - rect.left;
            int thumbRight = thumbOffset + this.f332B + rect.right;
            thumbDrawable.setBounds(thumbLeft, this.f334D, thumbRight, this.f336F);
            Drawable background = getBackground();
            if (background != null) {
                C0360f.m1425Q(background, thumbLeft, this.f334D, thumbRight, this.f336F);
            }
        }
        super.draw(canvas);
    }"""

OLD_CANCEL = """                    if (motionEvent.getAction() == 1) {
                        z = false;
                    } else {
                        z = false;
                    }
                    zIsChecked = isChecked();
                    if (z) {
                        this.f366w.computeCurrentVelocity(1000);
                        xVelocity = this.f366w.getXVelocity();
                        if (Math.abs(xVelocity) <= this.f367x) {
                            targetCheckedState = getTargetCheckedState();
                        } else if (C0253d1.m1050b(this)) {
                        }
                    } else {
                        targetCheckedState = zIsChecked;
                    }"""
NEW_CANCEL = """                    zIsChecked = isChecked();
                    targetCheckedState = zIsChecked;"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    path = Path(args.root) / TARGET
    if not path.is_file():
        raise SystemExit(f"Missing target: {path}")
    original = path.read_text(encoding="utf-8")
    source = original
    if source.count(NEW_DRAW) != 1:
        if source.count(OLD_DRAW) != 1:
            raise SystemExit("Expected exactly one SwitchCompat.draw method anchor")
        source = source.replace(OLD_DRAW, NEW_DRAW, 1)
    if source.count(NEW_CANCEL) != 1:
        if source.count(OLD_CANCEL) != 1:
            raise SystemExit("Expected exactly one ACTION_CANCEL state anchor")
        source = source.replace(OLD_CANCEL, NEW_CANCEL, 1)
    if source.count(NEW_DRAW) != 1 or source.count(NEW_CANCEL) != 1:
        raise SystemExit("Round135 post-validation failed")
    if args.check_only:
        print(f"Round135 validation passed: {path}")
        return
    if source != original:
        backup = path.with_suffix(path.suffix + ".round135.bak")
        if not backup.exists():
            backup.write_text(original, encoding="utf-8")
        path.write_text(source, encoding="utf-8")
        print(f"Round135 applied: {path}")
    else:
        print(f"Round135 already applied: {path}")

if __name__ == "__main__":
    main()
