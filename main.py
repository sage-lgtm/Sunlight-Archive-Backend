from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json
import os
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FEEDBACK_FILE = "feedback.json"


class FeedbackRequest(BaseModel):
    name: Optional[str] = ""
    email: Optional[str] = ""
    type: Optional[str] = "other"
    message: str


@app.get("/")
def root():
    return {"status": "success"}


@app.post("/submit_feedback")
def submit_feedback(body: FeedbackRequest):
    if not body.message.strip():
        return {"status": "error", "detail": "Message is required."}

    entry = {
        "name": body.name,
        "email": body.email,
        "type": body.type,
        "message": body.message,
        "submitted_at": datetime.utcnow().isoformat(),
    }

    entries = []
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, "r") as f:
            entries = json.load(f)
    entries.append(entry)
    with open(FEEDBACK_FILE, "w") as f:
        json.dump(entries, f, indent=2)

    return {"status": "success"}
