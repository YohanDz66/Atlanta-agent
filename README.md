# 🎙️ Atlanta-agent

**A free, local AI voice agent to practice "street English".**

Most English courses teach textbook English. This project is a conversation partner that talks the way people really talk: relaxed, fast, full of slang and shortcuts like *gonna*, *finna*, *y'all* and *tryna*. You speak into your microphone, the agent answers out loud, and you can ask it at any time *"what does that mean?"* to get a simple explanation of any slang.

Everything runs **on your own computer**. No paid APIs, no subscriptions, and your conversations never leave your machine.

---

## ✨ Features

- 🗣️ **Voice conversation**: talk to the agent with your microphone and hear it answer.
- 🧠 **Local AI brain**: powered by an open-source model running through [Ollama](https://ollama.com).
- 👂 **Speech recognition**: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) turns your voice into text, offline.
- 🔊 **Natural voice**: [Kokoro TTS](https://github.com/hexgrad/kokoro), an open-source text-to-speech model with several American voices.
- 💬 **Slang explainer**: ask "what does that mean?" and get a plain-English explanation.
- 🧼 **Friendly by design**: casual and relaxed, with no cursing and nothing aggressive.
- 💸 **100% free** to run.

## 🧩 How it works

```
 Microphone ──► Whisper (speech → text) ──► Llama 3.2 via Ollama (the brain) ──► Kokoro (text → speech) ──► Speakers
```

1. You press Enter, talk, and press Enter again.
2. **faster-whisper** transcribes what you said.
3. **Llama 3.2**, guided by a system prompt, answers in a laid-back Atlanta style.
4. **Kokoro** reads the answer out loud.

## 📁 Project structure

| File | What it does |
|---|---|
| `agent.py` | Text-only version of the agent. A good first test of the "brain". |
| `voice_agent.py` | The full voice agent (microphone in, voice out). |
| `test_voice.py` | Plays sample sentences with different Kokoro voices so you can pick one. |
| `requirements.txt` | Python packages needed to run the project. |

## 🚀 Getting started

### Requirements

- Windows, macOS or Linux with a microphone and speakers
- **Python 3.12** (newer versions, like 3.15, may fail to install some audio packages)
- [Ollama](https://ollama.com/download)
- About 16 GB of RAM recommended (a dedicated graphics card is **not** required)

### 1. Clone the repository

```bash
git clone https://github.com/YohanDz66/Atlanta-agent.git
cd Atlanta-agent
```

### 2. Download the AI model

```bash
ollama pull llama3.2
```

### 3. Create a virtual environment and install packages

**Windows**
```bash
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> On Windows, if Kokoro complains about **espeak-ng**, download the `.msi` installer from the [espeak-ng releases](https://github.com/espeak-ng/espeak-ng/releases) and run it.

### 4. Run it

Text chat only:
```bash
.venv\Scripts\python.exe agent.py
```

Voice agent:
```bash
.venv\Scripts\python.exe voice_agent.py
```

In the voice agent: press **Enter**, speak, press **Enter** again. Say **"goodbye"** to quit.

The first run downloads the speech models (a few hundred MB), so it takes a bit longer.

## 🎛️ Customize it

- **Change the voice:** edit `VOICE` in `voice_agent.py`. Run `test_voice.py` to hear the options (`am_michael`, `am_adam`, `am_fenrir`, `am_puck`, ...).
- **Change the personality:** edit `SYSTEM_PROMPT` in `voice_agent.py`. This is where the slang and speaking style live.
- **Change the speed:** adjust the `speed` value in the `speak()` function.
- **Use a different model:** replace `llama3.2` with any model you have in Ollama.

## ⚠️ Known limitations

- The voice is a natural **American English** voice, but it does **not** yet have a true Atlanta or Southern accent. The slang comes from the language model, not the voice.
- Responses can take a few seconds on a laptop without a dedicated GPU.
- You need to press Enter to start and stop recording (no automatic voice detection yet).

## 🗺️ Roadmap

- [x] Text chat agent with a casual Atlanta personality
- [x] Voice input (speech-to-text)
- [x] Voice output (text-to-speech)
- [x] Natural-sounding voice with Kokoro
- [ ] Hands-free mode (automatic speech detection)
- [ ] Find or fine-tune a voice with a Southern accent
- [ ] Practice mode: slang flashcards and short quizzes
- [ ] Save conversations and a personal vocabulary list
- [ ] Simple desktop or web interface

## 🛠️ Built with

[Python](https://www.python.org) · [Ollama](https://ollama.com) · [Llama 3.2](https://ollama.com/library/llama3.2) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [Kokoro TTS](https://github.com/hexgrad/kokoro) · [sounddevice](https://python-sounddevice.readthedocs.io)

## 👤 Author

**Yohan Diaz**, aspiring Data Analyst and AI Automation specialist.
[LinkedIn](https://www.linkedin.com/in/yohan-diaz) · [GitHub](https://github.com/YohanDz66)

---

*This is a learning project, built step by step. Feedback and ideas are welcome. Open an issue!*