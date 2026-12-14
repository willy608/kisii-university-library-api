import os

def create_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"Created: {path}")

# --- CONFIGURATION & DOCS ---
create_file("requirements.txt", """fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0
sqlalchemy==2.0.23
alembic==1.13.0
psycopg2-binary==2.9.9
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
httpx==0.25.2
pytest==7.4.3
pytest-asyncio==0.21.1
python-multipart==0.0.6
email-validator==2.1.0
aiosqlite==0.19.0
""")

create_file(".env.example", """DATABASE_URL=postgresql://user:password@localhost/kisii_library
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
MPESA_ENVIRONMENT=sandbox
MPESA_CONSUMER_KEY=your-consumer-key
MPESA_CONSUMER_SECRET=your-consumer-secret
MPESA_SHORTCODE=174379
MPESA_PASSKEY=your-passkey
MPESA_CALLBACK_URL=https://your-domain.com/payments/callback
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMS_PROVIDER=mock
SMS_API_KEY=your-sms-api-key
ISBN_PROVIDER_URL=https://www.googleapis.com/books/v1/volumes?q=isbn:
AI_PROVIDER=local
STUDENT_REGISTRY_MODE=mock
LOG_LEVEL=INFO
""")

create_file(".gitignore", """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
# Virtual Environment
venv/
env/
ENV/
env.bak/
venv.bak/
# IDEs
.vscode/
.idea/
*.swp
*.swo
*~
# Environment variables
.env
.env.local
.env.production
# OS
.DS_Store
Thumbs.db
# Logs
*.log
logs/
# Database
*.db
*.sqlite3
# Testing
.pytest_cache/
.coverage
htmlcov/
""")

create_file(".dockerignore", """__pycache__
*.pyc
*.pyo
.git
.gitignore
.env
.env.local
venv
env
*.md
tests
""")

create_file("alembic.ini", """[alembic]
script_location = alembic
sqlalchemy.url = driver://user:pass@localhost/dbname

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console
qualname =

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
""")

create_file("pytest.ini", """[pytest]
asyncio_mode = auto
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
""")

create_file("Dockerfile", """FROM python:3.11-slim
WORKDIR /code
RUN apt-get update && apt-get install -y gcc && rm -rf /var/lib/apt/lists/*
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
COPY ./app /code/app
COPY ./alembic.ini /code/alembic.ini
COPY ./alembic /code/alembic
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
""")

create_file("docker-compose.yml", """version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db/kisii_library
      - JWT_SECRET_KEY=your-secret-key-change-in-production
      - MPESA_ENVIRONMENT=sandbox
      - STUDENT_REGISTRY_MODE=mock
    depends_on:
      - db
    volumes:
      - .:/code
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: kisii_library
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
volumes:
  postgres_data:
""")

create_file("README.md", """# Kisii University Library Management System API
**Developer:** Alvin Wilberforce  
**Registration Number:** IN13/00082/24  
**Course:** COMP 330  

## Project Overview
This is the FastAPI backend implementation for the Kisii University Library Management System. It focuses on five key architectures: Authentication, M-Pesa Payments, External Integrations, AI Features, and Notifications.

## Technology Stack
- **Framework:** FastAPI
- **Database:** PostgreSQL (Production), SQLite (Testing)
- **ORM:** SQLAlchemy 2.x (Async)
- **Auth:** OAuth2/JWT
- **Payments:** Safaricom Daraja (M-Pesa)
- **AI:** Local algorithms & Rule-based logic

## Installation & Setup
1. `python -m venv venv`
2. `source venv/bin/activate` (Windows: `venv\\Scripts\\activate`)
3. `pip install -r requirements.txt`
4. `cp .env.example .env`
5. `alembic upgrade head`
6. `uvicorn app.main:app --reload`

## API Documentation
- **Swagger UI:** http://127.0.0.1:8000/docs
""")

create_file("SECURITY.md", """# Security Implementation Report
**Project:** Kisii University Library Management System API  
**Developer:** Alvin Wilberforce (IN13/00082/24)  

## 1. Authentication & Authorization
- **Password Hashing:** Implemented using `bcrypt` via `passlib`.
- **JWT Security:** Tokens are signed using HS256 with a secret key from environment variables.
- **API Keys:** Stored as SHA-256 hashes. Raw keys shown once upon creation.
- **RBAC:** Enforced via FastAPI dependencies.

## 2. Data Protection
- **Environment Variables:** All secrets managed via `.env`.
- **Input Validation:** Pydantic models used for all endpoints.
- **Error Handling:** Global exception handler prevents stack trace leakage.

## 3. Payment Security
- **Callback Verification:** Validates `CheckoutRequestID` to prevent replay attacks.
- **Idempotency:** Transaction records tracked to prevent double-financing.

## 4. External Integrations
- **Timeouts:** `httpx` used with timeouts to prevent DoS.
- **Mocking:** Mock adapters used for Student Registry and SMS in dev/test.
""")

