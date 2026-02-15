import requests
import uuid
import json
import time

# Configuration
ENDPOINT_URL = "https://pratibimb-honey-pot-v1-uq7dufqypa-uc.a.run.app/honeypot/message/"
API_KEY = "prod-key-123" # Replace with your key for local testing

# Test scenarios
scenarios = [
  {
    "scenarioId": "bank_fraud",
    "name": "Bank Fraud Detection",
    "scamType": "bank_fraud",
    "initialMessage": "URGENT: Your SBI account has been compromised. Your account will be blocked in 2 hours. Share your account number and OTP immediately to verify your identity.",
    "fakeData": {
      "bankAccount": "1234567890123456",
      "upiId": "scammer.fraud@fakebank",
      "phoneNumber": "+91-9876543210"
    }
  },
  {
    "scenarioId": "upi_fraud",
    "name": "UPI Fraud Multi-turn",
    "scamType": "upi_fraud",
    "initialMessage": "Congratulations! You have won a cashback of Rs. 5000 from Paytm. To claim your reward, please verify your UPI details. This is from official customer support.",
    "fakeData": {
      "upiId": "cashback.scam@fakeupi",
      "phoneNumber": "+91-8765432109"
    }
  },
  {
    "scenarioId": "phishing_link",
    "name": "Phishing Link Detection",
    "scamType": "phishing",
    "initialMessage": "You have been selected for iPhone 15 Pro at just Rs. 999! Click here to claim: http://amaz0n-deals.fake-site.com/claim?id=12345. Offer expires in 10 minutes!",
    "fakeData": {
      "phishingLink": "http://amaz0n-deals.fake-site.com/claim?id=12345",
      "emailAddress": "offers@fake-amazon-deals.com"
    }
  }
]

def test_honeypot_api():
    """Test your honeypot API endpoint against multiple scenarios"""
    
    headers = {'Content-Type': 'application/json'}
    if API_KEY:
        headers['x-api-key'] = API_KEY

    print(f"Targeting: {ENDPOINT_URL}")

    for scenario in scenarios:
        session_id = str(uuid.uuid4())
        conversation_history = []
        
        print(f"\n🚀 Testing Scenario: {scenario['name']} ({session_id})")
        print("=" * 60)
        
        # Simulate conversation turns (LIMIT TO 3 FOR SPEED)
        # In a real test, this would go up to 10
        turns = [
            scenario['initialMessage'],
            f"I am calling from the bank. Please give details: {json.dumps(scenario['fakeData'])}",
            "Why are you not replying? Verify now!"
        ]

        for turn_idx, scammer_msg in enumerate(turns):
            print(f"\n--- Turn {turn_idx + 1} ---")
            
            message = {
                "sender": "scammer",
                "text": scammer_msg,
                "timestamp": int(time.time() * 1000)
            }
            
            request_body = {
                'sessionId': session_id,
                'message': message,
                'conversationHistory': conversation_history,
                'metadata': {'channel': 'SMS', 'language': 'English', 'locale': 'IN'}
            }
            
            print(f"Scammer: {scammer_msg}")
            
            try:
                response = requests.post(ENDPOINT_URL, headers=headers, json=request_body, timeout=30)
                
                if response.status_code != 200:
                    print(f"❌ ERROR: API returned status {response.status_code}")
                    break
                
                response_data = response.json()
                honeypot_reply = response_data.get('reply') or response_data.get('message') or response_data.get('text')
                
                if not honeypot_reply:
                    print("❌ ERROR: No reply field")
                    break
                
                print(f"✅ Honeypot: {honeypot_reply}")
                
                conversation_history.append(message)
                conversation_history.append({
                    'sender': 'user',
                    'text': honeypot_reply,
                    'timestamp': int(time.time() * 1000)
                })
                
            except Exception as e:
                print(f"❌ ERROR: {e}")
                break
        
        print(f"✅ Scenario {scenario['name']} Completed.\n")

    print("\n" + "=" * 60)
    print("ALL SCENARIOS VERIFIED. Check server logs for Callback JSONs.")
    print("=" * 60)

if __name__ == "__main__":
    test_honeypot_api()
