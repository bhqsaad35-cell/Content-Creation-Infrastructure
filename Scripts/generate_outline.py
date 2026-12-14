#!/usr/bin/env python3
# =============================================================
# ماذا يفعل: يرسل موضوعاً إلى موديل ذكاء اصطناعي محلي (Ollama) ويحفظ مسودة أفكار
#             وهيكل سكربت في ملف Markdown. لا يحتاج إنترنت ولا حساباً ولا دفعاً.
# يحتاج: 1) تثبيت Ollama من https://ollama.com  2) تنزيل موديل: ollama pull qwen2.5:7b
#         3) أن يكون Ollama يعمل (الأمر: ollama serve)  4) pip install requests
# التشغيل:  python3 generate_outline.py "الموضوع: لماذا ننسى ما نقرأه"
# ملاحظة صريحة: لم أختبره هنا لأن Ollama وموديله غير مثبتين في بيئة الاختبار.
# الصعوبة: 🟡 يحتاج إعداداً (تنزيل موديل بحجم عدة غيغابايت).
# الرخصة: Ollama مرخّص MIT، والموديل له رخصته الخاصة (qwen2.5 مرخّص Apache-2.0).
# =============================================================
import json
import sys
from pathlib import Path

import requests

OLLAMA = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"

PROMPT = """أنت كاتب محتوى عربي قصير. أعطني لهذا الموضوع:
{idea}

1) ثلاث زوايا مختلفة للفيديو، كل واحدة في سطر.
2) أفضل زاوية، ولماذا في سطرين.
3) هيكل سكربت من خمسة أسطر: الخطاف، الفكرة، الدليل، المفاجأة، الخاتمة.
اكتب بالعربية البسيطة، بلا مقدمات ولا اعتذار."""


def main() -> None:
    if len(sys.argv) < 2:
        print('الاستخدام: python3 generate_outline.py "الموضوع"')
        raise SystemExit(1)
    idea = " ".join(sys.argv[1:])

    try:
        r = requests.post(OLLAMA, json={
            "model": MODEL,
            "prompt": PROMPT.format(idea=idea),
            "stream": False,
        }, timeout=300)
        r.raise_for_status()
    except requests.RequestException as exc:
        print("تعذّر الوصول إلى Ollama. تأكد أنه يعمل: ollama serve")
        print("الخطأ:", exc)
        raise SystemExit(1)

    text = r.json().get("response", "").strip()
    out = Path("outline.md")
    out.write_text(f"# {idea}\n\n{text}\n", encoding="utf-8")
    print("تم:", out.resolve())


if __name__ == "__main__":
    main()
