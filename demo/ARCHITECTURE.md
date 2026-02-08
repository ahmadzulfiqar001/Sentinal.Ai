# System Architecture

## High-Level Data Flow

```ascii
[REAL WORLD] 
     |
     +---(Vision)----> [OpenCV / Webcam] --+
     |                                     |
     +---(Audio)-----> [Microphone/File] --+---> [ PRE-PROCESSING FRAMEWORK ]
     |                                     |             (Media Normalization)
     +---(Text)------> [Incident Logs] ----+                     |
                                                                 v
                                                     [ GEMINI 3 REASONING ENGINE ]
                                                     (System Prompt: Risk Analyst)
                                                                 |
                                                                 v
                                                         (JSON Payload)
                                                                 |
                                                       [ RISK ENGINE (Python) ]
                                             +-------------------+------------------+
                                             |                   |                  |
                                     (Validation)           (Scoring)         (Safety)
                                             |                   |                  |
                                             +-------------------+------------------+
                                                                 |
                                                         [ STREAMLIT UI ]
                                                   (Cards, Charts, Action Plans)
```

## Component Breakdown

1.  **Input Layer**: 
    -   Accepts raw bytes from Streamlit camera/file widgets.
    -   Converts to PIL Images for Gemini consumption.
    -   Accepts raw text or extracted audio features.

2.  **Core Intelligence (Gemini 3)**:
    -   Acts as the brain.
    -   Receives a specialized System Prompt enforcing the "Operational Risk Analyst" persona.
    -   Forces strict JSON schema compliance to ensure machines can parse the output.

3.  **Risk Engine**:
    -   Wraps the API call.
    -   Sanitizes outputs (e.g., clamps confidence scores to 0-100).
    -   Handles failures gracefully (Fallback modes).
    -   Implements safety stops for illegal/harmful queries.

4.  **Presentation Layer**:
    -   Streamlit-based dashboard.
    -   Designed for high-contrast visibility (Dark mode default).
    -   Focuses on "Actionable" intel, not just data dumps.
