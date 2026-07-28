"""
الخطوة 2: LLM Processing
إرسال النص المستخرج من الصوت إلى نموذج Cohere اللغوي والحصول على رد مناسب.
"""

import os
import cohere
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("COHERE_API_KEY")
if not API_KEY:
    raise ValueError("⚠️ لم يتم العثور على COHERE_API_KEY. تأكدي من إنشاء ملف .env")

_client = cohere.ClientV2(api_key=API_KEY)

SYSTEM_PROMPT = "أنتِ مساعد صوتي ذكي، أجيبي بإيجاز ووضوح باللغة العربية."


def generate_response(user_text: str) -> str:
    """إرسال نص المستخدم إلى نموذج Cohere واستقبال الرد النصي."""
    response = _client.chat(
        model="command-r-plus-08-2024",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
    )
    reply = response.message.content[0].text
    print(f"🤖 رد النموذج: {reply}")
    return reply


if __name__ == "__main__":
    print(generate_response("مرحباً، من أنت؟"))
