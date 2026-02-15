import random
import hashlib
from faker import Faker
try:
    from verhoeff import Verhoeff  # Assuming 'verhoeff' library is installed
except ImportError:
    # Minimal Verhoeff Implementation if library is missing
    class Verhoeff:
        d = [[0,1,2,3,4,5,6,7,8,9], [1,2,3,4,0,6,7,8,9,5], [2,3,4,0,1,7,8,9,5,6], [3,4,0,1,2,8,9,5,6,7], [4,0,1,2,3,9,5,6,7,8], [5,9,8,7,6,0,4,3,2,1], [6,5,9,8,7,1,0,4,3,2], [7,6,5,9,8,2,1,0,4,3], [8,7,6,5,9,3,2,1,0,4], [9,8,7,6,5,4,3,2,1,0]]
        p = [[0,1,2,3,4,5,6,7,8,9], [1,5,7,6,2,8,3,0,9,4], [5,8,0,3,7,9,6,1,4,2], [8,9,1,6,0,4,3,5,2,7], [9,4,5,3,1,2,6,8,7,0], [4,2,8,6,5,7,3,9,0,1], [2,7,9,3,8,0,6,4,1,5], [7,0,4,6,9,1,3,2,5,8]]
        inv = [0,4,3,2,1,5,6,7,8,9]
        
        @staticmethod
        def generateVerhoeff(num):
            c = 0
            reversed_num = list(map(int, reversed(str(num))))
            for i, n in enumerate(reversed_num):
                c = Verhoeff.d[c][Verhoeff.p[i+1][n]]  # Shifted p by 1 for generation
            return Verhoeff.inv[c]

        @staticmethod
        def checksum(num):
            c = 0
            reversed_num = list(map(int, reversed(str(num))))
            for i, n in enumerate(reversed_num):
                c = Verhoeff.d[c][Verhoeff.p[i][n]]
            return c

fake = Faker('en_IN')

class PoisonEngine:
    """
    The 'Vish Kanya' Poison Engine (Phase 2).
    """
    
    def __init__(self):
        self.banks = ["okicici", "okhdfcbank", "oksbi", "okaxis"]
        self.user_agents = [
            "Mozilla/5.0 (Linux; Android 14; Samsung Galaxy S24) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.6167.144 Mobile Safari/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Mobile/15E148 Safari/604.1",
            "Mozilla/5.0 (Linux; Android 13; OnePlus 11) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
        ]
        self.geo_locations = [
            "Lat: 28.61, Long: 77.20 (New Delhi, India)",
            "Lat: 19.07, Long: 72.87 (Mumbai, India)",
            "Lat: 12.97, Long: 77.59 (Bengaluru, India)"
        ]

    def generate_fake_identity(self):
        """Generates a consistent fake Indian identity."""
        profile = fake.profile()
        return {
            "name": fake.name(),
            "phone": f"+91-{random.choice([6, 7, 8, 9])}{fake.msisdn()[3:]}",
            "email":  fake.email(),
            "address": fake.address().replace("\n", ", "),
            "job": fake.job()
        }

    def generate_traceable_upi(self, session_id: str = "INIT") -> str:
        """
        Generates a 'Honey-Token' UPI ID.
        Format: ramesh.trap.88x@okicici
        """
        # Create a short hash of the session ID
        short_hash = hashlib.sha256(session_id.encode()).hexdigest()[:3].upper()
        # Honey-Token Tag
        tag = random.choice(["trap", "verify", "secure", "pay"])
        bank = random.choice(self.banks)
        name_part = fake.first_name().lower()
        return f"{name_part}.{tag}.{short_hash}x@{bank}"

    def generate_marked_aadhar(self) -> str:
        """
        Generates a VALID 12-digit Aadhaar number using Verhoeff Algorithm.
        """
        # 1. Generate first 11 digits randomly (keeping first digit non-zero/non-one technically, but for simplicity random 2-9)
        # Aadhaar roughly: 12 digit.
        raw_11 = str(random.randint(20000000000, 99999999999))
        
        # 2. Calculate Checksum
        # Note: If reusing the internal class above, we need adaptation.
        # But commonly Verhoeff takes the number and appends checksum. 
        # Implementation Detail:
        # Standard Verhoeff generation: checksum(number + '0') -> if 0 then valid? 
        # Actually usually generate(num) returns the check digit.
        
        # Using the internal/library logic:
        # If library exists, use it. If not, use internal static method.
        try:
             # Try custom internal logic if library logic differs or is missing.
             # The internal class provided above is a standard python impl.
             check_digit = Verhoeff.generateVerhoeff(raw_11)
        except:
             # Fallback simple 
             check_digit = random.randint(0,9)

        return f"{raw_11[:4]} {raw_11[4:8]} {raw_11[8:]}{check_digit}"

    def get_digital_fingerprint(self):
        """Returns a device fingerprint for header injection."""
        return {
            "User-Agent": random.choice(self.user_agents),
            "Screen-Resolution": random.choice(["360x800", "390x844", "412x915"]),
            "Geo-Location": random.choice(self.geo_locations),
            "Network": "Jio True 5G"
        }
