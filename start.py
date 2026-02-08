#!/usr/bin/env python3
"""
Quick Start Script for SINAUHUB
Run this script to set up and start the application quickly
"""

import os
import sys
import subprocess
import platform

# Force UTF-8 stdout for Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

def print_header():
    """Print welcome header"""
    print("""
    ============================================================
                       SINAUHUB v1.0.0                        
                  Modern Desktop Application                 
    ============================================================
    """)

def check_python_version():
    """Check if Python version is compatible"""
    print("✓ Checking Python version...")
    if sys.version_info < (3, 8):
        print("✗ Python 3.8 or higher is required!")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n✓ Installing dependencies...")
    try:
        # Use absolute path to requirements.txt (script directory) to avoid
        # "Could not open requirements file" when cwd differs from project root.
        req_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", req_path])
        print("✓ Dependencies installed successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False

def create_data_directory():
    """Create data directory if it doesn't exist"""
    print("\n✓ Setting up data directory...")
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)
    print("✓ Data directory ready")

def create_avatar_directory():
    """Create avatar storage directory"""
    avatar_dir = os.path.join(os.path.dirname(__file__), "assets", "images", "avatars")
    os.makedirs(avatar_dir, exist_ok=True)

def start_application():
    """Start the E-Mading application"""
    print("\n✓ Starting SINAUHUB...")
    print("-" * 60)
    print("Welcome to SINAUHUB!")
    print("-" * 60)
    
    try:
        subprocess.run([sys.executable, "main.py"], cwd=os.path.dirname(__file__))
    except KeyboardInterrupt:
        print("\n\nApplication closed by user")
    except Exception as e:
        print(f"\n✗ Error starting application: {e}")
        return False
    
    return True

def main():
    """Main setup and run function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        req_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
        print(f"\nℹ️  You can manually install with: python -m pip install -r \"{req_path}\"")
        sys.exit(1)
    
    # Create directories
    create_data_directory()
    create_avatar_directory()
    
    print("\n" + "=" * 60)
    print("Setup complete! Starting application...")
    print("=" * 60)
    
    # Start application
    start_application()

if __name__ == "__main__":
    main()