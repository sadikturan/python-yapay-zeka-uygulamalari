from google import genai

MY_API_KEY = "API_KEY"

class SentimentAnalyzer:
    def __init__(self):
        try:
            self.client = genai.Client(api_key=MY_API_KEY)
            self.model_id = "gemini-2.5-flash"
        except Exception as e:
            print(f"Connection error: {e}")

    def analyze_text(self, text):
        pass


if __name__ == "__main__":
    analizci = SentimentAnalyzer()

    ornek_yorum = "Ürünü beğendim ama kargo çok geç kaldı, biraz sinirlendim."

    sonuc = analizci.analyze_text(ornek_yorum)

    print(sonuc)
