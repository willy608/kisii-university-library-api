from pydantic import BaseModel, Field
from typing import Optional
class PaymentRequest(BaseModel):
    phone_number: str = Field(..., pattern=r"^254\d{9}$")
    amount: float = Field(..., gt=0)
    account_reference: str
class PaymentResponse(BaseModel):
    message: str; checkout_request_id: str; merchant_request_id: Optional[str] = None; status: str
class CallbackData(BaseModel):
    Body: dict
