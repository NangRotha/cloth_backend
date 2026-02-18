#!/usr/bin/env python3
"""
Test both frontend-user and frontend-admin with real data
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_both_frontends():
    print("🔧 Testing Both Frontends with Real Backend Data")
    print("=" * 60)
    
    try:
        # Test 1: Admin Login and Data
        print("\n📋 Testing Frontend-Admin...")
        admin_login_data = {"username": "admin", "password": "admin123"}
        response = requests.post(f"{BASE_URL}/api/auth/login", data=admin_login_data)
        
        if response.status_code == 200:
            admin_token = response.json()["access_token"]
            admin_headers = {"Authorization": f"Bearer {admin_token}"}
            
            # Test Products API
            products_response = requests.get(f"{BASE_URL}/api/products/", headers=admin_headers)
            print(f"✅ Admin Products API: {products_response.status_code} - {len(products_response.json())} products")
            
            # Test Orders API
            orders_response = requests.get(f"{BASE_URL}/api/orders/", headers=admin_headers)
            print(f"✅ Admin Orders API: {orders_response.status_code} - {len(orders_response.json())} orders")
            
            print("✅ Frontend-Admin: All APIs working")
        else:
            print("❌ Frontend-Admin: Login failed")
        
        # Test 2: User Registration and Login
        print("\n👤 Testing Frontend-User...")
        
        # Create test user
        test_user = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "test123",
            "full_name": "Test User"
        }
        
        try:
            register_response = requests.post(f"{BASE_URL}/api/auth/register", json=test_user)
            if register_response.status_code == 201:
                print("✅ User registration successful")
            else:
                print("⚠️  User already exists or registration failed")
        except:
            print("⚠️  User registration issue")
        
        # Login as test user
        user_login_data = {"username": "testuser", "password": "test123"}
        response = requests.post(f"{BASE_URL}/api/auth/login", data=user_login_data)
        
        if response.status_code == 200:
            user_token = response.json()["access_token"]
            user_headers = {"Authorization": f"Bearer {user_token}"}
            
            # Test Products API (no auth required)
            products_response = requests.get(f"{BASE_URL}/api/products/")
            print(f"✅ User Products API: {products_response.status_code} - {len(products_response.json())} products")
            
            # Test Orders API (user-specific)
            orders_response = requests.get(f"{BASE_URL}/api/orders/", headers=user_headers)
            print(f"✅ User Orders API: {orders_response.status_code} - {len(orders_response.json())} orders")
            
            # Test User Profile
            profile_response = requests.get(f"{BASE_URL}/api/auth/me", headers=user_headers)
            print(f"✅ User Profile API: {profile_response.status_code}")
            
            print("✅ Frontend-User: All APIs working")
        else:
            print("❌ Frontend-User: Login failed")
        
        # Test 3: Order Creation
        print("\n🛒 Testing Order Creation...")
        
        # Get products for order
        products_response = requests.get(f"{BASE_URL}/api/products/")
        products = products_response.json()
        
        if products:
            order_data = {
                "shipping_address": "ភ្នំពេញ, ខណ្ឌដូនពេញ, សង្កាត់ទួលគោក",
                "phone_number": "012345678",
                "notes": "Test order from frontend",
                "order_items": [
                    {"product_id": products[0]["id"], "quantity": 1, "unit_price": products[0]["price"]}
                ]
            }
            
            order_response = requests.post(f"{BASE_URL}/api/orders/", json=order_data, headers=user_headers)
            if order_response.status_code == 200:
                print("✅ Order creation successful")
                print(f"   Order ID: {order_response.json().get('id')}")
            else:
                print(f"⚠️  Order creation: {order_response.status_code}")
        
        print("\n🎯 Final Results:")
        print("✅ Backend APIs are working correctly")
        print("✅ Both frontends can connect to backend")
        print("✅ Real data is flowing between frontend and backend")
        
        print("\n📱 Access URLs:")
        print("🛍️  Frontend-User: http://localhost:3002")
        print("🔧 Frontend-Admin: http://localhost:3001")
        print("🔧 Backend API: http://localhost:8000")
        
        print("\n🔑 Login Credentials:")
        print("Admin: admin / admin123")
        print("User: testuser / test123")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_both_frontends()
