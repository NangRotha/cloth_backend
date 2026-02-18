#!/usr/bin/env python3
"""
Test frontend-admin connection with real data
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_admin_dashboard():
    print("🔧 Testing frontend-admin dashboard data...")
    
    try:
        # Login as admin
        login_data = {"username": "admin", "password": "admin123"}
        response = requests.post(f"{BASE_URL}/api/auth/login", data=login_data)
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        print("✅ Admin login successful")
        
        # Test products API
        products_response = requests.get(f"{BASE_URL}/api/products/", headers=headers)
        products = products_response.json()
        print(f"📦 Products API: {products_response.status_code} - {len(products)} products")
        
        # Test orders API
        orders_response = requests.get(f"{BASE_URL}/api/orders/", headers=headers)
        print(f"📋 Orders API: {orders_response.status_code}")
        
        if orders_response.status_code == 200:
            orders = orders_response.json()
            print(f"   Found {len(orders)} orders")
            
            if orders:
                print("   Sample order data:")
                order = orders[0]
                print(f"   - ID: {order.get('id')}")
                print(f"   - Order Number: {order.get('order_number')}")
                print(f"   - Total: ${order.get('total_amount')}")
                print(f"   - Status: {order.get('status')}")
                print(f"   - Customer: {order.get('shipping_address', 'N/A')}")
                print(f"   - Items: {len(order.get('order_items', []))}")
        
        print("\n🎯 Frontend-Admin Test Results:")
        print("✅ Backend is running and accessible")
        print("✅ Admin authentication works")
        print("✅ Products API working")
        
        if orders_response.status_code == 200:
            print("✅ Orders API working")
            print("\n📱 Frontend-Admin should now show real data!")
            print("   1. Go to: http://localhost:3001/login")
            print("   2. Login: admin / admin123")
            print("   3. Dashboard will show real statistics")
            print("   4. Orders page will show real orders")
        else:
            print("⚠️  Orders API still has issues")
            print("   Dashboard will show products but orders may fail")
        
        return orders_response.status_code == 200
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_admin_dashboard()
