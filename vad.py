import numpy as np
from faster_whisper.vad import get_vad_model


class StreamingVAD:

    def __init__(self):
        self.session = get_vad_model().session
        self.reset()

    def reset(self):
        self.h = np.zeros((1, 1, 128), dtype="float32")
        self.c = np.zeros((1, 1, 128), dtype="float32")
        self.context = np.zeros((1, 64), dtype="float32")

    def predict(self, audio):
        audio = audio.reshape(1, 512)

        model_input = np.concatenate(
            [self.context, audio], axis=1
        )

        output, self.h, self.c = self.session.run(
            None,
            {
                "input": model_input,
                "h": self.h,
                "c": self.c
            }
        )

        self.context = audio[:, -64:].copy()

        return float(output.item())