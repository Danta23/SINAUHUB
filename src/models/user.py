"""
User Model
Represents a user in the E-Mading application
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    """User model class"""
    
    id: Optional[int] = None
    email: str = ""
    username: str = ""
    full_name: str = ""
    bio: str = ""
    avatar: Optional[bytes] = None
    avatar_path: str = ""
    auth_provider: str = ""  # 'google', 'belajar.id', 'local'
    two_fa_enabled: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'username': self.username,
            'full_name': self.full_name,
            'bio': self.bio,
            'avatar_path': self.avatar_path,
            'auth_provider': self.auth_provider,
            'two_fa_enabled': self.two_fa_enabled,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create user from dictionary"""
        return cls(
            id=data.get('id'),
            email=data.get('email', ''),
            username=data.get('username', ''),
            full_name=data.get('full_name', ''),
            bio=data.get('bio', ''),
            avatar_path=data.get('avatar_path', ''),
            auth_provider=data.get('auth_provider', ''),
            two_fa_enabled=data.get('two_fa_enabled', False),
            created_at=data.get('created_at'),
            updated_at=data.get('updated_at')
        )
