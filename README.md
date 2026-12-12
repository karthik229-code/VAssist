# Vassist

Vassist is a local-first AI voice assistant for Windows,
designed to evolve into a context-aware personal assistant
with desktop automation, natural conversations, and memory.

## Current Features (v0.2.0)

- Continuous microphone listening
- Real-time voice activity detection using Silero VAD
- Automatic speech segmentation
- Local speech-to-text using Faster-Whisper
- Multithreaded audio processing and transcription
- Voice-controlled website launching
- Modular architecture
- CPU-based inference
- No paid APIs required

## Tech Stack

- Python
- Faster-Whisper
- Silero VAD
- SoundDevice
- NumPy
- ONNX Runtime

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

Vassist continuously listens and processes speech locally.
Press Ctrl+C to stop the assistant.

The speech recognition model is automatically downloaded
on the first run if not already cached.

## Project Structure

| File | Responsibility |
|---|---|
| main.py | Application entry point |
| listener.py | Audio capture and pipeline coordination |
| vad.py | Stateful voice activity detection |
| utterance.py | Speech segmentation |
| transcriber.py | Local speech-to-text |
| commands.py | Command recognition and execution |

## Roadmap

- [x] Microphone input
- [x] Local speech recognition
- [x] Basic voice commands
- [x] Continuous listening
- [x] Automatic speech segmentation
- [x] Multithreaded transcription
- [ ] Intelligent intent detection
- [ ] Text-to-speech
- [ ] Local LLM integration
- [ ] Desktop automation
- [ ] Persistent memory
- [ ] Screen and context awareness
- [ ] Proactive assistance
- [ ] Minimal floating voice widget

## Known Limitations

- Only predefined English commands are supported.
- Speech recognition may produce inaccurate transcriptions.
- All detected speech is processed, regardless of intent.
- Background conversations may trigger commands.
- Maximum utterance duration is not yet limited.
- Audio may be dropped under heavy processing load.

## Privacy

Speech detection and transcription run locally.
The current implementation does not persist audio recordings
or transcripts to disk.

## Project Status

Early development. Features and architecture will evolve
with future releases.

## License

MIT License