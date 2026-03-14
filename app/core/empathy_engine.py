from app.core.emotion_model import detect_emotion
from app.core.voice_mapper import map_voice_settings
from app.core.tts_engine import generate_speech
from app.core.ssml_builder import build_ssml
def empathy_speak(text: str, user_intensity: float = 1.0):

    emotion, confidence = detect_emotion(text)

    final_intensity = min(1.0, confidence * user_intensity)

    voice_settings = map_voice_settings(emotion, final_intensity)

    ssml_text = build_ssml(text, emotion, final_intensity)

    audio_file = generate_speech(
        text=ssml_text,
        voice_settings=voice_settings
    )

    return {
        "emotion": emotion,
        "confidence": final_intensity,
        "audio_file": audio_file
    }