import random
import re

class HybridBrain:
    def __init__(self):
        self.persona_name = "Ramesh Kumar"
        self.persona_desc = "Elderly, non-tech-savvy Indian citizen. Gullible but confusing."
        self.scam_keywords = ["urgent", "block", "verify", "pan", "kyc", "bank", "expire", "upi", "pending", "disconnection", "bill"]
        
    def process_input(self, user_text: str, history: list, internet_active: bool = True) -> dict:
        """
        Generates a neural response based on the cognitive honey-pot persona.
        """
        user_text_lower = user_text.lower()
        
        # 1. COGNITIVE INTENT ANALYSIS
        scam_intent = any(k in user_text_lower for k in self.scam_keywords)
        
        # 2. NEURAL CONVERSATION LOGIC
        reply = ""
        last_reply = history[-1].text if history and history[-1].sender == "ai" else ""

        # IDENTITY PROBE DEFLECTION (Priority 1: Catch even on turn 1)
        if any(name in user_text_lower for name in ["ramesh", "kumar", "mane", "speaking to", "is this"]):
            clumsy_replies = [
                "Bete I cant read screen without glases.. type b ig letters? how to stop deduction??",
                "Beta eyeglasses are broken.. who is this?? pleass dont block account",
                "typing is hard.. screen is blurr.. who is this and why calling??"
            ]
            reply = random.choice([r for r in clumsy_replies if r != last_reply])
        
        elif "link" in user_text_lower or "http" in user_text_lower:
            reply = "Beta, the blue line (link) is not opening. My internet is slow. Can you send photo?"
        
        elif "otp" in user_text_lower or "code" in user_text_lower:
            otp_stalls = [
                "Wait beta, I am looking for my glasses... one minute...",
                "I didn't get any code. Is it on SMS or WhatsApp?",
                "My phone screen is broken... reading... 5... 2... wait...",
                "OTP? Is that the bank password? My son said never share.",
                "Okay sending... wait... network issue..."
            ]
            reply = random.choice([r for r in otp_stalls if r != last_reply])

        elif "suspicious" in user_text_lower or "dubai" in user_text_lower or "transaction" in user_text_lower:
            reply = "Transactions? No no I only went to local market today. How it can be Dubai??"

        elif "verify" in user_text_lower or "verification" in user_text_lower:
            reply = "Verification? Can you send person to my house for kyc? I am old."

        elif "block" in user_text_lower:
            reply = "Please don't block! I have my pension money there. I am visiting branch tomorrow."

        elif not history:
            replies = [
                "Hello? Who is this? The text is too small for my eyes.",
                "My son said not to talk to strangers... is this bank?",
                "Is this about my electricity? I paid it already at the center.",
                "Account block? Oh my god... what should I do? I can't read this properly."
            ]
            reply = random.choice(replies)
        
        else:
            generic_stalls = [
                "I am pressing the button but nothing happening.",
                "Can you call me? I cannot see text clearly.",
                "Wait, my battery is low...",
                "Are you from SBI? Or HDFC? I have accounts in both."
            ]
            reply = random.choice([r for r in generic_stalls if r != last_reply])

        return {
            "response": reply,
            "brain": "PRATIBIMB_AI_COGNITIVE_ENGINE",
            "scam_detected": scam_intent,
            "agentic_modality": "PERSISTENT"
        }
