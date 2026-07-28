"""
الخطوة 3: Text-to-Speech
تحويل الرد النصي الناتج من النموذج اللغوي إلى ملف صوتي، ثم تشغيله للمستخدم.
"""

from gtts import gTTS
from playsound import playsound

OUTPUT_FILE = "output.mp3"


def text_to_speech(text: str, filename: str = OUTPUT_FILE, lang: str = "ar") -> str:
    """تحويل نص إلى ملف صوتي mp3 باستخدام gTTS."""
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
    print(f"🔊 تم حفظ الرد الصوتي في: {filename}")
    return filename


def play_audio(filename: str = OUTPUT_FILE) -> None:
    """تشغيل الملف الصوتي الناتج."""
    playsound(filename)


if __name__ == "__main__":
    path = text_to_speech("مرحباً بك، أنا مساعدك الصوتي الذكي")
    play_audio(path)
