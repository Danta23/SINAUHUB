import sqlite3
import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.utils.database import Database

def verify():
    db = Database()
    db_path = db.db_path
    print(f"Checking database at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [t[0] for t in cursor.fetchall()]
    print(f"Tables found: {tables}")
    
    required = ['game_scores', 'game_challenges']
    for t in required:
        if t in tables:
            print(f"OK: Table {t} exists.")
        else:
            print(f"ERROR: Table {t} MISSING!")
            
    # Simulate score save (if a user exists)
    cursor.execute("SELECT id, username FROM users LIMIT 1")
    user = cursor.fetchone()
    if user:
        user_id, username = user
        print(f"Found user: {username} (ID: {user_id})")
        success = db.save_score(user_id, "snake", 150)
        print(f"Saving simulated score for {username}: {'SUCCESS' if success else 'FAILED'}")
        
        leaderboard = db.get_leaderboard("snake")
        print(f"Leaderboard for snake: {leaderboard}")
    else:
        print("No users found in database to test scoring.")
        
    conn.close()

if __name__ == "__main__":
    verify()
