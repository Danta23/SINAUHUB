"""
Belajar.ID Authentication Module
Handles belajar.id OAuth authentication
"""

from typing import Optional, Dict, Tuple
import config


class BelajarIDAuthenticator:
    """Belajar.ID authenticator"""
    
    def __init__(self, api_url: str = config.BELAJAR_ID_API_URL):
        self.api_url = api_url
        self.auth_endpoint = f"{api_url}/oauth/authorize"
        self.token_endpoint = f"{api_url}/oauth/token"
        self.userinfo_endpoint = f"{api_url}/api/user/info"
    
    def get_auth_url(self, client_id: str, redirect_uri: str) -> str:
        """Get belajar.id OAuth authorization URL"""
        params = {
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": "openid email profile"
        }
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        return f"{self.auth_endpoint}?{query_string}"
    
    def exchange_code_for_token(self, code: str, client_id: str, 
                                client_secret: str, redirect_uri: str) -> Optional[Dict]:
        """Exchange authorization code for access token"""
        
        """
        In production, implement like this:
        
        import requests
        
        data = {
            'code': code,
            'client_id': client_id,
            'client_secret': client_secret,
            'redirect_uri': redirect_uri,
            'grant_type': 'authorization_code'
        }
        
        response = requests.post(self.token_endpoint, data=data)
        if response.status_code == 200:
            return response.json()
        return None
        """
        pass
    
    def get_user_info(self, access_token: str) -> Optional[Dict]:
        """Get user info from belajar.id using access token"""
        
        """
        In production, implement like this:
        
        import requests
        
        headers = {'Authorization': f'Bearer {access_token}'}
        response = requests.get(self.userinfo_endpoint, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        return None
        """
        pass
    
    def verify_email(self, email: str) -> bool:
        """Verify if email is registered with belajar.id"""
        
        """
        In production, verify that email is from belajar.id domain
        or check against belajar.id API
        """
        
        # Basic check: belajar.id emails
        return email.endswith('@belajar.id') or email.endswith('@mail.belajar.id')
