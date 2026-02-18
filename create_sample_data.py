#!/usr/bin/env python3
"""
Create sample data for testing the admin dashboard
"""

import requests
import json

# Backend API URL
BASE_URL = "http://localhost:8000"

def create_sample_data():
    print("🔧 Creating sample data for admin dashboard...")
    
    # First, login as admin
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    
    try:
        # Login
        response = requests.post(f"{BASE_URL}/api/auth/login", data=login_data)
        if response.status_code != 200:
            print("❌ Login failed. Make sure admin user exists.")
            print("   Create admin user first or use existing credentials.")
            return False
        
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        print("✅ Logged in successfully")
        
        # Create sample products
        products = [
            {
                "name": "អាវសម្លៀកបំពាក់ខ្មែរ",
                "description": "អាវសម្លៀកបំពាក់បែបប្រពៃណីខ្មែរ",
                "price": 25.99,
                "stock_quantity": 50,
                "category": "អាវ"
            },
            {
                "name": "ក្រណាត់សូត្រ",
                "description": "ក្រណាត់សូត្រគុណភាពខ្ពស់",
                "price": 15.99,
                "stock_quantity": 30,
                "category": "ក្រណាត់"
            },
            {
                "name": "ស្រោមជើងខ្មែរ",
                "description": "ស្រោមជើងបែបប្រពៃណីខ្មែរ",
                "price": 12.99,
                "stock_quantity": 40,
                "category": "ស្រោមជើង"
            }
        ]
        
        print("\n📦 Creating sample products...")
        for product in products:
            response = requests.post(f"{BASE_URL}/api/products/", json=product, headers=headers)
            if response.status_code == 201:
                print(f"✅ Created product: {product['name']}")
            elif response.status_code == 400 and "already exists" in response.text.lower():
                print(f"⚠️  Product already exists: {product['name']}")
            else:
                print(f"❌ Failed to create product: {product['name']}")
        
        # Create sample orders
        orders = [
            {
                "shipping_address": "ភ្នំពេញ, ខណ្ឌដូនពេញ, សង្កាត់ទួលគោក",
                "phone_number": "012345678",
                "total_amount": 54.97,
                "payment_method": "cash",
                "status": "pending",
                "notes": "សូមផ្ញើរហ័ស",
                "order_items": [
                    {"product_id": 1, "quantity": 2, "unit_price": 25.99},
                    {"product_id": 2, "quantity": 1, "unit_price": 15.99}
                ]
            },
            {
                "shipping_address": "ភ្នំពេញ, ខណ្ឌ7មករា, សង្កាត់អូរឫស្សី",
                "phone_number": "089876543",
                "total_amount": 28.98,
                "payment_method": "bakong",
                "status": "confirmed",
                "notes": "អតិថិជនថ្មី",
                "order_items": [
                    {"product_id": 3, "quantity": 2, "unit_price": 12.99},
                    {"product_id": 1, "quantity": 1, "unit_price": 25.99}
                ]
            }
        ]
        
        print("\n📋 Creating sample orders...")
        for order in orders:
            response = requests.post(f"{BASE_URL}/api/orders/", json=order, headers=headers)
            if response.status_code == 201:
                print(f"✅ Created order: ${order['total_amount']} - {order['status']}")
            elif response.status_code == 400:
                print(f"⚠️  Order creation issue (may already exist)")
            else:
                print(f"❌ Failed to create order")
        
        print("\n🎉 Sample data creation complete!")
        print("📱 Now you can test the admin dashboard:")
        print("   1. Go to: http://localhost:3001/login")
        print("   2. Login with: admin / admin123")
        print("   3. View real data in Dashboard and Orders")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server.")
        print("   Make sure the backend is running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    create_sample_data()
