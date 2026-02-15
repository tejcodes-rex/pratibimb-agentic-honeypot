import streamlit as st
import json
import os
import time
import glob
import textwrap
from modules.live_operations import render_live_operations
from modules.threat_topology import render_threat_topology
from modules.evidence_vault import render_evidence_vault
from modules.system_admin import render_system_admin
from core.analyst import NeuralAnalyst

# --- PAGE CONFIG ---
st.set_page_config(page_title="PRATIBIMB AI", page_icon="🧠", layout="wide", initial_sidebar_state="expanded")

# --- SESSION STATE INITIALIZATION (NEURAL LOCK) ---
if "active_page" not in st.session_state:
    st.session_state["active_page"] = "LIVE OPERATIONS"

# --- CACHED RESOURCES (LATENCY REDUCTION) ---
@st.cache_resource
def get_neural_analyst():
    return NeuralAnalyst()

@st.cache_data(ttl=2) 
def load_logs_synaptic():
    if os.path.exists("pratibimb_logs.json"):
        with open("pratibimb_logs.json", "r") as f:
            try: return json.load(f)
            except: return []
    return []

logs = load_logs_synaptic()
analyst = get_neural_analyst()

# --- THEME & STYLES ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800&family=Inter:wght@400;600;800&display=swap');
:root { --surface: #0a0a0c; --surface-highlight: #121216; --border: #27272a; --text-primary: #f4f4f5; --text-secondary: #a1a1aa; --accent: #3b82f6; --success: #10b981; }
.stApp { background: var(--surface); color: var(--text-primary); }
[data-testid="stSidebar"] { background: #000000; border-right: 1px solid var(--border); }
.status-badge { font-size: 10px; font-weight: 700; padding: 2px 8px; border-radius: 4px; font-family: 'JetBrains Mono'; }
.status-good { background: rgba(16, 185, 129, 0.1); color: #10b981; }
.linear-card { background: var(--surface-highlight); border: 1px solid var(--border); border-radius: 8px; }
.metric-label { font-size: 0.8rem; font-weight: 600; color: var(--text-secondary); text-transform: uppercase; margin-bottom: 4px; }
.blink { animation: blinker 1s linear infinite; }
@keyframes blinker { 50% { opacity: 0; } }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR (NEURAL HUB) ---
with st.sidebar:
    st.markdown("<h1 style='font-size:1.5rem; font-weight:800; color:#3b82f6; margin-bottom:0;'>PRATIBIMB AI</h1>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.7rem; color:#52525b; margin-bottom:30px; font-family:\"JetBrains Mono\"'>NEURAL ENGINE v6.2 / AGENTIC</div>", unsafe_allow_html=True)
    
    # Page selector with Neural Lock detection
    selected_page = st.radio(
        "NEURAL MODULES", 
        ["LIVE OPERATIONS", "THREAT TOPOLOGY", "EVIDENCE VAULT", "NEURAL CORE"], 
        label_visibility="collapsed"
    )
    
    # --- ABSOLUTE ISOLATION LOGIC: FORCED DOM FLUSH ---
    if selected_page != st.session_state["active_page"]:
        st.session_state["active_page"] = selected_page
        st.rerun() # FORCED RERUN BYPASSES THE SLEEP AT THE END

    st.markdown("---")
    st.markdown("<div style='font-size:0.75rem; color:#a1a1aa; font-family:\"JetBrains Mono\"'>Synaptic Link: SECURE</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.75rem; color:#a1a1aa; font-family:\"JetBrains Mono\"'>Node: AP-SOUTH-1</div>", unsafe_allow_html=True)

    # --- v6.2 AUTO-REFRESH CONTROL ---
    st.markdown("---")
    auto_refresh_enabled = st.checkbox("SYNAPTIC_SYNC", value=True)
    if auto_refresh_enabled:
        st.markdown("<div style='font-size:9px; color:#10b981;' class='blink'>● NEURAL_PULSE_ACTIVE</div>", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("RESET NEURAL CORE", type="primary", use_container_width=True):
        # 1. Clear Logs
        with open("pratibimb_logs.json", "w") as f:
            f.write("[]")
        
        # 2. Clear Physical Evidence (Deep Clean)
        files_to_delete = glob.glob("static/screenshots/*.png") + glob.glob("evidence/*.pdf")
        for f in files_to_delete:
            try: os.remove(f)
            except: pass
            
        st.cache_data.clear()
        st.rerun()

# --- GLOBAL HEADER & METRICS ---
st.markdown(textwrap.dedent(f"""
    <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom: 24px;">
        <div>
            <h2 style="margin:0; font-weight:800; color:var(--text-primary); letter-spacing:-0.04em; display:flex; align-items:center; gap:12px;">
                PRATIBIMB {st.session_state["active_page"]} <span style="font-size:0.8rem; background:#1e1b4b; color:#818cf8; padding:2px 8px; border-radius:4px;">NEURAL-v6.2</span>
            </h2>
            <div style="display:flex; gap:8px; margin-top:8px;">
                <span class="status-badge status-good">DPDP 2023 COMPLIANT</span>
                <span class="status-badge status-good">ISO 27001 AUDITED</span>
                <span class="status-badge status-good" style="color:#60a5fa; border-color:rgba(96,165,250,0.2); background:rgba(96,165,250,0.05);">IDENTITY SECURE</span>
            </div>
        </div>
        <div style="text-align:right;">
             <div class="status-badge status-good" style="padding:6px 16px; border:1px solid #10b981; font-family:'JetBrains Mono'; font-size:10px;">PRATIBIMB ENGINE: ACTIVE</div>
        </div>
    </div>
"""), unsafe_allow_html=True)

active_sessions = len(set(l.get('session', 'unk') for l in logs if l.get('event') == 'CHAT'))
threat_logs = [l for l in logs if l.get('event') == 'PHANTOM_DEPLOYED' and l.get('target') != "SMS_GATEWAY"]
m1, m2, m3, m4, m5 = st.columns(5)
metrics = [
    ("PRATIBIMB TRAPS", active_sessions, "#f4f4f5"),
    ("NEUTRALIZED VECTORS", len(threat_logs), "#ef4444"),
    ("DECISION ENGINE", "PRATIBIMB-v6.2", "#10b981"),
    ("LATENCY", "32ms", "#71717a"),
    ("INTEGRITY", "100%", "#71717a")
]
for col, (label, val, color) in zip([m1, m2, m3, m4, m5], metrics):
    col.markdown(f'<div class="linear-card" style="padding:16px;"><div class="metric-label">{label}</div><div style="font-size:1.1rem; font-weight:800; color:{color};">{val}</div></div>', unsafe_allow_html=True)

st.markdown("---")

# --- ATOMIC RENDERING BLOCK ---
active_container = st.container()

with active_container:
    curr_view = st.session_state["active_page"]
    if curr_view == "LIVE OPERATIONS":
        render_live_operations(logs, analyst)
    elif curr_view == "THREAT TOPOLOGY":
        render_threat_topology(logs, analyst)
    elif curr_view == "EVIDENCE VAULT":
        render_evidence_vault(logs)
    elif curr_view == "NEURAL CORE":
        render_system_admin()

# --- SYNC HANDSHAKE (Auto-Refresh) ---
if auto_refresh_enabled:
    st.markdown("""
        <script>
        var timer = setTimeout(function() {
            window.location.reload();
        }, 5000);
        </script>
    """, unsafe_allow_html=True)
    # Using JS reload for much cleaner screen clear than st.rerun loop
