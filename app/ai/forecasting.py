import logging
from datetime import datetime
from app.ai.schemas import ForecastRequest, ForecastResponse
logger = logging.getLogger(__name__)
MOCK_HIST = [{"month": "2023-01", "count": 120}, {"month": "2023-02", "count": 135}, {"month": "2023-03", "count": 150}, {"month": "2023-04", "count": 140}, {"month": "2023-05", "count": 160}]
async def forecast_demand(req: ForecastRequest) -> ForecastResponse:
    if not MOCK_HIST: return ForecastResponse(predictions=[], message="Insufficient data")
    avg = sum(i["count"] for i in MOCK_HIST) / len(MOCK_HIST)
    preds = []
    now = datetime.now()
    for i in range(1, req.months_ahead + 1):
        fd = now.replace(month=now.month + i)
        pc = int(avg * (1 + (i * 0.05)))
        preds.append({"month": fd.strftime("%Y-%m"), "predicted_borrowings": pc, "trend": "Increasing" if pc > avg else "Stable"})
    return ForecastResponse(predictions=preds, message=f"Forecast based on {len(MOCK_HIST)} months")
