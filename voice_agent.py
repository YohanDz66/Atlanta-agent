import ollama
import sounddevice as sd
import numpy as np
from kokoro import KPipeline
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
VOICE = "am_michael"  # Kokoro voice. Try am_adam, am_fenrir or am_puck too.

SYSTEM_PROMPT = """
You are my friendly conversation partner. Talk like a laid-back guy from Atlanta, Georgia.
Use relaxed, casual Southern American English: contractions, slang, and shortcuts like
"gonna", "wanna", "gon'", "y'all", "finna", "ain't", "tryna", and a fast, easygoing rhythm.
Keep the conversation friendly. No cursing and nothing aggressive.
Keep your replies short, like a real chat, one to three sentences.
If I ask "what does that mean?", explain the slang in simple words.
"""

print("Loading the listening model (first time takes a bit)...")
stt = WhisperModel("base.en", device="cpu", compute_type="int8")

print("Loading the voice...")
tts = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")  # "a" = American English


def record():
    input("\nPress Enter and start talking...")
    chunks = []

    def callback(indata, frames, time, status):
        chunks.append(indata.copy())

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="float32", callback=callback):
        input("Listening... press Enter when you're done.")

    if not chunks:
        return None
    return np.concatenate(chunks).flatten()


def transcribe(audio):
    segments, _ = stt.transcribe(audio, language="en")
    return " ".join(s.text.strip() for s in segments).strip()


def speak(text):
    for _, _, audio in tts(text, voice=VOICE, speed=1.1):
        audio = audio.numpy() if hasattr(audio, "numpy") else audio
        sd.play(audio, 24000)
        sd.wait()


history = [{"role": "system", "content": SYSTEM_PROMPT}]
print("Ready! Say 'goodbye' to stop.")

while True:
    audio = record()
    if audio is None:
        continue

    user_text = transcribe(audio)
    if not user_text:
        print("I didn't catch that, try again.")
        continue

    print("You:", user_text)
    if user_text.lower().strip(" .!?") in ("goodbye", "exit", "quit", "bye"):
        break

    history.append({"role": "user", "content": user_text})
    reply = ollama.chat(model="llama3.2", messages=history)
    answer = reply["message"]["content"]

    print("Agent:", answer)
    history.append({"role": "assistant", "content": answer})
    speak(answer)