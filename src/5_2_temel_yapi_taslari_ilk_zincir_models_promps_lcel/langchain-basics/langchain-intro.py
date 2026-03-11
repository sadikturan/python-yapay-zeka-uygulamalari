from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

LLM = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

prompt = ChatPromptTemplate.from_template("Bana {meyve} ile yapılan bir tatlı ismi öner.")
# prompt = ChatPromptTemplate([
#     ("system", ""),
#     ("human", ""),
# ])

# LCEL ("|")
chain = prompt | LLM

sonuc = chain.invoke({"meyve":"Çilek"})

print(sonuc.content)


