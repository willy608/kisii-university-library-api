from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.payments.models import PaymentTransaction
from app.payments.daraja import daraja_client
from app.core.config import settings
import logging
logger = logging.getLogger(__name__)

async def initiate_payment(db: AsyncSession, phone: str, amount: float, ref: str) -> dict:
    if not phone.startswith("254") or len(phone) != 12: raise ValueError("Invalid phone format")
    try:
        res = await daraja_client.stk_push(phone, amount, ref, settings.MPESA_CALLBACK_URL)
        txn = PaymentTransaction(checkout_request_id=res["CheckoutRequestID"], merchant_request_id=res.get("MerchantRequestID"), phone_number=phone, amount=amount, account_reference=ref, status="PENDING")
        db.add(txn); await db.commit()
        return {"message": "STK Push sent", "checkout_request_id": res["CheckoutRequestID"], "status": "PENDING"}
    except Exception as e:
        logger.error(f"STK Push failed: {e}"); raise

async def process_callback(db: AsyncSession, data: dict):
    cb = data.get("Body", {}).get("stkCallback", {})
    cid = cb.get("CheckoutRequestID"); code = cb.get("ResultCode")
    res = await db.execute(select(PaymentTransaction).where(PaymentTransaction.checkout_request_id == cid))
    txn = res.scalar_one_or_none()
    if not txn: return
    if code == 0:
        meta = cb.get("CallbackMetadata", {}).get("Item", [])
        txn.status = "SUCCESS"
        txn.mpesa_receipt_number = next((i["Value"] for i in meta if i["Name"] == "MpesaReceiptNumber"), None)
        txn.transaction_date = next((i["Value"] for i in meta if i["Name"] == "TransactionDate"), None)
    else:
        txn.status = "FAILED"
    await db.commit(); logger.info(f"Txn {cid} -> {txn.status}")
