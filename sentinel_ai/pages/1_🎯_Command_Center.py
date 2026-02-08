"""
SENTINEL.AI - Command Center
Main risk analysis dashboard with multimodal AI processing
"""
import streamlit as st
import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.gemini_client import GeminiClient
from core.risk_engine import RiskEngine
from core.safety import validate_input
from utils.config import Config
from utils.media import MediaProcessor
from styles.theme import get_premium_css, get_page_header

# Page Config
st.set_page_config(
    page_title="Command Center | SENTINEL.AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Premium Theme
st.markdown(get_premium_css(), unsafe_allow_html=True)

# Initialize Session State
if "results" not in st.session_state:
    st.session_state.results = None
if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-size: 1.5rem; margin: 0; color: white;">🛡️ SENTINEL.AI</h1>
        <p style="font-size: 0.65rem; color: #666; letter-spacing: 2px; margin-top: 5px;">RISK INTELLIGENCE PLATFORM</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # System Status
    env_valid, env_msg = Config.validate()
    if env_valid:
        st.markdown("""
        <div class="status-online">SYSTEM ONLINE</div>
        """, unsafe_allow_html=True)
    else:
        st.error("⚠️ API Key Missing")
        api_key = st.text_input("Enter Gemini API Key", type="password", key="sidebar_api")
        if api_key:
            st.session_state['custom_api_key'] = api_key
            st.success("✓ Key saved for session")
    
    st.markdown("---")
    
    # Mode Toggle
    demo_mode = st.toggle("🎮 Demo Mode", value=False, help="Load pre-configured scenarios")
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 Session Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Analyses", len(st.session_state.analysis_history))
    with col2:
        critical_count = sum(1 for r in st.session_state.analysis_history if r.get('risk_level') == 'Critical')
        st.metric("Critical", critical_count)

# Main Content
st.markdown(get_page_header("Command Center", "// REAL-TIME MULTIMODAL RISK ANALYSIS"), unsafe_allow_html=True)

# Demo Scenarios
scenarios = {
    "Select Scenario...": {},
    "🏫 Campus Crowd Tension": {
        "text": "Large group of students gathering in the main quad. Shouting matches observed between two subgroups. Banners visible. Security reports rising tension.",
        "audio": "Loud chanting detected, escalating argument voices, no glass breaking sounds yet.",
        "img_desc": "Crowd of 50+ students facing off, angry expressions, aggressive hand gestures visible."
    },
    "🔥 Fire/Smoke Hazard": {
        "text": "Smoke detector triggered in Laboratory 4 at 14:32. Visual confirmation of black smoke seeping under door. Temperature sensors showing 85°C rise.",
        "audio": "Fire alarm ringing continuously, coughing sounds detected, evacuation announcement playing.",
        "img_desc": "Thick black smoke seeping from under a laboratory door, hallway is currently empty."
    },
    "⚙️ Factory Machine Anomaly": {
        "text": "Conveyor Belt 3 showing abnormal vibration patterns. Temperature sensor reading 150°C (Normal: 90°C). Maintenance last performed 6 months ago.",
        "audio": "High-pitched grinding metal sound detected, rhythmic thumping every 3 seconds, motor whining.",
        "img_desc": "Industrial conveyor belt visibly misaligned, heat shimmer visible above motor housing."
    },
    "🏥 Medical Emergency": {
        "text": "Person collapsed near reception desk at 09:45. Breathing appears shallow. Witness reports sudden loss of consciousness. No visible injuries.",
        "audio": "Thud sound detected followed by silence, then murmurs of 'Someone call 911' and 'Help him'.",
        "img_desc": "Person lying prone on tiled floor, two bystanders kneeling beside checking pulse."
    },
    "🚗 Parking Structure Incident": {
        "text": "Vehicle collision reported on Level 3 of parking structure. Airbags deployed. Fuel leak suspected. Two vehicles involved.",
        "audio": "Impact sound captured, followed by car alarm, glass shattering, voices calling for help.",
        "img_desc": "Two vehicles with front-end damage, deployed airbags visible, fluid on ground."
    }
}

# Input Section
col_input, col_output = st.columns([1, 1], gap="large")

with col_input:
    st.markdown('<p class="section-header">SIGNAL INGESTION</p>', unsafe_allow_html=True)
    
    # Scenario Selector (Demo Mode)
    if demo_mode:
        selected_scenario = st.selectbox(
            "Load Simulation Scenario",
            list(scenarios.keys()),
            help="Pre-configured scenarios for demonstration"
        )
        s_data = scenarios[selected_scenario]
    else:
        selected_scenario = "Select Scenario..."
        s_data = {}
    
    # Vision Input
    with st.container():
        st.markdown("#### 📷 Vision Channel")
        final_image = None
        
        if demo_mode and selected_scenario != "Select Scenario...":
            st.info(f"🎬 Simulated Feed: {s_data.get('img_desc', '')[:80]}...")
            final_image = MediaProcessor.generate_scenario_image(s_data.get('img_desc', ''))
            st.image(final_image, caption="CCTV Simulation", use_container_width=True)
        else:
            tab_upload, tab_cam = st.tabs(["📁 Upload", "📹 Webcam"])
            with tab_upload:
                img_file = st.file_uploader(
                    "Upload surveillance snapshot",
                    type=['jpg', 'png', 'jpeg', 'webp'],
                    help="Upload CCTV footage or security camera image"
                )
                if img_file:
                    final_image = MediaProcessor.process_image(img_file)
                    st.image(final_image, caption="Uploaded Feed", use_container_width=True)
            with tab_cam:
                cam_file = st.camera_input("Capture live feed")
                if cam_file:
                    final_image = MediaProcessor.process_image(cam_file)
    
    # Audio Input
    with st.container():
        st.markdown("#### 🔊 Audio Channel")
        if demo_mode and s_data:
            audio_val = st.text_area(
                "Audio Events (Simulated)",
                value=s_data.get('audio', ''),
                height=80
            )
        else:
            audio_val = st.text_area(
                "Describe detected sounds",
                placeholder="e.g., 'Screaming detected', 'Glass breaking', 'Gunshot-like sound', 'Alarm triggered'",
                height=80,
                help="Describe audio patterns or classifier output"
            )
            aud_file = st.file_uploader("Or upload audio clip", type=['wav', 'mp3'], key="audio_upload")
            if aud_file:
                st.audio(aud_file)
                audio_val = f"Audio clip uploaded. {audio_val}" if audio_val else "Audio clip uploaded for analysis."
    
    # Text/Report Input
    with st.container():
        st.markdown("#### 📋 Incident Report")
        def_text = s_data.get('text', '') if demo_mode else ""
        text_val = st.text_area(
            "Operational notes / Sensor logs",
            value=def_text,
            height=120,
            placeholder="Enter incident details, sensor readings, witness reports, or operational context..."
        )
    
    # Safety Validation
    is_safe, safe_msg = validate_input(text_val)
    if not is_safe:
        st.error(f"🚫 SAFETY BLOCK: {safe_msg}")
        st.stop()
    
    # Analyze Button
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("🚀 INITIATE RISK ANALYSIS", type="primary", use_container_width=True)

# Analysis Execution
if analyze_btn:
    api_key = Config.get_api_key(st.session_state.get('custom_api_key'))
    
    if not api_key:
        st.error("❌ No API key configured. Please add to .env file or enter in sidebar.")
    elif not (final_image or text_val or audio_val):
        st.warning("⚠️ Insufficient data. Please provide at least one input (Vision, Audio, or Text).")
    else:
        with st.spinner("🔄 SENTINEL CORE: Processing multimodal data stream..."):
            try:
                client = GeminiClient(api_key=api_key)
                raw_result = client.analyze_risk(
                    text_input=text_val or "",
                    image=final_image,
                    audio_summary=audio_val or ""
                )
                
                parsed = RiskEngine.process_response(raw_result)
                st.session_state.results = parsed
                st.session_state.analysis_history.append(parsed)
                
            except Exception as e:
                st.error(f"❌ Analysis Error: {str(e)}")

# Output Section
with col_output:
    st.markdown('<p class="section-header">RISK INTELLIGENCE OUTPUT</p>', unsafe_allow_html=True)
    
    res = st.session_state.results
    
    if res:
        risk = res.get('risk_level', 'Unknown')
        confidence = res.get('confidence', 0)
        
        color_map = {
            "Low": "#00FF88",
            "Medium": "#FFB800", 
            "High": "#FF6B35",
            "Critical": "#FF3131"
        }
        r_color = color_map.get(risk, "#8B9CB6")
        risk_class = f"risk-{risk.lower()}"
        
        # Risk Level Header Card
        st.markdown(f"""
        <div class="glass-card {risk_class}" style="margin-bottom: 24px;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <p style="color: #666; font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; letter-spacing: 2px; margin: 0;">THREAT LEVEL</p>
                    <h2 style="color: {r_color}; margin: 8px 0 0 0; font-size: 2.5rem; font-weight: 800; letter-spacing: -1px;">{risk.upper()}</h2>
                </div>
                <div style="text-align: right;">
                    <p style="color: #666; font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; letter-spacing: 2px; margin: 0;">CONFIDENCE</p>
                    <h3 style="color: #00F0FF; margin: 8px 0 0 0; font-size: 1.8rem; font-weight: 700;">{confidence:.0f}%</h3>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Situation Summary
        st.markdown(f"""
        <div class="glass-card" style="margin-bottom: 16px;">
            <p style="color: #666; font-size: 0.7rem; letter-spacing: 1px; margin: 0 0 8px 0;">SITUATION SUMMARY</p>
            <p style="color: white; margin: 0; line-height: 1.6;">{res.get('situation_summary', 'N/A')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Prediction
        st.markdown("#### 🔮 Predicted Trajectory")
        st.info(res.get('prediction', 'No prediction available'))
        
        # Reasoning
        with st.expander("💡 Strategic Reasoning", expanded=True):
            st.write(res.get('reasoning', 'No reasoning provided'))
        
        # Recommended Actions
        st.markdown("#### 🛡️ Recommended Actions")
        actions = res.get('recommended_actions', [])
        for i, action in enumerate(actions):
            st.markdown(f"""
            <div style="display: flex; align-items: flex-start; margin-bottom: 12px; padding: 12px; background: rgba(255,255,255,0.02); border-radius: 8px; border-left: 3px solid {r_color};">
                <span style="color: {r_color}; font-family: 'JetBrains Mono', monospace; font-weight: 700; margin-right: 12px;">{i+1:02d}</span>
                <span style="color: white;">{action}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Monitoring Protocol
        st.markdown("#### 📡 Monitoring Protocol")
        monitoring = res.get('monitoring_mode', [])
        if monitoring:
            st.write(" • ".join(monitoring))
        
        # Data Gaps
        if res.get('data_gaps'):
            st.warning(f"📊 Data Gaps: {', '.join(res.get('data_gaps', []))}")
        
        # Export
        st.markdown("<br>", unsafe_allow_html=True)
        col_dl1, col_dl2 = st.columns(2)
        with col_dl1:
            st.download_button(
                label="📥 Download Report (JSON)",
                data=json.dumps(res, indent=2),
                file_name="sentinel_risk_report.json",
                mime="application/json",
                use_container_width=True
            )
    else:
        # Waiting State
        st.markdown("""
        <div class="glass-card" style="text-align: center; padding: 60px 40px;">
            <div style="font-size: 4rem; margin-bottom: 20px;">🎯</div>
            <h3 style="color: white; margin: 0 0 10px 0;">AWAITING INPUT</h3>
            <p style="color: #666; margin: 0;">Configure signal sources and initiate analysis</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace;">
        SENTINEL.AI v2.0 // Powered by Google Gemini 2.0 Flash // Multimodal Risk Intelligence
    </p>
</div>
""", unsafe_allow_html=True)
