from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
import time
from .core.config import settings, validate_config
from .core.schemas import AnalysisRequest, RiskAnalysisResponse, SystemStatus
from .core.gemini_client import GeminiClient
from .core.risk_engine import RiskEngine
from .core.safety import SafetyLayer

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup validation
@app.on_event("startup")
async def startup_event():
    valid, msg = validate_config()
    if not valid:
        print(f"CRITICAL CONFIG ERROR: {msg}")

@app.get(f"{settings.API_V1_STR}/status", response_model=SystemStatus)
async def get_status():
    valid, _ = validate_config()
    return {
        "api_connected": valid,
        "model_active": True,
        "latency_ms": 120, # Mock latency
        "version": settings.VERSION
    }

@app.post(f"{settings.API_V1_STR}/analyze", response_model=RiskAnalysisResponse)
async def analyze_risk(request: AnalysisRequest):
    # 1. Safety Check
    is_safe, safety_msg = SafetyLayer.validate_request(request.text_input)
    if not is_safe:
        raise HTTPException(status_code=400, detail=safety_msg)

    # 2. Key Check
    if not settings.GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="Gemini API Key missing in backend.")

    try:
        # 3. Process with Gemini
        client = GeminiClient()
        raw_result = client.analyze(
            text=request.text_input,
            image_b64=request.image_base64,
            audio=request.audio_summary
        )

        # 4. Normalize and Return
        normalized = RiskEngine.normalize_response(raw_result)
        return normalized

    except Exception as e:
        print(f"Analysis Pipeline Error: {e}")
        return RiskEngine.get_fallback()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
