# api/ocr.py
from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/api/ocr")
async def process_receipt(request: Request):
    # TODO: Implement Tesseract / OCR processing for expense receipts
    return {"text_extracted": "Sample Data", "amount": 0}
