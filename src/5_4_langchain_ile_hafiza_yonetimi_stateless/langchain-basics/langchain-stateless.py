from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

LLM = ChatOpenAI(model="gpt-4o-mini")
prompt = ChatPromptTemplate.from_template("{soru}")

chain = prompt | LLM

print(chain.invoke({"soru":"Merhaba, benim adım Sadık."}).content)
print(chain.invoke({"soru":"Benim adım ne?"}).content)

