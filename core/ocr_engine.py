from functools import lru_cache
from PIL import Image
import numpy as np
import cv2
import easyocr

@lru_cache(maxsize=1)
def get_reader():
    # English OCR; add 'hi' later if you want Hindi support
    return easyocr.Reader(["en"], gpu=False)

def preprocess_for_ocr(pil_img: Image.Image) -> Image.Image:
    img = np.array(pil_img.convert("RGB"))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Light cleanup to improve OCR
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    thr = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

    return Image.fromarray(thr)

def ocr_pil_image(pil_img: Image.Image) -> str:
    reader = get_reader()
    clean = preprocess_for_ocr(pil_img)

    img_np = np.array(clean)
    # paragraph=True groups nearby words into lines
    lines = reader.readtext(img_np, detail=0, paragraph=True)
    return "\n".join([ln.strip() for ln in lines if ln.strip()]).strip()