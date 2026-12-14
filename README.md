# Kisii University Library Management System API
**Developer:** Alvin Wilberforce  
**Registration Number:** IN13/00082/24  
**Course:** COMP 330  

## Project Overview
FastAPI backend for Kisii University Library Management System. Implements Authentication, M-Pesa Payments, External Integrations, AI Features, and Notifications.

## Technology Stack
- FastAPI, SQLAlchemy 2.x (Async), PostgreSQL/SQLite
- OAuth2/JWT, Safaricom Daraja, Local AI Algorithms

## Installation & Setup
1. `python -m venv venv`
2. `source venv/bin/activate` (Windows: `venv\Scripts\activate`)
3. `pip install -r requirements.txt`
4. `cp .env.example .env`
5. `alembic upgrade head`
6. `uvicorn app.main:app --reload`

## API Documentation
- Swagger UI: http://127.0.0.1:8000/docs
