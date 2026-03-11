from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

emmedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

persist_directory = "./chroma_db"

vectorstore = Chroma(
    persist_directory=persist_directory,
    embedding_function=emmedding_model
)

sonuclar = vectorstore.get(include=["embeddings","documents","metadatas"])

toplam_sayi = len(sonuclar["ids"])
print(f"Veritabanında toplam {toplam_sayi} parça kayıtlı.\n")