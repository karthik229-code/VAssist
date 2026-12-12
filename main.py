import webbrowser
import sounddevice as sd
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
DURATION = 3

# Load the AI model
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

print("Speak now...")

audio = sd.rec(
    SAMPLE_RATE * DURATION,
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="float32"
)

sd.wait()

# Convert 2D audio array into 1D
audio = audio.flatten()

print("Processing speech...")

segments, info = model.transcribe(
    audio,
    language="en",
    vad_filter=True
)

command = " ".join(segment.text for segment in segments)
command = command.lower().strip()

print("You:", command)

if "open youtube" in command:
    webbrowser.open("https://www.youtube.com")

elif "open google" in command:
    webbrowser.open("https://www.google.com")

elif "open github" in command:
    webbrowser.open("https://www.github.com")

else:
    print("Command not recognized.")