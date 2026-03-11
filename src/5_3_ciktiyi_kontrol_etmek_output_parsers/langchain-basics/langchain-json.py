from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

load_dotenv()

LLM = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

class TatliTarifi(BaseModel):
    tatli_adi: str = Field(description="Tatlı adı")
    hazirlama_suresi: int = Field(description="Dakika cinsinden hazırlama süresi")
    malzemeler:list[str] = Field(description="Gerekli malzemeler listesi")
    kalori:int = Field(description="Tatlının yaklaşık kalorisi")

class TarifListesi(BaseModel):
    tarifler: list[TatliTarifi] = Field(description="Tatlı tariflerinden oluşan bir liste.")

parser = JsonOutputParser(pydantic_object=TarifListesi)

format_intructions = parser.get_format_instructions()
prompt = ChatPromptTemplate.from_template("Bana {meyve} ile yapılan bir 3 tane tatlı tarifi ver.\n{format_intructions}")
prompt = prompt.partial(format_intructions=format_intructions)

chain = prompt | LLM | parser

sonuc = chain.invoke({"meyve":"Çilek"})

import json
print(json.dumps(sonuc, indent=2, ensure_ascii=False))



