"""
Database Management Module
Handles all database operations for user data
"""

import sqlite3
import os
import json
import time
from datetime import datetime
from typing import Optional
from config import DATABASE_PATH
from src.utils.logger import logger


class Database:
    """Database handler for user information"""
    
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        """Initialize database tables"""
        try:
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            
            # Use a longer timeout and enable WAL to reduce "database is locked" errors
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            # Enable WAL journal mode for better concurrency
            try:
                cursor.execute('PRAGMA journal_mode=WAL')
            except Exception as e:
                logger.warning(f"Failed to enable WAL mode: {e}")
            
            # Create users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT UNIQUE NOT NULL,
                    username TEXT UNIQUE NOT NULL,
                    full_name TEXT,
                    bio TEXT,
                    avatar_path TEXT,
                    auth_provider TEXT,
                    two_fa_enabled BOOLEAN DEFAULT 0,
                    password_hash TEXT,
                    salt TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create settings table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS settings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    theme TEXT DEFAULT 'dark',
                    language TEXT DEFAULT 'en',
                    notifications_enabled BOOLEAN DEFAULT 1,
                    settings_json TEXT,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create two_fa_codes table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS two_fa_codes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    code TEXT NOT NULL,
                    expires_at TIMESTAMP,
                    used BOOLEAN DEFAULT 0,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create game_scores table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS game_scores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    game_key TEXT NOT NULL,
                    score INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create game_challenges table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS game_challenges (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    challenger_id INTEGER NOT NULL,
                    opponent_id INTEGER NOT NULL,
                    game_key TEXT NOT NULL,
                    status TEXT DEFAULT 'pending', -- pending, accepted, rejected, completed
                    result TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (challenger_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (opponent_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            # Create user_pinned_widgets table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_pinned_widgets (
                    user_id INTEGER NOT NULL,
                    widget_key TEXT NOT NULL,
                    PRIMARY KEY (user_id, widget_key),
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            ''')
            
            conn.commit()
            conn.close()
            logger.info(f"Database initialized at {self.db_path}")
        except Exception as e:
            logger.critical(f"Database initialization failed: {e}")
            raise
    
    def add_user(self, email: str, username: str, full_name: str = "", 
                 auth_provider: str = "local", password_hash: str = "", salt: str = "") -> Optional[int]:
        """Add a new user to database"""
        # Retry on "database is locked" for a short period
        attempts = 5
        for attempt in range(attempts):
            try:
                conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
                cursor = conn.cursor()
                
                # Check if salt column exists (for migration)
                try:
                    cursor.execute('''
                        INSERT INTO users (email, username, full_name, auth_provider, password_hash, salt)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (email, username, full_name, auth_provider, password_hash, salt))
                except sqlite3.OperationalError as e:
                    if "no column named salt" in str(e):
                        logger.info("Migrating database: Adding salt column")
                        try:
                            cursor.execute("ALTER TABLE users ADD COLUMN salt TEXT DEFAULT ''")
                            # Retry insert
                            try:
                                cursor.execute('''
                                    INSERT INTO users (email, username, full_name, auth_provider, password_hash, salt)
                                    VALUES (?, ?, ?, ?, ?, ?)
                                ''', (email, username, full_name, auth_provider, password_hash, salt))
                            except sqlite3.IntegrityError:
                                logger.warning(f"Registration failed during migration retry: User already exists ({email} / {username})")
                                return None
                        except Exception as migration_error:
                            logger.error(f"Migration failed: {migration_error}")
                            raise
                    else:
                        raise e
                
                user_id = cursor.lastrowid
                
                # Create default settings for user
                cursor.execute('''
                    INSERT INTO settings (user_id, theme)
                    VALUES (?, ?)
                ''', (user_id, 'dark'))
                
                conn.commit()
                conn.close()
                
                logger.info(f"New user registered: {username} ({email})")
                return user_id
            except sqlite3.IntegrityError:
                logger.warning(f"Registration failed: User already exists ({email} / {username})")
                return None
            except sqlite3.OperationalError as e:
                if 'locked' in str(e).lower() and attempt < attempts - 1:
                    logger.debug(f"Database locked, retrying... ({attempt + 1}/{attempts})")
                    time.sleep(0.15)
                    continue
                logger.error(f"Database error during add_user: {e}")
                raise
            except Exception as e:
                logger.error(f"Unexpected error adding user: {e}")
                raise
    
    def get_user_by_email(self, email: str) -> Optional[dict]:
        """Get user by email"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return self._row_to_dict(user, cursor.description)
            return None
        except Exception as e:
            logger.error(f"Error fetching user by email {email}: {e}")
            return None
    
    def get_user_by_username(self, username: str) -> Optional[dict]:
        """Get user by username"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return self._row_to_dict(user, cursor.description)
            return None
        except Exception as e:
            logger.error(f"Error fetching user by username {username}: {e}")
            return None
    
    def update_user(self, user_id: int, **kwargs) -> bool:
        """Update user information"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            # Build dynamic update query
            allowed_fields = ['username', 'full_name', 'bio', 'avatar_path', 'two_fa_enabled', 'password_hash', 'salt']
            fields_to_update = {k: v for k, v in kwargs.items() if k in allowed_fields}
            
            if not fields_to_update:
                return False
            
            field_list = ', '.join([f'{k} = ?' for k in fields_to_update.keys()])
            values = list(fields_to_update.values()) + [datetime.now(), user_id]
            
            # Check if salt column exists before update if we are updating it
            if 'salt' in fields_to_update or 'password_hash' in fields_to_update:
                 # Minimal check/migration just in case
                try:
                    cursor.execute("SELECT salt FROM users LIMIT 1")
                except sqlite3.OperationalError:
                    try:
                        cursor.execute("ALTER TABLE users ADD COLUMN salt TEXT DEFAULT ''")
                    except Exception:
                        pass

            cursor.execute(f'''
                UPDATE users SET {field_list}, updated_at = ?
                WHERE id = ?
            ''', values)
            
            conn.commit()
            conn.close()
            logger.info(f"User {user_id} updated profile")
            return True
        except Exception as e:
            logger.error(f"Error updating user {user_id}: {e}")
            return False
    
    def get_user_settings(self, user_id: int) -> Optional[dict]:
        """Get user settings"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM settings WHERE user_id = ?', (user_id,))
            settings = cursor.fetchone()
            conn.close()
            
            if settings:
                return self._row_to_dict(settings, cursor.description)
            return None
        except Exception as e:
            logger.error(f"Error getting settings for user {user_id}: {e}")
            return None
    
    def update_user_settings(self, user_id: int, **kwargs) -> bool:
        """Update user settings"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            allowed_fields = ['theme', 'language', 'notifications_enabled', 'settings_json']
            fields_to_update = {k: v for k, v in kwargs.items() if k in allowed_fields}
            
            if not fields_to_update:
                return False
            
            field_list = ', '.join([f'{k} = ?' for k in fields_to_update.keys()])
            values = list(fields_to_update.values()) + [user_id]
            
            cursor.execute(f'''
                UPDATE settings SET {field_list}
                WHERE user_id = ?
            ''', values)
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Error updating settings for user {user_id}: {e}")
            return False
    
    def save_2fa_code(self, user_id: int, code: str, expires_at: datetime) -> bool:
        """Save 2FA code"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO two_fa_codes (user_id, code, expires_at)
                VALUES (?, ?, ?)
            ''', (user_id, code, expires_at))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Error saving 2FA code for user {user_id}: {e}")
            return False
    
    def verify_2fa_code(self, user_id: int, code: str) -> bool:
        """Verify 2FA code"""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM two_fa_codes 
                WHERE user_id = ? AND code = ? AND used = 0 AND expires_at > datetime('now')
            ''', (user_id, code))
            
            result = cursor.fetchone()
            
            if result:
                # Mark code as used
                cursor.execute('UPDATE two_fa_codes SET used = 1 WHERE id = ?', (result[0],))
                conn.commit()
                conn.close()
                return True
            
            conn.close()
            return False
        except Exception as e:
            logger.error(f"Error verifying 2FA code for user {user_id}: {e}")
            return False
    
    @staticmethod
    def _row_to_dict(row, description):
        """Convert database row to dictionary"""
        return dict(zip([d[0] for d in description], row))

    # --- Game System Methods ---
    
    def save_score(self, user_id: int, game_key: str, score: int) -> bool:
        """Save a game score"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO game_scores (user_id, game_key, score)
                VALUES (?, ?, ?)
            ''', (user_id, game_key, score))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Error saving score: {e}")
            return False

    def get_leaderboard(self, game_key: str, limit: int = 10):
        """Get leaderboard for a specific game"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT u.username, s.score, s.created_at
                FROM game_scores s
                JOIN users u ON s.user_id = u.id
                WHERE s.game_key = ?
                ORDER BY s.score DESC
                LIMIT ?
            ''', (game_key, limit))
            res = cursor.fetchall()
            conn.close()
            return res
        except Exception as e:
            logger.error(f"Error getting leaderboard: {e}")
            return []

    def set_widget_pinned(self, user_id: int, widget_key: str, pinned: bool):
        """Save pinning state for a widget"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            if pinned:
                cursor.execute('INSERT OR IGNORE INTO user_pinned_widgets (user_id, widget_key) VALUES (?, ?)', (user_id, widget_key))
            else:
                cursor.execute('DELETE FROM user_pinned_widgets WHERE user_id = ? AND widget_key = ?', (user_id, widget_key))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            logger.error(f"Error setting widget pinned: {e}")
            return False

    def get_pinned_widgets(self, user_id: int):
        """Get list of pinned widget keys for a user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('SELECT widget_key FROM user_pinned_widgets WHERE user_id = ?', (user_id,))
            res = [row[0] for row in cursor.fetchall()]
            conn.close()
            return res
        except Exception as e:
            logger.error(f"Error getting pinned widgets: {e}")
            return []
