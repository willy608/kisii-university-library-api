from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from app.database.base import Base
class NotificationLog(Base):
    __tablename__ = "notification_logs"
    id = Column(Integer, primary_key=True, index=True)
    recipient = Column(String, nullable=False); channel = Column(String, nullable=False)
    subject = Column(String, nullable=True); message_body = Column(Text, nullable=False)
    status = Column(String, default="PENDING"); provider_response = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow); updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    retry_count = Column(Integer, default=0)
