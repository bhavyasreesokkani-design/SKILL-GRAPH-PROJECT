import asyncio
import sys
from fastapi.testclient import TestClient
from app.main import app

def test_phase2():
    client = TestClient(app)
    
    print("--- 1. Testing Health Endpoint ---")
    res = client.get("/api/health")
    print(f"Health Response ({res.status_code}): {res.json()}")
    assert res.status_code == 200
    
    print("\n--- 2. Testing User Registration ---")
    test_user_email = "teststudent@example.com"
    reg_payload = {
        "name": "Test Student",
        "email": test_user_email,
        "password": "StudentPass123!"
    }
    # Send registration request
    res = client.post("/api/auth/register", json=reg_payload)
    if res.status_code == 400 and "already exists" in res.text:
        print("Test user already exists, proceeding to login...")
    else:
        print(f"Register Response ({res.status_code}): {res.json()}")
        assert res.status_code == 201
        
    print("\n--- 3. Testing User Login ---")
    login_payload = {
        "email": test_user_email,
        "password": "StudentPass123!"
    }
    res = client.post("/api/auth/login", json=login_payload)
    print(f"User Login Response ({res.status_code}): {res.json()['token_type']} token received for role '{res.json()['user']['role']}'")
    assert res.status_code == 200
    user_token = res.json()["access_token"]
    
    print("\n--- 4. Testing Get Current User (/api/auth/me) ---")
    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {user_token}"})
    print(f"Me Response ({res.status_code}): {res.json()}")
    assert res.status_code == 200
    assert res.json()["email"] == test_user_email
    
    print("\n--- 5. Testing Admin Seed Login ---")
    admin_login_payload = {
        "email": "admin@skillgraph.com",
        "password": "AdminPass123!"
    }
    res = client.post("/api/auth/login", json=admin_login_payload)
    print(f"Admin Login Response ({res.status_code}): role '{res.json()['user']['role']}'")
    assert res.status_code == 200
    assert res.json()["user"]["role"] == "admin"
    admin_token = res.json()["access_token"]
    
    print("\n--- Phase 2 Test Verification PASSED ---")

if __name__ == "__main__":
    test_phase2()
