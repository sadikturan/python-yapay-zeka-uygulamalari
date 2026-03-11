from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

dosya_adi = "kvkk.pdf"

loader = PyPDFLoader(dosya_adi)
docs = loader.load()

spliter = RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=30
)

parcalar = spliter.split_documents(docs)

emmedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

persist_directory = "./chroma_db"

print(f"Vektör veritabanı oluşturuluyor...")

vectorstore = Chroma.from_documents(
    documents=parcalar,
    embedding=emmedding_model,
    persist_directory=persist_directory
)

print(f"Başarılı! Veriler {persist_directory} klasörüne kayıt edildi.")