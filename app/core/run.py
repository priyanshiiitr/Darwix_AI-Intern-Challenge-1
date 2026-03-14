from empathy_engine import empathy_speak

text = input("Enter text: ")

result = empathy_speak(text)

print("\nDetected Emotion:", result["emotion"])
print("Confidence:", result["confidence"])
print("Audio File:", result["audio_file"])