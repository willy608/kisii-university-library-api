import pytest
from unittest.mock import patch, AsyncMock
@pytest.mark.anyio
async def test_email(client):
    with patch("app.notifications.email_service.EmailDispatcher.send_email", new_callable=AsyncMock) as m:
        m.return_value = {"status": "SENT", "message": "OK"}
        r = await client.post("/notifications/email", json={"recipient": "t@e.com", "subject": "T", "body": "B"}, headers={"Authorization": "Bearer fake"}); assert r.status_code == 401
@pytest.mark.anyio
async def test_sms(client):
    with patch("app.notifications.sms_service.SMSDispatcher.send_sms", new_callable=AsyncMock) as m:
        m.return_value = {"status": "MOCK_SENT", "message": "OK"}
        r = await client.post("/notifications/sms", json={"recipient": "254712345678", "message": "T"}, headers={"Authorization": "Bearer fake"}); assert r.status_code == 401
