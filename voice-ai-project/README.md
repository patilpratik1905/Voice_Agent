# Voice AI Project

> 🎤 Voice → 📝 STT → 🧠 LLM → 🔊 TTS → 🎧 Audio Output

## Stack
- STT: SarvamAI (saaras:v3)
- LLM: Groq (llama-3.1-8b-instant)
- TTS: SarvamAI (bulbul:v3)

## Project Structure
```
voice-ai-project/
├── backend/
│   ├── pipeline/
│   │   ├── stt.py          # Speech-to-Text
│   │   ├── llm.py          # LLM inference
│   │   ├── tts.py          # Text-to-Speech
│   │   └── main_pipeline.py # Connects all modules
│   ├── app.py              # Flask API
│   └── requirements.txt
├── frontend/               # React app (added in STEP 4)
└── README.md
```

## Setup
```bash
cd backend
pip install -r requirements.txt
```

Add a `.env` file in `backend/` with:
```
SARVAM_API_KEY=your_key
GROQ_API_KEY=your_key
```
