from fastapi import FastAPI
from pydantic import BaseModel
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download pre-trained VADER lexicon model on startup
nltk.download('vader_lexicon')

app = FastAPI(title="DevOps ML Microservice")
sia = SentimentIntensityAnalyzer()

class TextPayload(BaseModel):
    text: str

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "ML Sentiment API"}

@app.post("/predict")
def predict(payload: TextPayload):
    # Get sentiment scores from the pre-trained model
    scores = sia.polarity_scores(payload.text)
    
    # Classify based on compound score threshold
    if scores['compound'] >= 0.05:
        sentiment = "Positive"
    elif scores['compound'] <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    return {
        "text": payload.text, 
        "sentiment": sentiment,
        "confidence_score": scores['compound']
    }
