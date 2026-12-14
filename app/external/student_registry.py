import logging
from app.core.config import settings
from app.external.schemas import StudentVerificationResponse
logger = logging.getLogger(__name__)
MOCK_STUDENTS = {"IN13/00082/24": {"name": "Alvin Wilberforce", "status": "Active"}, "IN13/00001/24": {"name": "Jane Doe", "status": "Active"}}

async def verify_student(reg_no: str) -> StudentVerificationResponse:
    if settings.STUDENT_REGISTRY_MODE == "mock":
        s = MOCK_STUDENTS.get(reg_no)
        if s: return StudentVerificationResponse(reg_no=reg_no, is_valid=True, student_name=s["name"], status=s["status"], message="Verified (Mock)")
        return StudentVerificationResponse(reg_no=reg_no, is_valid=False, message="Not found (Mock)")
    return StudentVerificationResponse(reg_no=reg_no, is_valid=False, message="Registry unavailable")
