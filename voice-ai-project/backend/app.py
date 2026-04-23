import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from pipeline.stt import transcribe_audio
from pipeline.llm import get_llm_response
from pipeline.tts import generate_speech

app = Flask(__name__)
CORS(app)

OUTPUT_AUDIO = "output.wav"


@app.route("/process", methods=["POST"])
def process():
    """
    Accepts either:
    - JSON body: { "text": "..." }        → skips STT
    - Form data with audio file           → runs STT first
    Returns: { "transcript": "...", "reply": "..." }
    """
    transcript = None

    # --- Audio input ---
    if "audio" in request.files:
        audio_file = request.files["audio"]
        temp_path = "temp_input.wav"
        audio_file.save(temp_path)
        transcript = transcribe_audio(temp_path)
        os.remove(temp_path)

        if not transcript:
            return jsonify({"error": "STT failed"}), 500

    # --- Text input ---
    elif request.is_json:
        data = request.get_json()
        transcript = data.get("text", "").strip()
        if not transcript:
            return jsonify({"error": "No text provided"}), 400

    else:
        return jsonify({"error": "No input provided"}), 400

    # --- LLM ---
    reply = get_llm_response(transcript)
    if not reply:
        return jsonify({"error": "LLM failed"}), 500

    # --- TTS ---
    result = generate_speech(reply, file_name=OUTPUT_AUDIO)
    if not result:
        return jsonify({"error": "TTS failed"}), 500

    return jsonify({"transcript": transcript, "reply": reply})


@app.route("/audio", methods=["GET"])
def audio():
    """Serves the latest generated audio file."""
    if not os.path.exists(OUTPUT_AUDIO):
        return jsonify({"error": "No audio file found"}), 404
    return send_file(OUTPUT_AUDIO, mimetype="audio/wav")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
