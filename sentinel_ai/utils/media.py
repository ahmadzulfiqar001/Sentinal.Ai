import logging
import io
from typing import Optional, Tuple
from PIL import Image
import numpy as np

# Try importing sound libraries, handle failure gracefully
try:
    import sounddevice as sd
    from scipy.io.wavfile import write
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

logger = logging.getLogger(__name__)

class MediaProcessor:
    @staticmethod
    def process_image(uploaded_file) -> Optional[Image.Image]:
        """
        Converts Streamlit UploadedFile to PIL Image.
        """
        if uploaded_file is None:
            return None
        try:
            image = Image.open(uploaded_file)
            return image
        except Exception as e:
            logger.error(f"Image processing error: {e}")
            return None

    @staticmethod
    def format_audio_input(audio_file=None, audio_text_fallback=None) -> str:
        """
        Returns a string summary of the audio input for the prompt.
        If we had a real audio classifier, we'd run it here.
        For this hackathon scope, we either accept a file and say 'Audio file provided' 
        (Gemini 1.5 Pro can actually listen to audio, but streamlining to text description/summary 
        or raw file upload is complex in stream without intermediate storage). 
        
        The prompt asked for: "Ingests audio input ... OR a simulated sound classifier result".
        To keep it simple and reliable:
        1. If text fallback is provided, use that.
        2. If audio file is provided, we *could* upload it to Gemini API directly if using File API,
           but for now let's stick to the text description or a placeholder if file is present.
           "Audio clip captured (Duration: X sec)".
        """
        if audio_text_fallback:
            return f"Detected events: {audio_text_fallback}"
        
        if audio_file:
            return "Audio clip loaded (Analysis delegate to vision/text context or future expansion)."
            
        return "No significant audio detected."

    @staticmethod
    def generate_scenario_image(text: str) -> Image.Image:
        """
        Generates a professional CCTV-style placeholder for simulation.
        """
        from PIL import ImageDraw, ImageFont, ImageEnhance
        import datetime
        
        # Create a dark, slightly blue-tinted background
        img = Image.new('RGB', (800, 600), color = (10, 15, 20))
        d = ImageDraw.Draw(img)
        
        # Draw some "grid" lines for a technical look
        for i in range(0, 800, 40):
            d.line([(i, 0), (i, 600)], fill=(20, 30, 40), width=1)
        for i in range(0, 600, 40):
            d.line([(0, i), (800, i)], fill=(20, 30, 40), width=1)

        # Draw "Scanlines"
        for i in range(0, 600, 4):
            d.line([(0, i), (800, i)], fill=(0, 0, 0, 50), width=1)
             
        # Content Box
        d.rectangle([50, 450, 750, 550], fill=(0, 0, 0, 150), outline=(0, 240, 255), width=2)
        d.text((70, 470), f"SIGNAL SOURCE: CCTV_SQUAD_CONF_0{np.random.randint(1,9)}", fill=(0, 240, 255))
        d.text((70, 495), f"SCENE ANALYSIS: {text.upper()}", fill=(255, 255, 255))

        # HUD Overlays
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        d.text((20, 20), f"REC ● LIVE", fill=(255, 49, 49))
        d.text((20, 45), f"CAM 01 // SENTINEL CORE", fill=(255, 255, 255))
        d.text((600, 20), f"{now}", fill=(255, 255, 255))
        d.text((600, 45), f"GPS: 34.0522 N, 118.2437 W", fill=(200, 200, 200))

        # Corners
        length = 20
        d.line([(10, 10), (10+length, 10)], fill=(255, 255, 255), width=2)
        d.line([(10, 10), (10, 10+length)], fill=(255, 255, 255), width=2)
        
        d.line([(790, 10), (790-length, 10)], fill=(255, 255, 255), width=2)
        d.line([(790, 10), (790, 10+length)], fill=(255, 255, 255), width=2)

        return img
