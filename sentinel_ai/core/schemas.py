import google.generativeai as genai
from typing import List, TypedDict

# Define the expected output structure using Python types for clarity and potential type checking
class SentinelResponse(TypedDict):
    situation_summary: str
    risk_level: str
    confidence: float
    prediction: str
    reasoning: str
    recommended_actions: List[str]
    monitoring_mode: List[str]
    data_gaps: List[str]

# Gemini Response Schema Configuration
# This is physically passed to the model generation configuration to enforce JSON
RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "situation_summary": {"type": "string"},
        "risk_level": {"type": "string", "enum": ["Low", "Medium", "High", "Critical"]},
        "confidence": {"type": "number"},
        "prediction": {"type": "string"},
        "reasoning": {"type": "string"},
        "recommended_actions": {
            "type": "array",
            "items": {"type": "string"}
        },
        "monitoring_mode": {
            "type": "array",
            "items": {"type": "string"}
        },
        "data_gaps": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": [
        "situation_summary",
        "risk_level",
        "confidence",
        "prediction",
        "reasoning",
        "recommended_actions",
        "monitoring_mode",
        "data_gaps"
    ]
}
