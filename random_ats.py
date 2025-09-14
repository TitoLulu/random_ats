#!/usr/bin/env python3
"""
Random ATS - Automated Resume Ranking System
Ranks candidate resumes against job descriptions using local AI (Llama)
"""

import argparse
import json
import os
import re
from pathlib import Path
from typing import Dict, List, Tuple
import logging

# Third-party imports (to be installed)
try:
    import PyPDF2
    from docx import Document
    from langchain_ollama import OllamaLLM
    from langchain.prompts import PromptTemplate
except ImportError as e:
    print(f"Required dependency not found: {e}")
    print("Please install: pip install PyPDF2 python-docx langchain-ollama")
    exit(1)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ResumeRanker:
    def __init__(self, model_name="llama3.2"):
        """Initialize the resume ranker with a local Ollama model."""
        try:
            self.llm = OllamaLLM(model=model_name)
            logger.info(f"Initialized Ollama model: {model_name}")
        except Exception as e:
            logger.error(f"Failed to initialize Ollama model: {e}")
            raise

    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from a PDF file."""
        try:
            with open(pdf_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            logger.error(f"Error reading PDF {pdf_path}: {e}")
            return ""

    def extract_text_from_docx(self, docx_path: str) -> str:
        """Extract text from a DOCX file."""
        try:
            doc = Document(docx_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            logger.error(f"Error reading DOCX {docx_path}: {e}")
            return ""

    def extract_text_from_txt(self, txt_path: str) -> str:
        """Extract text from a TXT file."""
        try:
            with open(txt_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            logger.error(f"Error reading TXT {txt_path}: {e}")
            return ""

    def extract_text_from_resume(self, file_path: str) -> str:
        """Extract text from resume file based on its extension."""
        file_extension = Path(file_path).suffix.lower()

        if file_extension == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_extension == '.docx':
            return self.extract_text_from_docx(file_path)
        elif file_extension == '.txt':
            return self.extract_text_from_txt(file_path)
        else:
            logger.warning(f"Unsupported file format: {file_extension}")
            return ""

    def extract_keywords_from_job_description(self, job_description: str) -> Dict[str, List[str]]:
        """Extract keywords, requirements, and qualifications from job description using AI."""
        prompt_template = PromptTemplate(
            input_variables=["job_description"],
            template="""
            Analyze the following job description and extract:
            1. Technical skills and keywords
            2. Required qualifications
            3. Preferred qualifications
            4. Key responsibilities

            Job Description:
            {job_description}

            Please provide the output in JSON format with the following structure:
            {{
                "technical_skills": ["skill1", "skill2", ...],
                "required_qualifications": ["req1", "req2", ...],
                "preferred_qualifications": ["pref1", "pref2", ...],
                "key_responsibilities": ["resp1", "resp2", ...]
            }}

            Only return valid JSON, no additional text.
            """
        )

        try:
            formatted_prompt = prompt_template.format(job_description=job_description)
            response = self.llm.invoke(formatted_prompt)

            # Clean the response and parse JSON
            response = response.strip()
            if response.startswith("```json"):
                response = response[7:-3]
            elif response.startswith("```"):
                response = response[3:-3]

            keywords_data = json.loads(response)
            logger.info("Successfully extracted keywords from job description")
            return keywords_data
        except Exception as e:
            logger.error(f"Error extracting keywords: {e}")
            logger.info("Falling back to basic keyword extraction...")
            # Return a basic fallback structure with simple keyword extraction
            return self.extract_keywords_fallback(job_description)

    def extract_keywords_fallback(self, job_description: str) -> Dict[str, List[str]]:
        """Basic keyword extraction without AI - looks for common patterns."""
        job_lower = job_description.lower()

        # Common technical skills patterns
        tech_skills = []
        common_tech_skills = [
            'python', 'java', 'javascript', 'sql', 'spark', 'hadoop', 'aws', 'gcp', 'azure',
            'docker', 'kubernetes', 'git', 'linux', 'snowflake', 'airflow', 'kafka', 'redis',
            'mongodb', 'postgresql', 'mysql', 'elasticsearch', 'jenkins', 'terraform', 'ansible',
            'scala', 'r', 'pandas', 'numpy', 'tensorflow', 'pytorch', 'machine learning', 'etl',
            'data warehouse', 'big data', 'rest api', 'microservices', 'agile', 'scrum'
        ]

        for skill in common_tech_skills:
            if skill in job_lower:
                tech_skills.append(skill.title())

        # Extract years of experience
        experience_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:experience|exp)',
            r'(\d+)\+?\s*(?:year|yr)s?\s*(?:experience|exp)',
        ]

        required_quals = []
        for pattern in experience_patterns:
            matches = re.findall(pattern, job_lower)
            if matches:
                years = matches[0]
                required_quals.append(f"{years}+ years experience")

        # Look for degree requirements
        degree_patterns = [
            r'bachelor[\'s]*\s*degree',
            r'master[\'s]*\s*degree',
            r'phd|doctorate',
            r'computer science',
            r'engineering degree'
        ]

        for pattern in degree_patterns:
            if re.search(pattern, job_lower):
                required_quals.append(pattern.replace('\\', '').title())

        # Extract preferred qualifications (words after "preferred", "nice to have", etc.)
        preferred_quals = []
        preferred_sections = re.findall(r'(?:preferred|nice to have|bonus|plus)[:.]?\s*(.{0,200})', job_lower)
        for section in preferred_sections:
            # Extract skills from these sections
            for skill in common_tech_skills:
                if skill in section and skill.title() not in preferred_quals:
                    preferred_quals.append(skill.title())

        # Basic responsibilities extraction
        responsibilities = []
        responsibility_keywords = ['develop', 'build', 'design', 'implement', 'maintain', 'optimize', 'analyze', 'manage']
        sentences = re.split(r'[.!?]', job_description)

        for sentence in sentences[:10]:  # Look at first 10 sentences
            sentence_lower = sentence.lower().strip()
            if any(keyword in sentence_lower for keyword in responsibility_keywords):
                if len(sentence.strip()) > 20 and len(sentence.strip()) < 150:
                    responsibilities.append(sentence.strip())

        return {
            "technical_skills": tech_skills[:10],  # Limit to 10 items
            "required_qualifications": required_quals[:5],
            "preferred_qualifications": preferred_quals[:5],
            "key_responsibilities": responsibilities[:5]
        }

    def extract_candidate_name(self, resume_text: str) -> str:
        """Extract candidate name from resume text using AI."""
        prompt_template = PromptTemplate(
            input_variables=["resume_text"],
            template="""
            Extract the candidate's full name from the following resume text.
            Return only the name, nothing else.

            Resume Text:
            {resume_text}

            Name:
            """
        )

        try:
            # Use only first 1000 characters to find the name (usually at the top)
            shortened_text = resume_text[:1000]
            formatted_prompt = prompt_template.format(resume_text=shortened_text)
            response = self.llm.invoke(formatted_prompt)

            # Clean up the response
            name = response.strip().replace("Name:", "").strip()

            # If AI fails, try regex fallback
            if not name or len(name) > 50:
                # Multiple patterns to catch different name formats
                name_patterns = [
                    r'^([A-Z][a-z]+\s+[A-Z][a-z]+)',  # "First Last" at start
                    r'Name[:\s]+([A-Z][a-z]+\s+[A-Z][a-z]+)',  # "Name: First Last"
                    r'^([A-Z][a-z]+\s+[A-Z]\.\s*[A-Z][a-z]+)',  # "First M. Last"
                    r'^([A-Z][a-z]+\s+[A-Z][a-z]+\s+[A-Z][a-z]+)',  # "First Middle Last"
                    r'([A-Z][a-z]+\s+[A-Z][a-z]+)(?:\s|\n)',  # Any "First Last" with space/newline after
                ]

                # Also try the first line of text which often contains the name
                first_line = shortened_text.split('\n')[0].strip() if shortened_text else ""
                lines_to_search = [shortened_text, first_line]

                for text_to_search in lines_to_search:
                    for pattern in name_patterns:
                        match = re.search(pattern, text_to_search, re.MULTILINE)
                        if match:
                            potential_name = match.group(1).strip()
                            # Validate the name doesn't contain common non-name words
                            if not any(word in potential_name.lower() for word in ['engineer', 'developer', 'manager', 'analyst', 'consultant', 'specialist']):
                                name = potential_name
                                break
                    if name and name != "Unknown Candidate":
                        break

                if not name or name == "Unknown Candidate":
                    # Try to extract from filename if it looks like a name
                    filename_without_ext = Path(shortened_text).stem if hasattr(Path, 'stem') else ""
                    if not filename_without_ext:
                        name = "Unknown Candidate"

            logger.info(f"Extracted candidate name: {name}")
            return name

        except Exception as e:
            logger.error(f"Error extracting candidate name: {e}")
            return "Unknown Candidate"

    def calculate_resume_score(self, resume_text: str, keywords_data: Dict[str, List[str]]) -> Tuple[float, Dict[str, int]]:
        """Calculate a score for the resume based on keyword matching."""
        score_breakdown = {
            "technical_skills": 0,
            "required_qualifications": 0,
            "preferred_qualifications": 0,
            "key_responsibilities": 0
        }

        resume_lower = resume_text.lower()

        # Weight different categories
        weights = {
            "technical_skills": 0.4,
            "required_qualifications": 0.3,
            "preferred_qualifications": 0.2,
            "key_responsibilities": 0.1
        }

        total_score = 0

        for category, keywords in keywords_data.items():
            if category in score_breakdown:
                matches = 0
                for keyword in keywords:
                    if keyword.lower() in resume_lower:
                        matches += 1

                if keywords:  # Avoid division by zero
                    category_score = (matches / len(keywords)) * 100
                    score_breakdown[category] = matches
                    total_score += category_score * weights[category]

        return total_score, score_breakdown

    def rank_candidates(self, job_description: str, resume_folder: str) -> List[Dict]:
        """Main function to rank all candidates."""
        logger.info("Starting candidate ranking process...")

        # Debug: Print job description content
        print(f"\n{'='*50}")
        print("JOB DESCRIPTION CONTENT:")
        print(f"{'='*50}")
        print(job_description[:500] + ("..." if len(job_description) > 500 else ""))
        print(f"{'='*50}\n")

        # Extract keywords from job description
        keywords_data = self.extract_keywords_from_job_description(job_description)

        # Get all resume files
        resume_folder_path = Path(resume_folder)
        if not resume_folder_path.exists():
            raise FileNotFoundError(f"Resume folder not found: {resume_folder}")

        supported_extensions = ['.pdf', '.docx', '.txt']
        resume_files = []

        for ext in supported_extensions:
            resume_files.extend(resume_folder_path.glob(f"*{ext}"))

        if not resume_files:
            logger.warning("No supported resume files found in the folder")
            return []

        logger.info(f"Found {len(resume_files)} resume files")

        candidates = []

        for resume_file in resume_files:
            logger.info(f"Processing: {resume_file.name}")

            # Extract text from resume
            resume_text = self.extract_text_from_resume(str(resume_file))

            # Debug: Print resume text content
            print(f"\n{'='*50}")
            print(f"RESUME TEXT FROM {resume_file.name}:")
            print(f"{'='*50}")
            if resume_text.strip():
                print(resume_text[:500] + ("..." if len(resume_text) > 500 else ""))
            else:
                print("NO TEXT EXTRACTED")
            print(f"{'='*50}\n")

            if not resume_text.strip():
                logger.warning(f"No text extracted from {resume_file.name}")
                continue

            # Extract candidate name
            candidate_name = self.extract_candidate_name(resume_text)

            # Calculate score
            total_score, score_breakdown = self.calculate_resume_score(resume_text, keywords_data)

            candidates.append({
                "name": candidate_name,
                "filename": resume_file.name,
                "total_score": round(total_score, 2),
                "score_breakdown": score_breakdown
            })

        # Sort candidates by total score (descending)
        candidates.sort(key=lambda x: x["total_score"], reverse=True)

        return candidates

    def display_results(self, candidates: List[Dict], keywords_data: Dict[str, List[str]]):
        """Display the ranking results."""
        print("\n" + "="*80)
        print("CANDIDATE RANKING RESULTS")
        print("="*80)

        print("\nExtracted Job Requirements:")
        for category, items in keywords_data.items():
            if items:
                print(f"\n{category.replace('_', ' ').title()}:")
                for item in items[:5]:  # Show first 5 items
                    print(f"  {item}")
                if len(items) > 5:
                    print(f"  ... and {len(items) - 5} more")

        print(f"\n\nRANKED CANDIDATES ({len(candidates)} total):")
        print("-"*80)

        for i, candidate in enumerate(candidates, 1):
            print(f"\n{i}. {candidate['name']}")
            print(f"   File: {candidate['filename']}")
            print(f"   Overall Score: {candidate['total_score']}/100")
            print("   Breakdown:")
            for category, matches in candidate['score_breakdown'].items():
                total_keywords = len(keywords_data.get(category, []))
                if total_keywords > 0:
                    percentage = (matches / total_keywords) * 100
                    print(f"     {category.replace('_', ' ').title()}: {matches}/{total_keywords} ({percentage:.1f}%)")

def main():
    parser = argparse.ArgumentParser(description="Rank candidate resumes against a job description using local AI")
    parser.add_argument("job_description", help="Path to job description text file")
    parser.add_argument("resume_folder", help="Path to folder containing candidate resumes")
    parser.add_argument("--model", default="llama3.2", help="Ollama model to use (default: llama3.2)")
    parser.add_argument("--output", help="Path to save results as JSON file")

    args = parser.parse_args()

    # Read job description
    try:
        with open(args.job_description, 'r', encoding='utf-8') as f:
            job_description = f.read()
    except FileNotFoundError:
        print(f"Error: Job description file not found: {args.job_description}")
        return 1
    except Exception as e:
        print(f"Error reading job description: {e}")
        return 1

    try:
        # Initialize ranker
        ranker = ResumeRanker(model_name=args.model)

        # Rank candidates
        candidates = ranker.rank_candidates(job_description, args.resume_folder)

        if not candidates:
            print("No candidates found or processed successfully.")
            return 1

        # Display results
        keywords_data = ranker.extract_keywords_from_job_description(job_description)
        ranker.display_results(candidates, keywords_data)

        # Save results if requested
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump({
                    "job_requirements": keywords_data,
                    "candidates": candidates
                }, f, indent=2)
            print(f"\nResults saved to: {args.output}")

        return 0

    except Exception as e:
        logger.error(f"Error during processing: {e}")
        return 1

if __name__ == "__main__":
    exit(main())