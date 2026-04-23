"""
Main pipeline: Audio/Text → STT → LLM → TTS → Output
"""
from pipeline.stt import record_audio, transcribe_audio
from pipeline.llm import get_llm_response
from pipeline.tts import generate_speech, play_audio


def run_pipeline(audio_file=None, text_input=None, output_file="output.wav"):
    """
    Run the full voice AI pipeline.
    - Provide audio_file to start from STT
    - Provide text_input to skip STT and go straight to LLM
    Returns: (transcript, llm_reply, output_audio_path)
    """

    # --- STT ---
    if text_input:
        transcript = text_input
        print(f"📝 Using text input: {transcript}")
    elif audio_file:
        transcript = transcribe_audio(audio_file)
    else:
        # Record from mic then transcribe
        audio_file = record_audio()
        transcript = transcribe_audio(audio_file)

    if not transcript:
        print("❌ Pipeline stopped: no transcript")
        return None, None, None

    # --- LLM ---
    llm_reply = get_llm_response(transcript)
    if not llm_reply:
        print("❌ Pipeline stopped: no LLM response")
        return transcript, None, None

    # --- TTS ---
    output_path = generate_speech(llm_reply, file_name=output_file)
    if output_path:
        play_audio(output_path)

    return transcript, llm_reply, output_path


if __name__ == "__main__":
    print("=== Voice AI Pipeline ===")
    print("1. Record from microphone")
    print("2. Use existing audio file")
    print("3. Type text input")
    choice = input("Choose (1/2/3): ").strip()

    if choice == "1":
        run_pipeline()
    elif choice == "2":
        path = input("Enter audio file path: ").strip()
        run_pipeline(audio_file=path)
    elif choice == "3":
        text = input("Enter your text: ").strip()
        run_pipeline(text_input=text)
    else:
        print("Invalid choice")
