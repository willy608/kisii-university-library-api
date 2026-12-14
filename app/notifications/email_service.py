import smtplib, logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings
logger = logging.getLogger(__name__)
class EmailDispatcher:
    def __init__(self):
        self.host = settings.SMTP_HOST; self.port = settings.SMTP_PORT
        self.user = settings.SMTP_USERNAME; self.pwd = settings.SMTP_PASSWORD
    async def send_email(self, to: str, subj: str, body: str) -> dict:
        if not self.user or not self.pwd:
            logger.info(f"Mock Email to {to}: {subj}"); return {"status": "MOCK_SENT", "message": "Mock"}
        try:
            msg = MIMEMultipart(); msg['From'] = self.user; msg['To'] = to; msg['Subject'] = subj
            msg.attach(MIMEText(body, 'plain'))
            s = smtplib.SMTP(self.host, self.port); s.starttls(); s.login(self.user, self.pwd)
            s.sendmail(self.user, to, msg.as_string()); s.quit()
            return {"status": "SENT", "message": "Success"}
        except Exception as e:
            logger.error(f"Email fail: {e}"); return {"status": "FAILED", "message": str(e)}
email_dispatcher = EmailDispatcher()
