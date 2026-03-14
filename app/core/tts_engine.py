import os
from elevenlabs.client import ElevenLabs
from elevenlabs import save
from app.core.config import ELEVEN_API_KEY, DEFAULT_VOICE_ID, MODEL_ID, OUTPUT_DIR


client = ElevenLabs(api_key=ELEVEN_API_KEY)


def generate_speech(text: str, voice_settings: dict, filename: str = "output.wav"):

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    output_path = os.path.join(OUTPUT_DIR, filename)

    audio = client.text_to_speech.convert(
        voice_id=DEFAULT_VOICE_ID,
        model_id=MODEL_ID,
        text=text,
        voice_settings=voice_settings,
        
    )

    save(audio, output_path)

    return output_path