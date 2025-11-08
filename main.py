from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd
import io
from decimal import Decimal, InvalidOperation
import re

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

EMAIL = "24f2004829@ds.study.iitm.ac.in"
EXAM = "tds-2025-05-roe"


def clean_amount(val):
    """Clean messy currency/number strings like '1,234.56', '1617,70', '(123.45)', etc."""
    if pd.isna(val):
        return Decimal("0")
    s = str(val).strip()
    if s == "":
        return Decimal("0")

    # Remove spaces, currency symbols, and other characters
    s = re.sub(r"[^\d,.\-()]", "", s)

    # Handle parentheses as negatives
    neg = s.startswith("(") and s.endswith(")")
    s = s.replace("(", "").replace(")", "")

    # Handle European commas as decimal separators
    if s.count(",") > 0 and s.count(".") == 0:
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")

    try:
        val = Decimal(s)
        return -val if neg else val
    except InvalidOperation:
        return Decimal("0")


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    # Read file bytes
    content = await file.read()
    if not content:
        return JSONResponse(
            {"error": "Empty file", "email": EMAIL, "exam": EXAM}, status_code=400
        )

    # Try to read as CSV (delimiter can vary)
    try:
        df = pd.read_csv(io.StringIO(content.decode("utf-8")), sep=";")
    except Exception:
        try:
            df = pd.read_csv(io.StringIO(content.decode("latin1")), sep=";")
        except Exception:
            return JSONResponse(
                {"error": "Unable to parse CSV", "email": EMAIL, "exam": EXAM},
                status_code=400,
            )

    # Normalize column names (strip and lowercase)
    df.columns = [col.strip().lower() for col in df.columns]

    # Find columns
    if "category" not in df.columns or "amount" not in df.columns:
        return JSONResponse(
            {"error": "Missing required columns", "email": EMAIL, "exam": EXAM},
            status_code=400,
        )

    # Normalize category and amount
    df["category"] = df["category"].astype(str).str.strip().str.lower()
    df["amount"] = df["amount"].apply(clean_amount)

    # Filter for 'food' category
    food_df = df[df["category"].str.contains("food", case=False, na=False)]

    # Compute total
    total = sum(food_df["amount"])

    return JSONResponse(
        {
            "answer": float(round(total, 2)),
            "email": EMAIL,
            "exam": EXAM,
        }
    )
