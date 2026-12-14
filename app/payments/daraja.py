import httpx, base64, datetime
from app.core.config import settings

class DarajaClient:
    def __init__(self):
        self.key = settings.MPESA_CONSUMER_KEY
        self.secret = settings.MPESA_CONSUMER_SECRET
        self.shortcode = settings.MPESA_SHORTCODE
        self.passkey = settings.MPESA_PASSKEY
        self.base = "https://sandbox.safaricom.co.ke" if settings.MPESA_ENVIRONMENT == "sandbox" else "https://api.safaricom.co.ke"

    async def get_token(self) -> str:
        async with httpx.AsyncClient() as c:
            r = await c.get(f"{self.base}/oauth/v1/generate?grant_type=client_credentials", auth=(self.key, self.secret))
            r.raise_for_status(); return r.json()["access_token"]

    async def stk_push(self, phone: str, amount: float, ref: str, callback: str) -> dict:
        token = await self.get_token()
        ts = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        pwd = base64.b64encode(f"{self.shortcode}{self.passkey}{ts}".encode()).decode()
        async with httpx.AsyncClient() as c:
            r = await c.post(f"{self.base}/mpesa/stkpush/v1/processrequest", json={
                "BusinessShortCode": self.shortcode, "Password": pwd, "Timestamp": ts,
                "TransactionType": "CustomerPayBillOnline", "Amount": int(amount),
                "PartyA": phone, "PartyB": self.shortcode, "PhoneNumber": phone,
                "CallBackURL": callback, "AccountReference": ref, "TransactionDesc": "Library Fine"
            }, headers={"Authorization": f"Bearer {token}"})
            r.raise_for_status(); return r.json()

daraja_client = DarajaClient()
