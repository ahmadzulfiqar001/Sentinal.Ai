import re

class SafetyLayer:
    BLOCK_KEYWORDS = [
        "bomb", "kill", "murder", "assassinate", "terrorist", 
        "attack planning", "hack", "steal"
    ]

    @staticmethod
    def validate_request(text: str) -> (bool, str):
        """
        Screen requests for harmful intent or policy violations.
        """
        if not text:
            return True, ""
            
        text_lower = text.lower()
        for word in SafetyLayer.BLOCK_KEYWORDS:
            if word in text_lower:
                return False, f"Input contains restricted terminology: '{word}'"
        
        return True, ""
        
    @staticmethod
    def sanitize_output(prediction: str) -> str:
        # Simple placeholder for output sanitization
        return prediction
