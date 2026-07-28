"""
الخطوة 1: Speech-to-Text
تسجيل صوت من المايك ثم تحويله إلى نص باستخدام نموذج Whisper (يعمل محلياً بدون إنترنت).
"""

import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
AUDIO_FILE = "input.wav"

# تحميل نموذج Whisper مرة واحدة فقط (base = دقة جيدة وسرعة معقولة)
_model = WhisperModel("base", device="cpu", compute_type="int8")


def record_audio(duration: int = 5, filename: str = AUDIO_FILE) -> str:
    """تسجيل صوت من المايكروفون لمدة duration بالثواني وحفظه كملف wav."""
    print(f"🎙️  التسجيل جارٍ لمدة {duration} ثوانٍ... تحدثي الآن")
    recording = sd.rec(int(duration * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="int16")
    sd.wait()
    write(filename, SAMPLE_RATE, recording)
    print("✅ انتهى التسجيل")
    return filename


def speech_to_text(filename: str = AUDIO_FILE) -> str:
    """تحويل ملف صوتي إلى نص باستخدام Whisper."""
    segments, _ = _model.transcribe(filename, language="ar")
    text = " ".join(segment.text.strip() for segment in segments)
    print(f"📝 النص المستخرج: {text}")
    return text


if __name__ == "__main__":
    record_audio(duration=5)
    result = speech_to_text()
    print("النتيجة النهائية:", result)
