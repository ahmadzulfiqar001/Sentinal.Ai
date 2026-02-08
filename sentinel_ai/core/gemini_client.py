import google.generativeai as genai
import logging
import time
from typing import Optional, Any
from PIL import Image
import os
from .prompts import SYSTEM_PROMPT
from .schemas import RESPONSE_SCHEMA

logger = logging.getLogger(__name__)

class GeminiClient:
    """Client for Google Gemini AI multimodal analysis."""
    
    # Model fallback order (when quota is hit, try next model)
    FALLBACK_MODELS = ["gemini-2.0-flash-lite", "gemini-flash-latest", "gemini-2.0-flash"]
    
    def __init__(self, api_key: str, model: str = "gemini-2.0-flash-lite"):
        if not api_key:
            raise ValueError("API Key is required for Gemini client")
        
        genai.configure(api_key=api_key)
        
        # Use Gemini 1.5 Flash as default (more generous free tier)
        self.model = genai.GenerativeModel(
            model,
            system_instruction=SYSTEM_PROMPT,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                response_schema=RESPONSE_SCHEMA
            )
        )
        self.model_name = model
        self.api_key = api_key

    def analyze_risk(
        self, 
        text_input: str, 
        image: Optional[Image.Image] = None, 
        audio_summary: Optional[str] = None,
        retry_count: int = 0
    ) -> str:
        """
        Sends multimodal data to Gemini for comprehensive risk analysis.
        Includes retry logic for rate limit errors.
        """
        inputs = []
        
        # Construct the analysis prompt
        prompt_parts = []
        prompt_parts.append("ANALYZE THE FOLLOWING OPERATIONAL CONTEXT FOR RISK ASSESSMENT:")
        
        if text_input:
            prompt_parts.append(f"\n📋 REPORT/SENSOR LOG:\n{text_input}")
            
        if audio_summary:
            prompt_parts.append(f"\n🔊 AUDIO ANALYSIS:\n{audio_summary}")
            
        if image:
            prompt_parts.append("\n📷 VISUAL FEED: Analyze the attached image for threats, anomalies, or safety concerns.")
            inputs.append(image)
        
        # Combine text parts
        full_text_prompt = "\n".join(prompt_parts)
        inputs.append(full_text_prompt)
        
        try:
            response = self.model.generate_content(inputs)
            return response.text
        except Exception as e:
            error_str = str(e)
            
            # Handle rate limit errors with retry
            if "429" in error_str or "quota" in error_str.lower():
                if retry_count < 2:
                    # Wait and retry with backoff
                    wait_time = (retry_count + 1) * 2
                    logger.warning(f"Rate limit hit, waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                    return self.analyze_risk(text_input, image, audio_summary, retry_count + 1)
                else:
                    raise Exception(
                        "API quota exceeded. Please wait a few minutes and try again, "
                        "or get a new API key from https://aistudio.google.com"
                    )
            
            logger.error(f"Gemini API Error: {e}")
            raise e
    
    def test_connection(self) -> tuple[bool, str]:
        """Test if the API connection is working."""
        try:
            # Use a simple text model for testing
            test_model = genai.GenerativeModel('gemini-1.5-flash')
            response = test_model.generate_content("Respond with just: OK")
            return True, "Connection successful"
        except Exception as e:
            return False, str(e)
