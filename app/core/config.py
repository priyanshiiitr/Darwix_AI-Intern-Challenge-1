import os
from dotenv import load_dotenv

load_dotenv()

ELEVEN_API_KEY = os.getenv("ELEVEN_API_KEY")

DEFAULT_VOICE_ID = "EXAVITQu4vr4xnSDxMaL"   # Rachel
MODEL_ID = "eleven_multilingual_v2"
OUTPUT_DIR = "outputs"