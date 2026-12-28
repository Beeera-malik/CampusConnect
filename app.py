from pathlib import Path
from datetime import date, time
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="CampusConnect API", version="2.0.0")
BASE = Path(__file__).resolve().parent

class EventInput(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    date: date
    time: time
    venue: str = Field(min_length=2, max_length=100)
    capacity: int = Field(ge=1, le=10000)

@app.get("/")
def home():
    return FileResponse(BASE / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "CampusConnect", "version": "2.0.0"}

@app.post("/api/validate-event")
def validate_event(event: EventInput):
    if event.date < date.today():
        raise HTTPException(
            status_code=400,
            detail="This date has already passed. Please select today or a future date."
        )
    return {"valid": True, "message": "Event details passed server-side validation."}
