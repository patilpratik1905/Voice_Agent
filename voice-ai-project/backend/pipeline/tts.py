import os
from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save
import sounddevice as sd
from scipy.io.wavfile import read

load_dotenv()
client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))


def generate_speech(text, file_name="output.wav"):
    try:
        audio = client.text_to_speech.convert(
            text=text,
            target_language_code="en-IN",
            model="bulbul:v3",
            speaker="shubh",
        )
        save(audio, file_name)
        print(f"✅ Speech saved as {file_name}")
        return file_name
    except Exception as e:
        print(f"❌ TTS Error: {e}")
        return None


def play_audio(file_path):
    try:
        samplerate, data = read(file_path)
        print("🔊 Playing audio...")
        sd.play(data, samplerate)
        sd.wait()
    except Exception as e:
        print(f"❌ Playback Error: {e}")
