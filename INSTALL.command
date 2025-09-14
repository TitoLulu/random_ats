#!/bin/bash
# Mac executable installer - double-click to run

cd "$(dirname "$0")"

echo "🚀 Random ATS - One-Click Installer"
echo "=================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ ERROR: Python 3 is required but not installed."
    echo ""
    echo "Please install Python 3 first:"
    echo "1. Go to python.org"
    echo "2. Download Python 3.7+ for macOS"
    echo "3. Install with default settings"
    echo "4. Run this installer again"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""
echo "Starting installation..."
echo ""

# Run the installer
python3 EASY_INSTALL.py

echo ""
echo "Installation completed!"
echo ""
read -p "Press Enter to exit..."