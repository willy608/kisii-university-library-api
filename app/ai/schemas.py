from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
class RecommendationRequest(BaseModel):
    user_id: Optional[str] = None; category: Optional[str] = None; limit: int = Field(5, ge=1, le=20)
class RecommendationResponse(BaseModel):
    books: List[Dict[str, Any]]; reason: str
class SearchRequest(BaseModel):
    query: str; category: Optional[str] = None; limit: int = Field(10, ge=1, le=50)
class SearchResponse(BaseModel):
    results: List[Dict[str, Any]]; total: int
class ForecastRequest(BaseModel):
    months_ahead: int = Field(3, ge=1, le=12)
class ForecastResponse(BaseModel):
    predictions: List[Dict[str, Any]]; message: str
class CategorizationRequest(BaseModel):
    title: str; description: Optional[str] = None
class CategorizationResponse(BaseModel):
    suggested_category: str; confidence: float; explanation: str
class ChatRequest(BaseModel):
    message: str; context: Optional[Dict[str, Any]] = None
class ChatResponse(BaseModel):
    reply: str; source: str
