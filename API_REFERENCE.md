# E-Mading API Reference

## Overview

This document provides detailed API reference for all classes and methods in the E-Mading application.

---

## Authentication Module (`src.auth`)

### AuthManager

Central authentication and user session controller.

```python
from src.auth import AuthManager

auth = AuthManager()
```

#### Properties

- `current_user: Optional[User]` - Currently logged-in user
- `current_user_id: Optional[int]` - ID of current user
- `db: Database` - Database instance
- `email_service: EmailService` - Email service instance

#### Methods

##### `register_local(email, username, password, full_name="") → Tuple[bool, str]`

Register a new local user account.

**Parameters:**
- `email` (str): User email (must be unique)
- `username` (str): Username (must be unique)
- `password` (str): Password (minimum 8 characters)
- `full_name` (str, optional): User's full name

**Returns:**
- `(True, "message")` on success
- `(False, "error message")` on failure

**Example:**
```python
success, msg = auth.register_local("user@example.com", "john_doe", "password123", "John Doe")
if success:
    print("Registered!")
else:
    print(f"Error: {msg}")
```

##### `login_local(email, password) → Tuple[bool, str]`

Login with email and password.

**Parameters:**
- `email` (str): User email
- `password` (str): User password

**Returns:**
- `(True, "Success message")` on success
- `(False, "Error message")` on failure

**Example:**
```python
success, msg = auth.login_local("user@example.com", "password123")
if success:
    print(f"Welcome {auth.current_user.username}!")
```

##### `login_google(email, full_name="", google_id="") → Tuple[bool, str]`

Login or auto-register with Google account.

**Parameters:**
- `email` (str): Google email
- `full_name` (str, optional): User's full name from Google
- `google_id` (str, optional): Google user ID

**Returns:**
- `(True, "Success")` on success
- `(False, "Error")` on failure

##### `login_belajar_id(email, full_name="") → Tuple[bool, str]`

Login or auto-register with Belajar.ID account.

**Parameters:**
- `email` (str): Belajar.ID email
- `full_name` (str, optional): User's full name

**Returns:**
- `(True, "Success")` on success
- `(False, "Error")` on failure

##### `request_2fa() → Tuple[bool, str]`

Request 2FA code to be sent to user's email.

**Returns:**
- `(True, "Code sent message")` on success
- `(False, "Error message")` on failure

**Note:** In demo mode, code is printed to console.

##### `verify_2fa(code: str) → Tuple[bool, str]`

Verify 2FA code.

**Parameters:**
- `code` (str): 6-digit verification code

**Returns:**
- `(True, "Verified")` on success
- `(False, "Invalid code")` on failure

##### `logout()`

Logout current user and clear session.

**Example:**
```python
auth.logout()
print(auth.current_user)  # None
```

##### `update_user_profile(**kwargs) → Tuple[bool, str]`

Update current user's profile information.

**Parameters:**
- `username` (str, optional): New username
- `full_name` (str, optional): New full name
- `bio` (str, optional): New bio
- `avatar_path` (str, optional): Avatar file path
- `two_fa_enabled` (bool, optional): Enable/disable 2FA

**Returns:**
- `(True, "Updated")` on success
- `(False, "Error")` on failure

**Example:**
```python
success, msg = auth.update_user_profile(
    username="new_username",
    bio="My new bio",
    full_name="Jane Doe"
)
```

---

## Models Module (`src.models`)

### User

User data model (dataclass).

```python
from src.models import User

user = User(
    id=1,
    email="user@example.com",
    username="john_doe",
    full_name="John Doe"
)
```

#### Attributes

- `id: Optional[int]` - User ID (auto-assigned)
- `email: str` - User email
- `username: str` - Unique username
- `full_name: str` - User's full name
- `bio: str` - User biography
- `avatar: Optional[bytes]` - Avatar image bytes
- `avatar_path: str` - Path to avatar file
- `auth_provider: str` - Auth method ('google', 'belajar.id', 'local')
- `two_fa_enabled: bool` - 2FA status
- `created_at: Optional[datetime]` - Account creation time
- `updated_at: Optional[datetime]` - Last update time

