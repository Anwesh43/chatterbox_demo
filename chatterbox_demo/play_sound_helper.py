from pydub import AudioSegment
from pydub.playback import play
from constants import AUDIO_FILE


class PlaySoundHelper:
    @staticmethod
    def speak():
        wave_obj = AudioSegment.from_wav(AUDIO_FILE)
        play(wave_obj)
