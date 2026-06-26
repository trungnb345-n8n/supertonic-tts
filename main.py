from supertonic import TTS
import os
import requests
from datetime import date

os.makedirs("/app/output", exist_ok=True)

path_save_file = "/app/output/output.wav"

BOT_TOKEN = "8996139751:AAGqgQvUFNUlaD0lZUDX9A3JKdrCUvhOW_c"

CHAT_ID = "733738760"

tts = TTS(auto_download=True)

style = tts.get_voice_style(voice_name="M1")

text = os.getenv("TEXT")

wav, duration = tts.synthesize(
    text=text,
    lang="vi",  
    voice_style=style, 
    total_steps=12, 
    speed=1.00,
)

tts.save_audio(wav, path_save_file)

today = date.today().strftime("%d/%m/%Y")

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendAudio"

with open(path_save_file, "rb") as f:
    response = requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "caption": f"Tóm tắt thông tin ngày {today}"
        },
        files={
            "audio": f
        }
    )
    print("the response from telegram")
    print(response.text)
    print("==========================")


print(f"Generated {duration[0]:.2f}s of audio")