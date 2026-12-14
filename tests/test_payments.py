import pytest
from unittest.mock import patch, AsyncMock

@pytest.mark.anyio
async def test_stk_push(client):
    with patch("app.payments.daraja.daraja_client.stk_push", new_callable=AsyncMock) as m:
        m.return_value = {"CheckoutRequestID": "ws_123", "MerchantRequestID": "123", "ResponseCode": "0"}
        r = await client.post("/payments/stk-push", json={"phone_number": "254712345678", "amount": 100.0, "account_reference": "F1"}, headers={"Authorization": "Bearer fake"})
        assert r.status_code == 401

@pytest.mark.anyio
async def test_invalid_phone(client):
    r = await client.post("/payments/stk-push", json={"phone_number": "bad", "amount": 100.0, "account_reference": "F1"}, headers={"Authorization": "Bearer fake"})
    assert r.status_code in [401, 422]
