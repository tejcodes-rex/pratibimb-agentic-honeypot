# System Architecture: Pratibimb AI Neural Sentinel

## 🏗️ High-Level Design
The Pratibimb AI system is built on a **Microservices Architecture** (monolithically deployed for simplicity) comprising three core layers:

1.  **Ingestion Layer (FastAPI)**: Handles high-throughput message processing and authentication.
2.  **Cognitive Layer (The Brain)**: 
    - **Intent Classifier**: Regex/Heuristic engine to categorize threats.
    - **Persona Engine**: Generates context-aware responses simulating a vulnerable user.
3.  **Action Layer (Phantom Intercept)**:
    - **Sandboxed Browser**: Chrome Headless instance for safe link detonation.
    - **Forensics Module**: Generating evidence packages (PDF/Screenshots).

## 🧩 Component Diagram

```mermaid
graph TD
    User(Scammer) -->|Message| API[FastAPI Gateway]
    API -->|Auth Check| Guard[Neural Lock]
    Guard -->|Valid| Brain[Cognitive Engine]
    
    Brain -->|Draft Response| Persona[Ramesh Persona]
    Brain -->|Extract Entities| Analyst[Intelligence Module]
    
    Analyst -->|Phishing Link| Phantom[Phantom Browser]
    Phantom -->|Screenshot| Evidence[Evidence Vault]
    
    Persona -->|Reply| API
    
    subgraph "Background Tasks"
        Analyst -->|JSON Payload| Callback[GUVI Evaluation System]
        Analyst -->|Log Data| Dashboard[Streamlit SOC]
    end
```

## 🔐 Security Measures
- **Input Sanitization**: Pydantic models validate all incoming JSON.
- **Neural Lock**: `x-api-key` enforcement prevents unauthorized access.
- **Isolation**: Phantom Browser runs in a headless, sandboxed environment to prevent malware breakout.
- **Data Privacy**: Logs are stored locally and flushed on reset; no external data leakage.

## ⚡ Performance Optimization
- **Asynchronous Processing**: Uses Python's `asyncio` for non-blocking I/O.
- **Background Tasks**: Heavy lifting (forensics, reporting) is offloaded to background threads to ensure sub-300ms API response time.
