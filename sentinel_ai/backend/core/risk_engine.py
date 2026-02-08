from typing import Dict, Any

class RiskEngine:
    @staticmethod
    def normalize_response(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Cleans and clamps model output to ensure schema compliance.
        """
        # Clamp confidence
        try:
            conf = float(data.get("confidence", 0))
            data["confidence"] = max(0.0, min(100.0, conf))
        except:
            data["confidence"] = 0.0

        # Enforce Risk Levels
        valid_levels = ["Low", "Medium", "High", "Critical"]
        if data.get("risk_level") not in valid_levels:
            data["risk_level"] = "Medium"

        # Ensure lists
        for key in ["recommended_actions", "monitoring_mode", "data_gaps"]:
            if not isinstance(data.get(key), list):
                data[key] = []
        
        return data

    @staticmethod
    def get_fallback():
        return {
            "situation_summary": "System anomaly detected during analysis pipeline.",
            "risk_level": "Medium",
            "confidence": 0.0,
            "prediction": "Indeterminate. Engage manual surveillance protocols.",
            "reasoning": "Internal analysis engine returned non-compliant data frame.",
            "recommended_actions": ["Restart SENTINEL core", "Initiate manual site check"],
            "monitoring_mode": ["System Health Logs"],
            "data_gaps": ["Logic pipeline failure"]
        }
