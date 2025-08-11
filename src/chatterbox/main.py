import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

class Generator:
    def __init__(self):
        self.model = ChatterboxTTS.from_pretrained(device="cpu")

    def generate_audio(self, text, audio_prompt_path, output_path):
        wav = self.model.generate(text, audio_prompt_path=audio_prompt_path)
        ta.save(output_path, wav, self.model.sr)
