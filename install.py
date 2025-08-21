#!/usr/bin/env python3
"""
Installation script for Cross-Platform UI Agent.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"{description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"{description} failed: {e}")
        if e.stdout:
            print(f"   Output: {e.stdout}")
        if e.stderr:
            print(f"   Error: {e.stderr}")
        return False


def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    
    if sys.version_info < (3, 8):
        print(f"Python 3.8+ required, found {sys.version}")
        return False
    
    print(f"Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def create_virtual_environment():
    """Create a virtual environment."""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("Virtual environment already exists")
        return True
    
    print("Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to create virtual environment: {e}")
        return False


def install_dependencies():
    """Install project dependencies."""
    print("Installing dependencies...")
    
    # Determine the pip command based on OS
    if os.name == 'nt':  # Windows
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        pip_cmd = "venv/bin/pip"
    
    # Upgrade pip first
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrading pip"):
        return False
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing requirements"):
        return False
    
    return True


def create_config_file():
    """Create a sample configuration file."""
    config_path = Path("config.json")
    
    if config_path.exists():
        print("Configuration file already exists")
        return True
    
    print("Creating configuration file...")
    
    config_content = """{
  "gmail_username": "your-email@gmail.com",
  "gmail_password": "your-app-password",
  "outlook_username": "your-email@outlook.com",
  "outlook_password": "your-password"
}"""
    
    try:
        with open(config_path, 'w') as f:
            f.write(config_content)
        print("Configuration file created: config.json")
        print("Please edit config.json with your actual credentials")
        return True
    except Exception as e:
        print(f"Failed to create configuration file: {e}")
        return False


def run_tests():
    """Run the test suite to verify installation."""
    print("Running tests...")
    
    # Determine the python command based on OS
    if os.name == 'nt':  # Windows
        python_cmd = "venv\\Scripts\\python"
    else:  # Unix/Linux/macOS
        python_cmd = "venv/bin/python"
    
    if run_command(f"{python_cmd} test_agent.py", "Running test suite"):
        print("All tests passed")
        return True
    else:
        print("Some tests failed")
        return False


def print_next_steps():
    """Print next steps for the user."""
    print("\nInstallation completed")
    print("\nNext steps:")
    print("1. Edit config.json with your email credentials")
    print("2. Activate the virtual environment:")
    
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print("   source venv/bin/activate")
    
    print("3. Run the agent:")
    print("   python scripts/run_agent.py --interactive")
    print("4. Try a simple command:")
    print("   python scripts/run_agent.py 'Check my Gmail inbox'")
    print("\nFor more information, see README.md")


def main():
    """Main installation function."""
    print("Cross-Platform UI Agent Installation")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        print("Installation failed at virtual environment creation")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("Installation failed at dependency installation")
        sys.exit(1)
    
    # Create configuration file
    if not create_config_file():
        print("Installation failed at configuration file creation")
        sys.exit(1)
    
    # Run tests
    if not run_tests():
        print("⚠️  Installation completed but tests failed")
        print("   You can still try using the agent")
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()

