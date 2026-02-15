import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk
import random
import textwrap

INDIAN_CITIES = {
    "Mumbai": [19.0760, 72.8777], "Delhi": [28.7041, 77.1025], "Bangalore": [12.9716, 77.5946],
    "Hyderabad": [17.3850, 78.4867], "Chennai": [13.0827, 80.2707], "Kolkata": [22.5726, 88.3639],
    "Pune": [18.5204, 73.8567], "Jaipur": [26.9124, 75.7873], "Lucknow": [26.8467, 80.9462],
    "Patna": [25.5941, 85.1376], "Bhopal": [23.2599, 77.4126]
}

SCAM_HUB_COORDS = [
    {"name": "JAM-A-01 (Jamtara)", "coord": [86.8373, 23.9458], "asn": "ASN-45812"},
    {"name": "MEW-B-02 (Mewat)", "coord": [77.0263, 28.0163], "asn": "ASN-55619"},
    {"name": "BHA-C-03 (Bharatpur)", "coord": [77.4891, 27.2152], "asn": "ASN-24150"},
    {"name": "NOI-D-04 (Noida)", "coord": [77.3605, 28.6041], "asn": "ASN-58479"},
    {"name": "KOL-E-05 (Kolkata Hub)", "coord": [88.3639, 22.5726], "asn": "ASN-12341"}
]

def render_threat_topology(logs, analyst):


    c_list, c_map = st.columns([1, 2.5])

    with c_list:
        st.markdown('<div class="label-dim" style="font-size:0.8rem; margin-bottom:12px;">Neural Attribution Hubs</div>', unsafe_allow_html=True)
        threat_logs = [l for l in logs if l.get('event') == 'PHANTOM_DEPLOYED']
        
        table_html = '<table class="attribution-table"><thead><tr><th>HUB</th><th>NEURAL_IDS</th></tr></thead><tbody>'
        if threat_logs:
            for l in threat_logs[-8:]:
                hub_name = l.get('origin_hub', "KOL-E-05 (Kolkata Hub)").split('(')[0]
                table_html += f"<tr><td>{hub_name}</td><td>SIG-{str(abs(hash(l.get('target', ''))) % 999).zfill(3)}</td></tr>"
        else:
            table_html += "<tr><td colspan='2'>LISTENING...</td></tr>"
        table_html += '</tbody></table>'
        st.markdown(table_html, unsafe_allow_html=True)

    with c_map:
        heatmap_data = []
        arcs = []
        text_data = []

        # Static Hubs
        for h in SCAM_HUB_COORDS:
            heatmap_data.append({"position": h['coord'], "weight": 10})
            text_data.append({"position": h['coord'], "text": h['name'].split('(')[0], "color": [255, 77, 77, 255], "size": 16, "offset": [0, -12]})

        # Live Arcs
        if threat_logs:
            for l in threat_logs:
                hub_meta = l.get('origin_hub', "KOL-E-05 (Kolkata Hub)")
                hub_obj = next((h for h in SCAM_HUB_COORDS if h['name'] == hub_meta), SCAM_HUB_COORDS[4])
                v_name, v_coord = random.choice(list(INDIAN_CITIES.items()))
                target_pos = [v_coord[1], v_coord[0]]
                arcs.append({"source": hub_obj['coord'], "target": target_pos, "source_color": [255, 77, 77], "target_color": [96, 165, 250]})
                text_data.append({"position": target_pos, "text": v_name.upper(), "color": [96, 165, 250, 255], "size": 12, "offset": [0, 10]})
                heatmap_data.append({"position": hub_obj['coord'], "weight": 20})

        view_state = pdk.ViewState(latitude=21.5, longitude=78.9, zoom=3.8, pitch=40)
        layers = [
            pdk.Layer("HeatmapLayer", data=heatmap_data, get_position="position", get_weight="weight", radius_pixels=40, opacity=0.7),
            pdk.Layer("ArcLayer", data=arcs, get_source_position="source", get_target_position="target", get_source_color="source_color", get_target_color="target_color", get_width=2),
            pdk.Layer("TextLayer", data=text_data, get_position="position", get_text="text", get_size="size", get_color="color", get_pixel_offset="offset", background=True, get_background_color=[0,0,0,180], font_family="'JetBrains Mono'")
        ]
        st.pydeck_chart(pdk.Deck(layers=layers, initial_view_state=view_state, map_style="mapbox://styles/mapbox/dark-v10"), use_container_width=True)
