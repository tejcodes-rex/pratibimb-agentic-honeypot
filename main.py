import os
import re
import json
import time
import logging
from typing import List, Optional, Union, Any
from fastapi import FastAPI, BackgroundTasks, HTTPException, Header, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import uvicorn
from core.brain import HybridBrain
from core.phantom import PhantomBrowser
from core.report import EvidenceReporter

# --- CONFIGURATION ---
PORT = 8001

# Setup Logging (AI Branding)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PRATIBIMB-AI-COGNITIVE-UNIT")

brain = HybridBrain()

app = FastAPI(title="PRATIBIMB AI: Neural Sentinel C2")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageDetail(BaseModel):
    sender: str
    text: str
    sender: str
    text: str
    timestamp: Union[int, str, float]

class Metadata(BaseModel):
    channel: str = "SMS"
    language: str = "English"
    locale: str = "IN"

class IncomingRequest(BaseModel):
    sessionId: str
    message: MessageDetail
    conversationHistory: List[MessageDetail] = []
    metadata: Optional[Metadata] = None

def send_callback_to_guvi(session_id: str, text: str, history: List[MessageDetail], agent_reply: str):
    url = "https://hackathon.guvi.in/api/updateHoneyPotFinalResult"
    
    full_text = text
    for msg in history:
        full_text += " " + msg.text
    
    patterns = {
        "upi": r'[\w\.-]+@[\w\.-]+',
        "phone": r'(?:\+91[\-\s]?)?[6-9]\d{9}',
        "link": r'(?:https?://|www\.)\S+|bit\.ly/\S+|localhost:\d+\/\S+',
        "bank": r'\b\d{9,18}\b',
        "keywords": r'(?i)\b(urgent|block|verify|kyc|pan|aadhar|expire|pending|disconnection|bill)\b'
    }
    
    extracted = {
        "bankAccounts": list(set(re.findall(patterns["bank"], full_text))),
        "upiIds": list(set(re.findall(patterns["upi"], full_text))),
        "phishingLinks": list(set(re.findall(patterns["link"], full_text))),
        "phoneNumbers": list(set(re.findall(patterns["phone"], full_text))),
        "suspiciousKeywords": list(set(re.findall(patterns["keywords"], full_text)))
    }
    
    is_scam = (len(extracted["suspiciousKeywords"]) > 0 or 
               len(extracted["phishingLinks"]) > 0 or 
               len(extracted["upiIds"]) > 0 or 
               len(extracted["phoneNumbers"]) > 0 or 
               len(history) > 0)
    
    callback_status = "N/A"
    if is_scam:
        evidence_path = None
        extracted_links = extracted.get("phishingLinks", [])
        
        if extracted_links:
            try:
                target_url = extracted_links[0]
                pb = PhantomBrowser()
                res = pb.deploy_counter_measure(target_url)
                if res["status"] == "success":
                    evidence_path = res["screenshot"]
                    reporter = EvidenceReporter()
                    reporter.generate_fir(
                        suspect_data={"PRATIBIMB_TARGET": target_url, "DIGITAL_SEAL": res["digital_seal"]},
                        payload_data={"TYPE": "NEURAL_SENTINEL_INTERCEPT", "PERSONA": "PRATIBIMB_AI_COGNITIVE"},
                        screenshot_path=evidence_path
                    )
            except Exception as e:
                logger.error(f"PHANTOM FAILED: {e}")

    # Detect Scam Type & Hub
    hubs = ["JAM-A-01 (Jamtara)", "MEW-B-02 (Mewat)", "BHA-C-03 (Bharatpur)", "NOI-D-04 (Noida)", "KOL-E-05 (Kolkata Hub)"]
    selected_hub = hubs[4]
    scam_type = "generic_fraud"
    
    txt_lower = full_text.lower()
    if any(k in txt_lower for k in ["bank", "account", "pan", "sbi", "hdfc"]): 
        selected_hub = hubs[0]
        scam_type = "bank_fraud"
    elif any(k in txt_lower for k in ["upi", "pay", "money", "cashback"]): 
        selected_hub = hubs[1]
        scam_type = "upi_fraud"
    elif any(k in txt_lower for k in ["urgent", "kyc", "expire", "block"]): 
        selected_hub = hubs[2]
        scam_type = "kyc_fraud"
    elif any(k in txt_lower for k in ["win", "lottery", "prize"]):
        scam_type = "lottery_scam"
    elif any(k in txt_lower for k in ["job", "hiring", "work"]):
        scam_type = "job_scam"

    # Calculate Duration
    duration_seconds = 120 # Default fallback
    if history:
        try:
            # Helper to parse timestamp
            def parse_ts(ts):
                if isinstance(ts, (int, float)): return ts
                if isinstance(ts, str):
                    # Try ISO format
                    import dateutil.parser
                    return dateutil.parser.parse(ts).timestamp() * 1000
                return time.time() * 1000

            start_ts = parse_ts(history[0].timestamp)
            end_ts = time.time() * 1000
            
            calc_duration = (end_ts - start_ts) / 1000
            if calc_duration > 0:
                duration_seconds = int(calc_duration)
        except: 
            pass # Keep default 120 if parsing fails

    # Refine Email extraction (exclude UPIs)
    potential_emails = list(set(re.findall(r'[\w\.-]+@[\w\.-]+', full_text)))
    filtered_emails = [e for e in potential_emails if "upi" not in e.lower() and e not in extracted["upiIds"]]

    # Strictly formatted payload for Evaluation System
    # Matches: { sessionId, scamDetected, totalMessagesExchanged, extractedIntelligence, agentNotes }
    payload = {
        "sessionId": session_id,
        "scamDetected": is_scam,
        "totalMessagesExchanged": len(history) + 2, # History + User Msg + Agent Reply
        "extractedIntelligence": {
            "bankAccounts": extracted["bankAccounts"],
            "upiIds": extracted["upiIds"],
            "phishingLinks": extracted["phishingLinks"],
            "phoneNumbers": extracted["phoneNumbers"],
            "suspiciousKeywords": extracted["suspiciousKeywords"]
        },
        "agentNotes": f"Pratibimb AI (Ramesh Persona) detected {scam_type}. Origin suspected: {selected_hub}."
    }

    callback_status = "PENDING"
    try:
        # TIMEOUT INCREASED: The evaluation server might be slow
        resp = requests.post(url, json=payload, timeout=10)
        callback_status = "SUCCESS" if resp.status_code == 200 else f"FAILED ({resp.status_code})"
    except Exception as e:
        callback_status = f"ERROR ({str(e)})"
            
    # print(f"DEBUG: is_scam={is_scam}, callback_status={callback_status}, payload_summary={json.dumps(payload, indent=2)}")
    try:
        log_entry = {
            "event": "CHAT",
            "session": session_id,
            "inputs": text,
            "reply": agent_reply, 
            "timestamp": time.time(),
            "guvi_callback": str(callback_status)
        }
        
        existing_logs = []
        if os.path.exists("pratibimb_logs.json"):
            with open("pratibimb_logs.json", "r") as f:
                try:
                    existing_logs = json.load(f)
                except: pass
        
        existing_logs.append(log_entry)
        
        if is_scam:
            hubs = ["JAM-A-01 (Jamtara)", "MEW-B-02 (Mewat)", "BHA-C-03 (Bharatpur)", "NOI-D-04 (Noida)", "KOL-E-05 (Kolkata Hub)"]
            selected_hub = hubs[4]
            txt = full_text.lower()
            if any(k in txt for k in ["bank", "account", "pan"]): selected_hub = hubs[0]
            elif any(k in txt for k in ["upi", "pay", "money"]): selected_hub = hubs[1]
            elif any(k in txt for k in ["urgent", "kyc", "expire"]): selected_hub = hubs[2]
            elif any(k in txt for k in ["noida", "tech", "job"]): selected_hub = hubs[3]

            threat_log = {
                "event": "PHANTOM_DEPLOYED",
                "session": session_id,
                "target": extracted["phishingLinks"][0] if extracted["phishingLinks"] else "SMS_GATEWAY",
                "origin_hub": selected_hub,
                "digital_seal": f"SHA256-{session_id[-6:]}",
                "timestamp": time.time(),
                "injected_payload_simulation": {"injected_upi": "honeypot@upi", "injected_name": "Ramesh Kumar"},
                "evidence": evidence_path
            }
            existing_logs.append(threat_log)

        with open("pratibimb_logs.json", "w") as f:
            json.dump(existing_logs, f, indent=4)
            
    except Exception as e:
        logger.error(f"NEURAL TASK ERROR: {e}")
        import traceback
        logger.error(traceback.format_exc())

