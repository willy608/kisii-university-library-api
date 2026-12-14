from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, APIKeyHeader
from app.core.security import decode_access_token
from app.auth.models import ApiKey
from app.database.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid credentials", headers={"WWW-Authenticate": "Bearer"})
    return payload

async def get_current_user_by_api_key(api_key: str = Depends(api_key_header), db: AsyncSession = Depends(get_db)):
    if not api_key: return None
    from app.core.security import hash_api_key
    result = await db.execute(select(ApiKey).where(ApiKey.key_hash == hash_api_key(api_key)))
    obj = result.scalar_one_or_none()
    if not obj or not obj.is_active:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return {"sub": f"api_key_{obj.id}", "role": "service"}

def require_role(role: str):
    async def checker(user: dict = Depends(get_current_user)):
        if user.get("role") != role and user.get("role") != "admin":
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return checker
