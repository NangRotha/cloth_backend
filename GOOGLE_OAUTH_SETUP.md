# Google OAuth Setup Guide

This guide will help you set up Google OAuth authentication for the Cloth E-commerce application.

## Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google+ API and Google OAuth2 API

## Step 2: Create OAuth 2.0 Credentials

1. In the Google Cloud Console, go to **APIs & Services** → **Credentials**
2. Click **+ CREATE CREDENTIALS** → **OAuth 2.0 Client IDs**
3. Select **Web application** as the application type
4. Add the following authorized redirect URIs:
   - `http://localhost:8000/api/auth/google/callback` (for development)
   - `http://localhost:3002/auth/google/callback` (for frontend)
5. Click **Create**

## Step 3: Get Your Credentials

After creating the credentials, you will get:
- **Client ID**: Your Google Client ID
- **Client Secret**: Your Google Client Secret

## Step 4: Configure Backend

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file and add your Google credentials:
   ```env
   GOOGLE_CLIENT_ID=your-google-client-id-here
   GOOGLE_CLIENT_SECRET=your-google-client-secret-here
   ```

## Step 5: Restart Backend

```bash
# Stop the current backend server
pkill -f "uvicorn app.main:app"

# Restart with new configuration
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Step 6: Test Google Login

1. Go to `http://localhost:3002/login` or `http://localhost:3002/register`
2. Click the "ភ្ជាប់ជាមួយ Google" (Connect with Google) button
3. Sign in with your Google account
4. You should be redirected back to the application and logged in

## Features

✅ **Google Login**: Users can login/register with their Google account
✅ **Auto Registration**: New Google users are automatically registered
✅ **Account Linking**: Existing users can link their Google account
✅ **Profile Sync**: Google profile picture and name are imported
✅ **Secure Authentication**: Uses OAuth 2.0 for secure authentication

## Troubleshooting

### "redirect_uri_mismatch" Error
Make sure the redirect URI in Google Console exactly matches:
`http://localhost:8000/api/auth/google/callback`

### "Invalid Client" Error
Check that your GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET are correct in the `.env` file.

### Database Issues
If you encounter database errors, run:
```bash
python update_db.py
```

## Production Deployment

For production, update the following:
1. Add your production domain to Google OAuth redirect URIs
2. Update the redirect URI in `backend/app/services/google_oauth.py`
3. Use HTTPS for all redirect URIs (Google requires HTTPS for production)
