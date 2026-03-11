from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()

class KeywordExtractor:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("API Key bulunamadı.")
        
        self.client = OpenAI(api_key=api_key)

        self.model_id = "gpt-4o-mini"

    def extract_keywords(self, text):
        system_prompt = """
            Sen deneyimli bir SEO uzmanısın.
            Görevin verilen metinden en önemli 5 anahtar kelimeyi bulmaktır.
            Cevabı SADECE şu JSON formatında ver:
            {"keywords": ["kelime1", "kelime2"...]}
        """

        user_prompt = f"Metin: {text}"

        print("AI analizi başlatıyor...")

        try:
            response = self.client.chat.completions.create(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={"type":"json_object"},
                temperature=0.2
            )

            raw_content = response.choices[0].message.content

            parsed_content = json.loads(raw_content)

            return parsed_content.get("keywords", [])
        
        except Exception as e:
            print(f"Hata: {e}")
            return []
        
def main():
    print("Test uygulaması başlatılıyor...")

    try:
        extractor = KeywordExtractor()
    except ValueError as e:
        print(f"hata: {e}")
        return
    
    test_metni = """
    Python, günümüzün en popüler programlama dillerinden biridir. 
    Özellikle Yapay Zeka, Veri Bilimi ve Web Geliştirme alanlarında sıkça kullanılır.
    Django ve FastAPI gibi kütüphaneler sayesinde hızlıca API geliştirebilirsiniz.
    """

    print(f"Analiz edilen metin:\n{test_metni}")

    sonuc = extractor.extract_keywords(test_metni)

    print("Çıkarılan kelimeler:")

    for i, kelime in enumerate(sonuc, 1):
        print(f"{i}. {kelime}")
        
if __name__ == "__main__":
    main()