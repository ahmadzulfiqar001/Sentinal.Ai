import google.generativeai as genai
import logging
from typing import Optional, Any
from PIL import Image
import base64
import io
import json
from .config import settings
from .prompt_engine import PromptEngine

logger = logging.getLogger(__name__)

class GeminiClient:
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found")
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            settings.GEMINI_MODEL,
            system_instruction=PromptEngine.SYSTEM_PROMPT
        )

    def analyze(self, text: Optional[str], image_b64: Optional[str], audio: Optional[str]) -> dict:
        inputs = []
        
        if image_b64:
            try:
                # Decode base64 to PIL Image
                image_data = base64.b64decode(image_b64)
                img = Image.open(io.BytesIO(image_data))
                inputs.append(img)
            except Exception as e:
                logger.error(f"Image decode error: {e}")

        # Construct textual part
        prompt = PromptEngine.get_analysis_prompt(text, audio)
        inputs.append(prompt)

        try:
            response = self.model.generate_content(
                inputs,
                generation_config=genai.GenerationConfig(
                    response_mime_type="application/json"
                )
            )
            return json.loads(response.text)
        except Exception as e:
            logger.error(f"Gemini API Error: {e}")
            raise e