#### Methods

##### `to_dict() → dict`

Convert user to dictionary.

**Example:**
```python
user_dict = user.to_dict()
print(user_dict['email'])  # "user@example.com"
```

##### `from_dict(data: dict) → User` (classmethod)

Create User from dictionary.

**Example:**
```python
data = {'email': 'user@example.com', 'username': 'john_doe'}
user = User.from_dict(data)
```

---

## Database Module (`src.utils.database`)

### Database

SQLite database manager.

```python
from src.utils import Database

db = Database()  # Uses default path from config
# or
db = Database(db_path="custom/path/users.db")
```

#### Methods

##### `add_user(email, username, full_name="", auth_provider="local", password_hash="") → Optional[int]`

Add new user to database.

**Parameters:**
- `email` (str): Unique email
- `username` (str): Unique username
- `full_name` (str, optional): Full name
- `auth_provider` (str): 'local', 'google', 'belajar.id'
- `password_hash` (str, optional): Hashed password

**Returns:** User ID on success, None on failure

##### `get_user_by_email(email: str) → Optional[dict]`

Retrieve user by email.

**Returns:** User dict or None if not found

##### `get_user_by_username(username: str) → Optional[dict]`

Retrieve user by username.

**Returns:** User dict or None if not found

##### `update_user(user_id: int, **kwargs) → bool`

Update user information.

**Parameters:**
- `user_id` (int): User ID
- `username`, `full_name`, `bio`, `avatar_path`, `two_fa_enabled`: Fields to update

**Returns:** True on success, False on failure

**Example:**
```python
success = db.update_user(1, username="newname", bio="New bio")
```

##### `get_user_settings(user_id: int) → Optional[dict]`

Get user settings.

**Returns:** Settings dict or None

##### `update_user_settings(user_id: int, **kwargs) → bool`

Update user settings.

**Parameters:**
- `user_id` (int): User ID
- `theme` (str): 'dark' or 'light'
- `language` (str): Language code
- `notifications_enabled` (bool): Notification toggle
- `settings_json` (str): Custom JSON settings

**Returns:** True on success

##### `save_2fa_code(user_id: int, code: str, expires_at: datetime) → bool`

Save 2FA code.

**Parameters:**
- `user_id` (int): User ID
- `code` (str): 6-digit code
- `expires_at` (datetime): Expiration time

**Returns:** True on success

##### `verify_2fa_code(user_id: int, code: str) → bool`

Verify 2FA code (marks as used if valid).

**Parameters:**
- `user_id` (int): User ID
- `code` (str): Code to verify

**Returns:** True if valid and not expired, False otherwise

---

## Email Service Module (`src.utils.email_service`)

### EmailService

Email handling for 2FA and notifications.

```python
from src.utils import EmailService

email_svc = EmailService()
```

#### Methods

##### `generate_2fa_code(length=6) → str` (static)

Generate random 2FA code.

**Parameters:**
- `length` (int): Code length (default 6 digits)

**Returns:** Random code string

**Example:**
```python
code = EmailService.generate_2fa_code()  # "123456"
```

##### `send_2fa_email(recipient_email: str, code: str) → bool`

Send 2FA code via email.

**Parameters:**
- `recipient_email` (str): Recipient email
- `code` (str): Verification code

**Returns:** True on success, False on failure

**Note:** Requires SMTP credentials configured in `email_service.py`

##### `send_welcome_email(recipient_email: str, username: str) → bool`

Send welcome email to new user.

**Parameters:**
- `recipient_email` (str): User email
- `username` (str): User's username

**Returns:** True on success, False on failure

---

## UI Module (`src.ui`)

### MainWindow

Main application window.

```python
from src.ui.main_window import MainWindow
from PyQt5.QtWidgets import QApplication

app = QApplication([])
window = MainWindow()
window.show()
```

#### Signals

- None (uses Qt signals internally)

#### Methods

##### `show_login()`

Display login dialog.

##### `request_2fa()`

Request 2FA verification.

##### `setup_main_ui()`

Initialize main dashboard UI after login.

##### `show_dashboard()`

Display dashboard page.

##### `show_profile()`

