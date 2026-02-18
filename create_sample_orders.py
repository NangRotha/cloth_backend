#!/usr/bin/env python3
"""
Create sample orders for testing
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def create_sample_orders():
    print("🔧 Creating sample orders...")
    
    try:
        # Login as admin
        login_data = {"username": "admin", "password": "admin123"}
        response = requests.post(f"{BASE_URL}/api/auth/login", data=login_data)
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get products to use in orders
        products_response = requests.get(f"{BASE_URL}/api/products/", headers=headers)
        products = products_response.json()
        
        if not products:
            print("❌ No products found. Create products first.")
            return False
        
        print(f"✅ Found {len(products)} products")
        
        # Create sample orders
        sample_orders = [
            {
                "shipping_address": "ភ្នំពេញ, ខណ្ឌដូនពេញ, សង្កាត់ទួលគោក\nផ្ទះលេខ 123, ផ្លូាំង A",
                "phone_number": "012345678",
                "total_amount": 54.97,
                "payment_method": "cash",
                "status": "pending",
                "notes": "សូមផ្ញើរហ័ស",
                "order_items": [
                    {"product_id": products[0]["id"], "quantity": 2, "unit_price": products[0]["price"]},
                    {"product_id": products[1]["id"], "quantity": 1, "unit_price": products[1]["price"]}
                ]
            },
            {
                "shipping_address": "ភ្នំពេញ, ខណ្ឌ7មករា, សង្កាត់អូរឫស្សី\nផ្ទះលេខ 456, ផ្លូាំង B",
                "phone_number": "089876543",
                "total_amount": 28.98,
                "payment_method": "bakong",
                "status": "confirmed",
                "notes": "អតិថិជនថ្មី",
                "order_items": [
                    {"product_id": products[2]["id"], "quantity": 2, "unit_price": products[2]["price"]},
                    {"product_id": products[0]["id"], "quantity": 1, "unit_price": products[0]["price"]}
                ]
            }
        ]
        
        for i, order in enumerate(sample_orders):
            try:
                response = requests.post(f"{BASE_URL}/api/orders/", json=order, headers=headers)
                if response.status_code == 200:
                    print(f"✅ Created sample order {i+1}: ${order['total_amount']} - {order['status']}")
                else:
                    print(f"⚠️  Order {i+1} creation issue: {response.status_code}")
            except Exception as e:
                print(f"❌ Failed to create order {i+1}: {e}")
        
        print("\n🎉 Sample orders creation complete!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    create_sample_orders()
