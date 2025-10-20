import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_auth_flow():
    email = "auth_test@example.com"
    password = "123456"

    # Register
    res = client.post("/auth/register", json={"email": email, "password": password, "full_name": "Auth Tester"})
    assert res.status_code == 200
    data = res.json()
    assert data["email"] == email

    # Login
    res = client.post("/auth/login", data={"username": email, "password": password})
    assert res.status_code == 200
    token = res.json()["access_token"]

    # Access /users/me
    headers = {"Authorization": f"Bearer {token}"}
    res = client.get("/users/me", headers=headers)
    assert res.status_code == 200
    user_data = res.json()
    assert user_data["email"] == email
    print("✅ Auth flow OK for", user_data["email"])
