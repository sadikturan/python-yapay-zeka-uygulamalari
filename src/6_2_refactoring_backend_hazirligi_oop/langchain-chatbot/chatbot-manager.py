from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory

load_dotenv()

class ChatbotManager:
    def __init__(self, model_name: str = "gpt-4o-mini", db_path: str = "sqlite:///history.db"):
        """
        Chatbot yöneticisini başlatır.
        :param model_name: Kullanıcılacak OPENAI modeli (Varsayılan: gpt-4o-mini)
        :param db_path: Geçmişin tutulacağı veritabanı yolu
        """
        self.model_name = model_name
        self.db_path = db_path
        self.LLM = ChatOpenAI(model=self.model_name)

        # zinciri kur
        self.conversation_chain = self._create_chain()

    def _get_session_history(self, session_id: str) -> BaseChatMessageHistory:
        """
        Belirtilen session_id için SQL geçmişini getirir.
        """
        return SQLChatMessageHistory(
            session_id=session_id,
            connection=self.db_path
        )

    def _create_chain(self):
        """
        Prompt ve LLM'i birleştiren hafızalı zinciri oluşturur.
        """

        prompt = ChatPromptTemplate.from_messages([
            ("system", "Sen yardımsever bir asistansın."),
            MessagesPlaceholder(variable_name="gecmis"),
            ("human", "{soru}")
        ])

        chain = prompt | self.LLM

        return RunnableWithMessageHistory(
            chain,
            self._get_session_history,
            input_messages_key="soru",
            history_messages_key="gecmis"
        )
    
    def chat(self, session_id: str, query: str) -> str:
        """
        Bot ile sohbet için dışarıya açılan metod.
        """
        config = {"configurable": {"session_id": session_id}}

        try:
            response = self.conversation_chain.invoke(
                {"soru": query},
                config=config
            )

            return response.content
        except Exception as e:
            return f"Bir hata oluştu: {str(e)}"
        
if __name__ == "__main__":
    bot = ChatbotManager()

    session_id = "sadikturan"

    cevap = bot.chat(session_id, "Benim adım ne ve ben be öğreniyorum?")

    print(f"Cevap: {cevap}")


