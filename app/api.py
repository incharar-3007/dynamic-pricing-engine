from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os

app = FastAPI()

# -----------------------------
# SAFE PROJECT ROOT DETECTION
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# -----------------------------
# FIXED MODEL PATH (YOUR CASE)
# -----------------------------
MODEL_PATH = os.path.join(
    PROJECT_ROOT,
    "notebooks",
    "models",
    "pricing_model.pkl"
)

# Debug (optional but helpful)
print("MODEL PATH:", MODEL_PATH)
print("EXISTS:", os.path.exists(MODEL_PATH))

# Load model
model = joblib.load(MODEL_PATH)


# -----------------------------
# REQUEST SCHEMA
# -----------------------------
class PricingRequest(BaseModel):
    sales: float
    inventory: float


# -----------------------------
# API ENDPOINT
# -----------------------------
@app.post("/predict")
def predict(request: PricingRequest):
    input_data = [[request.sales, request.inventory]]

    prediction = model.predict(input_data)

    return {
        "recommended_price": float(prediction[0])
    }