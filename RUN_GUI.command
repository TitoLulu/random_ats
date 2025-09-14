#!/bin/bash
# Mac GUI launcher - double-click to run the interface

cd "$(dirname "$0")"

echo "🚀 Random ATS - Starting GUI"
echo "============================"

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ ERROR: Python 3 is required but not installed."
    echo "Please run INSTALL.command first!"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

# Check if the GUI file exists
if [ ! -f "simple_gui.py" ]; then
    echo "❌ ERROR: simple_gui.py not found!"
    echo "Please run INSTALL.command first!"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Starting Random ATS interface..."
echo ""

# Run the GUI in background
echo "✅ Launching Random ATS interface in background..."
nohup python3 simple_gui.py > /dev/null 2>&1 &

echo ""
echo "Random ATS GUI launched! Check your applications or dock."
echo "The application is now running in the background."
echo "Process ID: $!"
read -p "Press Enter to exit..."