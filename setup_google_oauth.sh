#!/bin/bash

# Google OAuth Quick Setup Script
# This script will help you set up Google OAuth for the Cloth E-commerce app

echo "=== Google OAuth Setup ==="
echo ""
echo "To fix the 'Missing required parameter: client_id' error, follow these steps:"
echo ""

echo "1. Go to Google Cloud Console:"
echo "   https://console.cloud.google.com/"
echo ""

echo "2. Create a new project or select an existing one"
echo ""

echo "3. Enable APIs:"
echo "   - Go to 'APIs & Services' > 'Library'"
echo "   - Search and enable 'Google+ API' and 'Google OAuth2 API'"
echo ""

echo "4. Create OAuth 2.0 Credentials:"
echo "   - Go to 'APIs & Services' > 'Credentials'"
echo "   - Click '+ CREATE CREDENTIALS' > 'OAuth 2.0 Client IDs'"
echo "   - Select 'Web application'"
echo "   - Add authorized redirect URI: http://localhost:8000/api/auth/google/callback"
echo "   - Click 'Create'"
echo ""

echo "5. Get Your Credentials:"
echo "   - Copy the Client ID and Client Secret"
echo ""

echo "6. Update the .env file:"
echo "   - Edit: /Users/rotha/Documents/Project /Cloth/backend/.env"
echo "   - Replace:"
echo "     GOOGLE_CLIENT_ID=your-google-client-id-here"
echo "     GOOGLE_CLIENT_SECRET=your-google-client-secret-here"
echo "   - With your actual credentials"
echo ""

echo "7. Restart the backend server:"
echo "   - The server should automatically restart with --reload"
echo "   - Or manually restart it"
echo ""

echo "8. Test Google Login:"
echo "   - Go to: http://localhost:3002/login"
echo "   - Click 'ភ្ជាប់ជាមួយ Google'"
echo "   - Should work now!"
echo ""

echo "Current .env file location:"
echo "/Users/rotha/Documents/Project /Cloth/backend/.env"
echo ""

echo "Need help? Check the full setup guide:"
echo "/Users/rotha/Documents/Project /Cloth/backend/GOOGLE_OAUTH_SETUP.md"