Display profile settings.

##### `show_settings()`

Display settings page.

##### `handle_logout()`

Handle user logout with confirmation.

##### `change_theme(theme: str)`

Change application theme.

**Parameters:**
- `theme` (str): 'dark' or 'light'

##### `apply_theme(theme: str)`

Apply theme stylesheet to all widgets.

---

### LoginDialog

Login and registration dialog.

```python
from src.ui.login_dialog import LoginDialog

dialog = LoginDialog(parent_window)
if dialog.exec_() == LoginDialog.Accepted:
    # User logged in
    pass
```

#### Signals

- `login_successful`: Emitted on successful login

#### Tabs

1. **Email & Password**: Local authentication
   - Email and password inputs
   - Remember me checkbox
   - Login and Register buttons

2. **Google**: Google OAuth
   - "Login with Google" button

3. **Belajar.ID**: Belajar.ID OAuth
   - "Login with Belajar.ID" button

#### Methods

##### `login_local()`

Handle local login.

##### `login_google()`

Handle Google login.

##### `login_belajar()`

Handle Belajar.ID login.

##### `show_register_dialog()`

Open registration dialog.

---

### TwoFADialog

Two-Factor Authentication verification dialog.

```python
from src.ui.two_fa_dialog import TwoFADialog

twofa = TwoFADialog(parent_window, auth_manager)
if twofa.exec_() == TwoFADialog.Accepted:
    # 2FA verified
    pass
```

#### Signals

- `verification_complete`: Emitted on successful verification

#### Methods

##### `verify_code()`

Verify entered 2FA code.

##### `resend_code()`

Request new 2FA code.

---

### Dashboard

Main dashboard content widget.

```python
from src.ui.dashboard import Dashboard

dashboard = Dashboard(auth_manager=auth_mgr)
```

#### Methods

##### `update_theme(theme: str)`

Update dashboard appearance for new theme.

---

### SettingsWindow

User settings and profile customization.

```python
from src.ui.settings import SettingsWindow

settings = SettingsWindow(auth_manager=auth_mgr)
```

#### Signals

- `theme_changed(str)`: Emitted when theme changes
- `user_updated()`: Emitted when profile updates

#### Tabs

1. **Profile**: Edit user information and avatar
2. **Appearance**: Theme selection and display options
3. **Account**: Security and data management

#### Methods

##### `save_settings()`

Save all changes to database.

##### `reset_settings()`

Revert to saved settings.

##### `change_avatar()`

Open file dialog to select new avatar.

##### `on_theme_changed(theme_name: str)`

Handle theme selection change.

##### `change_password()`

Show password change dialog (placeholder).

##### `export_data()`

Export user data (placeholder).

##### `delete_account()`

Delete user account (with confirmation).

---

### Sidebar

Navigation sidebar component.

```python
from src.ui.sidebar import Sidebar

sidebar = Sidebar()
sidebar.dashboard_clicked.connect(show_dashboard)
sidebar.settings_clicked.connect(show_settings)
```

#### Signals

- `dashboard_clicked`: Dashboard button clicked
- `profile_clicked`: Profile button clicked
- `settings_clicked`: Settings button clicked
- `logout_clicked`: Logout button clicked

#### Methods

##### `update_theme(theme: str)`

Update sidebar styling for new theme.

---

## Resources Module (`src.resources`)

### StyleManager

Theme and stylesheet management.

```python
from src.resources import StyleManager

styles = StyleManager()
dark_css = styles.get_dark_theme()
light_css = styles.get_light_theme()
```

#### Constants

- `DARK_THEME = "dark"`
- `LIGHT_THEME = "light"`

#### Methods

##### `get_dark_theme() → str`

Get dark theme stylesheet (QSS).

**Returns:** Complete QSS stylesheet string

##### `get_light_theme() → str`

Get light theme stylesheet (QSS).

**Returns:** Complete QSS stylesheet string

---

## Configuration Module (`config.py`)

Application-wide constants and settings.

```python
import config

print(config.APP_NAME)  # "E-Mading"
print(config.WINDOW_WIDTH)  # 1200
```

### Key Constants

