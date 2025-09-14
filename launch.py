#!/usr/bin/env python3
"""
Universal launcher for Random ATS
This file should work when double-clicked on most systems
"""

import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
from pathlib import Path

def main():
    # Hide the root window initially
    root = tk.Tk()
    root.withdraw()

    try:
        # Check Python version
        if sys.version_info < (3, 7):
            messagebox.showerror("Python Version Error",
                               f"Python 3.7+ is required.\n"
                               f"You have Python {sys.version_info.major}.{sys.version_info.minor}\n\n"
                               f"Please install a newer Python version from python.org")
            return

        # Show welcome dialog
        response = messagebox.askyesno("Random ATS Launcher",
                                     "🚀 Welcome to Random ATS!\n\n"
                                     "What would you like to do?\n\n"
                                     "YES = Install Random ATS (first time)\n"
                                     "NO = Open Random ATS interface\n\n"
                                     "Choose YES if this is your first time using Random ATS.",
                                     icon="question")

        script_dir = Path(__file__).parent

        if response:  # User chose YES (Install)
            # Check if installer exists
            if (script_dir / "EASY_INSTALL.py").exists():
                try:
                    subprocess.Popen([sys.executable, str(script_dir / "EASY_INSTALL.py")])
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to start installer: {e}")
            else:
                messagebox.showerror("Error", "Installer not found!\n\nPlease make sure EASY_INSTALL.py is in the same folder.")

        else:  # User chose NO (Run GUI)
            # Check if GUI exists and dependencies are installed
            gui_path = script_dir / "simple_gui.py"
            if not gui_path.exists():
                messagebox.showerror("Not Installed",
                                   "Random ATS is not installed yet.\n\n"
                                   "Please run the installer first by double-clicking this file again and choosing YES.")
                return

            try:
                # Try to start the GUI
                subprocess.Popen([sys.executable, str(gui_path)])
            except Exception as e:
                messagebox.showerror("Error",
                                   f"Failed to start Random ATS interface: {e}\n\n"
                                   "You may need to run the installer first.")

    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error: {e}")

    finally:
        root.destroy()

if __name__ == "__main__":
    main()