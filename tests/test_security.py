import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.security import hash_password, verify_password, create_access_token, decode_token

def test_hash_and_jwt():
    raw_pw = "123456"
    hashed = hash_password(raw_pw)
    assert verify_password(raw_pw, hashed)
    token = create_access_token({"sub": "test@example.com"})
    decoded = decode_token(token)
    print("✅ Token decoded:", decoded)
    assert decoded["sub"] == "test@example.com"
