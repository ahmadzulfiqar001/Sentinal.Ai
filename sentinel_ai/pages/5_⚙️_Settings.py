"""
SENTINEL.AI - Settings
Configuration and API management
"""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles.theme import get_premium_css, get_page_header
from utils.config import Config

# Page Config
st.set_page_config(
    page_title="Settings | SENTINEL.AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_premium_css(), unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-size: 1.5rem; margin: 0; color: white;">🛡️ SENTINEL.AI</h1>
        <p style="font-size: 0.65rem; color: #666; letter-spacing: 2px; margin-top: 5px;">RISK INTELLIGENCE PLATFORM</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 📖 Quick Links")
    st.markdown("[Google AI Studio](https://aistudio.google.com/)")
    st.markdown("[Gemini API Docs](https://ai.google.dev/docs)")

# Header
st.markdown(get_page_header("Settings", "// SYSTEM CONFIGURATION & API MANAGEMENT"), unsafe_allow_html=True)

# System Status Section
st.markdown('<p class="section-header">SYSTEM STATUS</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

env_valid, env_msg = Config.validate()

with col1:
    if env_valid:
        st.markdown("""
        <div class="glass-card" style="text-align: center; border-left: 4px solid #00FF88;">
            <p style="color: #666; font-size: 0.7rem; margin: 0;">API STATUS</p>
            <h3 style="color: #00FF88; margin: 8px 0 0 0;">● CONNECTED</h3>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="glass-card" style="text-align: center; border-left: 4px solid #FF3131;">
            <p style="color: #666; font-size: 0.7rem; margin: 0;">API STATUS</p>
            <h3 style="color: #FF3131; margin: 8px 0 0 0;">● DISCONNECTED</h3>
        </div>
        """, unsafe_allow_html=True)

with col2:
    model_name = Config.GEMINI_MODEL or "gemini-2.0-flash"
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">ACTIVE MODEL</p>
        <h3 style="color: #00F0FF; margin: 8px 0 0 0; font-size: 1rem;">{model_name}</h3>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">VERSION</p>
        <h3 style="color: #A855F7; margin: 8px 0 0 0;">v2.0.0</h3>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# API Configuration
st.markdown('<p class="section-header">API CONFIGURATION</p>', unsafe_allow_html=True)

with st.container():
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: white; margin: 0 0 16px 0;">🔑 Gemini API Key</h4>
    </div>
    """, unsafe_allow_html=True)
    
    if env_valid:
        st.success("✓ API Key loaded from environment (.env file)")
        st.info(f"Key preview: {Config.GEMINI_API_KEY[:8]}...{Config.GEMINI_API_KEY[-4:]}" if Config.GEMINI_API_KEY else "")
    else:
        st.warning("No API key found in environment. Enter one below for this session.")
    
    # Session API Key Input
    api_key_input = st.text_input(
        "Enter API Key (Session Override)",
        type="password",
        placeholder="AIza...",
        help="This key will be used for this session only. For permanent use, add to .env file."
    )
    
    col_btn1, col_btn2 = st.columns(2)
    
    with col_btn1:
        if st.button("💾 Save for Session", use_container_width=True):
            if api_key_input:
                st.session_state['custom_api_key'] = api_key_input
                st.success("✓ API Key saved for this session!")
            else:
                st.error("Please enter an API key")
    
    with col_btn2:
        if st.button("🔄 Reload from .env", use_container_width=True):
            Config.reload()
            st.success("✓ Configuration reloaded!")
            st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

# Connection Test
st.markdown('<p class="section-header">CONNECTION TEST</p>', unsafe_allow_html=True)

if st.button("🧪 Test API Connection", use_container_width=False):
    api_key = Config.get_api_key(st.session_state.get('custom_api_key'))
    
    if not api_key:
        st.error("❌ No API key available. Please configure one above.")
    else:
        with st.spinner("Testing connection to Gemini API..."):
            try:
                from core.gemini_client import GeminiClient
                client = GeminiClient(api_key=api_key)
                success, message = client.test_connection()
                
                if success:
                    st.success(f"✓ Connection successful! Model: {client.model_name}")
                else:
                    st.error(f"❌ Connection failed: {message}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

st.markdown("<br>", unsafe_allow_html=True)

# Model Settings
st.markdown('<p class="section-header">MODEL SETTINGS</p>', unsafe_allow_html=True)

col_model1, col_model2 = st.columns(2)

with col_model1:
    selected_model = st.selectbox(
        "Select Gemini Model",
        ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro"],
        index=0,
        help="Gemini 2.0 Flash is recommended for real-time analysis"
    )
    st.session_state['selected_model'] = selected_model

with col_model2:
    st.markdown("""
    **Model Comparison:**
    - **gemini-2.0-flash**: Latest, fastest, best for real-time
    - **gemini-1.5-flash**: Fast, cost-effective
    - **gemini-1.5-pro**: More capable, slower
    """)

st.markdown("<br>", unsafe_allow_html=True)

# About Section
st.markdown('<p class="section-header">ABOUT</p>', unsafe_allow_html=True)

st.markdown("""
<div class="glass-card">
    <h4 style="color: white; margin: 0 0 16px 0;">🛡️ SENTINEL.AI</h4>
    <p style="color: #888; line-height: 1.8;">
        SENTINEL.AI is a multimodal risk intelligence platform that leverages Google's Gemini AI 
        to analyze visual, audio, and textual data for real-time threat detection and prediction.
        <br><br>
        <strong>Features:</strong><br>
        • Multimodal Analysis (Vision + Audio + Text)<br>
        • Real-time Risk Prediction<br>
        • Structured JSON Output for System Integration<br>
        • Safety Guardrails and Content Filtering<br>
        • Premium Command Center Interface
    </p>
</div>
""", unsafe_allow_html=True)

# Environment Info (Debug)
with st.expander("🔧 Debug Information"):
    st.json({
        "python_path": sys.executable,
        "env_key_loaded": bool(Config.GEMINI_API_KEY),
        "session_key_set": bool(st.session_state.get('custom_api_key')),
        "model": Config.GEMINI_MODEL,
        "working_dir": os.getcwd()
    })

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace;">
        SENTINEL.AI v2.0 // Settings & Configuration // Powered by Google Gemini
    </p>
</div>
""", unsafe_allow_html=True)
