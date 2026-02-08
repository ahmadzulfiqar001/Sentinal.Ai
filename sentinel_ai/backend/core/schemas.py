from pydantic import BaseModel, Field
from typing import List, Optional

class AnalysisRequest(BaseModel):
    text_input: Optional[str] = None
    image_base64: Optional[str] = None
    audio_summary: Optional[str] = None
    demo_mode: bool = False

class RiskAnalysisResponse(BaseModel):
    situation_summary: str
    risk_level: str = Field(pattern="^(Low|Medium|High|Critical)$")
    confidence: float
    prediction: str
    reasoning: str
    recommended_actions: List[str]
    monitoring_mode: List[str]
    data_gaps: List[str]

class SystemStatus(BaseModel):
    api_connected: bool
    model_active: bool
    latency_ms: int
    version: str
