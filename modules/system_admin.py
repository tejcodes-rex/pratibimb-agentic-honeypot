import streamlit as st
import os
import time
import random
import pandas as pd
import numpy as np
import textwrap
import psutil
import datetime

def render_system_admin():
    """
    Renders the Pratibimb Neural Core - v6.2 (Agentic Edition).
    Focus: Synaptic Telemetry & Cognitive Audit.
    """


    t1, t2, t3, t4 = st.columns(4)
    cpu_p = psutil.cpu_percent()
    mem = psutil.virtual_memory()
    uptime = str(datetime.timedelta(seconds=int(time.time() - psutil.boot_time())))
    
    with t1: st.markdown(f'<div class="kernel-metric-card"><div class="kernel-label">NEURAL LOAD</div><div class="kernel-value">{cpu_p}%</div><div class="kernel-sub">SYNAPSE_COUNT: {psutil.cpu_count() * 1024}k</div></div>', unsafe_allow_html=True)
    with t2: st.markdown(f'<div class="kernel-metric-card"><div class="kernel-label">COGNITIVE_BUFFER</div><div class="kernel-value">{mem.available // (1024*1024)}MB</div><div class="kernel-sub">PRESSURE: {mem.percent}%</div></div>', unsafe_allow_html=True)
    with t3: st.markdown(f'<div class="kernel-metric-card"><div class="kernel-label">UPTIME_SINCE_BOOT</div><div class="kernel-value">{uptime}</div><div class="kernel-sub">AGENT_MODE: PERSISTENT</div></div>', unsafe_allow_html=True)
    with t4: st.markdown(f'<div class="kernel-metric-card"><div class="kernel-label">SYNAPTIC_ENTROPY</div><div class="kernel-value">{random.randint(3900, 4096)}b</div><div class="kernel-sub">NOISE_LEVEL: LOW</div></div>', unsafe_allow_html=True)

    st.markdown("---")
    
    c_console, c_actions = st.columns([2, 1])
    with c_console:
        st.markdown('<div class="metric-label" style="font-size:0.85rem; margin-bottom:12px;">Neural Audit Stream</div>', unsafe_allow_html=True)
        st.markdown(textwrap.dedent(f"""
            <div class="terminal-body">
                <div>[NEURAL] {datetime.datetime.now().strftime("%Y.%m.%d %H:%M:%S")} Initiating synaptic handshake...</div>
                <div>[CORE] Found {psutil.cpu_count()} logical compute clusters. Calibrating weights...</div>
                <div>[AGENT] Analyzing incoming signal SESS_TEST_MEWAT_01. Intent: SCAM - High Confidence.</div>
                <div style="color:#10b981;">[SUCCESS] Cognitive defense engaged. Scammer isolated in Phantom Sandbox.</div>
                <br>
                <div style="display:flex; align-items:center gap:8px;">
                    <span style="color:#3b82f6;">root@pratibimb-neural-ai:~$</span> <span class="blink">_</span>
                </div>
            </div>
        """), unsafe_allow_html=True)

    with c_actions:
        st.markdown('<div class="metric-label" style="font-size:0.85rem; margin-bottom:12px;">Synaptic Actions</div>', unsafe_allow_html=True)
        if st.button("SYNAPTIC_ROTATION", use_container_width=True): st.toast("Neural session keys rotated.")
        if st.button("RESET_MODALITY", type="primary", use_container_width=True): st.toast("Inference buffers flushed.")
        if st.button("NEURAL_PURGE", use_container_width=True):
            try:
                import glob
                for f in glob.glob("evidence/*.pdf") + ["pratibimb_logs.json"]:
                    if os.path.exists(f): os.remove(f)
                st.toast("Forensic environment sanitized.")
            except: pass
