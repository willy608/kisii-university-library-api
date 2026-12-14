from sqlalchemy import Column, Integer, String, Float, DateTime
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
