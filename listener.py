from commands import CommandExecutor
import sounddevice as sd
import queue
import threading

from vad import StreamingVAD
from utterance import UtteranceDetector
from transcriber import Transcriber

SAMPLE_RATE = 16000
BLOCK_SIZE = 512

audio_queue = queue.Queue(maxsize=100)
utterance_queue = queue.Queue(maxsize=10)


def audio_callback(indata, frames, time, status):
    try:
        audio_queue.put_nowait(indata.copy())
    except queue.Full:
        pass


def transcription_worker(transcriber, executor):
    while True:
        audio = utterance_queue.get()

        try:
            text = transcriber.transcribe(audio)

            if text:
                print(f"You: {text}\n")
                executor.execute(text)

        except Exception as e:
            print(f"Transcription error: {e}")

        finally:
            utterance_queue.task_done()


def start_listening():
    vad = StreamingVAD()
    detector = UtteranceDetector()

    print("Loading Whisper model...")
    transcriber = Transcriber()
    executor = CommandExecutor()
    worker = threading.Thread(
        target=transcription_worker,
        args=(transcriber, executor),
        daemon=True
    )

    worker.start()

    try:
        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32",
            blocksize=BLOCK_SIZE,
            callback=audio_callback
        ):
            print("Listening continuously...")

            while True:
                audio = audio_queue.get()

                probability = vad.predict(audio.flatten())

                utterance = detector.process(audio, probability)

                if utterance is not None:
                    try:
                        utterance_queue.put_nowait(utterance)
                    except queue.Full:
                        print("Transcription queue full.")

    except KeyboardInterrupt:
        print("\nListening stopped.")