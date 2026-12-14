import pytest
from unittest.mock import patch, AsyncMock
from app.external.schemas import ISBNLookupResponse

@pytest.mark.anyio
async def test_isbn(client):
    with patch("app.external.router.lookup_isbn", new_callable=AsyncMock) as mock_lookup:
        mock_lookup.return_value = ISBNLookupResponse(
            isbn="9780134685991",
            title="TB",
            authors=["Author"],
            source="Google Books API"
        )
        r = await client.get("/external/isbn/9780134685991")
        assert r.status_code == 200
        assert r.json()["title"] == "TB"

@pytest.mark.anyio
async def test_student_valid(client):
    r = await client.get("/external/students/IN13/00082/24/verify")
    assert r.status_code == 200
    data = r.json()
    assert data["is_valid"] is True
    assert data["student_name"] == "Alvin Wilberforce"

@pytest.mark.anyio
async def test_student_invalid(client):
    r = await client.get("/external/students/BAD/123/verify")
    assert r.status_code == 200
    assert r.json()["is_valid"] is False
