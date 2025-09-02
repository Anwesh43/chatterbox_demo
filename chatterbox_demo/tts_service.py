import torchaudio as ta
from chatterbox.tts import ChatterboxTTS
from constants import AUDIO_FILE


class TTSService:
    def __init__(self):
        self.tts = ChatterboxTTS.from_pretrained(device="mps")

    def saveAsSound(self, prompt: str):
        wav = self.tts.generate(prompt)
        ta.save(AUDIO_FILE, wav, self.tts.sr)
