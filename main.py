from supertonic import TTS
import os

os.makedirs("/app/output", exist_ok=True)

tts = TTS(auto_download=True)

style = tts.get_voice_style(voice_name="M1")

text = os.getenv("TEXT")

wav, duration = tts.synthesize(
    text=text,
    lang="vi",  
    voice_style=style, 
    total_steps=12, 
    speed=1.05,
)

tts.save_audio(wav, "/app/output/output.wav")

print(f"Generated {duration[0]:.2f}s of audio")