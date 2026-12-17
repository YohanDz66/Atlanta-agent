from kokoro import KPipeline
import sounddevice as sd

pipeline = KPipeline(lang_code="a")  # "a" = American English

voices = ["am_michael", "am_adam", "am_fenrir", "am_puck"]
text = "Hey, what's up, y'all? I'm just chillin', tryna see how this voice sounds."

for voice in voices:
    print("Voice:", voice)
    for _, _, audio in pipeline(text, voice=voice, speed=1.1):
        audio = audio.numpy() if hasattr(audio, "numpy") else audio
        sd.play(audio, 24000)
        sd.wait()