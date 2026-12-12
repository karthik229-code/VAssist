from faster_whisper import WhisperModel


class Transcriber:

    def __init__(self):
        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, audio):
        segments, info = self.model.transcribe(
            audio,
            language="en",
            vad_filter=False,
            condition_on_previous_text=False
        )

        text = " ".join(segment.text for segment in segments)

        return text.strip()