# Pratibimb AI: Agentic Neural Sentinel
### 🛡️ Cognitive Anti-Fraud Honeypot | GUVI Buildathon 2025

![Pratibimb AI Banner](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Security](https://img.shields.io/badge/Security-Agentic-red) ![License](https://img.shields.io/badge/License-MIT-grey)

## 📖 Description
**Pratibimb AI** is an enterprise-grade **Agentic Honey-Pot** designed to proactively defend against digital financial fraud. Unlike passive recording systems, Pratibimb employs a **Cognitive AI Persona ("Ramesh Kumar")** to actively engage scammers in realistic, multi-turn conversations.

The system goes beyond simple chat; it includes a **Phantom Intercept Sandbox** that safely visits phishing links to capture forensic evidence, a **Neural Dashboard** for live threat monitoring, and automated **Law-Enforcement Grade Reporting (FIR)**.

## 🛠️ Tech Stack
- **Core Framework**: Python 3.9+, FastAPI (High-performance Async API)
- **Cognitive Engine**: Hybrid Neuro-Symbolic Logic (Regex + Contextual Intent Classification)
- **Active Intercept**: Selenium WebDriver (Headless Chrome) for safe link detonation
- **Visualization**: Streamlit (Real-time SOC Dashboard)
- **Forensics**: FPDF (Cryptographic PDF Generation), NetworkX (Scam Topology Mapping)
- **Deployment**: Docker, Uvicorn, LocalTunnel

## 🚀 Setup Instructions

### 1. Prerequisites
- Python 3.9 or higher
- Google Chrome (for Phantom Intercept module)

### 2. Clone the Repository
```bash
git clone https://github.com/tejcodes-rex/pratibimb-agentic-honeypot.git
cd pratibimb-agentic-honeypot
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
Create a `.env` file from the template:
```bash
cp .env.example .env
# Open .env and ensure keys are set (Default keys provided for Buildathon)
```

### 5. Launch Application
We provide a unified launcher for the API, Dashboard, and Tunnel:
**Windows**:
```powershell
.\ULTIMATE_DEMO_LAUNCHER.bat
```
**Linux/Mac**:
```bash
uvicorn main:app --host 0.0.0.0 --port 8001 &
streamlit run dashboard.py --server.port 8501
```

## 🔗 API Endpoint (Submission Details)
- **Public URL**: `https://pratibimb-honey-pot-v1-uq7dufqypa-uc.a.run.app/honeypot/message/`
- **Method**: `POST`
- **Authentication**: `x-api-key: (Ask Admin for Secret Key)`
- **Response Time**: < 300ms (Optimized for undetectability)

## 🧠 Approach & Architecture

### 1. Scam Detection (The Neural Core)
The system aims to identify fraudulent intent without triggering false positives.
- **Keyword & Intent Analysis**: Real-time evaluation of message content for urgency, financial demands, and KYC threats.
- **Pattern Matching**: optimized Regex engines to identify UPI handles, bank accounts, and non-standard phone number formats (e.g., `+91-XXXXX`).

### 2. Intelligence Extraction (The Analyst)
Once a threat is identified, the system silently harvests data:
- **Financial Entities**: Extracts UPI IDs (`scammer@bank`) and Account Numbers.
- **Digital Footprint**: Captures Phishing URLs.
- **Attribution**: Maps the probable "Scam Hub" (e.g., Jamtara, Mewat) based on linguistic markers.

### 3. Engagement Strategy (The Persona)
To keep the scammer online and extract maximum intelligence, we use the **"Ramesh Kumar" Persona**:
- **Simulated Vulnerability**: Plays the role of a confused, elderly citizen to lower the scammer's guard.
- **Stalling Tactics**: Intentionally delays responses ("Wait, looking for my glasses", "Internet is slow") to waste scammer resources.
- **Data Baiting**: Asks confirming questions ("Which bank account? Should I send 5000?") to force the scammer to reveal actionable details.

## 🌟 Advanced Features

### 🖥️ Neural Operations Dashboard (`dashboard.py`)
A real-time SOC (Security Operations Center) interface for monitoring active threats.
- **Live Wire**: Watch scammer conversations as they happen.
- **Threat Topology**: Visual graph of linked scammer networks.

### 🕵️ Phantom Intercept (Sandbox Environment)
When a phishing link is detected, the **Phantom Browser** (Headless Selenium) activates:
1.  **Detonation**: Safely opens the link in an isolated container.
2.  **Evidence Capture**: Takes a high-resolution screenshot of the fraudulent site.
3.  **Digital Seal**: Hashes the evidence for chain-of-custody integrity.

### 📝 Evidence Vault & Reporting
- **Auto-FIR Generation**: Compiles the Chat Log, Extracted Entities, and Phishing Screenshot into a formatted PDF.
- **Law Enforcement Ready**: Reports are structured to assist cyber-crime cells in immediate takedowns.

## 📂 Project Structure
```
pratibimb-agentic-honeypot/
├── core/
│   ├── brain.py          # Cognitive Persona Logic
│   ├── phantom.py        # Headless Browser Sandbox
│   ├── analyst.py        # Intelligence Graphing
│   └── report.py         # PDF Forensic Generator
├── modules/              # Dashboard UI Components
├── static/               # Evidence Storage
├── main.py               # FastAPI Entry Point
├── dashboard.py          # Streamlit Interface
├── Dockerfile            # Containerization
└── requirements.txt      # Dependencies
```

---
**Ethical Notice**: This tool is designed strictly for defensive research and scam baiting within legal boundaries.
