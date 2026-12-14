from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.schemas import UserCreate, UserLogin, Token, ApiKeyCreate, ApiKeyResponse
from app.core.security import get_password_hash, create_access_token, create_refresh_token, verify_password, generate_api_key, hash_api_key
from app.core.dependencies import get_current_user
from app.auth.models import User, ApiKey
from datetime import timedelta
from app.core.config import settings
from sqlalchemy import select
import datetime

router = APIRouter()

@router.post("/register", response_model=dict)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    if (await db.execute(select(User).where(User.reg_no == user.reg_no))).scalar_one_or_none():
        raise HTTPException(400, "Reg number exists")
    db.add(User(reg_no=user.reg_no, email=user.email, hashed_password=get_password_hash(user.password), role=user.role))
    await db.commit()
    return {"msg": "User registered successfully"}

@router.post("/login", response_model=Token)
async def login(creds: UserLogin, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User).where((User.reg_no == creds.username) | (User.email == creds.username)))
    user = res.scalar_one_or_none()
    if not user or not verify_password(creds.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials", headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": create_access_token({"sub": user.reg_no, "role": user.role}, timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)), "token_type": "bearer", "refresh_token": create_refresh_token({"sub": user.reg_no})}

@router.post("/api-keys", response_model=ApiKeyResponse)
async def create_api_key(data: ApiKeyCreate, user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    raw = generate_api_key()
    exp = datetime.datetime.utcnow() + timedelta(days=data.expires_in_days) if data.expires_in_days else None
    key = ApiKey(key_hash=hash_api_key(raw), owner_id=user.get("id"), description=data.description, expires_at=exp)
    db.add(key); await db.commit()
    return ApiKeyResponse(api_key=raw, description=data.description, created_at=key.created_at, expires_at=key.expires_at)
