import pytest
@pytest.mark.anyio
async def test_recommendations(client):
    r = await client.post("/ai/recommendations", json={"category": "Computer Science", "limit": 2}); assert r.status_code == 200 and len(r.json()["books"]) > 0
@pytest.mark.anyio
async def test_search(client):
    r = await client.get("/ai/search?query=python"); assert r.status_code == 200 and "results" in r.json()
@pytest.mark.anyio
async def test_chat(client):
    r = await client.post("/ai/chat", json={"message": "library hours"}); assert r.status_code == 200 and "8AM" in r.json()["reply"]
@pytest.mark.anyio
async def test_categorize(client):
    r = await client.post("/ai/categorize", json={"title": "Intro to Algorithms", "description": "coding"}); assert r.status_code == 200 and r.json()["suggested_category"] == "Computer Science"
