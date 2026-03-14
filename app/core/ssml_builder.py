def build_ssml(text: str, emotion: str, intensity: float):
    """
    Converts plain text into expressive SSML
    """

    if emotion == "happy":
        pitch = f"+{int(10 * intensity)}%"
        rate = f"{100 + int(20 * intensity)}%"
        style = "cheerful"

    elif emotion == "frustrated":
        pitch = f"-{int(8 * intensity)}%"
        rate = f"{95 - int(10 * intensity)}%"
        style = "serious"

    else:
        pitch = "0%"
        rate = "100%"
        style = "neutral"

    ssml = f"""
    <speak>
        <prosody pitch="{pitch}" rate="{rate}">
            {text}
        </prosody>
    </speak>
    """

    return ssml