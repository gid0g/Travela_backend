#!/usr/bin/env python3
"""
Simple test script to verify the Travela API endpoints are working.
Run this after starting the server with: uvicorn app.main:app --reload
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def test_health():
    """Test if the server is running"""
    try:
        response = requests.get(f"{BASE_URL}/docs")
        print("✅ Server is running - API docs available at /docs")
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Start with: uvicorn app.main:app --reload")
        return False


def test_register():
    """Test user registration"""
    url = f"{BASE_URL}/auth/register"
    data = {
        "full_name": "Test User",
        "email": "test@example.com",
        "password": "testpassword123"
    }

    try:
        response = requests.post(url, json=data)
        if response.status_code == 201:
            print("✅ User registration successful")
            return response.json()
        else:
            print(
                f"❌ Registration failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ Registration error: {e}")
        return None


def test_login(email, password):
    """Test user login"""
    url = f"{BASE_URL}/auth/login"
    data = {
        "username": email,
        "password": password
    }

    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            print("✅ User login successful")
            return response.json()["access_token"]
        else:
            print(f"❌ Login failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ Login error: {e}")
        return None


def test_protected_endpoint(token):
    """Test a protected endpoint"""
    url = f"{BASE_URL}/users/me"
    headers = {"Authorization": f"Bearer {token}"}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            print("✅ Protected endpoint access successful")
            return response.json()
        else:
            print(
                f"❌ Protected endpoint failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"❌ Protected endpoint error: {e}")
        return None


def main():
    print("🚀 Testing Travela API...")
    print("=" * 50)

    # Test server health
    if not test_health():
        return

    print("\n📝 Testing Authentication...")

    # Test registration
    user_data = test_register()
    if not user_data:
        print("Skipping login test due to registration failure")
        return

    # Test login
    token = test_login("test@example.com", "testpassword123")
    if not token:
        print("Skipping protected endpoint test due to login failure")
        return

    # Test protected endpoint
    profile = test_protected_endpoint(token)
    if profile:
        print(f"👤 User profile: {profile['full_name']} ({profile['email']})")

    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    print(f"📖 View full API documentation at: {BASE_URL}/docs")


if __name__ == "__main__":
    main()

