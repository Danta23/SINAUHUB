# E-Mading - Quick Start Guide

## Installation (One-Time Setup)

### Option 1: Automatic Setup (Recommended)
```bash
python start.py
```

The script will:
- ✓ Check Python version
- ✓ Install dependencies from requirements.txt
- ✓ Create necessary directories
- ✓ Start the application

### Option 2: Manual Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the application
python main.py
```

## Running the Application

### After Initial Setup
Simply run:
```bash
python main.py
```

Or use the quick start script:
```bash
python start.py
```

## First Time Setup

1. **Launch the application**
   ```bash
   python start.py
   ```

2. **Choose login method:**
   - **Register new account**: Click "Register" in Email & Password tab
   - **Login with existing account**: Enter credentials
   - **External login**: Use Google or Belajar.ID accounts

3. **Register (if needed):**
   - Email: Enter unique email
   - Username: Choose unique username
   - Full Name: (optional)
   - Password: Minimum 8 characters
   - Click "Register"

4. **Login (if registered):**
   - Email: Your registered email
   - Password: Your password
   - Click "Login"

5. **2FA (if enabled):**
   - Check email for verification code
   - Enter 6-digit code
   - Click "Verify"

6. **Explore the Dashboard:**
   - View welcome message
   - Check statistics cards
   - Browse features

## Navigation

### Sidebar Menu
- **📊 Dashboard**: Main page with overview
- **👤 Profile**: View/edit your profile (in Settings)
- **⚙️ Settings**: Customize application and account
- **🚪 Logout**: Sign out of application

### Settings Tabs
1. **Profile**: Change username, full name, bio, avatar
2. **Appearance**: Toggle dark/light theme
3. **Account**: Manage security and data

## Themes

### Dark Mode (Default)
- Click Settings → Appearance
- Select "Dark"
- Click "Save Changes"

### Light Mode
- Click Settings → Appearance
- Select "Light"
- Click "Save Changes"

## Account Settings

### Update Profile
1. Go to Settings → Profile
2. Edit fields (username, full name, bio)
3. Click "Change Avatar" to upload new profile picture
4. Click "Save Changes"

### Manage 2FA
1. Go to Settings → Account
2. Check "Enable 2FA" to activate
3. Uncheck to disable (local accounts only)
4. Click "Save Changes"

## Test Credentials

For testing without real emails/OAuth:

**Test Account:**
- Email: `test@example.com`
- Username: `testuser`
- Password: `password123`

**Register:** Use any email/username combination to create test accounts

## Troubleshooting

### "ModuleNotFoundError: No module named 'PyQt5'"
```bash
pip install -r requirements.txt
```

### "Database is locked"
- Close all E-Mading windows
- Wait a few seconds
- Restart the application

### "Failed to load theme"
- Check `src/resources/styles.py` for errors
- Try switching between themes

### Avatar not saving
- Ensure image is .png, .jpg, or .jpeg
- File must be smaller than 5MB
- Check `assets/images/avatars/` folder has write permissions

## Configuration

### For OAuth (Google & Belajar.ID)

Edit `config.py`:

```python
# Google Settings
GOOGLE_CLIENT_ID = "your_client_id.apps.googleusercontent.com"
GOOGLE_CLIENT_SECRET = "your_client_secret"

# Belajar.ID Settings
BELAJAR_ID_API_URL = "https://api.belajar.id"
```

Get credentials from:
- **Google**: https://console.cloud.google.com/
- **Belajar.ID**: https://developer.belajar.id/

## Performance Tips

1. Close unused applications to free memory
2. Keep Python updated for best performance
3. Clear browser cache for OAuth login (if issues)
4. Restart app if it becomes slow

## Security Tips

1. Use strong passwords (8+ characters)
2. Enable 2FA for added security
3. Don't share your credentials
4. Log out when finished
5. Keep Python and dependencies updated

## Advanced

### Custom Database Path
In `config.py`:
```python
DATABASE_PATH = "your_custom_path/users.db"
```

### Custom Window Size
In `config.py`:
```python
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900
```

### Email Configuration
In `config.py` and `src/utils/email_service.py`:
- Configure SMTP server
- Set proper credentials
- Enable in code for 2FA

## Support

If you encounter issues:

1. Check `README.md` for detailed information
2. Review `DEVELOPMENT.md` for architecture details
3. Check console output for error messages
4. Verify Python version: `python --version`
5. Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

## Directory Structure Reference

```
E-Mading/
├── main.py              ← Run this to start
├── start.py             ← Or run this for auto-setup
├── config.py            ← Configuration
├── README.md            ← Full documentation
├── QUICKSTART.md        ← This file
├── requirements.txt     ← Dependencies
│
├── src/                 ← Source code
│   ├── auth/           ← Authentication
│   ├── ui/             ← User interface
│   ├── models/         ← Data models
│   ├── utils/          ← Utilities
│   └── resources/      ← Themes & styles
│
├── assets/             ← Images & assets
│   ├── icons/
│   ├── images/
│   └── themes/
│
└── data/               ← Application data (created at runtime)
    └── users.db       ← SQLite database
```

## Enjoy E-Mading! 🚀

For more information, see README.md
