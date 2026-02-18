#!/usr/bin/env python3
"""
Simple script to help update Google OAuth credentials in .env file
"""

import os
import sys

def update_env_file():
    env_file = "/Users/rotha/Documents/Project /Cloth/backend/.env"
    
    print("=== Google OAuth Credential Updater ===")
    print()
    print("Current .env file location:")
    print(env_file)
    print()
    
    # Read current .env file
    try:
        with open(env_file, 'r') as f:
            content = f.read()
        print("✅ .env file found")
    except FileNotFoundError:
        print("❌ .env file not found")
        return
    
    # Check if credentials are still placeholders
    if "your-google-client-id-here" in content:
        print("⚠️  Google OAuth credentials need to be updated")
        print()
        print("Please follow these steps:")
        print("1. Go to: https://console.cloud.google.com/")
        print("2. Create OAuth 2.0 Client ID")
        print("3. Add redirect URI: http://localhost:8000/api/auth/google/callback")
        print("4. Copy your Client ID and Client Secret")
        print("5. Update the .env file manually")
        print()
        print("In the .env file, replace:")
        print("  GOOGLE_CLIENT_ID=your-google-client-id-here")
        print("  GOOGLE_CLIENT_SECRET=your-google-client-secret-here")
        print()
        print("With your actual credentials:")
        print("  GOOGLE_CLIENT_ID=your-actual-client-id")
        print("  GOOGLE_CLIENT_SECRET=your-actual-client-secret")
        print()
        print("File to edit:")
        print(env_file)
    else:
        print("✅ Google OAuth credentials appear to be set")
        print("If you're still getting errors, please check:")
        print("1. The credentials are correct")
        print("2. The redirect URI matches exactly")
        print("3. The backend server is restarted")

if __name__ == "__main__":
    update_env_file()
