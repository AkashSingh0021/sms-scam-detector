import re
from pathlib import Path

import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from link_check import check_url

BASE = Path(__file__).parent

app = FastAPI(title="SMS Scam Detector")
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

model = joblib.load(BASE / "model.pkl")
SCAM = list(model.classes_).index("scam")


class Message(BaseModel):
    text: str


@app.post("/check")
def check(msg: Message):
    score = float(model.predict_proba([msg.text])[0][SCAM])
    links = re.findall(r"(?:https?://|www\.|bit\.ly/)\S+", msg.text)
    reasons = [r for link in links for r in check_url(link)]
    if reasons:
        score = max(score, 0.5)
    if len(reasons) >= 2:
        score = max(score, 0.75)
    result = "SCAM" if score >= 0.7 else "SUSPICIOUS" if score >= 0.4 else "SAFE"
    return {"result": result, "score": round(score * 100), "reasons": reasons}


@app.get("/")
def home():
    return FileResponse(BASE / "frontend" / "index.html")