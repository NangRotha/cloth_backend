#!/usr/bin/env python3
"""
Quick fix for Google OAuth - check current status and provide instructions
"""

import os

def check_and_fix_google_oauth():
    env_file = "/Users/rotha/Documents/Project /Cloth/backend/.env"
    
    print("🔍 GOOGLE OAUTH STATUS CHECK")
    print("=" * 40)
    
    # Read .env file
    with open(env_file, 'r') as f:
        content = f.read()
    
    # Check if credentials are still placeholders
    if "your-google-client-id-here" in content:
        print("❌ STATUS: Google OAuth credentials are placeholders")
        print()
        print("🔧 QUICK FIX INSTRUCTIONS:")
        print("1. Go to: https://console.cloud.google.com/")
        print("2. Create OAuth 2.0 Client ID")
        print("3. Add redirect URI: http://localhost:8000/api/auth/google/callback")
        print("4. Copy Client ID and Client Secret")
        print("5. Edit this file:")
        print(f"   {env_file}")
        print()
        print("6. Replace lines 14-15:")
        print("   GOOGLE_CLIENT_ID=your-google-client-id-here")
        print("   GOOGLE_CLIENT_SECRET=your-google-client-secret-here")
        print()
        print("   With your actual credentials:")
        print("   GOOGLE_CLIENT_ID=your-actual-client-id")
        print("   GOOGLE_CLIENT_SECRET=your-actual-client-secret")
        print()
        print("7. Save the file - Google login will work!")
        
        # Create a simple template for easy editing
        print("\n📝 COPY THIS TEMPLATE:")
        print("-" * 25)
        print("GOOGLE_CLIENT_ID=YOUR_CLIENT_ID_HERE")
        print("GOOGLE_CLIENT_SECRET=YOUR_CLIENT_SECRET_HERE")
        
    else:
        print("✅ STATUS: Google OAuth credentials appear to be configured")
        print("If login still doesn't work, check:")
        print("1. Redirect URI matches exactly")
        print("2. Credentials are correct")
        print("3. Backend server is running")

if __name__ == "__main__":
    check_and_fix_google_oauth()
