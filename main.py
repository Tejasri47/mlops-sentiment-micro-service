import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Sentiment API")
model = joblib.load("model.joblib")


class TextPayload(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.get("/")
def health_check():
    return {"status": "healthy", "service": "ML Sentiment API"}


@app.post("/predict")
def predict(payload: TextPayload):
    probs = model.predict_proba([payload.text])[0]
    best = probs.argmax()
    return {
        "text": payload.text,
        "sentiment": str(model.classes_[best]),
        "confidence": round(float(probs[best]), 3),
    }
