from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory

load_dotenv()

LLM = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_messages([
    ("system", "Sen yardımsever bir asistansın."),
    MessagesPlaceholder(variable_name="gecmis"),
    ("human", "{soru}")
])

chain = prompt | LLM

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    return SQLChatMessageHistory(
        session_id=session_id,
        connection="sqlite:///history.db"
    )

chain_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="soru",
    history_messages_key="gecmis"
)

config = {"configurable": {"session_id": "sadik123"}}

response1 = chain_memory.invoke(
    {"soru": "Merhaba, benim adım Sadık Python öğreniyorum."},
    config=config
)

print(f"response 1: {response1.content}")

# print("-"*30)

# response2 = chain_memory.invoke(
#     {"soru": "Benim adım ne ve ben ne öğreniyorum?"},
#     config=config
# )

# print(f"response 2: {response2.content}")