```python
# Application
APP_NAME = "E-Mading"
APP_VERSION = "1.0.0"

# Window
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
SIDEBAR_WIDTH = 250

# Paths
BASE_DIR  = project root
ASSETS_DIR = assets folder
SRC_DIR = src folder
DATABASE_PATH = data/users.db

# API
GOOGLE_CLIENT_ID = "..."
GOOGLE_CLIENT_SECRET = "..."
BELAJAR_ID_API_URL = "https://api.belajar.id"

# Email
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# Security
DEFAULT_THEME = "dark"
TWO_FA_TIMEOUT = 300
PASSWORD_MIN_LENGTH = 8
```

---

## Usage Examples

### Example 1: Complete Login Flow

```python
from src.auth import AuthManager
from src.ui.login_dialog import LoginDialog

auth = AuthManager()

# Register
success, msg = auth.register_local(
    "user@example.com",
    "john_doe",
    "password123",
    "John Doe"
)

# Login
if success:
    success, msg = auth.login_local("user@example.com", "password123")
    
    if success:
        # Request 2FA
        success, msg = auth.request_2fa()
        
        # User enters code...
        success, msg = auth.verify_2fa("123456")
        
        if success:
            print(f"Welcome {auth.current_user.username}!")
```

### Example 2: Update User Profile

```python
auth = AuthManager()
# Assume user is logged in...

success, msg = auth.update_user_profile(
    username="new_name",
    bio="Software Engineer",
    full_name="John Developer"
)

if success:
    print(f"Updated {auth.current_user.username}")
    print(f"Bio: {auth.current_user.bio}")
```

### Example 3: Theme Management

```python
from src.resources import StyleManager

style_mgr = StyleManager()

# Get stylesheet
dark_sheet = style_mgr.get_dark_theme()

# Apply to widget
my_window.setStyleSheet(dark_sheet)
```

### Example 4: Database Operations

```python
from src.utils import Database

db = Database()

# Add user
user_id = db.add_user("user@example.com", "john_doe")

# Get user
user_data = db.get_user_by_email("user@example.com")

# Update user
db.update_user(user_id, bio="New bio", username="updated_name")

# Update settings
db.update_user_settings(user_id, theme="light")
```

---

## Common Workflows

### Workflow 1: User Registration & First Login

```python
1. Show LoginDialog
2. User clicks "Register"
3. Show RegisterDialog
4. User fills form and clicks "Register"
5. Call AuthManager.register_local()
6. Save to database
7. Show success message
8. User returns to LoginDialog
9. User enters credentials
10. Call AuthManager.login_local()
11. If 2FA enabled:
    - Call AuthManager.request_2fa()
    - Show TwoFADialog
    - User enters code
    - Call AuthManager.verify_2fa()
12. Show MainWindow with Dashboard
```

### Workflow 2: Update Profile Theme

```python
1. User in SettingsWindow, Appearance tab
2. User selects "Light" theme
3. on_theme_changed signal emitted
4. MainWindow.change_theme("light") called
5. MainWindow calls apply_theme("light")
6. StyleManager.get_light_theme() loads stylesheet
7. setStyleSheet() applies to all widgets
8. All UI elements update appearance
9. User clicks "Save Changes"
10. Database updated with new theme setting
```

---

## Error Handling Patterns

### Pattern 1: Success/Failure Tuple

```python
success, message = auth.login_local(email, password)

if success:
    # Handle success
    print(message)
else:
    # Handle failure
    print(f"Error: {message}")
```

### Pattern 2: Optional Return

```python
user_data = db.get_user_by_email(email)

if user_data:
    # User exists
    return user_data
else:
    # User not found
    return None
```

### Pattern 3: Boolean Return

```python
success = db.update_user(user_id, username="new_name")

if success:
    # Updated successfully
    pass
else:
    # Update failed
    pass
```

---

## Notes

- All methods are documented with types and examples
- Database operations use parameterized queries for safety
- all timestamps are UTC
- Passwords are hashed with SHA256 (upgradeable to bcrypt)
- 2FA codes expire after 300 seconds (configurable)

For more information, see README.md and DEVELOPMENT.md
