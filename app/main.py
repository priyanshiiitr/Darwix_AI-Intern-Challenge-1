from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import FileResponse
from app.core.empathy_engine import empathy_speak
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="Empathy Engine API",
    description="Emotion-aware AI Voice Synthesis Service",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SpeakRequest(BaseModel):
    text: str
    intensity: float = 1.0


@app.get("/")
def home():
    return {"message": "Empathy Engine Running 🚀"}


@app.post("/speak")
def speak(req: SpeakRequest):

    result = empathy_speak(req.text, req.intensity)

    return {
        "emotion": result["emotion"],
        "confidence": result["confidence"],
        "audio_file": result["audio_file"]
    }


@app.get("/audio")
def get_audio():

    return FileResponse(
        path="outputs/output.wav",
        media_type="audio/wav",
        filename="output.wav"
    )