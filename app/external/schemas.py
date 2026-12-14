from pydantic import BaseModel
from typing import Optional, List
class ISBNLookupResponse(BaseModel):
    isbn: str; title: Optional[str] = None; authors: Optional[List[str]] = None
    publisher: Optional[str] = None; published_date: Optional[str] = None
    description: Optional[str] = None; categories: Optional[List[str]] = None
    image_url: Optional[str] = None; source: str = "Google Books API"
class StudentVerificationResponse(BaseModel):
    reg_no: str; is_valid: bool; student_name: Optional[str] = None
    status: Optional[str] = None; message: str
