from fastapi import APIRouter
from app.ai.schemas import *
from app.ai.recommendations import get_recommendations
from app.ai.semantic_search import semantic_search
from app.ai.forecasting import forecast_demand
from app.ai.categorization import categorize_book
from app.ai.chatbot import chat_with_bot

router = APIRouter()
@router.post("/recommendations", response_model=RecommendationResponse)
async def recommend(req: RecommendationRequest): return await get_recommendations(req)
@router.get("/search", response_model=SearchResponse)
async def search(query: str, category: str = None, limit: int = 10): return await semantic_search(SearchRequest(query=query, category=category, limit=limit))
@router.post("/forecast", response_model=ForecastResponse)
async def forecast(req: ForecastRequest): return await forecast_demand(req)
@router.post("/categorize", response_model=CategorizationResponse)
async def categorize(req: CategorizationRequest): return await categorize_book(req)
@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest): return await chat_with_bot(req)
