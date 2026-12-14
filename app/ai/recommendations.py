import logging
from app.ai.schemas import RecommendationRequest, RecommendationResponse
logger = logging.getLogger(__name__)
MOCK_BOOKS = [
    {"id": 1, "title": "Intro to Algorithms", "category": "Computer Science", "keywords": ["algorithms", "coding"]},
    {"id": 2, "title": "Clean Code", "category": "Computer Science", "keywords": ["software", "engineering"]},
    {"id": 3, "title": "The Great Gatsby", "category": "Literature", "keywords": ["fiction", "classic"]},
    {"id": 4, "title": "Principles of Economics", "category": "Economics", "keywords": ["money", "market"]},
    {"id": 5, "title": "Data Structures in Python", "category": "Computer Science", "keywords": ["python", "data"]}
]
async def get_recommendations(req: RecommendationRequest) -> RecommendationResponse:
    recs = []
    if req.category: recs = [b for b in MOCK_BOOKS if b["category"].lower() == req.category.lower()]
    elif req.user_id:
        if req.user_id[-1].isdigit() and int(req.user_id[-1]) % 2 == 0: recs = [b for b in MOCK_BOOKS if b["category"] == "Computer Science"]
        else: recs = [b for b in MOCK_BOOKS if b["category"] == "Literature"]
    if not recs: recs = MOCK_BOOKS[:req.limit]
    return RecommendationResponse(books=recs[:req.limit], reason="Based on category/trends (Mock)")
