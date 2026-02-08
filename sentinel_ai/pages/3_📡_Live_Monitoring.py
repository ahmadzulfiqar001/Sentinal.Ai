"""
SENTINEL.AI - Live Monitoring
Simulated real-time monitoring dashboard
"""
import streamlit as st
import os
import sys
import random
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles.theme import get_premium_css, get_page_header
from utils.media import MediaProcessor

# Page Config
st.set_page_config(
    page_title="Live Monitoring | SENTINEL.AI",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_premium_css(), unsafe_allow_html=True)

# Initialize session state
if "alerts_queue" not in st.session_state:
    st.session_state.alerts_queue = []
if "monitoring_active" not in st.session_state:
    st.session_state.monitoring_active = False

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-size: 1.5rem; margin: 0; color: white;">🛡️ SENTINEL.AI</h1>
        <p style="font-size: 0.65rem; color: #666; letter-spacing: 2px; margin-top: 5px;">RISK INTELLIGENCE PLATFORM</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### ⚙️ Monitoring Controls")
    
    monitoring_toggle = st.toggle("🔴 Active Monitoring", value=st.session_state.monitoring_active)
    st.session_state.monitoring_active = monitoring_toggle
    
    if monitoring_toggle:
        st.success("System is actively monitoring")
    else:
        st.warning("Monitoring paused")
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    st.metric("Active Cameras", "12/12")
    st.metric("Alerts Today", len(st.session_state.alerts_queue))

# Header
st.markdown(get_page_header("Live Monitoring", "// REAL-TIME SURVEILLANCE DASHBOARD"), unsafe_allow_html=True)

# Status Bar
col_status = st.columns(5)
current_time = datetime.now().strftime("%H:%M:%S")
current_date = datetime.now().strftime("%Y-%m-%d")

with col_status[0]:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; padding: 16px;">
        <p style="color: #666; font-size: 0.65rem; margin: 0;">SYSTEM TIME</p>
        <h3 style="color: #00F0FF; margin: 4px 0 0 0; font-family: 'JetBrains Mono';">{current_time}</h3>
    </div>
    """, unsafe_allow_html=True)

with col_status[1]:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; padding: 16px;">
        <p style="color: #666; font-size: 0.65rem; margin: 0;">DATE</p>
        <h3 style="color: white; margin: 4px 0 0 0; font-family: 'JetBrains Mono';">{current_date}</h3>
    </div>
    """, unsafe_allow_html=True)

with col_status[2]:
    status_color = "#00FF88" if st.session_state.monitoring_active else "#FF3131"
    status_text = "ACTIVE" if st.session_state.monitoring_active else "PAUSED"
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; padding: 16px; border-left: 3px solid {status_color};">
        <p style="color: #666; font-size: 0.65rem; margin: 0;">STATUS</p>
        <h3 style="color: {status_color}; margin: 4px 0 0 0;">{status_text}</h3>
    </div>
    """, unsafe_allow_html=True)

with col_status[3]:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 16px;">
        <p style="color: #666; font-size: 0.65rem; margin: 0;">THREAT LEVEL</p>
        <h3 style="color: #FFB800; margin: 4px 0 0 0;">ELEVATED</h3>
    </div>
    """, unsafe_allow_html=True)

with col_status[4]:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 16px;">
        <p style="color: #666; font-size: 0.65rem; margin: 0;">RESPONSE TEAM</p>
        <h3 style="color: #00FF88; margin: 4px 0 0 0;">READY</h3>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Camera Grid
st.markdown('<p class="section-header">CAMERA FEEDS</p>', unsafe_allow_html=True)

# Generate simulated camera feeds
camera_locations = [
    ("CAM-01", "Main Entrance", "Normal"),
    ("CAM-02", "Parking Lot A", "Normal"),
    ("CAM-03", "Loading Dock", "Motion Detected"),
    ("CAM-04", "Server Room", "Normal"),
    ("CAM-05", "Lobby", "Normal"),
    ("CAM-06", "Emergency Exit", "Normal"),
    ("CAM-07", "Warehouse", "Alert"),
    ("CAM-08", "Office Floor 2", "Normal"),
    ("CAM-09", "Cafeteria", "Normal"),
    ("CAM-10", "Rooftop", "Normal"),
    ("CAM-11", "Perimeter East", "Normal"),
    ("CAM-12", "Control Room", "Normal"),
]

# Display cameras in grid
cols = st.columns(4)
for idx, (cam_id, location, status) in enumerate(camera_locations):
    with cols[idx % 4]:
        status_color = "#00FF88" if status == "Normal" else ("#FFB800" if status == "Motion Detected" else "#FF3131")
        
        # Generate placeholder image
        img = MediaProcessor.generate_scenario_image(f"{location} surveillance feed")
        
        st.markdown(f"""
        <div class="glass-card" style="padding: 12px; margin-bottom: 16px; border-top: 3px solid {status_color};">
            <div style="display: flex; justify-content: space-between; margin-bottom: 8px;">
                <span style="color: #00F0FF; font-family: 'JetBrains Mono'; font-size: 0.7rem;">{cam_id}</span>
                <span style="color: {status_color}; font-size: 0.65rem;">● {status.upper()}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.image(img, caption=location, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# Alert Queue
st.markdown('<p class="section-header">ALERT QUEUE</p>', unsafe_allow_html=True)

# Simulated alerts
sample_alerts = [
    {"time": "14:32:15", "camera": "CAM-07", "type": "Motion", "level": "Medium", "desc": "Unauthorized movement detected in restricted area"},
    {"time": "14:28:42", "camera": "CAM-03", "type": "Anomaly", "level": "Low", "desc": "Unusual pattern detected near loading dock"},
    {"time": "13:55:18", "camera": "CAM-01", "type": "Access", "level": "Low", "desc": "Badge scan failed - retry successful"},
]

if sample_alerts:
    for alert in sample_alerts:
        level_color = {"Critical": "#FF3131", "High": "#FF6B35", "Medium": "#FFB800", "Low": "#00FF88"}.get(alert['level'], "#888")
        
        st.markdown(f"""
        <div class="glass-card" style="padding: 16px; margin-bottom: 12px; border-left: 4px solid {level_color};">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <span style="color: {level_color}; font-weight: 700; font-size: 0.8rem;">● {alert['type'].upper()}</span>
                    <span style="color: #666; font-size: 0.75rem; margin-left: 12px;">{alert['camera']}</span>
                </div>
                <span style="color: #888; font-family: 'JetBrains Mono'; font-size: 0.75rem;">{alert['time']}</span>
            </div>
            <p style="color: white; margin: 8px 0 0 0; font-size: 0.9rem;">{alert['desc']}</p>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No active alerts")

# Simulation Controls
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<p class="section-header">SIMULATION CONTROLS</p>', unsafe_allow_html=True)

col_sim1, col_sim2, col_sim3 = st.columns(3)

with col_sim1:
    if st.button("🚨 Simulate Critical Alert", use_container_width=True):
        st.session_state.alerts_queue.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "type": "CRITICAL",
            "desc": "Simulated critical event for testing"
        })
        st.toast("Critical alert simulated!", icon="🚨")

with col_sim2:
    if st.button("📹 Refresh Feeds", use_container_width=True):
        st.rerun()

with col_sim3:
    if st.button("🗑️ Clear Alerts", use_container_width=True):
        st.session_state.alerts_queue = []
        st.toast("Alerts cleared", icon="✓")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace;">
        SENTINEL.AI v2.0 // Live Monitoring Dashboard // 12 Active Feeds
    </p>
</div>
""", unsafe_allow_html=True)
