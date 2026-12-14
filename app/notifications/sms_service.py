import logging
from app.core.config import settings
logger = logging.getLogger(__name__)
class SMSDispatcher:
    def __init__(self):
        self.provider = settings.SMS_PROVIDER; self.api_key = settings.SMS_API_KEY
    async def send_sms(self, to: str, msg: str) -> dict:
        if self.provider == "mock" or not self.api_key:
            logger.info(f"Mock SMS to {to}: {msg}"); return {"status": "MOCK_SENT", "message": "Mock"}
        logger.warning(f"Real SMS provider '{self.provider}' not implemented"); return {"status": "FAILED", "message": "Not configured"}
sms_dispatcher = SMSDispatcher()
