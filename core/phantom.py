import os
import time
from typing import Dict, Any
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

class PhantomBrowser:
    """
    Pratibimb AI Forensic Layer.
    Uses Selenium to visit phishing sites, identify threats, and capture evidence.
    """
    def __init__(self):
        self.screenshot_dir = "static/screenshots"
        os.makedirs(self.screenshot_dir, exist_ok=True)

    def _get_chrome_options(self):
        chrome_options = Options()
        chrome_options.add_argument("--headless") # Run in background
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        # Fake User-Agent to look like a real mobile victim
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Linux; Android 10; SM-G960F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.77 Mobile Safari/537.36")
        return chrome_options

    def deploy_counter_measure(self, url: str) -> Dict[str, Any]:
        """
        Launches the browser, navigates to the URL, highlights inputs, and snapshots.
        """
        driver = None
        screenshot_path = ""
        inputs_found = 0
        
        try:
            with open("phantom_debug.txt", "a") as f: f.write(f"[*] Phantom deployed against: {url}\n")
            print(f"[*] Phantom deployed against: {url}")
            
            options = self._get_chrome_options()
            with open("phantom_debug.txt", "a") as f: f.write("Options set. Initializing Driver...\n")
            
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
            with open("phantom_debug.txt", "a") as f: f.write("Driver Initialized.\n")
            
            # 1. Navigate
            driver.get(url)
            with open("phantom_debug.txt", "a") as f: f.write("Navigated to URL.\n")
            time.sleep(3) # Wait for render
            
            # 2. Heuristics: Find Inputs
            inputs = driver.find_elements(By.TAG_NAME, "input")
            inputs_found = len(inputs)
            
            # 3. Forensic Highlight & FORM FILLING (Active Defense)
            js_highlight = "arguments[0].style.border='3px solid red'; arguments[0].style.backgroundColor='#ffebee';"
            
            fake_persona = {
                "text": "Ramesh Kumar", 
                "email": "ramesh.kumar@fakemail.com",
                "tel": "9876543210",
                "password": "Password@123",
                "number": "123456"
            }
            
            for inp in inputs:
                try:
                    # Visual: Highlight
                    driver.execute_script(js_highlight, inp)
                    
                    # Functional: Fill Data
                    input_type = inp.get_attribute("type")
                    if input_type in fake_persona:
                        inp.clear()
                        inp.send_keys(fake_persona[input_type])
                    else:
                        inp.send_keys("N/A") # Default fill
                        
                except Exception as e:
                    print(f"Input interaction failed: {e}")

            # 4. Capture Evidence (After filling)
            timestamp = int(time.time())
            filename = f"evidence_{timestamp}.png"
            screenshot_path = os.path.join(self.screenshot_dir, filename)
            driver.save_screenshot(screenshot_path)
            
            # --- PHASE 3: CRYPTOGRAPHIC SEAL ---
            import hashlib
            with open(screenshot_path, "rb") as f:
                bytes_data = f.read()
                readable_hash = hashlib.sha256(bytes_data).hexdigest()
            # -----------------------------------
            
            print(f"[+] Evidence captured: {screenshot_path}")
            print(f"[+] Digital Seal: {readable_hash}")
            
            return {
                "status": "success",
                "screenshot": screenshot_path,
                "inputs_detected": inputs_found,
                "digital_seal": readable_hash,
                "message": "Target acquired & documented."
            }

        except Exception as e:
            print(f"[-] Phantom Error: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
        finally:
            if driver:
                driver.quit()

# For testing independently
if __name__ == "__main__":
    pb = PhantomBrowser()
    # Test on a safe example if run directly
    print(pb.deploy_counter_measure("https://example.com"))
