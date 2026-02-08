"""
Configuration file for SINAUHUB Application
"""

import os

# Application Information
APP_NAME = "SINAUHUB"
APP_VERSION = "1.0.0"
APP_AUTHOR = "SINAUHUB Team"

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
SRC_DIR = os.path.join(BASE_DIR, "src")
DATABASE_PATH = os.path.join(BASE_DIR, "data", "users.db")

# UI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
SIDEBAR_WIDTH = 250

# Authentication Settings
GOOGLE_CLIENT_ID = "1093330352227-8nmah6mp89oc6c2k9g35ejssl3o761l5.apps.googleusercontent.com"
GOOGLE_CLIENT_SECRET = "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"
BELAJAR_ID_API_URL = "https://api.belajar.id"

# Email Settings (for 2FA)
EMAIL_PROVIDER = "gmail"  # Can be: gmail, smtp
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# Default Theme
DEFAULT_THEME = "dark"  # dark or light

# Security
TWO_FA_TIMEOUT = 300  # 5 minutes in seconds
PASSWORD_MIN_LENGTH = 8
