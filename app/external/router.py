from fastapi import APIRouter, HTTPException, Path
from app.external.isbn import lookup_isbn
from app.external.student_registry import verify_student
from app.external.schemas import ISBNLookupResponse, StudentVerificationResponse

router = APIRouter()

@router.get("/isbn/{isbn}", response_model=ISBNLookupResponse)
async def get_isbn(isbn: str = Path(...)):
    if len(isbn) < 10: raise HTTPException(400, "Invalid ISBN")
    return await lookup_isbn(isbn)

@router.get("/students/{regNo:path}/verify", response_model=StudentVerificationResponse)
async def verify_student_endpoint(regNo: str = Path(...)):
    return await verify_student(regNo)
