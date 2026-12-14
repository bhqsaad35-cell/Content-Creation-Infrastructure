#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يصنع صورة غلاف 1080x1920 من صورة + شريط عنوان داكن في الأعلى.
#             (النص العربي داخل الصورة يحتاج خطاً عربياً في نظامك، انظر FONT_PATH)
# يحتاج: pip install pillow
# التشغيل:  python3 make_cover.py photo.jpg cover.jpg "عنوان الريل"
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: Pillow مرخّص MIT-CMU.
# =============================================================
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
# ضع مسار خط عربي موجود في نظامك. إن لم تجده، اترك النص فارغاً واستعمل صورة فقط.
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SIZE = 78


def main() -> None:
    if len(sys.argv) < 3:
        print('الاستخدام: python3 make_cover.py <صورة> <خرج.jpg> ["العنوان"]')
        raise SystemExit(1)
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    title = sys.argv[3] if len(sys.argv) > 3 else ""

    img = Image.open(src).convert("RGB")
    scale = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)))
    left = (img.width - W) // 2
    top = (img.height - H) // 2
    img = img.crop((left, top, left + W, top + H))

    if title:
        draw = ImageDraw.Draw(img, "RGBA")
        draw.rectangle([0, 0, W, 420], fill=(0, 0, 0, 140))
        try:
            font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
        except OSError:
            font = ImageFont.load_default()
            print("تنبيه: الخط غير موجود، استعملت الخط الافتراضي (قد لا يعرض العربية).")
        # يدعم العربية (RTL) في Pillow 8+ عبر libraqm إن كان مثبتاً
        draw.multiline_text((60, 90), title, font=font, fill=(255, 255, 255),
                            align="right", spacing=20)

    img.save(out, quality=90)
    print("تم:", out)


if __name__ == "__main__":
    main()
