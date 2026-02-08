import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils.database import Database
import sqlite3

def test_pinning():
    db = Database()
    user_id = 1 # Assuming test user exists
    widget_key = "test_widget"
    
    print("Testing widget pinning persistence...")
    
    # 1. Set pinned
    success = db.set_widget_pinned(user_id, widget_key, True)
    print(f"Set pinned successful: {success}")
    
    # 2. Get pinned
    pinned = db.get_pinned_widgets(user_id)
    print(f"Pinned widgets for user {user_id}: {pinned}")
    
    if widget_key in pinned:
        print("OK: PIN SUCCESSFUL")
    else:
        print("FAIL: PIN FAILED")
        
    # 3. Unpin
    db.set_widget_pinned(user_id, widget_key, False)
    pinned = db.get_pinned_widgets(user_id)
    if widget_key not in pinned:
        print("OK: UNPIN SUCCESSFUL")
    else:
        print("FAIL: UNPIN FAILED")

if __name__ == "__main__":
    test_pinning()
