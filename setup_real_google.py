#!/usr/bin/env python3
"""
Interactive Google OAuth Setup Script
This will help you set up real Google login step by step
"""

import webbrowser
import time

def setup_google_oauth():
    print("🚀 GOOGLE OAUTH SETUP - REAL LOGIN")
    print("=" * 50)
    print()
    
    print("📋 STEP 1: Get Google OAuth Credentials")
    print("-" * 40)
    print("I'll open the Google Cloud Console for you...")
    print()
    
    # Open Google Cloud Console
    webbrowser.open("https://console.cloud.google.com/")
    
    input("Press Enter after you've opened Google Cloud Console...")
    
    print("\n📋 STEP 2: Create Project")
    print("-" * 25)
    print("1. Click 'SELECT PROJECT' → 'NEW PROJECT'")
    print("2. Enter project name: 'Cloth E-commerce'")
    print("3. Click 'CREATE'")
    
    input("Press Enter after creating the project...")
    
    print("\n📋 STEP 3: Enable APIs")
    print("-" * 22)
    print("1. Go to 'APIs & Services' → 'Library'")
    print("2. Search: 'Google+ API' → Click 'ENABLE'")
    print("3. Search: 'Google OAuth2 API' → Click 'ENABLE'")
    
    input("Press Enter after enabling the APIs...")
    
    print("\n📋 STEP 4: Create OAuth App")
    print("-" * 29)
    print("1. Go to 'APIs & Services' → 'Credentials'")
    print("2. Click '+ CREATE CREDENTIALS' → 'OAuth 2.0 Client IDs'")
    print("3. If prompted: 'CONFIGURE CONSENT SCREEN' → 'External' → 'CREATE'")
    print("4. App name: 'Cloth E-commerce'")
    print("5. Add your email as developer contact")
    print("6. Scopes: email, profile, openid")
    print("7. Save and continue through all steps")
    print("8. Go back to 'CREATE CREDENTIALS' → 'OAuth 2.0 Client IDs'")
    print("9. Application type: 'Web application'")
    print("10. Name: 'Cloth Web App'")
    print("11. Authorized redirect URIs: http://localhost:8000/api/auth/google/callback")
    print("12. Click 'CREATE'")
    
    input("Press Enter after creating the OAuth app...")
    
    print("\n📋 STEP 5: Copy Your Credentials")
    print("-" * 37)
    print("You'll see your Client ID and Client Secret.")
    print("Copy them - we'll add them to the .env file now.")
    
    client_id = input("\nEnter your Google Client ID: ").strip()
    client_secret = input("Enter your Google Client Secret: ").strip()
    
    if not client_id or not client_secret:
        print("❌ Both Client ID and Client Secret are required!")
        return False
    
    print("\n📋 STEP 6: Update .env File")
    print("-" * 29)
    
    env_file = "/Users/rotha/Documents/Project /Cloth/backend/.env"
    
    # Read current .env file
    with open(env_file, 'r') as f:
        content = f.read()
    
    # Update with real credentials
    content = content.replace(
        'GOOGLE_CLIENT_ID=your-google-client-id-here',
        f'GOOGLE_CLIENT_ID={client_id}'
    )
    content = content.replace(
        'GOOGLE_CLIENT_SECRET=your-google-client-secret-here',
        f'GOOGLE_CLIENT_SECRET={client_secret}'
    )
    
    # Write updated content
    with open(env_file, 'w') as f:
        f.write(content)
    
    print(f"✅ Updated {env_file}")
    print("✅ Google OAuth credentials saved!")
    
    print("\n📋 STEP 7: Test Google Login")
    print("-" * 30)
    print("1. Backend will auto-restart")
    print("2. Go to: http://localhost:3002/login")
    print("3. Click: 'ភ្ជាប់ជាមួយ Google'")
    print("4. Sign in with your Google account")
    print("5. Should work! 🎉")
    
    return True

if __name__ == "__main__":
    success = setup_google_oauth()
    if success:
        print("\n🎉 GOOGLE OAUTH SETUP COMPLETE!")
        print("Real Google login is now configured!")
    else:
        print("\n❌ Setup incomplete. Please try again.")
