#!/usr/bin/env python3
"""
Check and create admin user for frontend-admin
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def check_and_create_admin():
    print("🔧 Checking admin user for frontend-admin...")
    
    try:
        # Try to login with admin credentials
        login_data = {
            "username": "admin",
            "password": "admin123"
        }
        
        response = requests.post(f"{BASE_URL}/api/auth/login", data=login_data)
        
        if response.status_code == 200:
            print("✅ Admin user exists and login works")
            token = response.json()["access_token"]
            
            # Test API access with admin token
            headers = {"Authorization": f"Bearer {token}"}
            
            # Test products API
            products_response = requests.get(f"{BASE_URL}/api/products/", headers=headers)
            print(f"📦 Products API: {products_response.status_code} - {len(products_response.json())} products")
            
            # Test orders API
            orders_response = requests.get(f"{BASE_URL}/api/orders/", headers=headers)
            print(f"📋 Orders API: {orders_response.status_code} - {len(orders_response.json())} orders")
            
            return True
            
        elif response.status_code == 401:
            print("❌ Admin user exists but password is wrong")
            print("   Try different password or create new admin user")
            return False
            
        else:
            print("❌ Admin user doesn't exist")
            return create_admin_user()
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server")
        print("   Make sure backend is running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def create_admin_user():
    print("\n👤 Creating admin user...")
    
    admin_data = {
        "username": "admin",
        "email": "admin@cloth.com",
        "password": "admin123",
        "full_name": "Administrator",
        "is_admin": True
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=admin_data)
        
        if response.status_code == 201:
            print("✅ Admin user created successfully")
            print("   Username: admin")
            print("   Password: admin123")
            return True
        else:
            print(f"❌ Failed to create admin user: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        return False

def test_frontend_admin_connection():
    print("\n🌐 Testing frontend-admin connection...")
    print("📱 Open your browser and go to: http://localhost:3001/login")
    print("🔑 Login with: admin / admin123")
    print("📊 You should see real data in the dashboard and orders")

if __name__ == "__main__":
    if check_and_create_admin():
        test_frontend_admin_connection()
    else:
        print("\n❌ Please fix the backend connection first")
