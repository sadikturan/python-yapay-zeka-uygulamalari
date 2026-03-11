from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

emmedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

persist_directory = "./chroma_db_veri"

vectorstore = Chroma(
    persist_directory=persist_directory,
    embedding_function=emmedding_model
)

# sonuclar = vectorstore.similarity_search_with_score("Filtresini nasıl temizlerim?", k=2)

retriever = vectorstore.as_retriever(search_kwargs={"k":2})

chat_model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

template = """
    Sen CleanBot X-500 süpürgeleri için uzman bir teknik destek asistanısın.
    Sana aşağıda verilen 'Bağlam' (Context) içindeki bilgileri kullanarak soruları cevapla.
    Eğer cevap bu başlamda yoksa, üzülerek bilmediğini söyle. Asla uydurma.
    Cevabı 3 cümleyi geçmeyecek şekilde, net ve yardımsever bir dille ver.

    {context}

    Soru: {question}
"""

def format_docs(docs):
    return "\n\n".join([d.page_content for d in docs])

prompt = ChatPromptTemplate.from_template(template)

chain = (
    { "context": retriever | format_docs, "question": RunnablePassthrough() }
    | prompt
    | chat_model
    | StrOutputParser()
)

sonuc = chain.invoke("Bu robot bana kahve yapar mı?")

print(sonuc)

# arama("Filtresini nasıl temizlerim?")
# arama("Robot bir engele takılırsa ne yapmam gerekiyor?")
# arama("Büyük parçaları temizler mi?")



