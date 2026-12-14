from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    reg_no: str; email: EmailStr; password: str; role: str = "student"
class UserLogin(BaseModel):
    username: str; password: str
class Token(BaseModel):
    access_token: str; token_type: str; refresh_token: Optional[str] = None
class TokenData(BaseModel):
    sub: Optional[str] = None; role: Optional[str] = None
class ApiKeyCreate(BaseModel):
    description: Optional[str] = None; expires_in_days: Optional[int] = 30
class ApiKeyResponse(BaseModel):
    api_key: str; description: Optional[str]; created_at: datetime; expires_at: Optional[datetime]
