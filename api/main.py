from fastapi import FastAPI, HTTPException
import httpx
from schemas import DetectionRequest,DetectionResponse
import os

DETECTOR_URL = os.getenv("DETECTOR_URL", "http://127.0.0.1:8001")
app = FastAPI()

@app.get("/health")
def get_health():
    message = {
    "status": "ok",
    "service": "api"
}
    return message

@app.post("/detect",response_model=DetectionResponse)
def detector(request: DetectionRequest):
    try:
        data = request.model_dump(mode='json')
        response = httpx.post(f"{DETECTOR_URL}/detect",json=data,timeout=5.0)
        response.raise_for_status()
    except httpx.ConnectError:
        raise HTTPException(status_code=503, detail="Service unavailable")
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Detector timeout")
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=502,detail="Detector returned an error")
    except httpx.RequestError:
        raise HTTPException(status_code=502,detail="Detector communication error")
    return response.json()

