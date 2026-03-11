from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("Hata: API Anahtarı bulunamadı.")
else:
    print(f"Anahtar başarıyla yüklendi. {api_key[:5]}...***")

    client = OpenAI(api_key=api_key)

    print("OpenAI' a Merhaba deniliyor...")

    try:
        response = client.chat.completions.create(
            model = "gpt-4o-mini",
            messages=[
                {"role":"user", "content": "Yazılımcılara motive edici, kısa tek bir cümle söyle."}
            ]
        )

        print("-" * 40)
        print(f"AI Cevabı:\n{response.choices[0].message.content}")
        print("-" * 40)
    except Exception as e:
        print("Bağlantı hatası")