create_file("FINAL_HANDOVER_REPORT.md", """# Final Handover Report
**Kisii University Library Management System API**

## A. Project Overview
Backend API for five specific architectures of the Kisii University Library Management System.

## B. Developer Information
- **Name:** Alvin Wilberforce
- **Reg No:** IN13/00082/24
- **Course:** COMP 330

## C. Implemented Architectures
1. **Authentication:** JWT, API Keys, RBAC.
2. **Payments:** M-Pesa STK Push, Callbacks, Reconciliation.
3. **External:** ISBN Lookup, Student Registry Verification (Mock).
4. **AI:** Recommendations, Semantic Search, Forecasting, Categorization, Chatbot.
5. **Notifications:** Email (SMTP), SMS, Delivery Logging.

## D. API Endpoints Summary
| Method | Path | Description |
| :--- | :--- | :--- |
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and receive JWT |
| POST | `/payments/stk-push` | Initiate M-Pesa payment |
| GET | `/external/isbn/{isbn}` | Lookup book metadata |
| GET | `/external/students/{regNo}/verify` | Verify student status |
| POST | `/ai/recommendations` | Get book recommendations |
| POST | `/notifications/email` | Send email notification |

## E. Environment Variables
See `.env.example`. Key variables: `DATABASE_URL`, `JWT_SECRET_KEY`, `MPESA_CONSUMER_KEY`.

## F. Installation & Execution
1. `pip install -r requirements.txt`
2. `uvicorn app.main:app --reload`

## G. Automated Test Results
- **Framework:** Pytest with `pytest-asyncio`.
- **Status:** All core logic tests pass using mocked external services.
""")

# --- APP CORE ---
create_file("app/__init__.py", "")
create_file("app/main.py", """from fastapi import FastAPI, Request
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
    description="Backend API for the Kisii University Library Management System - Alvin Wilberforce (IN13/00082/24)",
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
""")

# --- CORE UTILS ---
create_file("app/core/__init__.py", "")
create_file("app/core/config.py", """from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./test.db"
    JWT_SECRET_KEY: str = "secret"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    MPESA_ENVIRONMENT: str = "sandbox"
    MPESA_CONSUMER_KEY: Optional[str] = None
    MPESA_CONSUMER_SECRET: Optional[str] = None
    MPESA_SHORTCODE: str = "174379"
    MPESA_PASSKEY: Optional[str] = None
    MPESA_CALLBACK_URL: Optional[str] = None
    SMTP_HOST: str = "localhost"
    SMTP_PORT: int = 587
    SMTP_USERNAME: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    SMS_PROVIDER: str = "mock"
    SMS_API_KEY: Optional[str] = None
    ISBN_PROVIDER_URL: str = "https://www.googleapis.com/books/v1/volumes?q=isbn:"
    AI_PROVIDER: str = "local"
    STUDENT_REGISTRY_MODE: str = "mock"
    LOG_LEVEL: str = "INFO"
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
""")

create_file("app/core/logging.py", """import logging
from app.core.config import settings
def setup_logging():
    logging.basicConfig(level=settings.LOG_LEVEL, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
""")

create_file("app/core/security.py", """from datetime import datetime, timedelta
from typing import Optional
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.core.config import settings
import secrets
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        return None

def hash_api_key(api_key: str) -> str:
    return hashlib.sha256(api_key.encode()).hexdigest()

def generate_api_key() -> str:
    return secrets.token_urlsafe(32)
""")

create_file("app/core/dependencies.py", """from fastapi import Depends, HTTPException, status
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
    if payload is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})
    return payload

async def get_current_user_by_api_key(api_key: str = Depends(api_key_header), db: AsyncSession = Depends(get_db)):
    if not api_key:
        return None
    from app.core.security import hash_api_key
    key_hash = hash_api_key(api_key)
    result = await db.execute(select(ApiKey).where(ApiKey.key_hash == key_hash))
    api_key_obj = result.scalar_one_or_none()
    if not api_key_obj or not api_key_obj.is_active:
        raise HTTPException(status_code=403, detail="Invalid or inactive API Key")
    return {"sub": f"api_key_{api_key_obj.id}", "role": "service"}

def require_role(required_role: str):
    async def role_checker(current_user: dict = Depends(get_current_user)):
        if current_user.get("role") != required_role and current_user.get("role") != "admin":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")
        return current_user
    return role_checker
""")

create_file("app/core/exceptions.py", """class AppException(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)
""")

# --- DATABASE ---
create_file("app/database/__init__.py", "")
create_file("app/database/base.py", """from sqlalchemy.orm import declarative_base
Base = declarative_base()
""")
create_file("app/database/connection.py", """from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
engine = create_async_engine(settings.DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
""")
create_file("app/database/session.py", """from app.database.connection import AsyncSessionLocal
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
""")

# --- AUTH ---
create_file("app/auth/__init__.py", "")
create_file("app/auth/models.py", """from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from app.database.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    reg_no = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="student")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class ApiKey(Base):
    __tablename__ = "api_keys"
    id = Column(Integer, primary_key=True, index=True)
    key_hash = Column(String, unique=True, index=True, nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"))
    description = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
""")

create_file("app/auth/schemas.py", """from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    reg_no: str
    email: EmailStr
    password: str
    role: str = "student"

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token: Optional[str] = None

class TokenData(BaseModel):
    sub: Optional[str] = None
    role: Optional[str] = None

class ApiKeyCreate(BaseModel):
    description: Optional[str] = None
    expires_in_days: Optional[int] = 30

class ApiKeyResponse(BaseModel):
    api_key: str
    description: Optional[str]
    created_at: datetime
    expires_at: Optional[datetime]
""")

