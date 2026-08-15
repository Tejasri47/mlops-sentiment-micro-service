from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = FastAPI(title="DevOps ML Microservice")

# 1. Train a tiny, fast model directly in memory
train_texts = ["great service excellent", "bad horrible terrible", "love it wonderful", "hate it worst"]
train_labels = [1, 0, 1, 0] # 1 = Positive, 0 = Negative

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(train_texts)
model = MultinomialNB()
model.fit(X, train_labels)

class TextPayload(BaseModel):
    text: str

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "ML Sentiment API"}

@app.post("/predict")
def predict(payload: TextPayload):
    vec = vectorizer.transform([payload.text])
    pred = model.predict(vec)[0]
    sentiment = "Positive" if pred == 1 else "Negative"
    return {"text": payload.text, "sentiment": sentiment}
