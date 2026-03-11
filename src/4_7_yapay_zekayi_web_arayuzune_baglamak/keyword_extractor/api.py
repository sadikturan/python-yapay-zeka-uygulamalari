from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from extractor import KeywordExtractor # Senin yazdığın sınıfı çağırıyoruz

# 1. Uygulamayı Başlat
app = FastAPI(
    title="AI Content Analyzer API",
    description="Metin analizi, SEO kelimeleri ve Hashtag üretimi için servis.",
    version="1.0.0"
)

# 2. CORS AYARLARI (Platform Bağımsız Olması İçin Kritik!)
# Bu ayar sayesinde herhangi bir web sitesi (JS), React, Vue veya Mobile App bu API'ye erişebilir.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Güvenlik için gerçekte ["https://seninsiten.com"] yapılır. Şimdilik herkese açık (*).
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, PUT, DELETE hepsine izin ver.
    allow_headers=["*"],
)

# 3. Model Başlatma (Server kalkarken 1 kere çalışır)
try:
    extractor_service = KeywordExtractor()
    print("✅ AI Servisi başarıyla yüklendi.")
except Exception as e:
    print(f"❌ Kritik Hata: {e}")
    # Gerçek hayatta burada log basılır, biz şimdilik geçiyoruz.

# 4. Veri Modeli (Pydantic)
# Kullanıcıdan gelecek JSON formatını kurala bağlıyoruz.
class AnalyzeRequest(BaseModel):
    text: str
    language: str = "tr" # Varsayılan dil Türkçe (Opsiyonel alan)

# --- ENDPOINTLER ---

@app.get("/")
def home():
    return {"message": "API Çalışıyor! Dokümantasyon için /docs adresine gidin."}

@app.post("/analyze/all")
def analyze_content(request: AnalyzeRequest):
    """
    Tek bir istekte hem SEO kelimelerini hem de Hashtag'leri getirir.
    En verimli yöntem budur.
    """
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Metin alanı boş olamaz.")

    if len(request.text) < 10:
        raise HTTPException(status_code=400, detail="Metin analizi için içerik çok kısa.")

    # Senin yazdığın sınıfın metotlarını kullanıyoruz
    keywords = extractor_service.extract_keywords(request.text)
    hashtags = extractor_service.extract_hashtags(request.text)

    return {
        "status": "success",
        "data": {
            "keywords": keywords,
            "hashtags": hashtags
        },
        "meta": {
            "char_count": len(request.text)
        }
    }

# Tekil işlemler için ayrı endpointler de açabilirsin
@app.post("/analyze/hashtags")
def get_hashtags_only(request: AnalyzeRequest):
    return {"hashtags": extractor_service.extract_hashtags(request.text)}