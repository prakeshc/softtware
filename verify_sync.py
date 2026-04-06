import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_sync():
    print("Starting functional verification...")
    email = f"test_user_{int(time.time())}@example.com"
    password = "password123"
    
    # 1. Register User
    print(f"[*] Registering user: {email}")
    res = requests.post(f"{BASE_URL}/register", json={
        "email": email,
        "password": password,
        "username": "TestSyncUser"
    })
    if res.status_code != 200:
        print(f"[!] Registration failed: {res.text}")
        return
    
    # 2. Update Settings (Enable 2FA and Email Digests)
    print("[*] Updating settings: 2FA=ON, EmailUpdates=ON")
    res = requests.post(f"{BASE_URL}/update-settings", json={
        "email": email,
        "two_factor": True,
        "email_updates": True
    })
    if res.status_code != 200:
        print(f"[!] Update settings failed: {res.text}")
        return
    
    # 3. Verify User Info
    print("[*] Verifying user info via /user/{email}")
    res = requests.get(f"{BASE_URL}/user/{email}")
    data = res.json()
    if not data.get("two_factor_enabled") or not data.get("email_updates_enabled"):
        print(f"[!] Sync verification failed in /user info: {data}")
        return
    print("[+] Sync confirmed in DB via /user endpoint.")
    
    # 4. Attempt Login (Should require 2FA)
    print("[*] Attempting login to verify 2FA trigger")
    res = requests.post(f"{BASE_URL}/login", json={
        "email": email,
        "password": password
    })
    data = res.json()
    if data.get("two_factor_required"):
        print("[+] 2FA requirement detected successfully.")
    else:
        print(f"[!] 2FA trigger failed: {data}")
        return
        
    # 5. Check Digest Generation
    print("[*] Checking admin digest generation")
    res = requests.post(f"{BASE_URL}/admin/generate-digests")
    data = res.json()
    found = any(d["email"] == email for d in data.get("details", []))
    if found:
        print("[+] User included in email digest generation successfully.")
    else:
        print(f"[!] User NOT found in digests: {data}")
        return
        
    print("\n[SUCCESS] All synchronization tests passed!")

if __name__ == "__main__":
    test_sync()
