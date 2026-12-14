from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.logging import setup_logging
from app.auth.router import router as auth_router
from app.payments.router import router as payments_router
from app.external.router import router as external_router
from app.ai.router import router as ai_router
from app.notifications.router import router as notifications_router

setup_logging()

app = FastAPI(
    title="Kisii University Library Management System API",
    description="Backend API - Alvin Wilberforce (IN13/00082/24)",
    version="1.0.0"
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "developer": "Alvin Wilberforce"}

app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(payments_router, prefix="/payments", tags=["Payments"])
app.include_router(external_router, prefix="/external", tags=["External Integrations"])
app.include_router(ai_router, prefix="/ai", tags=["AI Features"])
app.include_router(notifications_router, prefix="/notifications", tags=["Notifications"])

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})
