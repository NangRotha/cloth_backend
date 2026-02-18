#!/usr/bin/env python3
"""
Auto-update .env file with better Google OAuth instructions
"""

import os
import sys

def update_env_with_instructions():
    env_file = "/Users/rotha/Documents/Project /Cloth/backend/.env"
    
    # Read current content
    with open(env_file, 'r') as f:
        content = f.read()
    
    # Add instructions to the .env file
    updated_content = """# Database
DATABASE_URL=sqlite:///./cloth.db

# JWT Secret Key (change this in production!)
SECRET_KEY=your-secret-key-here-change-in-production

# Google OAuth Credentials - IMPORTANT SETUP REQUIRED!
# Follow these steps to get your credentials:
# 1. Go to: https://console.cloud.google.com/
# 2. Create project → Enable APIs (Google+ API, Google OAuth2 API)
# 3. Create OAuth 2.0 Client ID
# 4. Add redirect URI: http://localhost:8000/api/auth/google/callback
# 5. Copy Client ID and Client Secret below
GOOGLE_CLIENT_ID=your-google-client-id-here
GOOGLE_CLIENT_SECRET=your-google-client-secret-here

# Bakong KHQR (optional)
BAKONG_API_URL=https://api-bakong.nbc.gov.kh/v1
BAKONG_API_KEY=your-bakong-api-key-here
"""
    
    # Write updated content
    with open(env_file, 'w') as f:
        f.write(updated_content)
    
    print("✅ .env file updated with setup instructions")
    print("📁 File location:", env_file)
    print("🔧 Edit lines 19-20 with your Google OAuth credentials")

if __name__ == "__main__":
    update_env_with_instructions()
