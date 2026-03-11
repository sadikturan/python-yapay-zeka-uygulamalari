from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

emmedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

persist_directory = "./chroma_db_veri"

vectorstore = Chroma(
    persist_directory=persist_directory,
    embedding_function=emmedding_model
)

def arama(soru):
    print(f"Soru: {soru} aranıyor...")
    print("-"*50)

    sonuclar = vectorstore.similarity_search_with_score(soru, k=2)

    if not sonuclar:
        print("sonuç bulunamadı")
        return
    
    for i, (belge, puan) in enumerate(sonuclar):
        print(f"bulunan parça: {i+1}")
        print(f"içerik: {belge.page_content}")
        print(f"kaynak: {belge.metadata}")
        print(f"benzerlik skoru: {puan:.4f}")
        print("-"*20)

# arama("Filtresini nasıl temizlerim?")
# arama("Robot bir engele takılırsa ne yapmam gerekiyor?")
arama("Büyük parçaları temizler mi?")



