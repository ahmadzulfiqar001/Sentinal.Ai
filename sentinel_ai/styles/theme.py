"""
SENTINEL.AI Premium Theme System
Ultra-clean glassmorphism design with neon accents
"""

def get_premium_css():
    """Returns the complete CSS theme for SENTINEL.AI"""
    return """
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700;800&family=Outfit:wght@300;400;500;600;700;800&display=swap');

    :root {
        --primary: #FF3131;
        --primary-glow: rgba(255, 49, 49, 0.4);
        --accent-cyan: #00F0FF;
        --accent-purple: #A855F7;
        --accent-green: #00FF88;
        --bg-dark: #0A0D12;
        --bg-card: rgba(15, 20, 30, 0.8);
        --bg-glass: rgba(255, 255, 255, 0.03);
        --border-subtle: rgba(255, 255, 255, 0.08);
        --text-primary: #FFFFFF;
        --text-secondary: #8B9CB6;
        --text-muted: #4A5568;
        --gradient-primary: linear-gradient(135deg, #FF3131 0%, #FF6B6B 100%);
        --gradient-dark: radial-gradient(ellipse at top right, #1a1c2e 0%, #0A0D12 50%, #0A0D12 100%);
    }

    /* Base App Styling */
    .stApp {
        background: var(--gradient-dark);
        font-family: 'Outfit', sans-serif;
    }

    .stApp > header {
        background: transparent;
    }

    /* Hide Streamlit Branding */
    #MainMenu, footer, header[data-testid="stHeader"] {
        visibility: hidden;
    }

    /* Typography */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'JetBrains Mono', monospace !important;
        color: var(--text-primary) !important;
        letter-spacing: -0.5px;
    }

    p, span, label, .stMarkdown {
        color: var(--text-secondary);
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: var(--bg-card);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 24px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .glass-card:hover {
        border-color: rgba(255, 255, 255, 0.15);
        transform: translateY(-2px);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
    }

    /* Risk Level Cards */
    .risk-critical {
        border-left: 4px solid var(--primary) !important;
        box-shadow: 0 0 30px var(--primary-glow);
        animation: pulse-critical 2s infinite;
    }

    .risk-high {
        border-left: 4px solid #FF6B35 !important;
    }

    .risk-medium {
        border-left: 4px solid #FFB800 !important;
    }

    .risk-low {
        border-left: 4px solid var(--accent-green) !important;
    }

    @keyframes pulse-critical {
        0%, 100% { box-shadow: 0 0 20px rgba(255, 49, 49, 0.3); }
        50% { box-shadow: 0 0 40px rgba(255, 49, 49, 0.6); }
    }

    /* Neon Glow Effects */
    .neon-text {
        text-shadow: 0 0 10px var(--accent-cyan), 0 0 20px var(--accent-cyan), 0 0 40px var(--accent-cyan);
    }

    .neon-border {
        box-shadow: 0 0 15px var(--accent-cyan), inset 0 0 15px rgba(0, 240, 255, 0.1);
    }

    /* Premium Buttons */
    .stButton > button {
        background: var(--gradient-primary) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
        padding: 0.75rem 2rem !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 15px var(--primary-glow) !important;
    }

    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02) !important;
        box-shadow: 0 8px 25px var(--primary-glow) !important;
    }

    .stButton > button:active {
        transform: translateY(-1px) scale(0.98) !important;
    }

    /* Input Fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div {
        background: var(--bg-glass) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 12px !important;
        color: var(--text-primary) !important;
        font-family: 'Outfit', sans-serif !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--accent-cyan) !important;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.2) !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0D1117 0%, #0A0D12 100%) !important;
        border-right: 1px solid var(--border-subtle);
    }

    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: var(--text-primary) !important;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        padding: 16px;
    }

    [data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace !important;
        color: var(--accent-cyan) !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: var(--bg-glass);
        border-radius: 12px;
        padding: 4px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: var(--text-secondary);
        font-family: 'JetBrains Mono', monospace;
        font-weight: 500;
    }

    .stTabs [aria-selected="true"] {
        background: var(--gradient-primary) !important;
        color: white !important;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background: var(--bg-glass) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 12px !important;
        color: var(--text-primary) !important;
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Alerts & Info Boxes */
    .stAlert {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 12px !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-color: var(--primary) transparent transparent transparent !important;
    }

    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: var(--bg-glass);
        border: 2px dashed var(--border-subtle);
        border-radius: 16px;
        padding: 20px;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: var(--accent-cyan);
    }

    /* Camera Input */
    .stCameraInput > div {
        border-radius: 16px;
        overflow: hidden;
    }

    /* Progress Bar */
    .stProgress > div > div {
        background: var(--gradient-primary) !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-dark);
    }

    ::-webkit-scrollbar-thumb {
        background: var(--border-subtle);
        border-radius: 4px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--text-muted);
    }

    /* Custom Header Classes */
    .hero-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FFFFFF 0%, #8B9CB6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        line-height: 1.1;
    }

    .hero-subtitle {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1rem;
        color: var(--text-muted);
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-top: 8px;
    }

    .section-header {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-muted);
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .section-header::before {
        content: '';
        width: 12px;
        height: 2px;
        background: var(--primary);
    }

    /* Status Indicators */
    .status-online {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        color: var(--accent-green);
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
    }

    .status-online::before {
        content: '';
        width: 8px;
        height: 8px;
        background: var(--accent-green);
        border-radius: 50%;
        animation: blink 2s infinite;
    }

    @keyframes blink {
        0%, 50%, 100% { opacity: 1; }
        25%, 75% { opacity: 0.4; }
    }

    /* Floating Animation */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }

    .floating {
        animation: float 3s ease-in-out infinite;
    }

    /* Shimmer Effect */
    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    .shimmer {
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        background-size: 200% 100%;
        animation: shimmer 2s infinite;
    }
</style>
"""