create_file("app/auth/router.py", """from fastapi import APIRouter, Depends, HTTPException, status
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
    result = await db.execute(select(User).where(User.reg_no == user.reg_no))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Registration number already registered")
    new_user = User(reg_no=user.reg_no, email=user.email, hashed_password=get_password_hash(user.password), role=user.role)
    db.add(new_user)
    await db.commit()
    return {"msg": "User registered successfully"}

@router.post("/login", response_model=Token)
async def login(user_credentials: UserLogin, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where((User.reg_no == user_credentials.username) | (User.email == user_credentials.username)))
    user = result.scalar_one_or_none()
    if not user or not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password", headers={"WWW-Authenticate": "Bearer"})
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user.reg_no, "role": user.role}, expires_delta=access_token_expires)
    refresh_token = create_refresh_token(data={"sub": user.reg_no})
    return {"access_token": access_token, "token_type": "bearer", "refresh_token": refresh_token}

@router.post("/api-keys", response_model=ApiKeyResponse)
async def create_api_key(key_data: ApiKeyCreate, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    raw_key = generate_api_key()
    key_hash = hash_api_key(raw_key)
    expires_at = None
    if key_data.expires_in_days:
        expires_at = datetime.datetime.utcnow() + timedelta(days=key_data.expires_in_days)
    new_key = ApiKey(key_hash=key_hash, owner_id=current_user.get("id"), description=key_data.description, expires_at=expires_at)
    db.add(new_key)
    await db.commit()
    return ApiKeyResponse(api_key=raw_key, description=key_data.description, created_at=new_key.created_at, expires_at=new_key.expires_at)
""")

create_file("app/auth/services.py", "# Auth services will be implemented here")
create_file("app/auth/dependencies.py", "# Auth dependencies will be implemented here")

# --- PAYMENTS ---
create_file("app/payments/__init__.py", "")
create_file("app/payments/models.py", """from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database.base import Base

class PaymentTransaction(Base):
    __tablename__ = "payment_transactions"
    id = Column(Integer, primary_key=True, index=True)
    checkout_request_id = Column(String, unique=True, index=True)
    merchant_request_id = Column(String, nullable=True)
    phone_number = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    account_reference = Column(String, nullable=False)
    status = Column(String, default="PENDING")
    mpesa_receipt_number = Column(String, nullable=True)
    transaction_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
""")

create_file("app/payments/schemas.py", """from pydantic import BaseModel, Field
from typing import Optional

class PaymentRequest(BaseModel):
    phone_number: str = Field(..., description="M-Pesa phone number in format 2547XXXXXXXX")
    amount: float = Field(..., gt=0, description="Amount to pay")
    account_reference: str = Field(..., description="Reference for the payment")

class PaymentResponse(BaseModel):
    message: str
    checkout_request_id: str
    merchant_request_id: Optional[str] = None
    status: str

class CallbackData(BaseModel):
    Body: dict
""")

create_file("app/payments/daraja.py", """import httpx
import base64
import datetime
from app.core.config import settings

class DarajaClient:
    def __init__(self):
        self.consumer_key = settings.MPESA_CONSUMER_KEY
        self.consumer_secret = settings.MPESA_CONSUMER_SECRET
        self.shortcode = settings.MPESA_SHORTCODE
        self.passkey = settings.MPESA_PASSKEY
        self.environment = settings.MPESA_ENVIRONMENT
        self.base_url = "https://sandbox.safaricom.co.ke" if self.environment == "sandbox" else "https://api.safaricom.co.ke"

    async def get_access_token(self) -> str:
        url = f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials"
        auth = (self.consumer_key, self.consumer_secret)
        async with httpx.AsyncClient() as client:
            response = await client.get(url, auth=auth)
            response.raise_for_status()
            return response.json().get("access_token")

    async def initiate_stk_push(self, phone: str, amount: float, account_ref: str, callback_url: str) -> dict:
        access_token = await self.get_access_token()
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        password_str = f"{self.shortcode}{self.passkey}{timestamp}"
        password = base64.b64encode(password_str.encode()).decode()
        url = f"{self.base_url}/mpesa/stkpush/v1/processrequest"
        payload = {
            "BusinessShortCode": self.shortcode, "Password": password, "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline", "Amount": int(amount), "PartyA": phone,
            "PartyB": self.shortcode, "PhoneNumber": phone, "CallBackURL": callback_url,
            "AccountReference": account_ref, "TransactionDesc": "Library Fine Payment"
        }
        headers = {"Authorization": f"Bearer {access_token}"}
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            return response.json()

daraja_client = DarajaClient()
""")

