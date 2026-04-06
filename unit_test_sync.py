import os
import sys
from datetime import datetime, timedelta

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), "backend"))

import auth
import database

def test_logic():
    print("Starting unit test verification (logic only)...")
    
    # Initialize database
    database.init_db()
    
    email = f"unit_test_{int(datetime.now().timestamp())}@example.com"
    password = "pass"
    
    # 1. Register
    print(f"[*] Registering user: {email}")
    res = auth.register_user(email, password, "UnitTestUser")
    if not res["success"]:
        print(f"[!] Registration failed: {res}")
        return
        
    # 2. Update Settings
    print("[*] Updating settings: 2FA=ON, EmailUpdates=ON")
    res = auth.update_user_settings(email, True, True)
    if not res["success"]:
        print(f"[!] Update settings failed: {res}")
        return
        
    # 3. Verify via get_user_info
    print("[*] Verifying via auth.get_user_info()")
    info = auth.get_user_info(email)
    if not info["two_factor_enabled"] or not info["email_updates_enabled"]:
        print(f"[!] Sync verification failed: {info}")
        return
    print("[+] Sync confirmed in DB via auth.get_user_info.")
    
    # 4. Test Login 2FA Trigger
    print("[*] Testing login to verify 2FA requirement")
    res = auth.login_user(email, password)
    if res.get("two_factor_required"):
        print("[+] 2FA requirement correctly returned on login.")
    else:
        print(f"[!] 2FA trigger failed: {res}")
        return
        
    # 5. Test Verify 2FA
    # We need to get the OTP from the DB first as it was just sent
    import sqlite3
    db_path = os.path.join(os.getcwd(), "backend", "arena.db")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT otp FROM otps WHERE email=? ORDER BY created_at DESC LIMIT 1", (email,))
    otp = cur.fetchone()[0]
    conn.close()
    
    print(f"[*] Verifying 2FA with OTP: {otp}")
    res = auth.verify_2fa(email, otp)
    if res["success"]:
        print("[+] 2FA verification successful.")
    else:
        print(f"[!] 2FA verification failed: {res}")
        return
        
    print("\n[SUCCESS] All unit tests for sync logic passed!")

if __name__ == "__main__":
    test_logic()
