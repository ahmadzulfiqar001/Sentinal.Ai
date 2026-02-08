"""
SENTINEL.AI - Reports & Analytics
Analysis history and export center
"""
import streamlit as st
import json
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from styles.theme import get_premium_css, get_page_header

# Page Config
st.set_page_config(
    page_title="Reports | SENTINEL.AI",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_premium_css(), unsafe_allow_html=True)

# Initialize session state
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
    
    st.markdown("### 🗂️ Report Options")
    export_format = st.selectbox("Export Format", ["JSON", "CSV", "PDF (Coming Soon)"])
    
    st.markdown("---")
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.analysis_history = []
        st.success("History cleared!")

# Header
st.markdown(get_page_header("Reports & Analytics", "// ANALYSIS HISTORY & EXPORT CENTER"), unsafe_allow_html=True)

# Stats Overview
col1, col2, col3, col4 = st.columns(4)

history = st.session_state.analysis_history

with col1:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">TOTAL ANALYSES</p>
        <h2 style="color: #00F0FF; margin: 8px 0 0 0;">{len(history)}</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    critical_count = sum(1 for r in history if r.get('risk_level') == 'Critical')
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; border-left: 3px solid #FF3131;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">CRITICAL</p>
        <h2 style="color: #FF3131; margin: 8px 0 0 0;">{critical_count}</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    high_count = sum(1 for r in history if r.get('risk_level') == 'High')
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; border-left: 3px solid #FF6B35;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">HIGH RISK</p>
        <h2 style="color: #FF6B35; margin: 8px 0 0 0;">{high_count}</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    avg_conf = sum(r.get('confidence', 0) for r in history) / len(history) if history else 0
    st.markdown(f"""
    <div class="glass-card" style="text-align: center;">
        <p style="color: #666; font-size: 0.7rem; margin: 0;">AVG CONFIDENCE</p>
        <h2 style="color: #A855F7; margin: 8px 0 0 0;">{avg_conf:.0f}%</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Analysis History
st.markdown('<p class="section-header">ANALYSIS HISTORY</p>', unsafe_allow_html=True)

if history:
    for idx, report in enumerate(reversed(history)):
        risk = report.get('risk_level', 'Unknown')
        color_map = {"Low": "#00FF88", "Medium": "#FFB800", "High": "#FF6B35", "Critical": "#FF3131"}
        r_color = color_map.get(risk, "#888")
        
        with st.expander(f"Report #{len(history) - idx} — {risk.upper()} ({report.get('confidence', 0):.0f}% confidence)", expanded=(idx == 0)):
            col_a, col_b = st.columns([2, 1])
            
            with col_a:
                st.markdown(f"""
                <div class="glass-card risk-{risk.lower()}" style="margin-bottom: 16px;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <span style="color: {r_color}; font-size: 1.5rem; font-weight: 700;">{risk.upper()}</span>
                        </div>
                        <div>
                            <span style="color: #00F0FF; font-family: 'JetBrains Mono';">{report.get('confidence', 0):.0f}%</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("**Situation Summary**")
                st.write(report.get('situation_summary', 'N/A'))
                
                st.markdown("**Prediction**")
                st.info(report.get('prediction', 'N/A'))
                
                st.markdown("**Reasoning**")
                st.write(report.get('reasoning', 'N/A'))
            
            with col_b:
                st.markdown("**Recommended Actions**")
                for i, action in enumerate(report.get('recommended_actions', [])):
                    st.markdown(f"{i+1}. {action}")
                
                st.markdown("**Monitoring Protocol**")
                for mode in report.get('monitoring_mode', []):
                    st.markdown(f"• {mode}")
                
                if report.get('data_gaps'):
                    st.warning(f"Data Gaps: {', '.join(report.get('data_gaps', []))}")
            
            # Download button for individual report
            st.download_button(
                label="📥 Download This Report",
                data=json.dumps(report, indent=2),
                file_name=f"sentinel_report_{len(history) - idx}.json",
                mime="application/json",
                key=f"dl_{idx}"
            )
else:
    st.markdown("""
    <div class="glass-card" style="text-align: center; padding: 60px 40px;">
        <div style="font-size: 4rem; margin-bottom: 20px;">📋</div>
        <h3 style="color: white; margin: 0 0 10px 0;">NO REPORTS YET</h3>
        <p style="color: #666; margin: 0;">Complete an analysis in Command Center to see reports here</p>
    </div>
    """, unsafe_allow_html=True)

# Bulk Export
if history:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p class="section-header">BULK EXPORT</p>', unsafe_allow_html=True)
    
    col_export1, col_export2 = st.columns(2)
    
    with col_export1:
        all_reports_json = json.dumps(history, indent=2)
        st.download_button(
            label="📥 Download All Reports (JSON)",
            data=all_reports_json,
            file_name=f"sentinel_all_reports_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    with col_export2:
        # CSV export
        if export_format == "CSV":
            import io
            csv_data = io.StringIO()
            csv_data.write("risk_level,confidence,situation_summary,prediction\n")
            for r in history:
                csv_data.write(f'"{r.get("risk_level", "")}",{r.get("confidence", 0)},"{r.get("situation_summary", "")}","{r.get("prediction", "")}"\n')
            
            st.download_button(
                label="📥 Download All Reports (CSV)",
                data=csv_data.getvalue(),
                file_name=f"sentinel_all_reports_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.button("📄 PDF Export (Coming Soon)", disabled=True, use_container_width=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
    <p style="color: #444; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace;">
        SENTINEL.AI v2.0 // Reports & Analytics // Export Center
    </p>
</div>
""", unsafe_allow_html=True)
