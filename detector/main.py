from fastapi import FastAPI
from schemas import DetectionRequest, DetectionResponse
from service import detect_anomalies

app = FastAPI()

@app.get("/health")
def get_health():
    message = {
    "status": "ok",
    "service": "detector"
}
    return message

@app.post("/detect", response_model=DetectionResponse)
def detector(request: DetectionRequest):
    return detect_anomalies(request)