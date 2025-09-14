#!/usr/bin/env python3
"""
Random ATS Auto-Installer
Automatically installs all dependencies including Ollama on Mac/Windows/Linux
"""

import os
import sys
import subprocess
import platform
import urllib.request
import shutil
import json
import time
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print(f"\n{'='*60}")
    print(f" {text}")
    print(f"{'='*60}")

def print_status(text):
    """Print status message"""
    print(f"[INFO] {text}")

def print_error(text):
    """Print error message"""
    print(f"[ERROR] {text}")

def print_success(text):
    """Print success message"""
    print(f"[SUCCESS] {text}")

def run_command(command, check=True, shell=True):
    """Run a command and return the result"""
    try:
        print_status(f"Running: {command}")
        if isinstance(command, list):
            result = subprocess.run(command, capture_output=True, text=True, check=check)
        else:
            result = subprocess.run(command, capture_output=True, text=True, shell=shell, check=check)

        if result.returncode == 0:
            return result.stdout.strip()
        else:
            if result.stderr:
                print_error(f"Command failed: {result.stderr}")
            return None
    except subprocess.CalledProcessError as e:
        print_error(f"Command failed with error: {e}")
        return None
    except Exception as e:
        print_error(f"Error running command: {e}")
        return None

def check_python_version():
    """Check if Python version is compatible"""
    print_status("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print_success(f"Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print_error(f"Python {version.major}.{version.minor}.{version.micro} is too old. Need Python 3.7+")
        return False

def install_pip_if_needed():
    """Install pip if not available"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "--version"], stdout=subprocess.DEVNULL)
        print_success("pip is available")
        return True
    except subprocess.CalledProcessError:
        print_status("Installing pip...")
        try:
            # Download get-pip.py
            urllib.request.urlretrieve("https://bootstrap.pypa.io/get-pip.py", "get-pip.py")
            subprocess.check_call([sys.executable, "get-pip.py"])
            os.remove("get-pip.py")
            print_success("pip installed successfully")
            return True
        except Exception as e:
            print_error(f"Failed to install pip: {e}")
            return False

def install_python_dependencies():
    """Install Python dependencies"""
    print_status("Installing Python dependencies...")

    # List of required packages
    packages = [
        "PyPDF2==3.0.1",
        "python-docx==1.1.2",
        "langchain-ollama==0.2.2",
        "langchain==0.3.7"
    ]

    for package in packages:
        print_status(f"Installing {package}...")
        result = run_command([sys.executable, "-m", "pip", "install", package], shell=False)
        if result is not None:
            print_success(f"Installed {package}")
        else:
            print_error(f"Failed to install {package}")
            return False

    print_success("All Python dependencies installed")
    return True

def detect_os():
    """Detect the operating system"""
    system = platform.system().lower()
    if system == "darwin":
        return "macos"
    elif system == "windows":
        return "windows"
    elif system == "linux":
        return "linux"
    else:
        return "unknown"

def check_command_exists(command):
    """Check if a command exists in PATH"""
    return shutil.which(command) is not None

def install_ollama_macos():
    """Install Ollama on macOS"""
    print_status("Installing Ollama on macOS...")

    # Check if Homebrew is available
    if check_command_exists("brew"):
        print_status("Using Homebrew to install Ollama...")
        result = run_command("brew install ollama")
        if result is not None:
            print_success("Ollama installed via Homebrew")
            return True

    # Fallback to direct download
    print_status("Installing Ollama directly...")
    try:
        # Download and install Ollama
        download_cmd = 'curl -fsSL https://ollama.ai/install.sh | sh'
        result = run_command(download_cmd)
        if result is not None:
            print_success("Ollama installed successfully")
            return True
        else:
            print_error("Failed to install Ollama")
            return False
    except Exception as e:
        print_error(f"Error installing Ollama: {e}")
        return False

def install_ollama_windows():
    """Install Ollama on Windows"""
    print_status("Installing Ollama on Windows...")

    try:
        # Download Ollama installer for Windows
        installer_url = "https://ollama.ai/download/OllamaSetup.exe"
        installer_path = "OllamaSetup.exe"

        print_status("Downloading Ollama installer...")
        urllib.request.urlretrieve(installer_url, installer_path)

        print_status("Running Ollama installer...")
        print_status("Please follow the installation prompts in the installer window...")

        # Run the installer
        result = subprocess.run([installer_path], check=False)

        # Clean up
        try:
            os.remove(installer_path)
        except:
            pass

        if result.returncode == 0:
            print_success("Ollama installed successfully")
            return True
        else:
            print_error("Ollama installation may have failed")
            return False

    except Exception as e:
        print_error(f"Error installing Ollama: {e}")
        return False

def install_ollama_linux():
    """Install Ollama on Linux"""
    print_status("Installing Ollama on Linux...")

    try:
        # Use the official installation script
        download_cmd = 'curl -fsSL https://ollama.ai/install.sh | sh'
        result = run_command(download_cmd)
        if result is not None:
            print_success("Ollama installed successfully")
            return True
        else:
            print_error("Failed to install Ollama")
            return False
    except Exception as e:
        print_error(f"Error installing Ollama: {e}")
        return False

def install_ollama():
    """Install Ollama based on the operating system"""
    print_header("INSTALLING OLLAMA")

    # Check if Ollama is already installed
    if check_command_exists("ollama"):
        print_success("Ollama is already installed")
        return True

    os_type = detect_os()
    print_status(f"Detected OS: {os_type}")

    if os_type == "macos":
        return install_ollama_macos()
    elif os_type == "windows":
        return install_ollama_windows()
    elif os_type == "linux":
        return install_ollama_linux()
    else:
        print_error(f"Unsupported operating system: {os_type}")
        print_error("Please install Ollama manually from https://ollama.ai/")
        return False

def start_ollama_service():
    """Start Ollama service"""
    print_status("Starting Ollama service...")

    os_type = detect_os()

    if os_type == "macos" or os_type == "linux":
        # On macOS and Linux, try to start ollama serve in background
        try:
            subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(3)  # Give it time to start
            print_success("Ollama service started")
            return True
        except Exception as e:
            print_status(f"Ollama service may already be running or will start automatically: {e}")
            return True
    elif os_type == "windows":
        # On Windows, Ollama typically starts as a service automatically
        print_status("Ollama should start automatically on Windows")
        return True

    return True

def download_ollama_model():
    """Download the required Ollama model"""
    print_header("DOWNLOADING AI MODEL")
    print_status("Downloading llama3.2 model (this may take several minutes)...")

    # Check if model is already downloaded
    check_model = run_command("ollama list", check=False)
    if check_model and "llama3.2" in check_model:
        print_success("llama3.2 model already available")
        return True

    # Download the model
    result = run_command("ollama pull llama3.2")
    if result is not None:
        print_success("llama3.2 model downloaded successfully")
        return True
    else:
        print_error("Failed to download llama3.2 model")
        print_status("You can manually download it later with: ollama pull llama3.2")
        return False

def create_sample_files():
    """Create sample files if they don't exist"""
    print_header("CREATING SAMPLE FILES")

    # Create a sample resumes folder
    resumes_folder = Path("sample_resumes")
    if not resumes_folder.exists():
        resumes_folder.mkdir()
        print_success("Created sample_resumes folder")

        # Create a simple sample resume
        sample_resume = resumes_folder / "sample_resume.txt"
        with open(sample_resume, 'w') as f:
            f.write("""John Doe
Software Engineer

EXPERIENCE:
Senior Python Developer at Tech Corp (2020-2023)
- Developed REST APIs using Python and Django
- Worked with PostgreSQL databases
- Implemented automated testing with pytest
- Used Docker for containerization
- Experience with AWS cloud services

SKILLS:
Python, Django, PostgreSQL, Docker, AWS, Git, Linux, REST APIs, Machine Learning

EDUCATION:
Bachelor's Degree in Computer Science
""")
        print_success("Created sample resume: sample_resumes/sample_resume.txt")
    else:
        print_status("sample_resumes folder already exists")

def test_installation():
    """Test if everything is working"""
    print_header("TESTING INSTALLATION")

    # Test Python imports
    print_status("Testing Python dependencies...")
    try:
        import PyPDF2
        import docx
        from langchain_ollama import OllamaLLM
        print_success("All Python dependencies are working")
    except ImportError as e:
        print_error(f"Python import error: {e}")
        return False

    # Test Ollama
    print_status("Testing Ollama connection...")
    try:
        result = run_command("ollama list", check=False)
        if result is not None:
            print_success("Ollama is responding")
            return True
        else:
            print_error("Ollama is not responding")
            return False
    except Exception as e:
        print_error(f"Error testing Ollama: {e}")
        return False

def create_run_scripts():
    """Create easy-to-run scripts"""
    print_header("CREATING RUN SCRIPTS")

    # Create run script for Unix systems (Mac/Linux)
    if detect_os() in ["macos", "linux"]:
        with open("run_ats.sh", 'w') as f:
            f.write("""#!/bin/bash
# Random ATS Runner Script

echo "Random ATS - Resume Ranking System"
echo "=================================="

# Check if arguments provided
if [ $# -eq 0 ]; then
    echo "Usage: ./run_ats.sh <job_description_file> <resumes_folder>"
    echo ""
    echo "Example: ./run_ats.sh job_description.txt sample_resumes/"
    echo ""
    echo "Available files:"
    ls -la *.txt 2>/dev/null || echo "No .txt files found"
    echo ""
    echo "Available folders:"
    ls -d */ 2>/dev/null || echo "No folders found"
    exit 1
fi

# Run the Python script
python3 random_ats.py "$@"
""")
        os.chmod("run_ats.sh", 0o755)
        print_success("Created run_ats.sh (executable)")

    # Create run script for Windows
    if detect_os() == "windows":
        with open("run_ats.bat", 'w') as f:
            f.write("""@echo off
REM Random ATS Runner Script

echo Random ATS - Resume Ranking System
echo ==================================

if "%1"=="" (
    echo Usage: run_ats.bat ^<job_description_file^> ^<resumes_folder^>
    echo.
    echo Example: run_ats.bat job_description.txt sample_resumes\\
    echo.
    echo Available files:
    dir *.txt /b 2>nul || echo No .txt files found
    echo.
    echo Available folders:
    dir /ad /b 2>nul || echo No folders found
    pause
    exit /b 1
)

REM Run the Python script
python random_ats.py %*
pause
""")
        print_success("Created run_ats.bat")

def main():
    """Main installation function"""
    print_header("RANDOM ATS AUTO-INSTALLER")
    print("This installer will set up everything you need to run Random ATS")
    print("- Python dependencies")
    print("- Ollama AI runtime")
    print("- Required AI model (llama3.2)")
    print("- Sample files and run scripts")

    # Check Python version
    if not check_python_version():
        print_error("Please install Python 3.7+ and run this installer again")
        return 1

    # Install pip if needed
    if not install_pip_if_needed():
        print_error("Failed to install pip")
        return 1

    # Install Python dependencies
    if not install_python_dependencies():
        print_error("Failed to install Python dependencies")
        return 1

    # Install Ollama
    if not install_ollama():
        print_error("Failed to install Ollama")
        return 1

    # Start Ollama service
    start_ollama_service()

    # Download model
    download_ollama_model()

    # Create sample files
    create_sample_files()

    # Create run scripts
    create_run_scripts()

    # Test installation
    if test_installation():
        print_header("INSTALLATION COMPLETE!")
        print_success("Random ATS is ready to use!")
        print("\nHow to use:")

        if detect_os() in ["macos", "linux"]:
            print("  ./run_ats.sh job_description.txt sample_resumes/")
        else:
            print("  run_ats.bat job_description.txt sample_resumes\\")

        print("\nOr use Python directly:")
        print("  python3 random_ats.py job_description.txt sample_resumes/")

        return 0
    else:
        print_error("Installation completed but some tests failed")
        print_status("You may still be able to use Random ATS")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nInstallation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)