#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يحرق الترجمة (.srt) داخل الفيديو، بخط عربي كبير مقروء على الهاتف.
# يحتاج: ffmpeg فقط، وملف .srt جاهز (يُنتج من Audio/transcribe.py).
# التشغيل:  bash burn_subtitles.sh video.mp4 video.srt final.mp4
#           لملف بترجمة منفصلة بدون حرق: استعمل -c:s mov_text بدل الفلتر (انظر آخر الملف).
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: FFmpeg مرخّص LGPL-2.1+.
# ملاحظة: الخط المستعمل Cairo إن كان مثبتاً في نظامك، وإلا استعمل خطاً عربياً موجوداً
#          مثل DejaVu Sans (لا يدعم العربية جيداً)، الأفضل تثبيت خط عربي أولاً.
# =============================================================
set -euo pipefail

VIDEO="${1:?الاستخدام: bash burn_subtitles.sh <فيديو> <ملف.srt> <خرج>}"
SRT="${2:?الاستخدام: bash burn_subtitles.sh <فيديو> <ملف.srt> <خرج>}"
OUT="${3:?الاستخدام: bash burn_subtitles.sh <فيديو> <ملف.srt> <خرج>}"
FONT="${FONT:-Cairo}"
SIZE="${SIZE:-18}"

ffmpeg -y -i "$VIDEO" \
  -vf "subtitles=${SRT}:force_style='FontName=${FONT},FontSize=${SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60'" \
  -c:v libx264 -preset veryfast -crf 20 -c:a copy "$OUT"
echo "تم: $OUT"

# بديل: ترجمة منفصلة يمكن تشغيلها/إطفاؤها في المشغّل
# ffmpeg -y -i "$VIDEO" -i "$SRT" -c copy -c:s mov_text -metadata:s:s:0 language=ara "$OUT"
