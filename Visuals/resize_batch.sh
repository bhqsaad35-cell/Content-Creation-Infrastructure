#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يجهّز كل صور مجلد واحد لمقاس الريلز 1080x1920 (قصّ من المنتصف + ضغط).
# يحتاج: ImageMagick 7 (الأمر magick). تثبيت: apt install imagemagick  أو  brew install imagemagick
# التشغيل:  bash resize_batch.sh ./صوري ./جاهز
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: ImageMagick مرخّص برخصة ImageMagick (مبنية على Apache-2.0).
# =============================================================
set -euo pipefail

SRC="${1:?الاستخدام: bash resize_batch.sh <مجلد_الدخل> <مجلد_الخرج>}"
DST="${2:?الاستخدام: bash resize_batch.sh <مجلد_الدخل> <مجلد_الخرج>}"
mkdir -p "$DST"

# ImageMagick 7 يستعمل magick، والنسخة 6 تستعمل convert
IM="magick"; command -v magick >/dev/null || IM="convert"

shopt -s nullglob
for f in "$SRC"/*.{jpg,jpeg,png,JPG,JPEG,PNG}; do
  name="$(basename "${f%.*}").jpg"
  "$IM" "$f" -auto-orient -resize 1080x1920^ -gravity center -extent 1080x1920 \
    -quality 88 "$DST/$name"
  echo "✔ $name"
done
echo "تم في: $DST"
