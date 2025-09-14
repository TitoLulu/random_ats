# 🚀 Random ATS - AI Resume Ranking System

An automated resume ranking system that uses local AI to analyze and rank candidate resumes against job descriptions. **No programming knowledge required!**

## 🎯 Features

- **AI-Powered Analysis**: Uses local Ollama AI for intelligent keyword extraction and matching
- **Multiple File Formats**: Supports PDF, DOCX, and TXT resume files
- **Automatic Name Extraction**: Identifies candidate names from resumes
- **Weighted Scoring System**: Prioritizes technical skills and required qualifications
- **User-Friendly Interface**: Both GUI and command-line options available
- **Complete Privacy**: Everything runs locally - no data sent to external servers
- **Cross-Platform**: Works on Mac, Windows, and Linux

## 🚀 One-Click Installation (Recommended)

**For Complete Beginners (Double-Click Method):**
- **Mac**: Double-click `INSTALL.command`
- **Windows**: Double-click `INSTALL.cmd`
- **Any System**: Double-click `launch.py` and choose "YES"

**Alternative Method:**
- **Terminal/Command Prompt**: Run `python3 install.py`

### What Gets Installed Automatically:
- ✅ Python dependencies (PyPDF2, langchain, etc.)
- ✅ Ollama AI runtime
- ✅ llama3.2 AI model (~2GB download)
- ✅ Sample files for testing
- ✅ Easy-run scripts

## 🖥️ How to Use After Installation

### Option 1: Simple GUI (Best for Beginners)
**Double-Click Method:**
- **Mac**: Double-click `RUN_GUI.command`
- **Windows**: Double-click `RUN_GUI.cmd`
- **Any System**: Double-click `launch.py` and choose "NO"

**Or via Terminal:**
```bash
python3 simple_gui.py
```

Features:
- Point and click interface
- Browse to select job description file
- Browse to select resume folder
- Click "Rank Candidates" and view results!

### Option 2: Direct Python Command
```bash
python3 random_ats.py job_description.txt sample_resumes/
```

### Advanced Usage with Options
```bash
python3 random_ats.py job_description.txt resumes/ --model llama3.2 --output results.json
```

## 📁 Quick Test Run

After installation, test with the provided samples:

```bash
# Using GUI (recommended)
python3 simple_gui.py

# Using command line
python3 random_ats.py job_description.txt sample_resumes/
```

## 📋 Preparing Your Files

### Job Description File
- Create a `.txt` file with your complete job description
- Include required skills, qualifications, experience, and responsibilities
- The more detailed, the better the AI analysis

### Resume Files
- Put all candidate resumes in one folder
- Supported formats: `.pdf`, `.docx`, `.txt`
- Files can have any names (AI extracts candidate names automatically)

## ⚙️ Manual Installation (Advanced Users)

If you prefer manual setup or the auto-installer doesn't work:

### Prerequisites
1. **Python 3.7+** from [python.org](https://python.org)
2. **Ollama** from [ollama.ai](https://ollama.ai)

### Manual Steps
```bash
# Install Python dependencies
pip install -r requirements.txt

# Install and start Ollama
# (Download from ollama.ai for your platform)

# Download AI model
ollama pull llama3.2

# Test the system
python3 random_ats.py job_description.txt sample_resumes/
```

## 📊 What You Get

The system provides detailed analysis including:

### Job Requirements Analysis
- **Technical Skills**: Programming languages, tools, frameworks
- **Required Qualifications**: Education, certifications, experience years
- **Preferred Qualifications**: Nice-to-have skills and experience
- **Key Responsibilities**: Main duties and role expectations

### Candidate Rankings
- **Overall Match Score**: 0-100% compatibility rating
- **Individual Breakdowns**: Scores for each requirement category
- **Ranked List**: All candidates sorted by relevance
- **Detailed Matches**: Specific keywords found in each resume

## 🧮 Scoring System

The AI uses a weighted scoring algorithm:

- **Technical Skills**: 40% (most important)
- **Required Qualifications**: 30%
- **Preferred Qualifications**: 20%
- **Key Responsibilities**: 10%

Each category score is based on the percentage of required keywords found in the candidate's resume.

## 🛠️ Troubleshooting

### Common Issues

**"Python not found"**
- Install Python 3.7+ from [python.org](https://python.org)
- On Windows: Check "Add Python to PATH" during installation

**"Ollama connection failed"**
- Run: `ollama serve` in a terminal
- Wait a few seconds, then try again

**"No text extracted from resume"**
- Check if PDF files are password-protected
- Try converting problematic files to .txt format

**Installation Problems**
- Run the installer as administrator/root if needed
- Check your internet connection for downloads
- Ensure you have enough disk space (~3GB needed)

### Getting Help

1. Try the sample files first: `python3 random_ats.py job_description.txt sample_resumes/`
2. Check error messages carefully - they usually explain the issue
3. Restart your computer and try again if installation fails

## 🔒 Privacy & Security

- **100% Local Processing**: All analysis happens on your computer
- **No Internet Required**: After initial setup and model download
- **No Data Transmission**: Your resumes never leave your machine
- **Open Source**: Full code transparency

## 📋 System Requirements

- **Operating System**: Windows 10+, macOS 10.14+, or Linux
- **Python**: Version 3.7 or newer
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: ~3GB free space (for AI model and dependencies)
- **Internet**: Required only for initial installation

## 🎉 Quick Start Summary

### First Time Setup:
1. **Double-click** `INSTALL.command` (Mac) or `INSTALL.cmd` (Windows)
2. **Wait** for automatic installation (5-10 minutes)
3. **Installation complete!**

### Daily Usage:
1. **Double-click** `RUN_GUI.command` (Mac) or `RUN_GUI.cmd` (Windows)
2. **Select** your job description file
3. **Select** your resume folder
4. **Click** "Rank Candidates"
5. **Review** the results!

### Universal Option:
- **Double-click** `launch.py` for both installation and daily use

---

**Ready to rank some resumes?** Start with the appropriate `INSTALL` file for your system! 🚀