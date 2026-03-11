from extractor import KeywordExtractor
import time

def main():
    # Sınıfımızı çağırıyoruz (Arka planda OpenAI çalışacak)
    bot = KeywordExtractor()

    print("--- 🤖 OPENAI SEO UZMANI BAŞLATILIYOR ---\n")

    # Test Metni: Uzaktan Çalışma Hakkında
    blog_yazisi = """
    Uzaktan çalışma (Remote Work), son yıllarda iş dünyasının vazgeçilmezi haline geldi.
    Evden çalışırken disiplinli olmak ve zaman yönetimi yapmak kritiktir.
    Zoom ve Slack gibi dijital araçlar, ekiplerin iletişimini güçlendiriyor.
    Ancak sosyal izolasyon ve tükenmişlik sendromuna dikkat etmek gerekir.
    Başarılı bir remote kariyer için ev ofis ergonomisi de çok önemlidir.
    """

    print(f"📄 Metin Okunuyor... ({len(blog_yazisi)} karakter)")
    
    # İşlem başladığını hissettirmek için minik bir bekleme (Opsiyonel)
    time.sleep(1)

    # 1. Anahtar Kelimeleri Çek
    # OpenAI API'ye gidip cevabın gelmesi 1-2 saniye sürebilir.
    kelimeler = bot.extract_keywords(blog_yazisi)
    
    if not kelimeler:
        print("❌ Hata: Hiç anahtar kelime bulunamadı veya API hatası oluştu.")
        return

    print("\n🔑 BULUNAN ANAHTAR KELİMELER (JSON):")
    for k in kelimeler:
        print(f"- {k}")

    # 2. Hashtag'e Çevir
    print("\n📱 INSTAGRAM ETİKETLERİ:")
    etiketler = bot.create_hashtags(kelimeler)
    
    # Hepsini yan yana yazdıralım
    print(" ".join(etiketler))
    print("\n✅ Test Başarıyla Tamamlandı!")

if __name__ == "__main__":
    main()