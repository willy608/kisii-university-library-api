import logging
from app.ai.schemas import SearchRequest, SearchResponse
from app.ai.recommendations import MOCK_BOOKS
logger = logging.getLogger(__name__)
def calc_rel(q: str, b: dict) -> float:
    qw = set(q.lower().split()); bw = set(f"{b['title']} {' '.join(b.get('keywords',[]))}".lower().split())
    inter = qw.intersection(bw); return len(inter)/len(qw) if inter else 0.0
async def semantic_search(req: SearchRequest) -> SearchResponse:
    res = []
    for b in MOCK_BOOKS:
        if req.category and b["category"] != req.category: continue
        s = calc_rel(req.query, b)
        if s > 0: bc = b.copy(); bc["relevance_score"] = s; res.append(bc)
    res.sort(key=lambda x: x["relevance_score"], reverse=True)
    return SearchResponse(results=res[:req.limit], total=len(res))
