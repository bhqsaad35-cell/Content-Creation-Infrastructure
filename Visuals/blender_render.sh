#!/usr/bin/env bash
# =============================================================
# ماذا يفعل: يرندر مشهد Blender من سطر الأوامر (بدون فتح الواجهة) إلى ملف فيديو.
# يحتاج: Blender مثبتاً (blender.org) + ملف .blend جاهز.
# التشغيل:  bash blender_render.sh scene.blend 240 out.mp4
#           240 = عدد الإطارات. النتيجة تخرج PNG في مجلد، ثم نحوّلها إلى MP4.
# ملاحظة صريحة: لم أختبره هنا لأن Blender غير مثبت في بيئة الاختبار.
# الصعوبة: 🔴 يحتاج إعداداً حقيقياً (Blender + مشهد + وقت رندر طويل).
# الرخصة: Blender مرخّص GPL-3.0-or-later.
# =============================================================
set -euo pipefail

BLEND="${1:?الاستخدام: bash blender_render.sh <scene.blend> <عدد_الإطارات> <out.mp4>}"
FRAMES="${2:?الاستخدام: bash blender_render.sh <scene.blend> <عدد_الإطارات> <out.mp4>}"
OUT="${3:?الاستخدام: bash blender_render.sh <scene.blend> <عدد_الإطارات> <out.mp4>}"
TMP="$(mktemp -d)"

blender -b "$BLEND" -o "$TMP/frame_####" -F PNG -x 1 -a
ffmpeg -y -framerate 30 -i "$TMP/frame_%04d.png" -c:v libx264 -pix_fmt yuv420p "$OUT"
rm -rf "$TMP"
echo "تم: $OUT"
