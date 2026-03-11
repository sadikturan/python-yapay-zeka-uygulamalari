from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

dosya_adi = "kullanim_kilavuzu.pdf"

loader = PyPDFLoader(dosya_adi)
docs = loader.load()

spliter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

parcalar = spliter.split_documents(docs)

emmedding_model = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

persist_directory = "./chroma_db_veri"

print(f"Vektör veritabanı oluşturuluyor...")

vectorstore = Chroma.from_documents(
    documents=parcalar,
    embedding=emmedding_model,
    persist_directory=persist_directory
)

print(f"Başarılı! Veriler {persist_directory} klasörüne kayıt edildi.")