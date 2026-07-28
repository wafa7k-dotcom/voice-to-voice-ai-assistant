"""
الملف الرئيسي: يربط الخطوات الثلاث لبناء المساعد الصوتي الذكي
Speech-to-Text  ->  LLM Processing  ->  Text-to-Speech
"""

from stt import record_audio, speech_to_text
from llm import generate_response
from tts import text_to_speech, play_audio


def run_assistant(record_seconds: int = 5) -> None:
    print("=" * 50)
    print("🚀 المساعد الصوتي الذكي جاهز")
    print("=" * 50)

    # 1) تحويل الصوت إلى نص
    audio_path = record_audio(duration=record_seconds)
    user_text = speech_to_text(audio_path)

    if not user_text.strip():
        print("⚠️ لم يتم التقاط أي كلام، حاولي مرة أخرى.")
        return

    # 2) معالجة النص وتوليد الرد
    reply_text = generate_response(user_text)

    # 3) تحويل النص إلى صوت وتشغيله
    audio_reply = text_to_speech(reply_text)
    play_audio(audio_reply)


if __name__ == "__main__":
    run_assistant()
