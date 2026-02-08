# SINAUHUB - Modern PyQt5 Application

A sleek, minimalist, and modern desktop application built with PyQt5 for secure document management and user authentication.

## Features

✨ **Authentication**
- Local authentication with email and password
- Google OAuth integration (ready for configuration)
- Belajar.ID OAuth integration (ready for configuration)
- Two-Factor Authentication (2FA) support
- Secure password hashing

🎨 **User Interface**
- Modern, minimalist, and fluent design
- Dark and Light theme support (Dark mode is default)
- Responsive sidebar navigation
- Clean dashboard with statistics
- Professional settings panel

👤 **User Management**
- Customizable user profiles
- Avatar/Profile picture upload
- Bio and username management
- Theme customization
- Account security settings

📊 **Dashboard**
- Welcome message
- Statistics cards
- Feature overview
- Quick access to all sections

⚙️ **Settings**
- Profile customization (username, full name, bio, avatar)
- Appearance settings (theme toggle)
- Account security (2FA, password change)
- Data management (export, delete account)

## Project Structure

```
SINAUHUB/
├── main.py                       # Application entry point
├── config.py                     # Configuration and constants
├── requirements.txt              # Python dependencies
├── README.md                     # This file
│
├── src/
│   ├── __init__.py
│   │
│   ├── auth/                     # Authentication modules
│   │   ├── __init__.py
│   │   ├── auth_manager.py      # Main auth controller
│   │   ├── google_auth.py       # Google OAuth implementation
│   │   └── belajar_id_auth.py   # Belajar.ID OAuth implementation
│   │
│   ├── models/                   # Data models
│   │   ├── __init__.py
│   │   └── user.py              # User model/dataclass
│   │
│   ├── ui/                       # User interface components
│   │   ├── __init__.py
│   │   ├── main_window.py       # Main application window
│   │   ├── login_dialog.py      # Login/registration dialogs
│   │   ├── two_fa_dialog.py     # 2FA verification dialog
│   │   ├── sidebar.py           # Navigation sidebar
│   │   ├── dashboard.py         # Main dashboard content
│   │   └── settings.py          # Settings and profile window
│   │
│   ├── utils/                    # Utility modules
│   │   ├── __init__.py
│   │   ├── database.py          # SQLite database management
│   │   └── email_service.py     # Email service for 2FA
│   │
│   └── resources/                # Application resources
│       ├── __init__.py
│       └── styles.py            # Theme stylesheets management
│
└── assets/                       # Application assets
    ├── icons/                   # Application icons
    ├── images/                  # Images and avatars
    │   └── avatars/            # User avatar storage
    └── themes/                  # Theme files (optional)
        ├── dark.qss            # Dark theme stylesheet
        └── light.qss           # Light theme stylesheet
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd SINAUHUB
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Start the application:

```bash
python main.py
```

Or directly:

```bash
python -m main
```

## Usage Guide

### Login

1. **On first launch**, the login dialog will appear
2. **Choose authentication method:**
   - **Email & Password**: Enter credentials or register a new account
   - **Google**: Click "Login with Google" (requires OAuth configuration)
   - **Belajar.ID**: Click "Login with Belajar.ID" (requires OAuth configuration)

### Registration

1. Click "Register" in the Email & Password tab
2. Fill in required information:
   - Email (unique)
   - Username (unique)
   - Full Name (optional)
   - Password (minimum 8 characters)
3. Click "Register"

### Two-Factor Authentication

If 2FA is enabled on your account:
1. A verification code will be sent to your email
2. Enter the 6-digit code within 5 minutes
3. Click "Verify" to complete authentication

### Dashboard

Once logged in, you'll see the dashboard with:
- Welcome message with your username
- Statistics cards
- Feature overview
- Navigation sidebar for all sections

### Settings & Profile

Access settings from the sidebar to:
- **Update Profile**: Change username, full name, bio, and avatar
- **Customize Appearance**: Toggle between dark and light themes
- **Manage Account**: Configure 2FA, change password, or delete account

### Theme Switching

1. Go to Settings → Appearance
2. Select "Dark" or "Light" theme
3. Click "Save Changes" to apply

## Configuration

### API Keys & OAuth Setup

To enable Google and Belajar.ID login, update `config.py`:

```python
# Google OAuth
GOOGLE_CLIENT_ID = "YOUR_GOOGLE_CLIENT_ID"
GOOGLE_CLIENT_SECRET = "YOUR_GOOGLE_CLIENT_SECRET"

