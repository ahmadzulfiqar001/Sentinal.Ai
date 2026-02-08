"""
SENTINEL.AI - Multimodal Risk Intelligence Platform
Main Application Entry Point
"""
import streamlit as st
import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from styles.theme import get_premium_css
from utils.config import Config

# Page Config
st.set_page_config(
    page_title="SENTINEL.AI // Risk Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Premium Theme
st.markdown(get_premium_css(), unsafe_allow_html=True)

# Custom Landing Page CSS
st.markdown("""
<style>
    .hero-container {
        text-align: center;
        padding: 60px 20px;
        margin-bottom: 40px;
    }
    
    .hero-logo {
        font-size: 5rem;
        margin-bottom: 20px;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
    }
    
    .hero-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FFFFFF 0%, #666 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: -2px;
    }
    
    .hero-tagline {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #666;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-top: 10px;
    }
    
    .hero-version {
        display: inline-block;
        background: linear-gradient(135deg, #FF3131 0%, #FF6B6B 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.7rem;
        font-family: 'JetBrains Mono', monospace;
        margin-top: 20px;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        margin-top: 40px;
    }
    
    .feature-card {
        background: rgba(15, 20, 30, 0.8);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 30px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        border-color: rgba(255, 255, 255, 0.15);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 15px;
    }
    
    .feature-title {
        color: white;
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 0 0 10px 0;
    }
    
    .feature-desc {
        color: #888;
        font-size: 0.85rem;
        line-height: 1.6;
        margin: 0;
    }
    
    .stats-container {
        display: flex;
        justify-content: center;
        gap: 60px;
        margin: 50px 0;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.5rem;
        font-weight: 800;
        color: #00F0FF;
    }
    
    .stat-label {
        color: #666;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .cta-container {
        text-align: center;
        margin-top: 50px;
    }
</style>
""", unsafe_allow_html=True)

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
    env_valid, _ = Config.validate()
    if env_valid:
        st.markdown("""
        <div style="text-align: center; padding: 15px; background: rgba(0,255,136,0.1); border-radius: 10px; border: 1px solid rgba(0,255,136,0.3);">
            <span style="color: #00FF88; font-size: 0.85rem;">● SYSTEM ONLINE</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align: center; padding: 15px; background: rgba(255,49,49,0.1); border-radius: 10px; border: 1px solid rgba(255,49,49,0.3);">
            <span style="color: #FF3131; font-size: 0.85rem;">⚠️ API KEY REQUIRED</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.info("Go to **Settings** page to configure your API key")
    
    st.markdown("---")
    
    st.markdown("### 🚀 Quick Navigation")
    st.page_link("pages/1_🎯_Command_Center.py", label="🎯 Command Center", icon="🎯")
    st.page_link("pages/2_📊_Threat_Intelligence.py", label="📊 Threat Intelligence", icon="📊")
    st.page_link("pages/3_📡_Live_Monitoring.py", label="📡 Live Monitoring", icon="📡")
    st.page_link("pages/4_📋_Reports.py", label="📋 Reports", icon="📋")
    st.page_link("pages/5_⚙️_Settings.py", label="⚙️ Settings", icon="⚙️")

# Hero Section
st.markdown("""
<div class="hero-container">
    <div class="hero-logo">🛡️</div>
    <h1 class="hero-title">SENTINEL.AI</h1>
    <p class="hero-tagline">Multimodal Risk Intelligence Platform</p>
    <span class="hero-version">v2.0 • Powered by Google Gemini</span>
</div>
""", unsafe_allow_html=True)

# Stats
st.markdown("""
<div class="stats-container">
    <div class="stat-item">
        <div class="stat-value">3</div>
        <div class="stat-label">Input Modalities</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">&lt;5s</div>
        <div class="stat-label">Analysis Time</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">4</div>
        <div class="stat-label">Risk Levels</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">24/7</div>
        <div class="stat-label">Monitoring</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Feature Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">📷</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">Vision Analysis</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Process CCTV feeds, surveillance images, and visual data for threat detection
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">🔊</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">Audio Intelligence</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Analyze acoustic patterns, detect anomalies, and classify threatening sounds
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">📋</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">Text Processing</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Parse incident reports, sensor logs, and operational data for context
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px; border-left: 3px solid #FF3131;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">🔮</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">Predictive Analysis</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Forecast risk trajectories 2-10 minutes into the future
        </p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px; border-left: 3px solid #00F0FF;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">🛡️</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">Safety Guardrails</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Built-in content filtering and policy enforcement
        </p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 30px; height: 220px; border-left: 3px solid #A855F7;">
        <div style="font-size: 2.5rem; margin-bottom: 15px;">⚡</div>
        <h4 style="color: white; margin: 0 0 10px 0; font-family: 'JetBrains Mono';">JSON Output</h4>
        <p style="color: #888; font-size: 0.85rem; line-height: 1.6;">
            Structured data for IoT integration and automated responses
        </p>
    </div>
    """, unsafe_allow_html=True)

# CTA Button
st.markdown("<br><br>", unsafe_allow_html=True)
col_cta1, col_cta2, col_cta3 = st.columns([1, 2, 1])
with col_cta2:
    if st.button("🚀 LAUNCH COMMAND CENTER", type="primary", use_container_width=True):
        st.switch_page("pages/1_🎯_Command_Center.py")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 30px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.8rem; font-family: 'JetBrains Mono', monospace; margin: 0;">
        SENTINEL.AI v2.0 // Built for the Gemini Hackathon // Multimodal Risk Intelligence
    </p>
    <p style="color: #333; font-size: 0.7rem; margin-top: 10px;">
        Powered by Google Gemini 2.0 Flash • Vision + Audio + Text Fusion
    </p>
</div>
""", unsafe_allow_html=True)