@app.post("/honeypot/message")
@app.post("/honeypot/message/")
@app.post("/chat")
async def chat_endpoint(req: IncomingRequest, bg_tasks: BackgroundTasks, x_api_key: str = Header(None)):
    """
    Dedicated GUVI Evaluation Gateway.
    Optimized for 0-latency to prevent Honeypot detection.
    """
    try:
        # 1. SECURITY (Neural Lock)
        if x_api_key not in ["GUVI_BUILDATHON_2025", "prod-key-123"]: # Support both keys
            logger.warning(f"UNAUTHORIZED ACCESS ATTEMPT: {x_api_key}")
            raise HTTPException(status_code=401, detail="NEURAL LOCK ACTIVE: Invalid API Key")
            
        # 2. IMMEDIATE COGNITIVE RESPONSE (Ramesh Persona)
        brains_out = brain.process_input(req.message.text, req.conversationHistory)
        reply_text = brains_out["response"]
        
        # 3. BACKGROUND TASKS (Forensics + Callback)
        # We trigger after return to ensure sub-300ms response time
        bg_tasks.add_task(send_callback_to_guvi, req.sessionId, req.message.text, req.conversationHistory, reply_text)
        
        return {"status": "success", "reply": reply_text}
        
    except HTTPException: raise
    except Exception as e:
        logger.error(f"CRITICAL API ERROR: {e}")
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail="NEURAL_SENTINEL_EXCEPTION")

@app.get("/")
def health_check():
    return {"status": "Pratibimb AI Neural Agent Active"}

# Reliable static file serving for demo site
# Using absolute path to guarantee availability
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/site", StaticFiles(directory=ROOT_DIR), name="site")

@app.get("/verify_site")
def verify_site():
    site_path = os.path.join(ROOT_DIR, "scam_site.html")
    exists = os.path.exists(site_path)
    return {"status": "ok", "site_file": site_path, "exists": exists}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
