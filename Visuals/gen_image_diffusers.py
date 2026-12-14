#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يولّد صورة من وصف نصي بموديل مفتوح (Stable Diffusion) عبر مكتبة diffusers.
# يحتاج: pip install torch diffusers transformers accelerate  (تنزيل ثقيل، وGPU أفضل بكثير)
# التشغيل:  python3 gen_image_diffusers.py "وصف الصورة بالإنجليزية" out.png
# ملاحظة صريحة: لم أختبر هذا الملف عند كتابة المستودع (تنزيل PyTorch كبير جداً).
#               على CPU قد يستغرق التوليد عدة دقائق للصورة الواحدة.
# الصعوبة: 🔴 يحتاج GPU وإعداداً حقيقياً.
# الرخصة: diffusers مرخّص Apache-2.0. رخصة الموديل تختلف: اقرأ صفحة الموديل قبل الاستعمال التجاري.
# =============================================================
import sys

import torch
from diffusers import AutoPipelineForText2Image

MODEL = "stabilityai/sd-turbo"  # موديل سريع نسبياً؛ يمكنك تجربة موديل آخر من Hugging Face


def main() -> None:
    if len(sys.argv) < 2:
        print('الاستخدام: python3 gen_image_diffusers.py "a prompt in English" [out.png]')
        raise SystemExit(1)
    prompt = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "out.png"

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    pipe = AutoPipelineForText2Image.from_pretrained(MODEL, torch_dtype=dtype).to(device)
    image = pipe(prompt=prompt, num_inference_steps=2, guidance_scale=0.0,
                 height=1024, width=576).images[0]
    image.save(out)
    print("تم:", out, "على", device)


if __name__ == "__main__":
    main()
