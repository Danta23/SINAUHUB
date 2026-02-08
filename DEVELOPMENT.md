# Development Documentation

## Architecture Overview

### Module Organization

```
Authentication Flow:
User Input → LoginDialog → AuthManager → Database → User Session

UI Flow:
MainWindow → Sidebar Navigation → Content (Dashboard/Settings) → Database

Theme Application:
StyleManager → Stylesheet Loading → Widget Styling
```

### Key Classes

#### `AuthManager` (src/auth/auth_manager.py)
- Central authentication controller
- Handles local, Google, and Belajar.ID login
- Manages 2FA flow
- User profile updates

**Methods:**
- `register_local(email, username, password, full_name)`: Create new account
- `login_local(email, password)`: Login with credentials
- `login_google(email, full_name, google_id)`: Google OAuth
- `login_belajar_id(email, full_name)`: Belajar.ID OAuth
- `request_2fa()`: Send 2FA code via email
- `verify_2fa(code)`: Verify 2FA code
- `update_user_profile(**kwargs)`: Update user info
- `logout()`: Clear session

#### `Database` (src/utils/database.py)
- SQLite database operations
- User CRUD operations
- Settings management
- 2FA code management

**Methods:**
- `add_user()`, `get_user_by_email()`, `update_user()`: User operations
- `get_user_settings()`, `update_user_settings()`: Settings ops
- `save_2fa_code()`, `verify_2fa_code()`: 2FA management

#### `MainWindow` (src/ui/main_window.py)
- Application main window
- Manages content stacking
- Theme management
- Navigation control

**Key Methods:**
- `show_login()`: Display login dialog
- `setup_main_ui()`: Initialize main interface
- `apply_theme(theme)`: Apply stylesheet
- `change_theme(theme)`: Handle theme switching

#### `StyleManager` (src/resources/styles.py)
- Manages themeing
- Loads stylesheets from files
- Provides default themes

**Methods:**
- `get_dark_theme()`: Returns dark stylesheet
- `get_light_theme()`: Returns light stylesheet

## Data Flow

### Login Flow
```
MainWindow → show_login() 
    ↓
LoginDialog (Email/Password/Google/Belajar ID)
    ↓
AuthManager.login_*() 
    ↓
Database.get_user_by_email()
    ↓
Success → Check 2FA enabled?
    ├ Yes → request_2fa() → TwoFADialog → verify_2fa()
    └ No → setup_main_ui()
```

### Profile Update Flow
```
SettingsWindow (User edits fields)
    ↓
Click "Save Changes"
    ↓
AuthManager.update_user_profile()
    ↓
Database.update_user()
    ↓
Success → Reload user data → Signal emit
```

### Theme Switch Flow
```
SettingsWindow (Select theme)
    ↓
theme_changed Signal
    ↓
MainWindow.change_theme()
    ↓
StyleManager.get_*_theme()
    ↓
setStyleSheet() applied
```

## UI Components

### Dialog Stacking Order
```
MainWindow (Base)
├── LoginDialog (Modal, shown first)
│   └── RegisterDialog (Modal, from LoginDialog)
└── TwoFADialog (Modal, after login if needed)

MainWindow (After login)
├── Sidebar (Left panel, fixed)
└── ContentStack (Right panel, variable)
    ├── Dashboard
    └── SettingsWindow
```

## Database Schema

### users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE,
    username TEXT UNIQUE,
    full_name TEXT,
    bio TEXT,
    avatar_path TEXT,
    auth_provider TEXT,
    two_fa_enabled BOOLEAN,
    password_hash TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
)
```

### settings Table
```sql
CREATE TABLE settings (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    theme TEXT,
    language TEXT,
    notifications_enabled BOOLEAN,
    settings_json TEXT
)
```

### two_fa_codes Table
```sql
CREATE TABLE two_fa_codes (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    code TEXT,
    expires_at TIMESTAMP,
    used BOOLEAN
)
```

## Configuration

### config.py Parameters

- `APP_NAME`: "E-Mading"
- `APP_VERSION`: "1.0.0"
- `WINDOW_WIDTH/HEIGHT`: 1200x800
- `SIDEBAR_WIDTH`: 250px
- `DEFAULT_THEME`: "dark"
- `TWO_FA_TIMEOUT`: 300 seconds
- `PASSWORD_MIN_LENGTH`: 8 characters

## OAuth Integration

### Google OAuth Setup
1. Create credentials at [Google Cloud Console](https://console.cloud.google.com/)
2. Get Client ID and Secret
3. Set redirect URI: `http://localhost:8080/callback`
4. Update `config.py` with credentials

### Belajar.ID OAuth Setup
1. Register application at Belajar.ID developer portal
2. Get API credentials
3. Update `config.py` with API URL and credentials

## Error Handling

### Validation Layers
```
User Input
    ↓
UI Validation (length, format)
    ↓
Business Logic Validation (unique checks)
    ↓
Database Operations (constraints)
    ↓
User Feedback (QMessageBox)
```

### Exception Handling
- Try-except blocks around database operations
- Graceful error messages to user
- Logging for debugging (can be enhanced)

## Performance Considerations

- Lazy loading of settings pages
- Database queries optimized with indexes
- Async email sending (future enhancement)
- Cached theme stylesheets

## Security Best Practices

1. **Password Hashing**: SHA256 (can be upgraded to bcrypt)
2. **Input Validation**: All user inputs validated
3. **SQL Injection**: Using parameterized queries
4. **Session Management**: Current user stored in AuthManager
5. **2FA**: Time-limited one-use codes

## Testing Recommendations

### Unit Tests
- AuthManager methods
- Database operations
- User model validation

### Integration Tests
- Login flow with 2FA
- Profile updates
- Theme switching

### UI Tests
- Dialog opening/closing
- Sidebar navigation
- Settings persistence

## Code Quality

- **Style**: PEP 8 compliant
- **Documentation**: Docstrings for all classes/methods
- **Modularity**: Separated concerns
- **Testability**: Dependency injection where possible

## Future Improvements

1. Replace SHA256 with bcrypt for passwords
2. Add async database operations
3. Implement proper logging system
4. Add unit tests and CI/CD
5. Implement caching layer
6. Add database migrations
7. Implement audit logging
8. Add biometric authentication

## Debugging Tips

1. Check database at `data/users.db` with SQLite browser
2. Print statements in auth flow to trace logins
3. Use browser DevTools for OAuth debugging
4. Check Qt stylesheet syntax in theme files
5. Enable Qt logging for detailed information

## Common Issues & Solutions

### Issue: "User already exists"
**Solution**: Clear database or use different username

### Issue: Theme not applying
**Solution**: Verify QSS stylesheet syntax, check style_manager loading

### Issue: 2FA code not sent
**Solution**: Configure SMTP credentials, check email service settings

### Issue: OAuth login fails
**Solution**: Verify Client ID/Secret, check redirect URIs, confirm API access
