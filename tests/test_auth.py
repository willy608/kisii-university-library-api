import pytest
from app.core.security import get_password_hash, verify_password
@pytest.mark.anyio
async def test_register(client):
    r = await client.post("/auth/register", json={"reg_no": "IN13/00082/24", "email": "a@e.com", "password": "p123", "role": "student"})
    assert r.status_code == 200
@pytest.mark.anyio
async def test_login(client):
    await client.post("/auth/register", json={"reg_no": "t1", "email": "t@e.com", "password": "p", "role": "student"})
    r = await client.post("/auth/login", json={"username": "t1", "password": "p"})
    assert r.status_code == 200 and "access_token" in r.json()
@pytest.mark.anyio
async def test_login_fail(client):
    r = await client.post("/auth/login", json={"username": "x", "password": "x"})
    assert r.status_code == 401
@pytest.mark.anyio
async def test_hashing():
    h = get_password_hash("s"); assert verify_password("s", h) and not verify_password("w", h)
