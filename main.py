from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from decision_engine import make_decision

app = FastAPI(title="AI Decision Engine")

# API endpoint FIRST
@app.post("/decision")
def decision_endpoint(applicant: dict):
    return make_decision(applicant)

# UI mounted separately
app.mount("/ui", StaticFiles(directory="static", html=True), name="static")
