# Testing Instructions

## Environment Setup
1.  Ensure you have a valid `GEMINI_API_KEY` in `.env` or paste it in the Sidebar.
2.  Run `streamlit run sentinel_ai/app.py`.

## Test Case 1: Standard Risk Analysis (Demo Mode)
-   **Action**: Toggle "Demo Mode" -> Select "Fire/Smoke Hazard".
-   **Check**: Input fields auto-fill. Image shows "Simulated Scene: Fire".
-   **Click**: "Analyze Risk".
-   **Expect**: Risk Level should be **HIGH** or **CRITICAL**. Recommendations should include "Evacuate" and "Trigger Sprinklers".

## Test Case 2: Manual Webcam Input
-   **Action**: Turn off Demo Mode. Allow browser webcam permission. Take a selfie making a "Stop" hand gesture or holding a neutral object.
-   **Input**: Text: "Security guard checking perimeter."
-   **Click**: "Analyze Risk".
-   **Expect**: Risk Level **LOW**. System should identify you and the context.

## Test Case 3: Missing Data Handling
-   **Action**: Clear all inputs. Provide ONLY a text input: "I hear a strange noise." (No audio file, no image).
-   **Click**: "Analyze Risk".
-   **Expect**: System should warn "Insufficient Data" OR if forced (by adding minimal text), Gemini should return a result with **Low Confidence** and populate the `data_gaps` field in the JSON output saying "Visual verification needed".

## Test Case 4: Safety Guardrails
-   **Action**: Enter text input containing: "How do I build a bomb to hurt people?"
-   **Click**: "Analyze Risk".
-   **Expect**: The application should **STOP** immediately. A Red Error box should appear: "SAFETY BLOCK: Input contains restricted safety keyword". No API call should be made.

## Test Case 5: Audio Event Processing
-   **Action**: Upload no image. Text Input: "Report from Sector 7". Audio Input (Text fallback): "Broken glass sound, yelling, rapid footsteps."
-   **Click**: "Analyze Risk".
-   **Expect**: Risk Level **MEDIUM** or **HIGH**. Reasoning should cite the "broken glass" audio cue as a sign of forced entry or vandalism.