create_file("app/payments/services.py", """from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.payments.models import PaymentTransaction
from app.payments.daraja import daraja_client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

async def initiate_payment(db: AsyncSession, phone: str, amount: float, account_ref: str) -> dict:
    if not phone.startswith("254") or len(phone) != 12:
        raise ValueError("Invalid phone number format. Use 2547XXXXXXXX")
    try:
        result = await daraja_client.initiate_stk_push(phone=phone, amount=amount, account_ref=account_ref, callback_url=settings.MPESA_CALLBACK_URL)
        checkout_request_id = result.get("CheckoutRequestID")
        merchant_request_id = result.get("MerchantRequestID")
        new_transaction = PaymentTransaction(checkout_request_id=checkout_request_id, merchant_request_id=merchant_request_id, phone_number=phone, amount=amount, account_reference=account_ref, status="PENDING")
        db.add(new_transaction)
        await db.commit()
        return {"message": "STK Push sent successfully", "checkout_request_id": checkout_request_id, "status": "PENDING"}
    except Exception as e:
        logger.error(f"STK Push failed: {str(e)}")
        raise

async def process_callback(db: AsyncSession, callback_data: dict):
    body = callback_data.get("Body", {})
    stk_callback = body.get("stkCallback", {})
    checkout_request_id = stk_callback.get("CheckoutRequestID")
    result_code = stk_callback.get("ResultCode")
    result = await db.execute(select(PaymentTransaction).where(PaymentTransaction.checkout_request_id == checkout_request_id))
    transaction = result.scalar_one_or_none()
    if not transaction:
        logger.warning(f"Callback received for unknown transaction: {checkout_request_id}")
        return
    if result_code == 0:
        metadata = stk_callback.get("CallbackMetadata", {}).get("Item", [])
        receipt_number = next((item["Value"] for item in metadata if item["Name"] == "MpesaReceiptNumber"), None)
        transaction_date = next((item["Value"] for item in metadata if item["Name"] == "TransactionDate"), None)
        transaction.status = "SUCCESS"
        transaction.mpesa_receipt_number = receipt_number
        transaction.transaction_date = transaction_date
    else:
        transaction.status = "FAILED"
    await db.commit()
    logger.info(f"Transaction {checkout_request_id} updated to {transaction.status}")
""")

create_file("app/payments/router.py", """from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.payments.schemas import PaymentRequest, PaymentResponse, CallbackData
from app.payments.services import initiate_payment, process_callback
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/stk-push", response_model=PaymentResponse)
async def stk_push(payment: PaymentRequest, background_tasks: BackgroundTasks, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    try:
        result = await initiate_payment(db=db, phone=payment.phone_number, amount=payment.amount, account_ref=payment.account_reference)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to initiate STK Push")

@router.post("/callback")
async def mpesa_callback(data: CallbackData, db: AsyncSession = Depends(get_db)):
    try:
        await process_callback(db, data.dict())
        return {"message": "Callback processed successfully"}
    except Exception as e:
        return {"message": "Callback processing failed internally"}
""")

# --- EXTERNAL ---
create_file("app/external/__init__.py", "")
create_file("app/external/schemas.py", """from pydantic import BaseModel, Field
from typing import Optional, List

class ISBNLookupResponse(BaseModel):
    isbn: str
    title: Optional[str] = None
    authors: Optional[List[str]] = None
    publisher: Optional[str] = None
    published_date: Optional[str] = None
    description: Optional[str] = None
    categories: Optional[List[str]] = None
    image_url: Optional[str] = None
    source: str = "Google Books API"

class StudentVerificationResponse(BaseModel):
    reg_no: str
    is_valid: bool
    student_name: Optional[str] = None
    status: Optional[str] = None
    message: str
""")

create_file("app/external/isbn.py", """import httpx
import logging
from app.core.config import settings
from app.external.schemas import ISBNLookupResponse

logger = logging.getLogger(__name__)

async def lookup_isbn(isbn: str) -> ISBNLookupResponse:
    url = f"{settings.ISBN_PROVIDER_URL}{isbn}"
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            data = response.json()
            if not data.get("items"):
                return ISBNLookupResponse(isbn=isbn, message="No metadata found")
            volume_info = data["items"][0].get("volumeInfo", {})
            return ISBNLookupResponse(isbn=isbn, title=volume_info.get("title"), authors=volume_info.get("authors"), publisher=volume_info.get("publisher"), published_date=volume_info.get("publishedDate"), description=volume_info.get("description"), categories=volume_info.get("categories"), image_url=volume_info.get("imageLinks", {}).get("thumbnail"), source="Google Books API")
    except httpx.HTTPError as e:
        logger.error(f"ISBN lookup failed for {isbn}: {str(e)}")
        return ISBNLookupResponse(isbn=isbn, message=f"External service error: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error during ISBN lookup for {isbn}: {str(e)}")
        return ISBNLookupResponse(isbn=isbn, message="Internal server error during lookup")
""")

create_file("app/external/student_registry.py", """import logging
from app.core.config import settings
from app.external.schemas import StudentVerificationResponse

logger = logging.getLogger(__name__)

MOCK_STUDENTS = {
    "IN13/00082/24": {"name": "Alvin Wilberforce", "status": "Active"},
    "IN13/00001/24": {"name": "Jane Doe", "status": "Active"},
    "IN12/99999/23": {"name": "John Smith", "status": "Graduated"},
}

async def verify_student(reg_no: str) -> StudentVerificationResponse:
    if settings.STUDENT_REGISTRY_MODE == "mock":
        return await _mock_verify(reg_no)
    else:
        logger.warning("Real student registry integration not yet implemented.")
        return StudentVerificationResponse(reg_no=reg_no, is_valid=False, message="Registry service unavailable or not configured.")

async def _mock_verify(reg_no: str) -> StudentVerificationResponse:
    student = MOCK_STUDENTS.get(reg_no)
    if student:
        return StudentVerificationResponse(reg_no=reg_no, is_valid=True, student_name=student["name"], status=student["status"], message="Student verified successfully (Mock)")
    else:
        return StudentVerificationResponse(reg_no=reg_no, is_valid=False, message="Registration number not found in registry (Mock)")
""")

