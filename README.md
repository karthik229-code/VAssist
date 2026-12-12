# Vassist

Vassist is a local-first AI voice assistant for Windows,
designed to evolve into a context-aware personal assistant
with desktop automation, natural conversations, and memory.

## Current Features (v0.1.0)

- Microphone-based voice input
- Local speech recognition using Faster-Whisper
- Voice-controlled website launching
- No paid APIs required

## Tech Stack

- Python
- Faster-Whisper
- SoundDevice
- NumPy

## Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Available voice commands:

- Open YouTube
- Open Google
- Open GitHub

The speech recognition model is automatically downloaded
on the first run.

## Roadmap

- [x] Microphone input
- [x] Local speech recognition
- [x] Basic voice commands
- [ ] Continuous listening
- [ ] Text-to-speech
- [ ] Intelligent command processing
- [ ] Local LLM integration
- [ ] Desktop automation
- [ ] Persistent memory
- [ ] Screen and context awareness
- [ ] Proactive assistance
- [ ] Minimal floating voice widget

## Project Status

Early development. Features and architecture will evolve
with future releases.

## License

MIT License