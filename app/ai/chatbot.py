import logging
from app.ai.schemas import ChatRequest, ChatResponse
logger = logging.getLogger(__name__)
KNOWLEDGE = {"hours": "Open 8AM-8PM weekdays, 9AM-5PM weekends.", "fines": "KES 20/day overdue. Pay via M-Pesa.", "borrowing": "Max 5 books for 14 days.", "return": "Return at circulation desk or drop-box.", "wifi": "Free WiFi. Username = Reg No."}
def find_intent(msg: str) -> str:
    m = msg.lower()
    if "hour" in m or "open" in m: return "hours"
    if "fine" in m or "penalty" in m: return "fines"
    if "borrow" in m or "loan" in m: return "borrowing"
    if "return" in m or "drop" in m: return "return"
    if "wifi" in m or "internet" in m: return "wifi"
    return "unknown"
async def chat_with_bot(req: ChatRequest) -> ChatResponse:
    intent = find_intent(req.message)
    if intent in KNOWLEDGE: return ChatResponse(reply=KNOWLEDGE[intent], source="local_knowledge_base")
    return ChatResponse(reply="I don't have info on that. Contact librarian.", source="fallback")
