import logging
from app.ai.schemas import CategorizationRequest, CategorizationResponse
logger = logging.getLogger(__name__)
CAT_KW = {"Computer Science": ["algorithm", "code", "software", "data", "python", "java", "computer"], "Literature": ["novel", "story", "fiction", "poetry", "classic", "gatsby"], "Economics": ["money", "market", "finance", "economy", "trade", "business"], "Science": ["biology", "chemistry", "physics", "nature", "experiment"]}
async def categorize_book(req: CategorizationRequest) -> CategorizationResponse:
    txt = f"{req.title} {req.description or ''}".lower()
    scores = {cat: sum(1 for kw in kws if kw in txt) for cat, kws in CAT_KW.items()}
    best = max(scores, key=scores.get); ms = scores[best]
    if ms == 0: return CategorizationResponse(suggested_category="General", confidence=0.0, explanation="No keywords matched")
    return CategorizationResponse(suggested_category=best, confidence=min(ms/5.0, 1.0), explanation=f"Matched {ms} keywords for {best}")
