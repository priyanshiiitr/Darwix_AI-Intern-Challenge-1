# 🎙️ Empathy Engine

## Emotion-Aware AI Voice Synthesis Service

### 🚀 Overview

Empathy Engine is an intelligent voice synthesis system that dynamically adapts speech delivery based on the emotional tone and intensity of user input text.

Traditional Text-to-Speech systems often sound monotonic and robotic, leading to reduced trust and engagement in conversational AI interactions. Empathy Engine addresses this gap by introducing **affect-aware vocal modulation**, enabling more natural, expressive, and human-like communication.

The system detects emotional sentiment in real time, maps it to expressive vocal characteristics, and generates emotionally resonant speech using neural voice synthesis.

This architecture is designed to serve as a foundational layer for next-generation conversational AI systems such as AI sales agents, virtual assistants, voice-first applications, and customer support automation platforms.

---

### 🧠 Core Features

* ✅ Real-time Emotion Detection Engine
* ✅ Intensity-Aware Empathy Modulation
* ✅ Dynamic Voice Personality Mapping
* ✅ Neural Speech Synthesis using ElevenLabs
* ✅ REST API Microservice Architecture
* ✅ Interactive Web Demo Interface
* ✅ User-Controlled Emotional Intensity Slider
* ✅ Eleven Labs Inbuilt and  SSML Integration
---

### 🧩 System Architecture

```
                ┌──────────────────────────┐
                │        Web UI Demo        │
                │  (Text Input + Slider)    │
                └────────────┬─────────────┘
                             │ HTTP Request
                             ▼
                ┌──────────────────────────┐
                │       FastAPI Server      │
                │   Empathy Voice Service   │
                └────────────┬─────────────┘
                             │
                ┌────────────▼────────────┐
                │   Emotion Detection      │
                │   (VADER Sentiment AI)   │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │ Emotion Intensity Engine │
                │  (Confidence × Slider)   │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │ Voice Personality Mapper │
                │ (Stability / Style /     │
                │  Similarity Boost Logic) │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │ Neural Speech Synthesis  │
                │      ElevenLabs API      │
                └────────────┬────────────┘
                             │
                ┌────────────▼────────────┐
                │   Generated Audio File   │
                │        (.wav/.mp3)       │
                └────────────┬────────────┘
                             │
                             ▼
                       🎧 User Playback
```

This modular pipeline ensures scalability and allows independent upgrades of emotion inference models or speech synthesis engines.

---

### ⚙️ Technology Stack

* **Backend:** Python, FastAPI
* **Emotion Inference:** VADER Sentiment Analysis
* **Voice Synthesis:** ElevenLabs Neural TTS
* **Frontend Demo:** HTML, JavaScript
* **Architecture Style:** AI Microservice

---

### ▶️ Setup & Execution

#### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

#### 2️⃣ Configure API key

Create a `.env` file in project root:

```
ELEVEN_API_KEY=your_api_key_here
```

#### 3️⃣ Run the backend server

```bash
uvicorn app.main:app --reload
```

#### 4️⃣ Launch the demo interface

Open the following file in your browser:

```
web/index.html
```

---

### 🎯 Key Design Decisions

* A lexicon-based sentiment engine was chosen for deterministic, low-latency emotional inference suitable for real-time conversational systems.
* Emotional intensity is computed by combining model confidence with user-controlled exaggeration parameters.
* Voice personality mapping translates emotional signals into expressive synthesis controls such as stability, style, and similarity boost.
* FastAPI enables scalable deployment as a plug-and-play conversational voice microservice.

---

### 🌟 Future Enhancements

* Multi-dimensional emotion recognition (e.g., excitement, persuasion, concern)
* Conversational memory and dialogue context awareness
* Real-time streaming voice synthesis
* Personalised voice cloning and speaker adaptation
* Integration with agentic AI frameworks for autonomous voice agents

---

### 👨‍💻 Author

**Priyansh Agarwal**
B.Tech — Artificial Intelligence & Data Science
Indian Institute of Information Technology

---