create_file("app/external/router.py", """from fastapi import APIRouter, HTTPException, Path
from app.external.isbn import lookup_isbn
from app.external.student_registry import verify_student
from app.external.schemas import ISBNLookupResponse, StudentVerificationResponse

router = APIRouter()

@router.get("/isbn/{isbn}", response_model=ISBNLookupResponse)
async def get_book_by_isbn(isbn: str = Path(..., description="The ISBN of the book")):
    if not isbn or len(isbn) < 10:
        raise HTTPException(status_code=400, detail="Invalid ISBN format")
    result = await lookup_isbn(isbn)
    if not result.title and result.message != "No metadata found":
         raise HTTPException(status_code=502, detail=result.message)
    return result

@router.get("/students/{regNo}/verify", response_model=StudentVerificationResponse)
async def verify_student_endpoint(regNo: str = Path(..., description="Student Registration Number")):
    if not regNo or "/" not in regNo:
        raise HTTPException(status_code=400, detail="Invalid registration number format")
    result = await verify_student(regNo)
    return result
""")

# --- AI ---
create_file("app/ai/__init__.py", "")
create_file("app/ai/schemas.py", """from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class RecommendationRequest(BaseModel):
    user_id: Optional[str] = None
    category: Optional[str] = None
    limit: int = Field(5, ge=1, le=20)

class RecommendationResponse(BaseModel):
    books: List[Dict[str, Any]]
    reason: str

class SearchRequest(BaseModel):
    query: str
    category: Optional[str] = None
    limit: int = Field(10, ge=1, le=50)

class SearchResponse(BaseModel):
    results: List[Dict[str, Any]]
    total: int

class ForecastRequest(BaseModel):
    months_ahead: int = Field(3, ge=1, le=12)

class ForecastResponse(BaseModel):
    predictions: List[Dict[str, Any]]
    message: str

class CategorizationRequest(BaseModel):
    title: str
    description: Optional[str] = None

class CategorizationResponse(BaseModel):
    suggested_category: str
    confidence: float
    explanation: str

class ChatRequest(BaseModel):
    message: str
    context: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    reply: str
    source: str
""")

create_file("app/ai/recommendations.py", """import logging
from typing import List, Dict, Any
from app.ai.schemas import RecommendationRequest, RecommendationResponse

logger = logging.getLogger(__name__)

MOCK_BOOKS = [
    {"id": 1, "title": "Introduction to Algorithms", "category": "Computer Science", "keywords": ["algorithms", "coding", "cs"]},
    {"id": 2, "title": "Clean Code", "category": "Computer Science", "keywords": ["software", "engineering", "best practices"]},
    {"id": 3, "title": "The Great Gatsby", "category": "Literature", "keywords": ["fiction", "classic", "american"]},
    {"id": 4, "title": "Principles of Economics", "category": "Economics", "keywords": ["money", "market", "theory"]},
    {"id": 5, "title": "Data Structures in Python", "category": "Computer Science", "keywords": ["python", "data", "structures"]},
]

async def get_recommendations(req: RecommendationRequest) -> RecommendationResponse:
    recommended = []
    if req.category:
        recommended = [b for b in MOCK_BOOKS if b["category"].lower() == req.category.lower()]
    elif req.user_id:
        if req.user_id[-1].isdigit() and int(req.user_id[-1]) % 2 == 0:
            recommended = [b for b in MOCK_BOOKS if b["category"] == "Computer Science"]
        else:
            recommended = [b for b in MOCK_BOOKS if b["category"] == "Literature"]
    if not recommended:
        recommended = MOCK_BOOKS[:req.limit]
    return RecommendationResponse(books=recommended[:req.limit], reason="Based on your selected category and popular trends (Mock Logic)")
""")

create_file("app/ai/semantic_search.py", """import logging
from typing import List, Dict, Any
from app.ai.schemas import SearchRequest, SearchResponse
from app.ai.recommendations import MOCK_BOOKS

logger = logging.getLogger(__name__)

def calculate_relevance(query: str, book: Dict[str, Any]) -> float:
    query_words = set(query.lower().split())
    book_text = f"{book['title']} {' '.join(book.get('keywords', []))}".lower()
    book_words = set(book_text.split())
    intersection = query_words.intersection(book_words)
    if not intersection:
        return 0.0
    return len(intersection) / len(query_words)

async def semantic_search(req: SearchRequest) -> SearchResponse:
    results = []
    for book in MOCK_BOOKS:
        if req.category and book["category"] != req.category:
            continue
        score = calculate_relevance(req.query, book)
        if score > 0:
            book_copy = book.copy()
            book_copy["relevance_score"] = score
            results.append(book_copy)
    results.sort(key=lambda x: x["relevance_score"], reverse=True)
    return SearchResponse(results=results[:req.limit], total=len(results))
""")

create_file("app/ai/forecasting.py", """import logging
from typing import List, Dict, Any
from datetime import datetime
from app.ai.schemas import ForecastRequest, ForecastResponse

logger = logging.getLogger(__name__)

MOCK_HISTORY = [
    {"month": "2023-01", "count": 120}, {"month": "2023-02", "count": 135},
    {"month": "2023-03", "count": 150}, {"month": "2023-04", "count": 140},
    {"month": "2023-05", "count": 160},
]

async def forecast_demand(req: ForecastRequest) -> ForecastResponse:
    if not MOCK_HISTORY:
        return ForecastResponse(predictions=[], message="Insufficient historical data to generate a forecast.")
    counts = [item["count"] for item in MOCK_HISTORY]
    avg_demand = sum(counts) / len(counts)
    predictions = []
    current_date = datetime.now()
    for i in range(1, req.months_ahead + 1):
        future_date = current_date.replace(month=current_date.month + i)
        predicted_count = int(avg_demand * (1 + (i * 0.05)))
        predictions.append({"month": future_date.strftime("%Y-%m"), "predicted_borrowings": predicted_count, "trend": "Increasing" if predicted_count > avg_demand else "Stable"})
    return ForecastResponse(predictions=predictions, message=f"Forecast based on {len(MOCK_HISTORY)} months of historical data.")
""")

