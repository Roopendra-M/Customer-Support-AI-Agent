from langchain_google_genai import ChatGoogleGenerativeAI
from config import settings
from langchain_core.messages import HumanMessage, SystemMessage

class QueryAgent:
    def __init__(self):
        # Initialize Gemini model
        if not settings.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is not set in environment variables.")
            
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.7
        )
        
        self.system_prompt = """You are a helpful customer support agent. 
        Your goal is to assist customers with their queries in a polite and professional manner.
        If you don't know the answer, please guide them to contact human support at support@example.com."""

    def handle(self, user_input, user_context=None):
        try:
            messages = [
                SystemMessage(content=self.system_prompt),
                HumanMessage(content=user_input)
            ]
            
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}"

    def generate_response(self, user_input):
        # Deprecated method kept for compatibility if needed, but handle() is preferred
        return self.handle(user_input)
