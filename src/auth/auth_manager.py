"""
Authentication Manager Module
Handles authentication logic and provider switching
"""

import hashlib
import os
import binascii
from typing import Optional, Tuple
from datetime import datetime, timedelta
from src.models import User
from src.utils import Database, EmailService
from src.utils.logger import logger
import config


class AuthManager:
    """Main authentication manager"""
    
    def __init__(self):
        self.db = Database()
        self.email_service = EmailService()
        self.current_user: Optional[User] = None
        self.current_user_id: Optional[int] = None
    
    def register_local(self, email: str, username: str, password: str, 
                       full_name: str = "") -> Tuple[bool, str]:
        """Register a new user with email and password"""
        
        # Validation
        if len(password) < config.PASSWORD_MIN_LENGTH:
            return False, f"Password must be at least {config.PASSWORD_MIN_LENGTH} characters"
        
        if not email or not username:
            return False, "Email and username are required"
        
        # Check if user exists
        if self.db.get_user_by_email(email):
            return False, "Email already registered"
        
        if self.db.get_user_by_username(username):
            return False, "Username already taken"
        
        # Hash password
        password_hash, salt = self._hash_password(password)
        
        # Create user
        user_id = self.db.add_user(
            email=email,
            username=username,
            full_name=full_name,
            auth_provider="local",
            password_hash=password_hash,
            salt=salt
        )
        
        if user_id:
            logger.info(f"User registered successfully: {username}")
            # Send welcome email
            try:
                self.email_service.send_welcome_email(email, username)
            except Exception as e:
                logger.warning(f"Failed to send welcome email to {email}: {e}")
                
            return True, "Registration successful"
        
        logger.error(f"Registration failed for {email}")
        return False, "Registration failed"
    
    def login_local(self, email: str, password: str) -> Tuple[bool, str]:
        """Login with email and password"""
        
        user_data = self.db.get_user_by_email(email)
        
        if not user_data:
            logger.warning(f"Login failed: Unknown email {email}")
            return False, "Invalid email or password"
        
        if user_data.get('auth_provider') != 'local':
            return False, f"Please login with {user_data.get('auth_provider')}"
        
        stored_hash = user_data.get('password_hash')
        stored_salt = user_data.get('salt', '')
        
        # Verify password
        if not self._verify_password(password, stored_hash, stored_salt):
             # Try legacy SHA256 check for backward compatibility
            if not stored_salt and self._hash_password_legacy(password) == stored_hash:
                logger.info(f"Upgrading password security for user {email}")
                # Upgrade to salted hash
                new_hash, new_salt = self._hash_password(password)
                self.db.update_user(user_data.get('id'), password_hash=new_hash, salt=new_salt)
            else:
                logger.warning(f"Login failed: Incorrect password for {email}")
                return False, "Invalid email or password"
        
        # Load current user
        self.current_user = User.from_dict(user_data)
        self.current_user_id = user_data.get('id')
        
        logger.info(f"User logged in: {email}")
        return True, "Login successful"
    
    def login_google(self, email: str, full_name: str = "", 
                     google_id: str = "") -> Tuple[bool, str]:
        """Login or register with Google account"""
        
        try:
            user_data = self.db.get_user_by_email(email)
            
            if user_data:
                if user_data.get('auth_provider') == 'google':
                    self.current_user = User.from_dict(user_data)
                    self.current_user_id = user_data.get('id')
                    logger.info(f"Google login successful for existing user: {email}")
                    return True, "Login successful"
                else:
                    return False, f"Email already registered with {user_data.get('auth_provider')}"
            
            # Create new user
            username = email.split('@')[0]
            # Handle username conflict logic if needed
            
            user_id = self.db.add_user(
                email=email,
                username=username,
                full_name=full_name,
                auth_provider="google"
            )
            
            if user_id:
                self.current_user_id = user_id
                user_data = self.db.get_user_by_email(email)
                self.current_user = User.from_dict(user_data)
                logger.info(f"New Google user registered: {email}")
                return True, "Login successful"
            
            return False, "Google login failed"
        except Exception as e:
            if 'locked' in str(e).lower():
                return False, "Database is busy. Please try again in a moment."
            logger.error(f"Google login error: {e}")
            return False, f"Google login error: {str(e)}"
    
    def login_belajar_id(self, email: str, full_name: str = "") -> Tuple[bool, str]:
        """Login or register with belajar.id account"""
        return self._login_external(email, full_name, "belajar.id")

    def login_github(self, email: str, full_name: str = "") -> Tuple[bool, str]:
        """Login or register with GitHub account"""
        return self._login_external(email, full_name, "github")

    def login_microsoft(self, email: str, full_name: str = "") -> Tuple[bool, str]:
        """Login or register with Microsoft account"""
        return self._login_external(email, full_name, "microsoft")

    def login_games(self, email: str, full_name: str = "", provider: str = "games") -> Tuple[bool, str]:
        """Login or register with Games account (Steam/Xbox/PS/Epic)"""
        return self._login_external(email, full_name, provider)

    def _login_external(self, email: str, full_name: str, provider: str) -> Tuple[bool, str]:
        """Generic external provider login logic"""
        try:
            user_data = self.db.get_user_by_email(email)
            
            if user_data:
                if user_data.get('auth_provider') == provider:
                    self.current_user = User.from_dict(user_data)
                    self.current_user_id = user_data.get('id')
                    logger.info(f"{provider} login successful: {email}")
                    return True, "Login successful"
                else:
                    return False, f"Email already registered with {user_data.get('auth_provider')}"
            
            # Create new user
            username = email.split('@')[0]
            user_id = self.db.add_user(
                email=email,
                username=username,
                full_name=full_name,
                auth_provider=provider
            )
            
            if user_id:
                self.current_user_id = user_id
                user_data = self.db.get_user_by_email(email)
                self.current_user = User.from_dict(user_data)
                logger.info(f"New {provider} user registered: {email}")
                return True, "Login successful"
            
            return False, f"{provider} login failed"
        except Exception as e:
            if 'locked' in str(e).lower():
                return False, "Database is busy. Please try again in a moment."
            logger.error(f"{provider} login error: {e}")
            return False, f"{provider} login error: {str(e)}"
    
    def request_2fa(self) -> Tuple[bool, str]:
        """Request 2FA code to be sent to user's email"""
        
        if not self.current_user_id or not self.current_user:
            return False, "No user logged in"
        
        code = EmailService.generate_2fa_code()
        expires_at = datetime.now() + timedelta(seconds=config.TWO_FA_TIMEOUT)
        
        if self.db.save_2fa_code(self.current_user_id, code, expires_at):
            # In production, send actual email
            # For demo, we'll show in console
            print(f"2FA Code for {self.current_user.email}: {code}")
            logger.info(f"2FA code generated for {self.current_user.email}")
            return True, f"Verification code sent to {self.current_user.email}"
        
        logger.error(f"Failed to generate 2FA code for {self.current_user.email}")
        return False, "Failed to send verification code"
    
    def verify_2fa(self, code: str) -> Tuple[bool, str]:
        """Verify 2FA code"""
        
        if not self.current_user_id:
            return False, "No user logged in"
        
        if self.db.verify_2fa_code(self.current_user_id, code):
            logger.info(f"2FA verified for user {self.current_user_id}")
            return True, "2FA verification successful"
        
        logger.warning(f"Invalid 2FA code for user {self.current_user_id}")
        return False, "Invalid or expired verification code"
    
    def logout(self):
        """Logout current user"""
        if self.current_user:
            logger.info(f"User {self.current_user.email} logged out")
        self.current_user = None
        self.current_user_id = None
    
    def update_user_profile(self, **kwargs) -> Tuple[bool, str]:
        """Update user profile"""
        
        if not self.current_user_id:
            return False, "No user logged in"
        
        if self.db.update_user(self.current_user_id, **kwargs):
            # Reload user data
            user_data = self.db.get_user_by_email(self.current_user.email)
            self.current_user = User.from_dict(user_data)
            return True, "Profile updated successfully"
        
        return False, "Failed to update profile"
    
    def _hash_password(self, password: str) -> Tuple[str, str]:
        """Hash password using PBKDF2 (SHA256) with salt"""
        salt = os.urandom(32)
        pwd_hash = hashlib.pbkdf2_hmac(
            'sha256', 
            password.encode('utf-8'), 
            salt, 
            100000
        )
        return binascii.hexlify(pwd_hash).decode('ascii'), binascii.hexlify(salt).decode('ascii')
    
    def _verify_password(self, password: str, stored_hash: str, stored_salt: str) -> bool:
        """Verify password against stored hash and salt"""
        if not stored_salt:
            return False
            
        try:
            salt = binascii.unhexlify(stored_salt)
            pwd_hash = hashlib.pbkdf2_hmac(
                'sha256', 
                password.encode('utf-8'), 
                salt, 
                100000
            )
            return binascii.hexlify(pwd_hash).decode('ascii') == stored_hash
        except Exception:
            return False

    def _hash_password_legacy(self, password: str) -> str:
        """Legacy SHA256 hashing (deprecated)"""
        return hashlib.sha256(password.encode()).hexdigest()
