#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يوحّد مستوى الصوت (loudness) ويحوّله إلى M4A جاهز للمونتاج،
#             حتى لا يكون صوتك عالياً في مقطع ومنخفضاً في آخر.
# يحتاج: ffmpeg  +  pip install ffmpeg-normalize
# التشغيل:  bash clean_audio.sh voice.mp3 voice_clean.m4a
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: ffmpeg-normalize مرخّص MIT، و FFmpeg مرخّص LGPL-2.1+.
# =============================================================
set -euo pipefail

IN="${1:?الاستخدام: bash clean_audio.sh <ملف_الدخل> <ملف_الخرج.m4a>}"
OUT="${2:?الاستخدام: bash clean_audio.sh <ملف_الدخل> <ملف_الخرج.m4a>}"

# -t -14 : مستوى صوت مناسب لمنصات الفيديو (LUFS)
ffmpeg-normalize "$IN" -o "$OUT" -c:a aac -b:a 192k -t -14 --progress
echo "تم: $OUT"
