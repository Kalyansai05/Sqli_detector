
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
from scipy.sparse import hstack
from src.preprocess import normalize_text, features_from_text

ROOT = os.path.dirname(os.path.dirname(__file__))
MODELS_DIR = os.path.join(ROOT, "models")

MODEL_PATH = os.path.join(MODELS_DIR, "model.joblib")
TFIDF_PATH = os.path.join(MODELS_DIR, "tfidf.joblib")
SCALER_PATH = os.path.join(MODELS_DIR, "scaler.joblib")

# Load artifacts
model = joblib.load(MODEL_PATH)
tfidf = joblib.load(TFIDF_PATH)
scaler = joblib.load(SCALER_PATH)

app = FastAPI(title="Simple SQLi Detector")

class PredictIn(BaseModel):
    text: str

@app.get("/")
def root():
    return {"service": "sqli-detector", "status": "ready"}

@app.post("/predict")
def predict(payload: PredictIn):
    s = normalize_text(payload.text)
    x_text = tfidf.transform([s])
    x_num = scaler.transform(features_from_text([s]))
    x = hstack([x_text, x_num])
    pred = model.predict(x)[0]
    prob = None
    if hasattr(model, "predict_proba"):
        try:
            prob = float(model.predict_proba(x).max())
        except Exception:
            prob = None
    return {"label": pred, "score": prob, "input": payload.text}