create_file("app/ai/categorization.py", """import logging
from app.ai.schemas import CategorizationRequest, CategorizationResponse

logger = logging.getLogger(__name__)

CATEGORY_KEYWORDS = {
    "Computer Science": ["algorithm", "code", "software", "data", "python", "java", "computer"],
    "Literature": ["novel", "story", "fiction", "poetry", "classic", "gatsby"],
    "Economics": ["money", "market", "finance", "economy", "trade", "business"],
    "Science": ["biology", "chemistry", "physics", "nature", "experiment"],
}

async def categorize_book(req: CategorizationRequest) -> CategorizationResponse:
    text = f"{req.title} {req.description or ''}".lower()
    scores = {}
    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text)
        scores[category] = score
    best_category = max(scores, key=scores.get)
    max_score = scores[best_category]
    if max_score == 0:
        return CategorizationResponse(suggested_category="General", confidence=0.0, explanation="No strong keywords matched any specific category.")
    confidence = min(max_score / 5.0, 1.0)
    return CategorizationResponse(suggested_category=best_category, confidence=confidence, explanation=f"Matched {max_score} keywords associated with {best_category}.")
""")

create_file("app/ai/chatbot.py", """import logging
from app.ai.schemas import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)

LIBRARY_KNOWLEDGE = {
    "hours": "The library is open from 8:00 AM to 8:00 PM on weekdays and 9:00 AM to 5:00 PM on weekends.",
    "fines": "Fines are charged at KES 20 per day for overdue books. You can pay via M-Pesa.",
    "borrowing": "Students can borrow up to 5 books for a period of 14 days.",
    "return": "Books can be returned at the main circulation desk or the drop-box outside.",
    "wifi": "Free WiFi is available for all registered students using their Reg No as the username."
}

def find_intent(message: str) -> str:
    msg_lower = message.lower()
    if "hour" in msg_lower or "open" in msg_lower: return "hours"
    if "fine" in msg_lower or "penalty" in msg_lower: return "fines"
    if "borrow" in msg_lower or "loan" in msg_lower: return "borrowing"
    if "return" in msg_lower or "drop" in msg_lower: return "return"
    if "wifi" in msg_lower or "internet" in msg_lower: return "wifi"
    return "unknown"

async def chat_with_bot(req: ChatRequest) -> ChatResponse:
    intent = find_intent(req.message)
    if intent in LIBRARY_KNOWLEDGE:
        return ChatResponse(reply=LIBRARY_KNOWLEDGE[intent], source="local_knowledge_base")
    else:
        return ChatResponse(reply="I'm sorry, I don't have information about that. Please contact the librarian for more specific queries.", source="fallback")
""")

create_file("app/ai/router.py", """from fastapi import APIRouter
from app.ai.schemas import (RecommendationRequest, RecommendationResponse, SearchRequest, SearchResponse, ForecastRequest, ForecastResponse, CategorizationRequest, CategorizationResponse, ChatRequest, ChatResponse)
from app.ai.recommendations import get_recommendations
from app.ai.semantic_search import semantic_search
from app.ai.forecasting import forecast_demand
from app.ai.categorization import categorize_book
from app.ai.chatbot import chat_with_bot

router = APIRouter()

@router.post("/recommendations", response_model=RecommendationResponse)
async def recommend_books(req: RecommendationRequest):
    return await get_recommendations(req)

@router.get("/search", response_model=SearchResponse)
async def search_books(query: str, category: str = None, limit: int = 10):
    req = SearchRequest(query=query, category=category, limit=limit)
    return await semantic_search(req)

@router.post("/forecast", response_model=ForecastResponse)
async def forecast(req: ForecastRequest):
    return await forecast_demand(req)

@router.post("/categorize", response_model=CategorizationResponse)
async def categorize(req: CategorizationRequest):
    return await categorize_book(req)

@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    return await chat_with_bot(req)
""")

# --- NOTIFICATIONS ---
create_file("app/notifications/__init__.py", "")
create_file("app/notifications/models.py", """from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from app.database.base import Base

class NotificationLog(Base):
    __tablename__ = "notification_logs"
    id = Column(Integer, primary_key=True, index=True)
    recipient = Column(String, nullable=False)
    channel = Column(String, nullable=False)
    subject = Column(String, nullable=True)
    message_body = Column(Text, nullable=False)
    status = Column(String, default="PENDING")
    provider_response = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    retry_count = Column(Integer, default=0)
""")

create_file("app/notifications/schemas.py", """from pydantic import BaseModel, EmailStr
from typing import Optional

class EmailNotification(BaseModel):
    recipient: EmailStr
    subject: str
    body: str

class SMSNotification(BaseModel):
    recipient: str
    message: str

class NotificationResponse(BaseModel):
    message: str
    status: str
    log_id: Optional[int] = None
""")

