from play_sound_helper import PlaySoundHelper
from tts_service import TTSService
import sys
from llm_helper import LLMHelper
tts = TTSService()
print("loaded model")


def main(prompt: str):
    ollma_res = LLMHelper.generate(prompt)
    print("Saving sound", ollma_res)
    tts.saveAsSound(ollma_res)
    print("Saved sound")
    # PlaySoundHelper.speak()


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        main(" ".join(sys.argv[1:]))
    else:
        PlaySoundHelper.speak()
