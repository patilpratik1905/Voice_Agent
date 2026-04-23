import os
from dotenv import load_dotenv
import sounddevice as sd
from scipy.io.wavfile import write
from sarvamai import SarvamAI

load_dotenv()
client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))


def record_audio(filename="recorded.wav", duration=7, samplerate=16000):
    print("🎤 Recording... Speak now")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    write(filename, samplerate, audio)
    print(f"✅ Audio saved as {filename}")
    return filename


def transcribe_audio(file_path):
    try:
        with open(file_path, "rb") as audio_file:
            response = client.speech_to_text.translate(
                file=audio_file,
                model="saaras:v3",
            )
        transcript = response.transcript
        print(f"📝 Transcript: {transcript}")
        return transcript
    except Exception as e:
        print(f"❌ STT Error: {e}")
        return None
