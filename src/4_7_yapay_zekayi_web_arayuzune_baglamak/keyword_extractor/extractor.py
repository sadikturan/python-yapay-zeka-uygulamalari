from openai import OpenAI
import json
import os

# NOT: Öğrencilere OpenAI API'sinin ücretli olduğunu (veya deneme kredisi gerektiğini)
# mutlaka hatırlat.
MY_API_KEY = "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"

class KeywordExtractor:
    def __init__(self):
        # OpenAI istemcisi (Client) kurulumu
        self.client = OpenAI(api_key=MY_API_KEY)
        # Model seçimi: 'gpt-4o-mini' hem çok ucuz hem çok hızlıdır (SEO için ideal)
        self.model_id = "gpt-4o-mini"

    def extract_keywords(self, text):
        """
        Metni analiz eder ve OpenAI kullanarak anahtar kelimeleri çeker.
        """
        
        # OpenAI'da "System Prompt" (Yapay zekanın karakteri) ayrı tanımlanır
        system_prompt = """
        Sen profesyonel bir SEO (Arama Motoru Optimizasyonu) uzmanısın.
        Görevin, verilen metinden en etkili 5 anahtar kelimeyi çıkarmaktır.
        Yanıtı SADECE geçerli bir JSON formatında ver.
        Format: {"keywords": ["kelime1", "kelime2"...]}
        """

        user_prompt = f"İşte analiz etmen gereken metin:\n{text}"

        try:
            response = self.client.chat.completions.create(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                # --- JSON MODU ---
                # OpenAI'ın JSON dönmesini garanti eden ayar:
                response_format={"type": "json_object"}, 
                temperature=0.2 # Düşük yaratıcılık, yüksek doğruluk
            )
            
            # Cevabı alıyoruz
            raw_content = response.choices[0].message.content
            
            # String -> Dictionary dönüşümü
            result = json.loads(raw_content)
            
            return result.get("keywords", [])

        except Exception as e:
            print(f"OpenAI Hatası: {e}")
            return []

    def create_hashtags(self, keywords):
        # Bu kısım Python kodu olduğu için aynı kalıyor
        hashtag_listesi = []
        for kelime in keywords:
            tag = "#" + kelime.replace(" ", "").lower()
            hashtag_listesi.append(tag)
        return hashtag_listesi