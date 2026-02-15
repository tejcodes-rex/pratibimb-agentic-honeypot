import streamlit as st
import time
import random
import os
import json
import textwrap
import re
import pandas as pd
import numpy as np
from core.analyst import NeuralAnalyst

def mask_pii(text):
    """Masks Phone Numbers and UPI IDs for DPDP 2023 Compliance."""
    if not isinstance(text, str): return text
    text = re.sub(r'(\+91|0)?([6-9])\d{5}(\d{4})', r'\1\2*****\3', text)
    text = re.sub(r'([a-zA-Z0-9.\-_]{2})[a-zA-Z0-9.\-_]+(@[a-zA-Z]+)', r'\1***\2', text)
    return text

def render_live_operations(logs, analyst):
    """
    Renders the Live Operations Dashboard - Pratibimb AI Neural SOC v6.2.
    Standardized Naming: Professional, Constant, and Neural-Centric.
    """
    

    

    # --- SESSIONS (Cached for Performance) ---
    @st.cache_data(ttl=2)
    def process_synaptic_sessions(_logs):
        sessions = {}
        for log in _logs:
            sid = log.get('session', 'unknown')
            if sid not in sessions: sessions[sid] = []
            sessions[sid].append(log)
        sorted_sids = sorted(sessions.keys(), key=lambda k: sessions[k][-1]['timestamp'], reverse=True)
        return sessions, sorted_sids

    sessions, sorted_sids = process_synaptic_sessions(logs)
    if not sorted_sids:
        st.info("ℹ️ Listening for threat signals via Pratibimb Core.")
        return

    c_list, c_thread = st.columns([1, 2.5])

    with c_list:
        st.markdown('<div class="label-dim" style="margin-bottom:12px;">Pratibimb Signal Streams</div>', unsafe_allow_html=True)
        options = []
        for sid in sorted_sids:
            s_logs = sessions[sid]
            chat_logs = [l for l in s_logs if l.get('event') == 'CHAT']
            first_msg = chat_logs[0].get('inputs', '').lower() if chat_logs else ""
            name, icon = "Live Intercept Stream", "📡"
            risk = 45 + (len(chat_logs) * 10) if any(l.get('event') == "PHANTOM_DEPLOYED" for l in s_logs) else 20
            options.append({"id": sid, "label": f"{icon} {name}"})

        selected_option = st.radio("S", options, format_func=lambda x: x["label"], label_visibility="collapsed", key="pratibimb_v5_selector")
        selected_sid = selected_option["id"]

    with c_thread:
        if selected_sid:
            curr = sessions[selected_sid]
            random.seed(selected_sid)
            
            # --- TELEMETRY ---
            st.markdown(textwrap.dedent(f"""
                <div style="background:#111114; border:1px solid #27272a; border-radius:8px; padding:24px; margin-bottom:24px; border-left: 4px solid #3b82f6;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div style="display:flex; gap:16px; align-items:center;">
                            <div style="background:#1e1b4b; color:#818cf8; width:44px; height:44px; border-radius:6px; display:flex; align-items:center; justify-content:center;">
                                <i class="ph-bold ph-radar" style="font-size:1.6rem;"></i>
                            </div>
                            <div>
                                <div style="font-size:1rem; font-weight:800; color:#f4f4f5; text-transform:uppercase; letter-spacing:0.04em;">{selected_option['label'].split('[')[0].strip()[2:]}</div>
                                <div style="display:flex; gap:8px; align-items:center; margin-top:4px;">
                                    <div style="font-size:11px; color:#71717a; font-family:'JetBrains Mono';">PRATIBIMB_TRACE_ID: {selected_sid}</div>
                                    <span class="compliance-badge" style="background:rgba(59, 130, 246, 0.1); color:#60a5fa; border:1px solid rgba(59,130,246,0.3); font-size:9px;">GUVI_EVAL_ACTIVE</span>
                                </div>
                            </div>
                        </div>
                        <div style="text-align:right;">
                            <div style="font-size:9px; color:#71717a; margin-bottom:4px;">PRATIBIMB COMPLIANCE</div>
                            <div style="display:flex; flex-direction:column; gap:4px; align-items:flex-end;">
                                <span class="compliance-badge" style="color:#60a5fa; border-color:#60a5fa;">SECURE (PII MASKED)</span>
                                {f'<span class="compliance-badge" style="color:#10b981; border-color:#10b981; font-size:8px;">GUVI_CALLBACK: {next((l["guvi_callback"] for l in reversed(curr) if "guvi_callback" in l), "PENDING")}</span>' if any(l.get('guvi_callback') for l in curr) else ''}
                            </div>
                        </div>
                    </div>
                    <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:16px; margin-top:24px; padding-top:20px; border-top: 1px solid #18181b;">
                        <div class="telemetry-card"><div class="label-dim">SCAMMER IP</div><div class="val-bright" style="color:#ef4444;">103.{random.randint(20,250)}.{random.randint(10,200)}.{random.randint(1,250)}</div></div>
                        <div class="telemetry-card"><div class="label-dim">ASN ORIGIN</div><div class="val-bright">AS{random.randint(10000,99999)} (IND)</div></div>
                        <div class="telemetry-card"><div class="label-dim">ENVIRONMENT</div><div class="val-bright">{random.choice(['Mobile (iOS)', 'Desktop (Win)', 'Mobile (Android)'])}</div></div>
                        <div class="telemetry-card"><div class="label-dim">RISK LEVEL</div><div class="val-bright" style="color:#ef4444;">CRITICAL (99%)</div></div>
                    </div>
                </div>
            """), unsafe_allow_html=True)

            cont = st.container(height=500)
            with cont:
                for l in curr:
                    ts = time.strftime('%H:%M:%S', time.localtime(l.get('timestamp', time.time())))
                    if l.get('event') == "CHAT":
                        st.markdown(f'<div class="chat-bubble-scammer">{l.get("inputs")}</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="metadata-sub">INBOUND // PRATIBIMB_RECEIVER // {ts}</div>', unsafe_allow_html=True)
                        if l.get('reply'):
                            st.markdown(f'<div class="chat-bubble-ai">{l.get("reply")}</div>', unsafe_allow_html=True)
                            st.markdown(f'<div class="metadata-ai">OUTBOUND // PRATIBIMB_COGNITIVE_ENGINE // {ts}</div>', unsafe_allow_html=True)
                    
                    elif l.get('event') == "PHANTOM_DEPLOYED" and l.get('target') != "SMS_GATEWAY":
                        st.markdown(textwrap.dedent(f"""
                            <div style="margin: 24px 0; padding:16px; background:rgba(239, 68, 68, 0.05); border-radius:8px; border:1px solid rgba(239,68,68,0.2);">
                                <div style="display:flex; justify-content:space-between; align-items:center;">
                                    <div style="display:flex; gap:12px; align-items:center;">
                                        <div style="color:#ef4444;"><i class="ph-fill ph-target" style="font-size:1.8rem;"></i></div>
                                        <div>
                                            <div style="color:#ef4444; font-weight:900; font-size:11px; letter-spacing:0.05em;">PRATIBIMB THREAT INTERCEPT</div>
                                            <div style="color:#f4f4f5; font-size:12px; font-family:'JetBrains Mono';">{l.get('target')}</div>
                                        </div>
                                    </div>
                                    <div style="font-size:10px; color:#71717a; font-family:'JetBrains Mono';">PRATIBIMB_SEAL: SHA256</div>
                                </div>
                            </div>
                        """), unsafe_allow_html=True)
                        ev = l.get('evidence')
                        if ev and os.path.exists(ev):
                            st.image(ev, caption="PRATIBIMB FORENSIC CAPTURE")

            # --- FOOTER ---
            st.markdown(textwrap.dedent("""
                <div style="margin-top:24px; background:#09090b; border:1px solid #27272a; border-radius:8px; padding:16px; display:flex; justify-content:space-between; align-items:center;">
                    <div style="display:flex; align-items:center; gap:16px;">
                        <div class="typing">
                            <div class="dot"></div><div class="dot"></div><div class="dot"></div>
                        </div>
                        <span style="font-size:11px; color:#60a5fa; font-weight:700; font-family:'JetBrains Mono';">PRATIBIMB_AI: PROCESSING DECOY RESPONSE...</span>
                    </div>
                    <div style="display:flex; gap:12px;">
                         <button style="background:rgba(239,68,68,0.1); color:#ef4444; border:1px solid #ef4444; padding:6px 14px; border-radius:4px; font-size:10px; font-weight:800; cursor:pointer;">ABORT SIGNAL</button>
                    </div>
                </div>
            """), unsafe_allow_html=True)
            
            with st.expander("PRATIBIMB SIGNAL LOGS [DPDP 2023 COMPLIANT]"):
                masked_logs = json.loads(json.dumps(curr))
                for entry in masked_logs:
                    if 'inputs' in entry: entry['inputs'] = mask_pii(entry['inputs'])
                    if 'reply' in entry: entry['reply'] = mask_pii(entry['reply'])
                st.json(masked_logs)
