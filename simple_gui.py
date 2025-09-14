#!/usr/bin/env python3
"""
Simple GUI for Random ATS
Provides a user-friendly interface for non-programmers
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import subprocess
import threading
import os
import sys
from pathlib import Path

class RandomATSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Random ATS - Resume Ranking System")
        self.root.geometry("800x600")

        # Variables
        self.job_desc_file = tk.StringVar()
        self.resume_folder = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Title
        title_label = ttk.Label(main_frame, text="Random ATS - Resume Ranking System",
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))

        # Job Description Section
        ttk.Label(main_frame, text="1. Select Job Description File:",
                 font=("Arial", 12, "bold")).grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(0, 5))

        self.job_desc_entry = ttk.Entry(main_frame, textvariable=self.job_desc_file, width=60)
        self.job_desc_entry.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 5))

        ttk.Button(main_frame, text="Browse...",
                  command=self.select_job_description).grid(row=2, column=2)

        # Resume Folder Section
        ttk.Label(main_frame, text="2. Select Resume Folder:",
                 font=("Arial", 12, "bold")).grid(row=3, column=0, columnspan=3, sticky=tk.W, pady=(20, 5))

        self.resume_folder_entry = ttk.Entry(main_frame, textvariable=self.resume_folder, width=60)
        self.resume_folder_entry.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 5))

        ttk.Button(main_frame, text="Browse...",
                  command=self.select_resume_folder).grid(row=4, column=2)

        # Run Button
        self.run_button = ttk.Button(main_frame, text="🚀 Rank Candidates",
                                    command=self.run_ranking, style="Accent.TButton")
        self.run_button.grid(row=5, column=0, columnspan=3, pady=(30, 10))

        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))

        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to rank candidates")
        self.status_label.grid(row=7, column=0, columnspan=3, pady=(0, 10))

        # Output text area
        ttk.Label(main_frame, text="Results:", font=("Arial", 12, "bold")).grid(
            row=8, column=0, columnspan=3, sticky=tk.W, pady=(10, 5))

        self.output_text = scrolledtext.ScrolledText(main_frame, width=80, height=20,
                                                   font=("Consolas", 10))
        self.output_text.grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=10, column=0, columnspan=3, pady=(10, 0))

        ttk.Button(buttons_frame, text="Clear Output",
                  command=self.clear_output).pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(buttons_frame, text="Save Results",
                  command=self.save_results).pack(side=tk.LEFT, padx=(0, 10))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(9, weight=1)

        # Set initial focus
        self.job_desc_entry.focus()

    def select_job_description(self):
        filename = filedialog.askopenfilename(
            title="Select Job Description File",
            filetypes=[
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.job_desc_file.set(filename)

    def select_resume_folder(self):
        folder = filedialog.askdirectory(title="Select Folder Containing Resumes")
        if folder:
            self.resume_folder.set(folder)

    def update_status(self, message):
        self.status_label.config(text=message)
        self.root.update_idletasks()

    def append_output(self, text):
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)
        self.root.update_idletasks()

    def clear_output(self):
        self.output_text.delete(1.0, tk.END)

    def save_results(self):
        content = self.output_text.get(1.0, tk.END)
        if content.strip():
            filename = filedialog.asksaveasfilename(
                title="Save Results",
                defaultextension=".txt",
                filetypes=[
                    ("Text files", "*.txt"),
                    ("All files", "*.*")
                ]
            )
            if filename:
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(content)
                    messagebox.showinfo("Success", f"Results saved to {filename}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to save file: {e}")
        else:
            messagebox.showwarning("Warning", "No results to save")

    def run_ranking_thread(self):
        """Run the ranking in a separate thread"""
        try:
            # Validate inputs
            if not self.job_desc_file.get():
                self.append_output("ERROR: Please select a job description file")
                return

            if not self.resume_folder.get():
                self.append_output("ERROR: Please select a resume folder")
                return

            if not os.path.exists(self.job_desc_file.get()):
                self.append_output("ERROR: Job description file does not exist")
                return

            if not os.path.exists(self.resume_folder.get()):
                self.append_output("ERROR: Resume folder does not exist")
                return

            # Update UI
            self.update_status("Running candidate ranking...")
            self.append_output("Starting Random ATS ranking process...")
            self.append_output(f"Job Description: {self.job_desc_file.get()}")
            self.append_output(f"Resume Folder: {self.resume_folder.get()}")
            self.append_output("-" * 60)

            # Run the ranking script
            script_path = Path(__file__).parent / "random_ats.py"
            cmd = [
                sys.executable,
                str(script_path),
                self.job_desc_file.get(),
                self.resume_folder.get()
            ]

            # Run the process
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )

            # Read output in real-time
            for line in process.stdout:
                self.append_output(line.rstrip())

            process.wait()

            if process.returncode == 0:
                self.update_status("Ranking completed successfully!")
                self.append_output("-" * 60)
                self.append_output("✅ Ranking completed successfully!")
            else:
                self.update_status("Ranking failed - check output for details")
                self.append_output("-" * 60)
                self.append_output("❌ Ranking failed - check output above for details")

        except Exception as e:
            self.append_output(f"ERROR: {e}")
            self.update_status("An error occurred")

        finally:
            # Re-enable the run button and stop progress bar
            self.run_button.config(state="normal")
            self.progress.stop()

    def run_ranking(self):
        # Disable the run button and start progress bar
        self.run_button.config(state="disabled")
        self.progress.start()

        # Run in a separate thread to prevent GUI freezing
        thread = threading.Thread(target=self.run_ranking_thread)
        thread.daemon = True
        thread.start()

def check_dependencies():
    """Check if all required dependencies are installed"""
    try:
        # Check if random_ats.py exists
        script_path = Path(__file__).parent / "random_ats.py"
        if not script_path.exists():
            return False, "random_ats.py not found"

        # Try importing required modules
        import PyPDF2
        import docx
        from langchain_ollama import OllamaLLM

        return True, "All dependencies available"

    except ImportError as e:
        return False, f"Missing dependency: {e}"

def main():
    # Check dependencies first
    deps_ok, message = check_dependencies()
    if not deps_ok:
        # Show error in a simple dialog
        root = tk.Tk()
        root.withdraw()  # Hide the main window

        response = messagebox.askyesno(
            "Dependencies Missing",
            f"Required dependencies are not installed:\n\n{message}\n\n"
            "Would you like to run the installer first?",
            icon="warning"
        )

        if response:
            # Try to run the installer
            try:
                installer_path = Path(__file__).parent / "install.py"
                if installer_path.exists():
                    subprocess.Popen([sys.executable, str(installer_path)])
                else:
                    messagebox.showerror("Error", "Installer not found. Please run install.py manually.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to run installer: {e}")

        root.destroy()
        return

    # Create and run the GUI
    root = tk.Tk()

    # Try to set a nice theme
    try:
        style = ttk.Style()
        style.theme_use('clam')  # Use a more modern theme
    except:
        pass

    app = RandomATSGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()