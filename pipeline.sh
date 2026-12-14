#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يشغّل الخط كاملاً: نص -> صوت -> تنظيف -> ترجمة -> صور -> فيديو -> حرق الترجمة.
# يحتاج: ffmpeg، ImageMagick، وكل مكتبات Audio و Video_Automation و Visuals مثبتة.
# التشغيل:  bash pipeline.sh Scripts/script_example.txt صوري
#           bash pipeline.sh نص.txt مجلد_الصور ملف_الخرج.mp4
# الصعوبة: 🟢 أمسية واحدة (بعد تثبيت المكتبات مرة واحدة).
# الرخصة: هذا الملف ملكك، استعمله كما تريد.
# =============================================================
set -euo pipefail

cd "$(dirname "$0")"

SCRIPT="${1:?الاستخدام: bash pipeline.sh <ملف_النص> <مجلد_الصور> [ملف_الخرج.mp4]}"
IMGDIR="${2:?الاستخدام: bash pipeline.sh <ملف_النص> <مجلد_الصور> [ملف_الخرج.mp4]}"
OUT="${3:-final_subs.mp4}"
WORK="${WORK:-work}"

mkdir -p "$WORK/images"

echo "== 1/6 النص إلى صوت"
python3 Audio/tts_edge.py "$(cat "$SCRIPT")" "$WORK/voice.mp3"

echo "== 2/6 توحيد مستوى الصوت"
bash Audio/clean_audio.sh "$WORK/voice.mp3" "$WORK/voice_clean.m4a"

echo "== 3/6 استخراج الترجمة"
python3 Audio/transcribe.py "$WORK/voice_clean.m4a" ar

echo "== 4/6 تجهيز الصور 1080x1920"
bash Visuals/resize_batch.sh "$IMGDIR" "$WORK/images"

echo "== 5/6 تجميع الفيديو"
python3 Video_Automation/assemble.py "$WORK/voice_clean.m4a" "$WORK/final.mp4" "$WORK"/images/*.jpg

echo "== 6/6 حرق الترجمة"
bash Video_Automation/burn_subtitles.sh "$WORK/final.mp4" "$WORK/voice_clean.srt" "$OUT"

echo "تم: $OUT"
