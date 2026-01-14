from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from decision_engine import make_decision
import os

app = FastAPI(title="AI Decision Engine")

# Applicant model
class Applicant(BaseModel):
    income: float
    credit_score: float
    loan_amount: float

# Root URL → redirect to UI
@app.get("/")
def root():
    if os.path.isdir("static"):
        return RedirectResponse(url="/ui")
    return {"message": "AI Decision Engine API is live"}

# API endpoint
@app.post("/decision")
def decision_endpoint(applicant: Applicant):
    return make_decision(applicant.dict())

# Mount static folder
if os.path.isdir("static"):
    app.mount("/ui", StaticFiles(directory="static", html=True), name="static")
