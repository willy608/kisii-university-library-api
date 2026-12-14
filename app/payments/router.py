from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.payments.schemas import PaymentRequest, PaymentResponse, CallbackData
from app.payments.services import initiate_payment, process_callback
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/stk-push", response_model=PaymentResponse)
async def stk_push(req: PaymentRequest, bg: BackgroundTasks, user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    try:
        return await initiate_payment(db, req.phone_number, req.amount, req.account_reference)
    except ValueError as e: raise HTTPException(400, str(e))
    except: raise HTTPException(500, "STK Push failed")

@router.post("/callback")
async def mpesa_callback(data: CallbackData, db: AsyncSession = Depends(get_db)):
    try:
        await process_callback(db, data.dict()); return {"message": "Callback processed"}
    except: return {"message": "Callback processing failed internally"}
