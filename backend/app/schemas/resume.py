from pydantic import BaseModel
from typing import Optional, Dict, Any, List

class ParsedInfo(BaseModel):
    name: Optional[str] = ""
    email: Optional[str] = ""
    phone: Optional[str] = ""
    links: Optional[Dict[str, str]] = {}
    education: Optional[List[Dict[str, Any]]] = []

class ResumeResponse(BaseModel):
    id: str
    user_id: str
    original_filename: str
    stored_filename: str
    file_type: str
    file_size: int
    upload_date: str
    processing_status: str
    ocr_used: bool
    parsed_info: ParsedInfo
    extracted_text_preview: str

class ResumeDeleteResponse(BaseModel):
    message: str
