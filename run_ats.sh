#!/bin/bash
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
