# 🚀 Random ATS - One-Click Installation Guide

**Welcome!** This is an automated resume ranking system that uses AI to analyze and rank candidate resumes against job descriptions. No programming knowledge required!

## 📋 What You'll Get

- **Automatic Installation**: Everything installs with one click
- **AI-Powered Analysis**: Uses local Ollama AI (completely private)
- **Multiple File Formats**: Supports PDF, Word documents, and text files
- **User-Friendly Interface**: Simple GUI and command-line options
- **Cross-Platform**: Works on Mac, Windows, and Linux

## 🎯 One-Click Installation

### For Mac Users:
1. **Double-click** `INSTALL.command`

### For Windows Users:
1. **Double-click** `INSTALL.cmd`

### Universal Option (All Platforms):
1. **Double-click** `launch.py` and choose "YES" to install

### Alternative (Terminal/Command Prompt):
```bash
python3 install.py
```

## ✨ What the Installer Does

The installer automatically handles everything:

1. ✅ **Checks Python version** (requires Python 3.7+)
2. ✅ **Installs Python dependencies**
   - PyPDF2 (for PDF files)
   - python-docx (for Word documents)
   - langchain-ollama (for AI integration)
3. ✅ **Downloads and installs Ollama** (local AI runtime)
4. ✅ **Downloads AI model** (llama3.2 - about 2GB)
5. ✅ **Creates sample files** for testing
6. ✅ **Creates easy-run scripts**
7. ✅ **Tests everything** to make sure it works

## 🖥️ How to Use After Installation

### Option 1: Simple GUI (Recommended for beginners)

**Double-Click Method:**
- **Mac**: Double-click `RUN_GUI.command`
- **Windows**: Double-click `RUN_GUI.cmd`
- **Any System**: Double-click `launch.py` and choose "NO"

**Or via Terminal:**
```bash
python3 simple_gui.py
```

Usage:
- Click and select your job description file
- Click and select your folder with resumes
- Click "Rank Candidates" and wait for results!

### Option 2: Direct Python Command
```bash
python3 random_ats.py job_description.txt sample_resumes/
```

## 📁 File Structure After Installation

```
random_ats_server/
├── INSTALL.command      # Mac installer (double-click)
├── INSTALL.cmd          # Windows installer (double-click)
├── RUN_GUI.command      # Mac GUI launcher (double-click)
├── RUN_GUI.cmd          # Windows GUI launcher (double-click)
├── launch.py            # Universal launcher
├── install.py           # Core installer
├── random_ats.py        # Main application
├── simple_gui.py        # User-friendly GUI
├── sample_resumes/      # Sample files for testing
├── job_description.txt  # Your job description
└── requirements.txt     # Python dependencies
```

## 📋 Preparing Your Files

### Job Description
- Create a `.txt` file with your job description
- Include requirements, skills, qualifications, and responsibilities
- The more detailed, the better the AI analysis

### Resumes
- Put all candidate resumes in one folder
- Supported formats: `.pdf`, `.docx`, `.txt`
- The AI will automatically extract text and candidate names

## 🔍 What the Analysis Provides

The system analyzes each resume and provides:

1. **Overall Match Score** (0-100%)
2. **Detailed Breakdown**:
   - Technical skills matches
   - Required qualifications matches
   - Preferred qualifications matches
   - Key responsibilities alignment
3. **Ranked List** of all candidates
4. **Individual Scores** for each category

## 🛠️ Troubleshooting

### Installation Issues

**"Python not found"**
- Install Python 3.7+ from [python.org](https://python.org)
- On Windows: Check "Add Python to PATH" during installation

**"Command not found: ollama"**
- The installer should handle this automatically
- If it fails, manually install from [ollama.ai](https://ollama.ai)

**"Permission denied"**
- On Mac/Linux: Run `chmod +x install.sh` then `./install.sh`

### Runtime Issues

**"Model not found"**
- Run: `ollama pull llama3.2`
- Wait for the ~2GB download to complete

**"No text extracted from resume"**
- Check if the PDF/Word file isn't password protected
- Try converting to `.txt` format manually

**"Connection refused"**
- Restart Ollama: `ollama serve`
- Wait a few seconds, then try again

## 🆘 Getting Help

1. **Check the sample files**: Try running with the provided `sample_resumes/`
2. **Read error messages**: They usually explain what's wrong
3. **Restart everything**: Close all programs, rerun the installer
4. **Check file permissions**: Make sure you can read your resume files

## 🔒 Privacy & Security

- **100% Local**: All processing happens on your computer
- **No Internet Required**: After initial installation and model download
- **No Data Sent**: Your resumes and job descriptions stay private
- **Open Source**: You can inspect all the code

## ⚡ Quick Test Run

After installation, test with the provided samples:

```bash
# Using GUI
python3 simple_gui.py

# Using command line
python3 random_ats.py job_description.txt sample_resumes/
```

## 🎉 Success!

If everything works, you should see:
- Extracted job requirements
- Ranked list of candidates
- Individual scores and breakdowns
- Professional analysis results

Now you're ready to analyze real candidates! 🚀

---

**Need more help?** Check the error messages carefully - they usually tell you exactly what to fix.