# Belajar.ID
BELAJAR_ID_API_URL = "https://api.belajar.id"
```

### Email Service (for 2FA)

Configure email settings in `config.py`:

```python
EMAIL_PROVIDER = "gmail"  # or "smtp"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
```

Then update credentials in `src/utils/email_service.py`.

## Database

The application uses SQLite for user data storage:
- Location: `SINAUHUB/data/users.db`
- Tables:
  - `users`: User profiles and authentication info
  - `settings`: User preferences and theme settings
  - `two_fa_codes`: 2FA verification codes

The database is automatically created on first run.

## Security Features

🔒 **Security Measures Implemented:**
- Passwords hashed using SHA256
- Two-factor authentication support
- Secure session management
- HTTPS-ready for OAuth
- Input validation and sanitization
- SQLite database with proper schema

## Customization

### Adding Custom Stylesheets

1. Create CSS stylesheet in `assets/themes/`
2. Update `src/resources/styles.py` to load custom sheets
3. Or edit the default stylesheets in `_get_default_dark_stylesheet()` and `_get_default_light_stylesheet()`

### Extending Features

- Add new pages: Create new classes in `src/ui/`
- Add new models: Create new dataclasses in `src/models/`
- Add services: Create new modules in `src/utils/`
- Update auth: Modify `src/auth/auth_manager.py`

## Troubleshooting

### "ModuleNotFoundError: No module named 'PyQt5'"
Solution: Make sure dependencies are installed:
```bash
pip install -r requirements.txt
```

### Database errors
Solution: Delete `data/users.db` and restart the application to recreate it.

### Theme not applying
Solution: Verify Qt stylesheet syntax and ensure `src/resources/styles.py` is correctly loaded.

## Development Notes

### Class Hierarchy
- `MainWindow`: Main application window hosting all components
- `Sidebar`: Navigation sidebar with buttons
- `Dashboard`: Main content area with welcome and stats
- `SettingsWindow`: Profile and preferences management
- `AuthManager`: Central authentication controller
- `Database`: SQLite database operations

### Key Technologies
- **PyQt5**: GUI framework
- **SQLite3**: Database
- **PIL/Pillow**: Image processing
- **SMTP**: Email service for 2FA
- **Google OAuth2**: Google authentication (optional)

### Best Practices Followed
✓ Modular code structure for maintainability
✓ Separation of concerns (auth, UI, models, utils)
✓ Clear naming conventions
✓ Comprehensive error handling
✓ User-friendly error messages
✓ Comments and docstrings throughout
✓ Configuration management
✓ Resource file organization

## Dependencies

- **PyQt5** (5.15.9): GUI framework
- **google-auth-oauthlib** (1.1.0): Google OAuth
- **google-auth-httplib2** (0.2.0): Google Auth HTTP client
- **google-api-python-client** (2.100.0): Google API
- **requests** (2.31.0): HTTP requests
- **PyJWT** (2.8.1): JWT authentication
- **cryptography** (41.0.7): Cryptographic operations
- **Pillow** (10.1.0): Image processing

## Future Enhancements

🚀 **Planned Features:**
- Email notification system
- Document management and storage
- Real-time sync capabilities
- Mobile app companion
- Advanced analytics dashboard
- Integration with more OAuth providers
- Biometric authentication
- End-to-end encryption for documents

## License

This project is provided as-is for educational purposes.

## Support & Contribution

For issues, suggestions, or contributions, please contact the SINAUHUB development team.

---

**SINAUHUB v1.0.0** - Modern, Minimalist, Secure