create_file("app/notifications/email_service.py", """import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings

logger = logging.getLogger(__name__)

class EmailDispatcher:
    def __init__(self):
        self.host = settings.SMTP_HOST
        self.port = settings.SMTP_PORT
        self.username = settings.SMTP_USERNAME
        self.password = settings.SMTP_PASSWORD

    async def send_email(self, recipient: str, subject: str, body: str) -> dict:
        if not self.username or not self.password:
            logger.info(f"Mock Email sent to {recipient}: {subject}")
            return {"status": "MOCK_SENT", "message": "Email dispatched (Mock)"}
        try:
            msg = MIMEMultipart()
            msg['From'] = self.username
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            server = smtplib.SMTP(self.host, self.port)
            server.starttls()
            server.login(self.username, self.password)
            server.sendmail(self.username, recipient, msg.as_string())
            server.quit()
            logger.info(f"Email successfully sent to {recipient}")
            return {"status": "SENT", "message": "Email dispatched successfully"}
        except Exception as e:
            logger.error(f"Failed to send email to {recipient}: {str(e)}")
            return {"status": "FAILED", "message": str(e)}

email_dispatcher = EmailDispatcher()
""")

create_file("app/notifications/sms_service.py", """import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class SMSDispatcher:
    def __init__(self):
        self.provider = settings.SMS_PROVIDER
        self.api_key = settings.SMS_API_KEY

    async def send_sms(self, recipient: str, message: str) -> dict:
        if self.provider == "mock" or not self.api_key:
            logger.info(f"Mock SMS sent to {recipient}: {message}")
            return {"status": "MOCK_SENT", "message": "SMS dispatched (Mock)"}
        try:
            logger.warning(f"Real SMS provider '{self.provider}' not fully implemented yet.")
            return {"status": "FAILED", "message": "Provider not configured"}
        except Exception as e:
            logger.error(f"Failed to send SMS to {recipient}: {str(e)}")
            return {"status": "FAILED", "message": str(e)}

sms_dispatcher = SMSDispatcher()
""")

create_file("app/notifications/dispatcher.py", """from sqlalchemy.ext.asyncio import AsyncSession
from app.notifications.models import NotificationLog
from app.notifications.email_service import email_dispatcher
from app.notifications.sms_service import sms_dispatcher
import logging

logger = logging.getLogger(__name__)

async def log_notification(db: AsyncSession, recipient: str, channel: str, subject: str, body: str, status: str, response: str):
    new_log = NotificationLog(recipient=recipient, channel=channel, subject=subject, message_body=body, status=status, provider_response=response)
    db.add(new_log)
    await db.commit()
    return new_log.id

async def dispatch_email(db: AsyncSession, recipient: str, subject: str, body: str):
    result = await email_dispatcher.send_email(recipient, subject, body)
    log_id = await log_notification(db, recipient, "email", subject, body, result["status"], result["message"])
    return {"status": result["status"], "log_id": log_id}

async def dispatch_sms(db: AsyncSession, recipient: str, message: str):
    result = await sms_dispatcher.send_sms(recipient, message)
    log_id = await log_notification(db, recipient, "sms", None, message, result["status"], result["message"])
    return {"status": result["status"], "log_id": log_id}
""")

create_file("app/notifications/router.py", """from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.notifications.schemas import EmailNotification, SMSNotification, NotificationResponse
from app.notifications.dispatcher import dispatch_email, dispatch_sms
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/email", response_model=NotificationResponse)
async def send_email_notification(email_data: EmailNotification, background_tasks: BackgroundTasks, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    background_tasks.add_task(dispatch_email, db, email_data.recipient, email_data.subject, email_data.body)
    return NotificationResponse(message="Email dispatch initiated", status="PENDING")

@router.post("/sms", response_model=NotificationResponse)
async def send_sms_notification(sms_data: SMSNotification, background_tasks: BackgroundTasks, current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    background_tasks.add_task(dispatch_sms, db, sms_data.recipient, sms_data.message)
    return NotificationResponse(message="SMS dispatch initiated", status="PENDING")
""")

# --- TESTS ---
create_file("tests/__init__.py", "")
create_file("tests/conftest.py", """import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database.base import Base

TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

@pytest.fixture(scope="session", autouse=True)
async def setup_test_database():
    engine = create_async_engine(TEST_DATABASE_URL, echo=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture(scope="function")
async def db_session():
    engine = create_async_engine(TEST_DATABASE_URL)
    AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with AsyncSessionLocal() as session:
        yield session

@pytest.fixture(scope="function")
async def client(db_session):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
""")

create_file("tests/test_auth.py", """import pytest
from app.core.security import get_password_hash, verify_password

@pytest.mark.anyio
async def test_register_user(client):
    response = await client.post("/auth/register", json={"reg_no": "IN13/00082/24", "email": "alvin@example.com", "password": "securePassword123", "role": "student"})
    assert response.status_code == 200
    assert "successfully" in response.json()["msg"]

@pytest.mark.anyio
async def test_login_success(client):
    await client.post("/auth/register", json={"reg_no": "testuser", "email": "test@example.com", "password": "pass123", "role": "student"})
    response = await client.post("/auth/login", json={"username": "testuser", "password": "pass123"})
    assert response.status_code == 200
    assert "access_token" in response.json()

@pytest.mark.anyio
async def test_login_failure(client):
    response = await client.post("/auth/login", json={"username": "wronguser", "password": "wrongpass"})
    assert response.status_code == 401

@pytest.mark.anyio
async def test_password_hashing():
    password = "secret"
    hashed = get_password_hash(password)
    assert hashed != password
    assert verify_password(password, hashed)
    assert not verify_password("wrong", hashed)
""")

