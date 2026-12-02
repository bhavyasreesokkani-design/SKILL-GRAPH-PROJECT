import os
import re
import uuid
import logging
from typing import Tuple, Dict, Any
import pymupdf as fitz  # PyMuPDF
import docx
from pdf2image import convert_from_path
import pytesseract
from app.core.config import settings

logger = logging.getLogger("skillgraph.doc_processor")

# Configure tesseract executable path if configured
if os.path.exists(settings.TESSERACT_CMD):
    pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_CMD

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".doc"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

def validate_file(filename: str, file_size: int) -> Tuple[bool, str]:
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file extension '{ext}'. Only PDF and DOCX files are supported."
    if file_size > MAX_FILE_SIZE:
        return False, f"File size exceeds maximum allowed limit of 10MB."
    if file_size == 0:
        return False, "Uploaded file is empty."
    return True, ""

def sanitize_filename(filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()
    unique_id = uuid.uuid4().hex[:12]
    return f"resume_{unique_id}{ext}"

def clean_text(text: str) -> str:
    if not text:
        return ""
    # Normalize line breaks and spaces
    text = re.sub(r'\r\n|\r', '\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def extract_text_from_pdf_pymupdf(file_path: str) -> str:
    extracted_text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            page_text = page.get_text("text")
            if page_text:
                extracted_text += page_text + "\n"
        doc.close()
    except Exception as e:
        logger.warning(f"PyMuPDF extraction error: {e}")
    return extracted_text.strip()

def extract_text_from_pdf_ocr(file_path: str) -> str:
    extracted_text = ""
    try:
        # Convert pages to images
        images = convert_from_path(file_path)
        for img in images:
            page_text = pytesseract.image_to_string(img)
            if page_text:
                extracted_text += page_text + "\n"
        logger.info(f"OCR successfully extracted text from image PDF")
    except Exception as e:
        logger.warning(f"OCR extraction failed or Tesseract is not available: {e}")
    return extracted_text.strip()

def extract_text_from_docx(file_path: str) -> str:
    extracted_text = ""
    try:
        doc = docx.Document(file_path)
        # Extract paragraph text
        for p in doc.paragraphs:
            if p.text:
                extracted_text += p.text + "\n"
        # Extract table text
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_text:
                    extracted_text += " | ".join(row_text) + "\n"
    except Exception as e:
        logger.warning(f"DOCX text extraction error: {e}")
    return extracted_text.strip()

def process_document(file_path: str, filename: str) -> Dict[str, Any]:
    ext = os.path.splitext(filename)[1].lower()
    extracted_text = ""
    ocr_used = False
    
    if ext == ".pdf":
        # 1. Try PyMuPDF normal text extraction
        extracted_text = extract_text_from_pdf_pymupdf(file_path)
        
        # 2. Check quality: if empty or very short (< 50 chars), fallback to OCR
        if len(extracted_text.strip()) < 50:
            logger.info("PDF text empty or too short. Falling back to Tesseract OCR...")
            ocr_text = extract_text_from_pdf_ocr(file_path)
            if len(ocr_text.strip()) > len(extracted_text.strip()):
                extracted_text = ocr_text
                ocr_used = True
                
    elif ext in [".docx", ".doc"]:
        extracted_text = extract_text_from_docx(file_path)
        
    cleaned = clean_text(extracted_text)
    
    if not cleaned:
        return {
            "success": False,
            "text": "",
            "ocr_used": ocr_used,
            "error": "Could not extract readable text from document. Ensure the document is not password protected or corrupted."
        }
        
    return {
        "success": True,
        "text": cleaned,
        "ocr_used": ocr_used,
        "error": None
    }
