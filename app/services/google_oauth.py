import httpx
from ..config import settings
from ..schemas.user import GoogleUserCreate

class GoogleOAuthService:
    def __init__(self):
        self.client_id = settings.GOOGLE_CLIENT_ID
        self.client_secret = settings.GOOGLE_CLIENT_SECRET
        self.redirect_uri = "http://localhost:3002/auth/google/callback"
    
    def is_configured(self):
        """Check if Google OAuth is properly configured"""
        return bool(self.client_id and self.client_secret and 
                   self.client_id != "your-google-client-id-here" and 
                   self.client_secret != "your-google-client-secret-here")
    
    def get_auth_url(self):
        """Get Google OAuth authorization URL"""
        if not self.is_configured():
            # For testing purposes, create a demo URL that shows setup instructions
            return "data:text/html;charset=utf-8," + """
            <html>
            <head><title>Google OAuth Setup Required</title></head>
            <body style="font-family: Arial, sans-serif; padding: 40px; max-width: 800px; margin: 0 auto;">
                <h1>🔧 Google OAuth Setup Required</h1>
                <p><strong>Problem:</strong> Google OAuth credentials are not configured.</p>
                
                <h2>🚀 Quick Fix (5 minutes):</h2>
                <ol>
                    <li>Go to <a href="https://console.cloud.google.com/" target="_blank">Google Cloud Console</a></li>
                    <li>Create project → Enable APIs (Google+ API, Google OAuth2 API)</li>
                    <li>Create OAuth 2.0 Client ID</li>
                    <li>Add redirect URI: <code>http://localhost:8000/api/auth/google/callback</code></li>
                    <li>Copy Client ID and Client Secret</li>
                    <li>Update <code>.env</code> file with your credentials</li>
                </ol>
                
                <h2>📁 File to Edit:</h2>
                <p><code>/Users/rotha/Documents/Project /Cloth/backend/.env</code></p>
                <p>Replace lines 9-10:</p>
                <pre>
GOOGLE_CLIENT_ID=your-google-client-id-here
GOOGLE_CLIENT_SECRET=your-google-client-secret-here
                </pre>
                <p>With your actual credentials.</p>
                
                <h2>🎯 After Setup:</h2>
                <ul>
                    <li>✅ Google login will work</li>
                    <li>✅ Auto-registration for new users</li>
                    <li>✅ Profile picture sync</li>
                    <li>✅ Secure OAuth 2.0 authentication</li>
                </ul>
                
                <p><a href="http://localhost:3002/login">← Back to Login</a></p>
            </body>
            </html>
            """
        
        base_url = "https://accounts.google.com/o/oauth2/v2/auth"
        params = {
            "client_id": self.client_id,
            "redirect_uri": self.redirect_uri,
            "response_type": "code",
            "scope": "openid email profile",
            "access_type": "offline",
            "prompt": "consent",
        }
        
        param_string = "&".join([f"{k}={v}" for k, v in params.items()])
        return f"{base_url}?{param_string}"
    
    async def get_user_info(self, code: str):
        """Exchange authorization code for user information"""
        if not self.is_configured():
            raise Exception("Google OAuth is not properly configured")
        
        # Exchange code for access token
        token_url = "https://oauth2.googleapis.com/token"
        token_data = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": self.redirect_uri,
        }
        
        async with httpx.AsyncClient() as client:
            token_response = await client.post(token_url, data=token_data)
            if token_response.status_code != 200:
                raise Exception("Failed to exchange code for token")
            
            token_info = token_response.json()
            access_token = token_info.get("access_token")
            
            # Get user info with access token
            user_info_url = "https://www.googleapis.com/oauth2/v2/userinfo"
            headers = {"Authorization": f"Bearer {access_token}"}
            
            user_response = await client.get(user_info_url, headers=headers)
            if user_response.status_code != 200:
                raise Exception("Failed to get user info")
            
            user_data = user_response.json()
            
            # Create GoogleUserCreate object
            return GoogleUserCreate(
                email=user_data.get("email"),
                full_name=user_data.get("name"),
                google_id=user_data.get("id"),
                avatar_url=user_data.get("picture"),
            )

google_oauth_service = GoogleOAuthService()
