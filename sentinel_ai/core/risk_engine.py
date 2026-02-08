import json
import logging
from typing import Dict, Any
from .schemas import SentinelResponse

logger = logging.getLogger(__name__)

class RiskEngine:
    @staticmethod
    def process_response(raw_response_text: str) -> Dict[str, Any]:
        """
        Parses and sanitizes the JSON response from Gemini.
        """
        try:
            # Attempt to locate JSON frame if extra text is present
            start_idx = raw_response_text.find('{')
            end_idx = raw_response_text.rfind('}')
            
            if start_idx == -1 or end_idx == -1:
                raise ValueError("No JSON object found in response")
                
            json_str = raw_response_text[start_idx : end_idx + 1]
            data = json.loads(json_str)
            
            return RiskEngine._sanitize_output(data)
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON Decode Error: {e}")
            return RiskEngine._get_fallback_response("Error decoding model response.")
        except Exception as e:
            logger.error(f"Processing Error: {e}")
            return RiskEngine._get_fallback_response(f"Processing error: {str(e)}")

    @staticmethod
    def _sanitize_output(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Ensures all keys exist and values are within ranges.
        """
        # Clamp confidence
        conf = data.get("confidence", 0)
        try:
            data["confidence"] = max(0, min(100, float(conf)))
        except:
            data["confidence"] = 0.0

        # Normalize Risk Level
        valid_risk_levels = ["Low", "Medium", "High", "Critical"]
        if data.get("risk_level") not in valid_risk_levels:
            data["risk_level"] = "Medium" # Default to caution
            
        # Ensure lists are lists
        for list_key in ["recommended_actions", "monitoring_mode", "data_gaps"]:
            if not isinstance(data.get(list_key), list):
                data[list_key] = []
                
        return data

    @staticmethod
    def _get_fallback_response(reason: str) -> Dict[str, Any]:
        return {
            "situation_summary": "System unable to process inputs definitively.",
            "risk_level": "Medium",
            "confidence": 0.0,
            "prediction": "Unknown. Manual assessment required.",
            "reasoning": f"Automated analysis failed: {reason}",
            "recommended_actions": ["Switch to manual monitoring", "Check system logs"],
            "monitoring_mode": ["System Health"],
            "data_gaps": ["Analysis pipeline failure"]
        }
