#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يحذف فترات السكوت من تسجيل صوتي أو فيديو تلقائياً، فيصبح الإيقاع أسرع.
# يحتاج: ffmpeg  +  pip install auto-editor
# التشغيل:  bash cut_silence.sh raw.mp4 fast.mp4
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: auto-editor بلا قيود (Unlicense).
# =============================================================
set -euo pipefail

IN="${1:?الاستخدام: bash cut_silence.sh <دخل> <خرج>}"
OUT="${2:?الاستخدام: bash cut_silence.sh <دخل> <خرج>}"

# --edit audio: يحذف السكوت من الصوت (ويحذف نفس المقاطع من الصورة في الفيديو)
auto-editor "$IN" --edit audio:threshold=0.04 --output "$OUT"
echo "تم: $OUT"
