import httpx, logging
from app.core.config import settings
from app.external.schemas import ISBNLookupResponse
logger = logging.getLogger(__name__)

async def lookup_isbn(isbn: str) -> ISBNLookupResponse:
    try:
        async with httpx.AsyncClient(timeout=10) as c:
            r = await c.get(f"{settings.ISBN_PROVIDER_URL}{isbn}"); r.raise_for_status(); d = r.json()
            if not d.get("items"): return ISBNLookupResponse(isbn=isbn, message="No metadata found")
            vi = d["items"][0].get("volumeInfo", {})
            return ISBNLookupResponse(isbn=isbn, title=vi.get("title"), authors=vi.get("authors"), publisher=vi.get("publisher"), published_date=vi.get("publishedDate"), description=vi.get("description"), categories=vi.get("categories"), image_url=vi.get("imageLinks", {}).get("thumbnail"))
    except Exception as e:
        logger.error(f"ISBN lookup error: {e}"); return ISBNLookupResponse(isbn=isbn, message=str(e))
