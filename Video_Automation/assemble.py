#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يبني فيديو عمودي 1080x1920 من صور ثابتة + ملف صوتي واحد.
#             يقسّم مدة الصوت على عدد الصور، فيظهر كل مشهد بنفس المدة.
# يحتاج: pip install moviepy  +  ffmpeg مثبت في النظام.
# التشغيل:  python3 assemble.py voice_clean.m4a final.mp4 img1.jpg img2.jpg img3.jpg
# ثم (اختياري) احرق الترجمة:  ./burn_subtitles.sh final.mp4 voice.srt final_subs.mp4
# الصعوبة: 🟢 أمسية واحدة.
# الرخصة: MoviePy مرخّص MIT.
# =============================================================
import sys

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips

W, H = 1080, 1920  # مقاس الريلز/شورتس
FPS = 30


def fit(clip):
    """يكبّر الصورة لتغطي الإطار كاملاً ثم يقصّ الزائد من المنتصف."""
    scale = max(W / clip.w, H / clip.h)
    clip = clip.resized(scale)
    return clip.cropped(x_center=clip.w / 2, y_center=clip.h / 2, width=W, height=H)


def main() -> None:
    if len(sys.argv) < 4:
        print("الاستخدام: python3 assemble.py <صوت> <خرج.mp4> <صورة1> [صورة2 ...]")
        raise SystemExit(1)

    audio_path, out_path, images = sys.argv[1], sys.argv[2], sys.argv[3:]
    audio = AudioFileClip(audio_path)
    per_image = audio.duration / len(images)

    clips = [fit(ImageClip(p)).with_duration(per_image) for p in images]
    video = concatenate_videoclips(clips, method="chain").with_audio(audio)
    video.write_videofile(out_path, fps=FPS, codec="libx264", audio_codec="aac",
                          preset="veryfast", threads=4)
    print("تم:", out_path)


if __name__ == "__main__":
    main()
