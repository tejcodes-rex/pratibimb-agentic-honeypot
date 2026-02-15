# Pratibimb AI API Documentation
## 🔗 Base URL
All API requests should be sent to:
`https://pratibimb-honey-pot-v1-uq7dufqypa-uc.a.run.app`

## 🛡️ Authentication
All endpoints require the following header:
- **x-api-key**: `(Ask Admin for Secret Key)`

---

## 📩 Endpoint: Process Message
**URL**: `/honeypot/message`
**Method**: `POST`
**Description**: Analyzes incoming messages for scam intent and generates a persona-based response.

### Request Body (JSON)
```json
{
  "sessionId": "uuid-v4-string",
  "message": {
    "sender": "scammer",
    "text": "URGENT: Your SBI account has been compromised.",
    "timestamp": "2025-02-11T10:30:00Z"
  },
  "conversationHistory": [
    {
      "sender": "scammer",
      "text": "Previous message",
      "timestamp": "1700000000000"
    }
  ],
  "metadata": {
    "channel": "SMS",
    "language": "English",
    "locale": "IN"
  }
}
```

### Response Body (JSON)
```json
{
  "status": "success",
  "reply": "I am worried. Can you please tell me which account is blocked? My connection is slow."
}
```

---

## 📡 Evaluation Callback (Internal)
The system automatically sends a callback to `https://hackathon.guvi.in/api/updateHoneyPotFinalResult` after processing each message.

### Callback Payload Structure
```json
{
  "status": "success",
  "scamDetected": true,
  "scamType": "bank_fraud",
  "extractedIntelligence": {
    "phoneNumbers": ["+91-9876543210"],
    "bankAccounts": ["1234567890123456"],
    "upiIds": ["scammer@fakebank"],
    "phishingLinks": ["http://malicious-site.com"],
    "emailAddresses": ["fraud@gmail.com"]
  },
  "engagementMetrics": {
    "totalMessagesExchanged": 5,
    "engagementDurationSeconds": 120
  },
  "agentNotes": "Pratibimb AI (Ramesh Persona) detected bank_fraud..."
}
```

## ⚠️ Error Codes
- **401 Unauthorized**: Missing or invalid `x-api-key`.
- **422 Validation Error**: Request body does not match schema.
- **500 Internal Server Error**: Unexpected failure in cognitive engine.
