from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from agents.query_agent import QueryAgent
from agents.order_agent import OrderAgent
from agents.recommendation_agent import RecommendationAgent
from config import settings
from utils.utils import log_request, format_response
import os

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agents
# We wrap them in lazy initialization or try-except if robust startup is needed, 
# but for now we assume config is correct.
try:
    query_agent = QueryAgent()
    order_agent = OrderAgent()
    recommendation_agent = RecommendationAgent()
except Exception as e:
    print(f"Error initializing agents: {e}")

# Mount static files
app.mount("/static", StaticFiles(directory="Frontend"), name="static")

@app.get("/")
async def read_root():
    return FileResponse('Frontend/index.html')

@app.post("/api/handle_query")
async def handle_query(request: Request):
    data = await request.json()
    user_input = data.get("message")
    user_context = data.get("context", {})

    log_request(user_input)

    # Improved routing logic
    # In a real app, this would be an LLM router/orchestrator
    user_input_lower = user_input.lower()
    
    if "order" in user_input_lower or "shipping" in user_input_lower or "tracking" in user_input_lower:
        response = order_agent.handle(user_input, user_context)
    elif "recommend" in user_input_lower or "suggest" in user_input_lower or "buy" in user_input_lower:
        response = recommendation_agent.handle(user_input, user_context)
    else:
        response = query_agent.handle(user_input, user_context)

    formatted_response = format_response(response)
    return {"response": formatted_response}
