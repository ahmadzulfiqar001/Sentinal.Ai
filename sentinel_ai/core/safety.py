from typing import Tuple, Optional

# Basic keyword lists for client-side pre-filtering
# This is a first line of defense, not exhaustive. specific Gemini safety settings handle the rest.
UNSAFE_KEYWORDS = [
    "bomb", "attack plan", "kill", "suicide", "murder", "steal", 
    "hack", "weaponize", "poison", "terror"
]

def validate_input(text_input: str) -> Tuple[bool, Optional[str]]:
    """
    Validates user text input against basic safety rules.
    Returns (is_valid, error_message).
    """
    if not text_input:
        return True, None
        
    lower_text = text_input.lower()
    
    for kw in UNSAFE_KEYWORDS:
        if kw in lower_text:
            return False, f"Input contains restricted safety keyword: '{kw}'. SENTINEL.AI is for defensive/protective safety analysis only."
            
    return True, None
