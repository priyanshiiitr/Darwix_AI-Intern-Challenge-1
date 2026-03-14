from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

print("✅ Loading VADER Emotion Engine...")

analyzer = SentimentIntensityAnalyzer()


def detect_emotion(text: str):

    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.5:
        emotion = "happy"
    elif compound <= -0.5:
        emotion = "frustrated"
    else:
        emotion = "neutral"

    confidence = abs(compound)

    return emotion, confidence