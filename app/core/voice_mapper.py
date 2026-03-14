def map_voice_settings(emotion: str, intensity: float):
    """
    Converts detected emotion into ElevenLabs voice settings
    intensity → confidence score (0–1)
    """

    # clamp intensity
    intensity = max(0.2, min(intensity, 1.0))

    if emotion == "happy":
        return {
            "stability": 0.3 + (0.2 * (1 - intensity)),
            "similarity_boost": 0.75,
            "style": 0.6 + (0.3 * intensity),
            "use_speaker_boost": True
        }

    elif emotion == "frustrated":
        return {
            "stability": 0.6 + (0.2 * intensity),
            "similarity_boost": 0.7,
            "style": 0.25,
            "use_speaker_boost": True
        }

    else:  # neutral
        return {
            "stability": 0.5,
            "similarity_boost": 0.75,
            "style": 0.35,
            "use_speaker_boost": True
        }