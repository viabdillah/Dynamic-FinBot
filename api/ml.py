# api/ml.py
from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/api/ml")
async def categorize_expense(request: Request):
    # TODO: Implement Machine Learning categorization (scikit-learn/pandas)
    return {"category": "Food & Beverage", "confidence": 0.95}
