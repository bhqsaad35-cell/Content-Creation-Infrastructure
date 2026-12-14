#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يحذف خلفية صورة ويجعلها شفافة (PNG)، أو يضع خلفية جديدة.
# يحتاج: pip install rembg pillow  +  أول تشغيل ينزّل موديل صغير تلقائياً.
# التشغيل:  python3 remove_background.py photo.jpg photo_nobg.png
# الصعوبة: 🟢 أمسية واحدة (يعمل على CPU).
# الرخصة: rembg مرخّص MIT، و Pillow مرخّص MIT-CMU.
# =============================================================
import sys
from pathlib import Path

from PIL import Image
from rembg import remove


def main() -> None:
    if len(sys.argv) < 2:
        print("الاستخدام: python3 remove_background.py <صورة> [خرج.png]")
        raise SystemExit(1)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name(src.stem + "_nobg.png")

    result = remove(Image.open(src))          # يرجع صورة بخلفية شفافة
    result.save(out)
    print("تم:", out)


if __name__ == "__main__":
    main()
