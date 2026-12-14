from pydantic import BaseModel, EmailStr
from typing import Optional
class EmailNotification(BaseModel):
    recipient: EmailStr; subject: str; body: str
class SMSNotification(BaseModel):
    recipient: str; message: str
class NotificationResponse(BaseModel):
    message: str; status: str; log_id: Optional[int] = None
