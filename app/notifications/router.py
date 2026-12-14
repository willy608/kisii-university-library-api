from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.notifications.schemas import EmailNotification, SMSNotification, NotificationResponse
from app.notifications.dispatcher import dispatch_email, dispatch_sms
from app.core.dependencies import get_current_user

router = APIRouter()
@router.post("/email", response_model=NotificationResponse)
async def send_email(data: EmailNotification, bg: BackgroundTasks, user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    bg.add_task(dispatch_email, db, data.recipient, data.subject, data.body)
    return NotificationResponse(message="Email initiated", status="PENDING")
@router.post("/sms", response_model=NotificationResponse)
async def send_sms(data: SMSNotification, bg: BackgroundTasks, user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    bg.add_task(dispatch_sms, db, data.recipient, data.message)
    return NotificationResponse(message="SMS initiated", status="PENDING")
