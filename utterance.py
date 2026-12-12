import numpy as np
from collections import deque


class UtteranceDetector:

    def __init__(self):
        self.threshold = 0.5
        self.silence_limit = 25
        self.silence_count = 0

        self.speaking = False
        self.buffer = []
        self.pre_buffer = deque(maxlen=10)

    def process(self, audio, probability):

        if not self.speaking:
            self.pre_buffer.append(audio)

            if probability >= self.threshold:
                self.speaking = True
                self.buffer = list(self.pre_buffer)
                self.pre_buffer.clear()

                print("Speech started")

            return None

        self.buffer.append(audio)

        if probability < self.threshold:
            self.silence_count += 1
        else:
            self.silence_count = 0

        if self.silence_count >= self.silence_limit:
            utterance = np.concatenate(self.buffer).flatten()

            self.speaking = False
            self.silence_count = 0
            self.buffer = []

            print("Speech ended")

            return utterance

        return None