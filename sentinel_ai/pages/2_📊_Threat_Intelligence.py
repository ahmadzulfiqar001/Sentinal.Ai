"""
SENTINEL.AI - Threat Intelligence
Historical threat analysis and pattern library
"""
import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles.theme import get_premium_css, get_page_header

# Page Config
st.set_page_config(
    page_title="Threat Intelligence | SENTINEL.AI",
    page_icon="📊",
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
    st.markdown("### 📚 Intelligence Categories")
    category = st.radio(
        "Select Category",
        ["All Threats", "Security", "Industrial", "Medical", "Environmental"],
        label_visibility="collapsed"
    )

# Header
st.markdown(get_page_header("Threat Intelligence", "// PATTERN LIBRARY & THREAT PROFILES"), unsafe_allow_html=True)

# Threat Database
threat_database = {
    "Security": [
        {
            "name": "Crowd Violence Escalation",
            "risk": "Critical",
            "indicators": ["Aggressive posturing", "Chanting/shouting", "Object throwing", "Group formation"],
            "prediction": "Full-scale riot within 5-10 minutes if not de-escalated",
            "response": ["Deploy de-escalation team", "Block exit routes", "Crowd control barriers", "Emergency broadcast"]
        },
        {
            "name": "Unauthorized Access",
            "risk": "High",
            "indicators": ["Tailgating", "Badge cloning attempts", "Door propping", "Suspicious loitering"],
            "prediction": "Potential theft, sabotage, or reconnaissance activity",
            "response": ["Lock down sector", "Deploy security", "Camera tracking", "Alert authorities"]
        },
        {
            "name": "Weapon Detection",
            "risk": "Critical",
            "indicators": ["Metallic object silhouette", "Concealed carry posture", "Threatening behavior"],
            "prediction": "Immediate threat to life - seconds matter",
            "response": ["Lockdown", "Evacuate", "Armed response", "Notify law enforcement"]
        }
    ],
    "Industrial": [
        {
            "name": "Equipment Failure",
            "risk": "High",
            "indicators": ["Abnormal vibration", "Temperature spike", "Unusual sounds", "Misalignment"],
            "prediction": "Machine breakdown within 30-60 minutes without intervention",
            "response": ["Emergency stop", "Clear area", "Maintenance team", "Backup systems"]
        },
        {
            "name": "Hazardous Leak",
            "risk": "Critical",
            "indicators": ["Chemical smell", "Visible vapor", "Pressure drop", "Corrosion signs"],
            "prediction": "Toxic exposure risk - immediate evacuation required",
            "response": ["Evacuate zone", "Seal source", "HAZMAT team", "Medical standby"]
        },
        {
            "name": "Fire/Smoke Detection",
            "risk": "Critical",
            "indicators": ["Smoke particles", "Heat anomaly", "Electrical smell", "Flame detection"],
            "prediction": "Rapid spread possible - building evacuation within 3 minutes",
            "response": ["Fire alarm", "Sprinkler activation", "Evacuation", "Fire department"]
        }
    ],
    "Medical": [
        {
            "name": "Cardiac Emergency",
            "risk": "Critical",
            "indicators": ["Sudden collapse", "Clutching chest", "Pale complexion", "Unresponsive"],
            "prediction": "Survival window: 4-6 minutes without CPR/AED",
            "response": ["CPR initiation", "AED deployment", "Call EMS", "Clear airway"]
        },
        {
            "name": "Mass Casualty Event",
            "risk": "Critical",
            "indicators": ["Multiple injuries", "Panic behavior", "Emergency calls spike"],
            "prediction": "Triage required - resources will be overwhelmed",
            "response": ["Activate MCI protocol", "Triage zones", "Resource allocation", "Hospital alert"]
        }
    ],
    "Environmental": [
        {
            "name": "Structural Compromise",
            "risk": "Critical",
            "indicators": ["Visible cracks", "Settling sounds", "Water damage", "Foundation shift"],
            "prediction": "Potential collapse - evacuation required",
            "response": ["Immediate evacuation", "Perimeter setup", "Engineering assessment", "Support structures"]
        },
        {
            "name": "Severe Weather Impact",
            "risk": "High",
            "indicators": ["Wind damage", "Flooding signs", "Power fluctuation", "Debris detection"],
            "prediction": "Infrastructure damage expected within 1-2 hours",
            "response": ["Shelter protocol", "Secure assets", "Backup power", "Communication plan"]
        }
    ]
}

# Display Threats
def get_color(risk):
    return {"Critical": "#FF3131", "High": "#FF6B35", "Medium": "#FFB800", "Low": "#00FF88"}.get(risk, "#8B9CB6")

# Stats Row
col1, col2, col3, col4 = st.columns(4)
all_threats = [t for threats in threat_database.values() for t in threats]
with col1:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">TOTAL PROFILES</p>
        <h2 style="color: #00F0FF; margin: 8px 0 0 0;">{len(all_threats)}</h2>
    </div>
    """, unsafe_allow_html=True)
with col2:
    critical = sum(1 for t in all_threats if t['risk'] == 'Critical')
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; border-left: 3px solid #FF3131;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">CRITICAL</p>
        <h2 style="color: #FF3131; margin: 8px 0 0 0;">{critical}</h2>
    </div>
    """, unsafe_allow_html=True)
with col3:
    high = sum(1 for t in all_threats if t['risk'] == 'High')
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; border-left: 3px solid #FF6B35;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">HIGH RISK</p>
        <h2 style="color: #FF6B35; margin: 8px 0 0 0;">{high}</h2>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">CATEGORIES</p>
        <h2 style="color: #A855F7; margin: 8px 0 0 0;">{len(threat_database)}</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Filter threats
if category == "All Threats":
    display_threats = [(cat, threat) for cat, threats in threat_database.items() for threat in threats]
else:
    display_threats = [(category, threat) for threat in threat_database.get(category, [])]

# Display threat cards
for cat, threat in display_threats:
    color = get_color(threat['risk'])
    risk_class = f"risk-{threat['risk'].lower()}"
    
    with st.expander(f"**{threat['name']}** — {threat['risk'].upper()}", expanded=False):
        st.markdown(f"""
        <div style="display: flex; gap: 8px; margin-bottom: 16px;">
            <span style="background: rgba(255,255,255,0.05); padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; color: #888;">📁 {cat}</span>
            <span style="background: {color}22; padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; color: {color}; border: 1px solid {color};">● {threat['risk']}</span>
        </div>
        """, unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("**🔍 Key Indicators**")
            for ind in threat['indicators']:
                st.markdown(f"- {ind}")
        with col_b:
            st.markdown("**🔮 Predicted Trajectory**")
            st.info(threat['prediction'])
        
        st.markdown("**🛡️ Response Protocol**")
        for i, resp in enumerate(threat['response']):
            st.markdown(f"{i+1}. {resp}")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace;">
        SENTINEL.AI v2.0 // Threat Intelligence Database // Pattern Recognition Library
    </p>
</div>
""", unsafe_allow_html=True)