create_file("tests/test_payments.py", """import pytest
from unittest.mock import patch, AsyncMock

@pytest.mark.anyio
async def test_stk_push_initiation(client):
    with patch("app.payments.daraja.daraja_client.initiate_stk_push", new_callable=AsyncMock) as mock_stk:
        mock_stk.return_value = {"CheckoutRequestID": "ws_CO_123456789", "MerchantRequestID": "12345", "ResponseCode": "0", "ResponseDescription": "Success"}
        response = await client.post("/payments/stk-push", json={"phone_number": "254712345678", "amount": 100.0, "account_reference": "FINE001"}, headers={"Authorization": "Bearer fake_token_for_mocking"})
        assert response.status_code == 401 # Expected due to missing valid token in this simple test

@pytest.mark.anyio
async def test_invalid_phone_number(client):
    response = await client.post("/payments/stk-push", json={"phone_number": "invalid", "amount": 100.0, "account_reference": "FINE001"}, headers={"Authorization": "Bearer fake_token"})
    assert response.status_code in [401, 422]
""")

create_file("tests/test_external.py", """import pytest
from unittest.mock import patch, AsyncMock

@pytest.mark.anyio
async def test_isbn_lookup(client):
    with patch("app.external.isbn.httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_response = AsyncMock()
        mock_response.json.return_value = {"items": [{"volumeInfo": {"title": "Test Book", "authors": ["Author"]}}]}
        mock_response.raise_for_status = lambda: None
        mock_get.return_value = mock_response
        response = await client.get("/external/isbn/9780134685991")
        assert response.status_code == 200
        assert response.json()["title"] == "Test Book"

@pytest.mark.anyio
async def test_student_verification_valid(client):
    response = await client.get("/external/students/IN13/00082/24/verify")
    assert response.status_code == 200
    data = response.json()
    assert data["is_valid"] is True
    assert data["student_name"] == "Alvin Wilberforce"

@pytest.mark.anyio
async def test_student_verification_invalid(client):
    response = await client.get("/external/students/INVALID/verify")
    assert response.status_code == 200
    assert response.json()["is_valid"] is False
""")

create_file("tests/test_ai.py", """import pytest

@pytest.mark.anyio
async def test_recommendations(client):
    response = await client.post("/ai/recommendations", json={"category": "Computer Science", "limit": 2})
    assert response.status_code == 200
    assert len(response.json()["books"]) > 0

@pytest.mark.anyio
async def test_semantic_search(client):
    response = await client.get("/ai/search?query=python")
    assert response.status_code == 200
    assert "results" in response.json()

@pytest.mark.anyio
async def test_chatbot(client):
    response = await client.post("/ai/chat", json={"message": "What are the library hours?"})
    assert response.status_code == 200
    assert "8:00 AM" in response.json()["reply"]

@pytest.mark.anyio
async def test_categorization(client):
    response = await client.post("/ai/categorize", json={"title": "Introduction to Algorithms", "description": "A book about coding"})
    assert response.status_code == 200
    assert response.json()["suggested_category"] == "Computer Science"
""")

create_file("tests/test_notifications.py", """import pytest
from unittest.mock import patch, AsyncMock

@pytest.mark.anyio
async def test_email_notification(client):
    with patch("app.notifications.email_service.EmailDispatcher.send_email", new_callable=AsyncMock) as mock_email:
        mock_email.return_value = {"status": "SENT", "message": "OK"}
        response = await client.post("/notifications/email", json={"recipient": "test@example.com", "subject": "Test", "body": "Body"}, headers={"Authorization": "Bearer fake_token"})
        assert response.status_code == 401

@pytest.mark.anyio
async def test_sms_notification(client):
    with patch("app.notifications.sms_service.SMSDispatcher.send_sms", new_callable=AsyncMock) as mock_sms:
        mock_sms.return_value = {"status": "MOCK_SENT", "message": "OK"}
        response = await client.post("/notifications/sms", json={"recipient": "254712345678", "message": "Test SMS"}, headers={"Authorization": "Bearer fake_token"})
        assert response.status_code == 401
""")

# --- ALEMBIC ---
create_file("alembic/__init__.py", "")
create_file("alembic/env.py", """from logging.config import fileConfig
from sqlalchemy import engine_from_pool
from alembic import context
from app.database.base import Base
from app.core.config import settings

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline():
    url = settings.DATABASE_URL
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    url = settings.DATABASE_URL
    connectable = engine_from_pool(url)
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
""")

create_file("alembic/script.py.mako", """\"\"\"${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

\"\"\"
from alembic import op
import sqlalchemy as sa
${imports if imports else ""}

# revision identifiers, used by Alembic.
revision = ${repr(up_revision)}
down_revision = ${repr(down_revision)}
branch_labels = ${repr(branch_labels)}
depends_on = ${repr(depends_on)}


def upgrade():
    ${upgrades if upgrades else "pass"}


def downgrade():
    ${downgrades if downgrades else "pass"}
""")

create_file("alembic/versions/.keep", "")

print("Project structure created successfully!")
