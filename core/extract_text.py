from io import BytesIO
from typing import Tuple

import pdfplumber
import fitz  # PyMuPDF
from PIL import Image

from core.ocr_engine import ocr_pil_image


def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> Tuple[str, str]:
    """
    Returns (text, method)
    method: 'pdf_text' or 'pdf_ocr'
    """
    # 1) Try normal text extraction (works when PDF has selectable text)
    text_parts = []
    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            t = (page.extract_text() or "").strip()
            if t:
                text_parts.append(t)

    text = "\n\n".join(text_parts).strip()
    if len(text) >= 50:  # threshold; adjust later
        return text, "pdf_text"

    # 2) Fallback to OCR (scanned PDF)
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    ocr_parts = []
    for page in doc:
        pix = page.get_pixmap(dpi=220)  # higher dpi => better OCR (slower)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        page_text = ocr_pil_image(img)
        if page_text:
            ocr_parts.append(page_text)

    ocr_text = "\n\n".join(ocr_parts).strip()
    return ocr_text, "pdf_ocr"


def extract_text_from_image_bytes(img_bytes: bytes) -> Tuple[str, str]:
    pil_img = Image.open(BytesIO(img_bytes)).convert("RGB")
    text = ocr_pil_image(pil_img)
    return text, "image_ocr"


def extract_text_from_upload(uploaded_file) -> Tuple[str, str]:
    """
    uploaded_file is Streamlit UploadedFile.
    Returns (text, method).
    """
    name = (uploaded_file.name or "").lower()
    data = uploaded_file.getvalue()

    if name.endswith(".pdf"):
        return extract_text_from_pdf_bytes(data)

    # assume image
    return extract_text_from_image_bytes(data)