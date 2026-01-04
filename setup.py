"""
Setup script to install dependencies and Playwright browsers.
Run this before using the scraper for the first time.
"""

import subprocess
import sys
import os


def install_requirements():
    """Install Python requirements."""
    print("Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Python dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        return False


def install_playwright():
    """Install Playwright browsers."""
    print("\nInstalling Playwright browsers...")
    try:
        subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        print("✓ Playwright browsers installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing Playwright: {e}")
        return False


def main():
    """Run setup."""
    print("=" * 60)
    print("UCC Scraper Setup")
    print("=" * 60)
    
    if not install_requirements():
        return 1
    
    if not install_playwright():
        return 1
    
    print("\n" + "=" * 60)
    print("Setup complete! You can now run the scraper.")
    print("=" * 60)
    print("\nExample command:")
    print('  python main.py --start-date 2024-01-01 --end-date 2024-01-07 --state "New York"')
    print("\nNote: You may need to customize the selectors in src/ucc_scraper.py")
    print("      based on the actual portal structure.")
    print("      See docs/CUSTOMIZATION_GUIDE.md for details.")
    print("=" * 60)
    
    return 0


if __name__ == "__main__":
    exit(main())

