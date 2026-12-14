from sqlalchemy.ext.asyncio import AsyncSession
from app.notifications.models import NotificationLog
from app.notifications.email_service import email_dispatcher
from app.notifications.sms_service import sms_dispatcher
import logging
logger = logging.getLogger(__name__)
async def log_notification(db: AsyncSession, recip: str, chan: str, subj: str, body: str, stat: str, resp: str):
    nl = NotificationLog(recipient=recip, channel=chan, subject=subj, message_body=body, status=stat, provider_response=resp)
    db.add(nl); await db.commit(); return nl.id
async def dispatch_email(db: AsyncSession, to: str, subj: str, body: str):
    r = await email_dispatcher.send_email(to, subj, body); lid = await log_notification(db, to, "email", subj, body, r["status"], r["message"]); return {"status": r["status"], "log_id": lid}
async def dispatch_sms(db: AsyncSession, to: str, msg: str):
    r = await sms_dispatcher.send_sms(to, msg); lid = await log_notification(db, to, "sms", None, msg, r["status"], r["message"]); return {"status": r["status"], "log_id": lid}
