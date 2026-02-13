from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from config import settings
import json

class RecommendationAgent:
    def __init__(self):
        # Load product data
        try:
            with open('data/sample_data.json', 'r') as f:
                self.product_data = json.load(f)["products"]
        except FileNotFoundError:
             self.product_data = [] # Fallback
        
        self.products_context = "\n".join([f"- {p['name']}: {p['description']}" for p in self.product_data])

        if settings.GOOGLE_API_KEY:
            self.llm = ChatGoogleGenerativeAI(
                model=settings.GEMINI_MODEL,
                google_api_key=settings.GOOGLE_API_KEY,
                temperature=0.3
            )
        else:
            self.llm = None

        self.system_prompt = f"""You are a helpful sales assistant. 
        Your goal is to recommend products based on the user's needs from the following list:
        
        {self.products_context}

        If the user asks for something not in the list, politely inform them we don't carry it but suggest the closest alternative if any.
        Only recommend products from the provided list.
        """

    def handle(self, user_input, user_context=None):
        if not self.llm:
            return "Recommendation service is currently unavailable (API Key missing)."

        try:
            messages = [
                SystemMessage(content=self.system_prompt),
                HumanMessage(content=user_input)
            ]
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
             return f"Error generating recommendation: {str(e)}"

    def generate_recommendations(self, user_input):
        return self.handle(user_input)