def get_sidebar_nav():
    """Returns sidebar navigation HTML"""
    return """
    <div style="text-align: center; margin-bottom: 30px;">
        <h1 style="font-size: 1.8rem; margin: 0;">🛡️ SENTINEL.AI</h1>
        <p class="hero-subtitle" style="font-size: 0.7rem; margin-top: 5px;">RISK INTELLIGENCE PLATFORM</p>
    </div>
    """


def get_page_header(title: str, subtitle: str = ""):
    """Returns styled page header HTML"""
    return f"""
    <div style="margin-bottom: 40px;">
        <h1 class="hero-title" style="font-size: 2.5rem;">{title}</h1>
        <p class="hero-subtitle">{subtitle}</p>
    </div>
    """


def get_metric_card(label: str, value: str, color: str = "#00F0FF"):
    """Returns styled metric card HTML"""
    return f"""
    <div class="glass-card" style="text-align: center; padding: 20px;">
        <p style="color: var(--text-muted); font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; margin: 0 0 8px 0;">{label}</p>
        <h2 style="color: {color}; font-size: 2rem; margin: 0; font-family: 'JetBrains Mono', monospace;">{value}</h2>
    </div>
    """


def get_risk_badge(risk_level: str):
    """Returns styled risk level badge"""
    colors = {
        "Critical": ("#FF3131", "pulse-critical"),
        "High": ("#FF6B35", ""),
        "Medium": ("#FFB800", ""),
        "Low": ("#00FF88", "")
    }
    color, animation = colors.get(risk_level, ("#8B9CB6", ""))
    
    return f"""
    <div class="glass-card risk-{risk_level.lower()}" style="display: inline-block; padding: 8px 20px;">
        <span style="color: {color}; font-family: 'JetBrains Mono', monospace; font-weight: 700; letter-spacing: 2px;">
            ● {risk_level.upper()}
        </span>
    </div>
    """
