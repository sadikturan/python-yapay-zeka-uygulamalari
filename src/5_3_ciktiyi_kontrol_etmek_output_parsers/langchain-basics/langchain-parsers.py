from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, CommaSeparatedListOutputParser

load_dotenv()

LLM = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# parser = StrOutputParser()
parser = CommaSeparatedListOutputParser()

format_intructions = parser.get_format_instructions()
prompt = ChatPromptTemplate.from_template("Bana {meyve} ile yapılan 5 tatlı ismi ver.\n{format_intructions}")
prompt = prompt.partial(format_intructions=format_intructions)

chain = prompt | LLM | parser

sonuc = chain.invoke({"meyve":"Çilek"})

print(sonuc)


