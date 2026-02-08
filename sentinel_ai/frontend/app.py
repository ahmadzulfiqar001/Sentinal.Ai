import streamlit as st
import requests
import base64
import json
import os
import time
from PIL import Image
import io

# --- Page Config ---
st.set_page_config(
    page_title="SENTINEL.AI // COMMAND CENTER",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Theme & CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Outfit:wght@300;400;600;800&display=swap');

    :root {
        --primary: #FF3131;
        --accent: #00F0FF;
        --bg-dark: #0B0E14;
        --glass-bg: rgba(23, 28, 36, 0.7);
    }

    .stApp {
        background: radial-gradient(circle at 0% 0%, #1a1c22 0%, #0b0e14 100%);
        font-family: 'Outfit', sans-serif;
    }

    /* Glassmorphism Panels */
    div[data-testid="stVerticalBlock"] > div:has(div.panel-card) {
        background: var(--glass-bg);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 20px;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
    }

    .panel-card {
        padding: 10px;
    }

    h1, h2, h3 {
        font-family: 'JetBrains Mono', monospace;
        letter-spacing: -0.5px;
    }

    /* Risk Badges */
    .risk-critical { border-left: 5px solid #FF3131; animation: pulse 2s infinite; }
    .risk-high { border-left: 5px solid #FF5C00; }
    .risk-medium { border-left: 5px solid #FFB800; }
    .risk-low { border-left: 5px solid #00FF41; }

    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(255, 49, 49, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(255, 49, 49, 0); }
        100% { box-shadow: 0 0 0 0 rgba(255, 49, 49, 0); }
    }

    /* Status Indicators */
    .status-dot {
        height: 10px;
        width: 10px;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
    }
    .status-active { background-color: #00FF41; box-shadow: 0 0 8px #00FF41; }
    .status-error { background-color: #FF3131; box-shadow: 0 0 8px #FF3131; }

    /* Custom Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #FF3131 0%, #BA0000 100%) !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 800 !important;
        text-transform: uppercase !important;
        height: 3.5rem !important;
        letter-spacing: 2px !important;
    }
</style>
""", unsafe_allow_html=True)

# --- State Management ---
if 'results' not in st.session_state:
    st.session_state.results = None

# --- API Interaction ---
def fetch_status():
    try:
        r = requests.get("http://localhost:8000/api/v1/status", timeout=2)
        return r.json()
    except:
        return None

def analyze(payload):
    try:
        r = requests.post("http://localhost:8000/api/v1/analyze", json=payload)
        if r.status_code == 200:
            return r.json()
        return {"error": r.json().get('detail', 'Unknown error')}
    except Exception as e:
        return {"error": str(e)}

# --- Sidebar: System Status ---
with st.sidebar:
    st.markdown("## 🛡️ SENTINEL.AI")
    st.markdown("### MISSION CONTROL")
    st.markdown("---")
    
    status = fetch_status()
    if status:
        api_class = "status-active" if status['api_connected'] else "status-error"
        st.markdown(f'<div class="status-dot {api_class}"></div> API CONNECTION', unsafe_allow_html=True)
        st.markdown(f'<div class="status-dot status-active"></div> MODEL: ONLINE', unsafe_allow_html=True)
        st.caption(f"Latency: {status['latency_ms']}ms | v{status['version']}")
    else:
        st.error("CORE BACKEND OFFLINE")
        st.stop()
        
    st.markdown("---")
    demo_mode = st.toggle("Simulation Mode (Demo)", value=False)
    
    st.markdown("---")
    with st.expander("Operational Guide"):
        st.info("Ingest multimodal telemetry to trigger the predictive risk engine.")

# --- Header ---
st.markdown('<h1 style="margin-bottom:0; font-size: 3.5rem;">SENTINEL.AI</h1>', unsafe_allow_html=True)
st.markdown('<p style="color: #666; font-family: \'JetBrains Mono\'; margin-top: -10px; margin-bottom: 30px;">// REAL-TIME MULTIMODAL RISK INTELLIGENCE PLATFORM</p>', unsafe_allow_html=True)

# --- Simulation Logic ---
scenarios = {
    "Campus Crowd Tension": {
        "text": "Large protest gathering in main square. Shouting observed.",
        "audio": "High decibel screaming, rhythmic chanting.",
        "img": "50+ students facing security line, aggressive gestures."
    },
    "Fire/Smoke Hazard": {
        "text": "Smoke detector triggered in Lab 4. Visual smoke confirmed.",
        "audio": "Fire alarm intermittent, crackling sounds.",
        "img": "Heavy black smoke from under server room door."
    },
    "Factory Machine Anomaly": {
        "text": "Conveyor 3 erratic speed. Manual override failed.",
        "audio": "Metal grinding, rhythmic thumping.",
        "img": "Drive belt misaligned, motor sparking."
    }
}

# --- Main Layout ---
col_in, col_out = st.columns([1, 1], gap="large")

with col_in:
    st.markdown('<div class="panel-card"><h3>[ INPUT TELEMETRY ]</h3></div>', unsafe_allow_html=True)
    
    if demo_mode:
        selected_s = st.selectbox("Load Tactical Scenario", list(scenarios.keys()))
        s_data = scenarios[selected_s]
        text_val = s_data['text']
        audio_val = s_data['audio']
        st.info(f"Simulating Feed: {s_data['img']}")
        img_b64 = None # In real demo we'd mock this better
    else:
        text_val = st.text_area("Operational Log / Incident Report", placeholder="Describe situation or paste sensor logs...")
        
        tab_cam, tab_ext = st.tabs(["Webcam Feed", "External Media"])
        with tab_cam:
            cam_file = st.camera_input("Optical Sensor")
        with tab_ext:
            up_file = st.file_uploader("Upload Frame", type=['jpg','png','jpeg'])
        
        img_b64 = None
        current_img = cam_file or up_file
        if current_img:
            img_b64 = base64.b64encode(current_img.read()).decode()
            
        audio_val = st.text_input("Audio Context / Sound Identification", placeholder="e.g. 'Screaming', 'Glass breaking', 'Alarm'")

    analyze_btn = st.button("INITIATE RISK ANALYSIS")
    
    if analyze_btn:
        with st.spinner("PROCESSOR ACTIVE: FUSING MULTIMODAL SIGNALS..."):
            payload = {
                "text_input": text_val,
                "image_base64": img_b64,
                "audio_summary": audio_val,
                "demo_mode": demo_mode
            }
            res = analyze(payload)
            if "error" in res:
                st.error(f"PIPELINE FAILURE: {res['error']}")
            else:
                st.session_state.results = res

with col_out:
    st.markdown('<div class="panel-card"><h3>[ RISK INTELLIGENCE ]</h3></div>', unsafe_allow_html=True)
    
    res = st.session_state.results
    if res:
        risk = res['risk_level']
        r_color = {"Low": "#00FF41", "Medium": "#FFB800", "High": "#FF5C00", "Critical": "#FF3131"}.get(risk, "#666")
        pulse_class = "risk-critical" if risk == "Critical" else f"risk-{risk.lower()}"
        
        st.markdown(f"""
        <div class="panel-card {pulse_class}" style="background: var(--glass-bg); padding: 25px; border-radius: 12px; margin-bottom: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div>
                    <p style="color: #888; font-family: 'JetBrains Mono'; font-size: 0.8rem; margin:0;">SEVERITY LEVEL</p>
                    <h2 style="color: {r_color}; margin:0; font-size: 3rem;">{risk.upper()}</h2>
                </div>
                <div style="text-align: right;">
                    <p style="color: #888; font-family: 'JetBrains Mono'; font-size: 0.8rem; margin:0;">CONFIDENCE</p>
                    <h2 style="color: white; margin:0;">{res['confidence']}%</h2>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"**SUMMARY**: {res['situation_summary']}")
        
        with st.expander("🔮 STRATEGIC PREDICTION", expanded=True):
            st.write(res['prediction'])
            
        with st.expander("🛡️ TACTICAL ACTION PLAN", expanded=True):
            for i, action in enumerate(res['recommended_actions']):
                st.markdown(f"**{i+1}.** {action}")
                
        with st.expander("📡 MONITORING SIGNALS"):
            st.write(", ".join(res['monitoring_mode']))
            
        if res['data_gaps']:
            st.warning(f"Data Gaps: {', '.join(res['data_gaps'])}")
            
    else:
        st.info("Awaiting System Input...")
        st.markdown("""
        <div style="text-align: center; color: #444; margin-top: 50px; font-family: 'JetBrains Mono';">
            SYSTEM STANDBY<br>
            READY FOR TELEMENTRY INGESTION
        </div>
        """, unsafe_allow_html=True)
