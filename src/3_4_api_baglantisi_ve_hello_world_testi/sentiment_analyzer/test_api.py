from google import genai

MY_API_KEY = "<API_KEY>"

client = genai.Client(api_key=MY_API_KEY)

try:
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents="Bana yazılımcılarla ilgili çok kısa, tek cümlelik komik bir şaka yap."
    )

    print(response.text)

except Exception as e:
    print("Hata oluştu.\n")
    print(f"Hata detayı: {e}")

