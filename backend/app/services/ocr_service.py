from PIL import Image
import pytesseract
import os

def ocr_extract_text(image_path: str) -> str:
    # simple OCR wrapper; production: call azure/google or custom model
    try:
        text = pytesseract.image_to_string(Image.open(image_path), lang='vie+eng')
        return text
    except Exception as e:
        return ""
