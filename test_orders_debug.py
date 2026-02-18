#!/usr/bin/env python3
"""
Test orders API directly
"""

import requests
import sqlite3

def test_orders_directly():
    print("🔧 Testing Orders API Directly")
    print("=" * 40)
    
    # Step 1: Check database directly
    print("\n📊 Checking database...")
    conn = sqlite3.connect('cloth.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, username FROM users WHERE username = "customer1"')
    user = cursor.fetchone()
    if user:
        print(f"✅ Found customer1: ID {user[0]}")
        
        cursor.execute('SELECT id, order_number, total_amount FROM orders WHERE user_id = ?', (user[0],))
        orders = cursor.fetchall()
        print(f"✅ Found {len(orders)} orders for customer1")
        for order in orders:
            print(f"  - {order[1]}: ${order[2]}")
    else:
        print("❌ customer1 not found")
    
    conn.close()
    
    # Step 2: Test authentication
    print("\n🔑 Testing authentication...")
    login_data = {'username': 'customer1', 'password': 'password123'}
    login_response = requests.post('http://localhost:8000/api/auth/login', data=login_data)
    
    if login_response.status_code == 200:
        token = login_response.json()['access_token']
        print("✅ Authentication successful")
        
        # Step 3: Test profile to get user ID
        headers = {'Authorization': f'Bearer {token}'}
        profile_response = requests.get('http://localhost:8000/api/auth/me', headers=headers)
        
        if profile_response.status_code == 200:
            profile = profile_response.json()
            print(f"✅ Profile: {profile['username']} (ID: {profile['id']})")
            
            # Step 4: Test orders API
            print("\n📋 Testing orders API...")
            orders_response = requests.get('http://localhost:8000/api/orders/', headers=headers)
            print(f"Orders API Status: {orders_response.status_code}")
            print(f"Orders API Response: {orders_response.text}")
            
            if orders_response.status_code == 200:
                orders = orders_response.json()
                print(f"Orders returned: {len(orders)}")
                
                if len(orders) == 0:
                    print("❌ No orders returned - API issue detected")
                    print("\n🔍 Possible causes:")
                    print("1. Authentication middleware issue")
                    print("2. Database connection issue in API")
                    print("3. Exception being caught and hidden")
                    print("4. User ID mismatch")
                else:
                    print("✅ Orders working correctly")
            else:
                print(f"❌ Orders API failed: {orders_response.status_code}")
        else:
            print(f"❌ Profile failed: {profile_response.status_code}")
    else:
        print(f"❌ Login failed: {login_response.status_code}")

if __name__ == "__main__":
    test_orders_directly()
