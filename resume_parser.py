# resume_parser.py
import docx
import PyPDF2
import re
import os

def parse_resume(file_path):
    try:
        if file_path.endswith('.pdf'):
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
        elif file_path.endswith('.docx'):
            doc = docx.Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
        else:
            return "Unsupported file type"

        # Extract name, skills, experience
        name_match = re.search(r"Name:\s*(.+)", text)
        skills_match = re.search(r"Skills:\s*(.+)", text)
        experience_match = re.search(r"Experience:\s*(.+)", text)

        name = name_match.group(1) if name_match else "Unknown"
        skills = [s.strip() for s in skills_match.group(1).split(",") if s.strip()] if skills_match else []
        experience = experience_match.group(1) if experience_match else "N/A"

        return {
            "name": name,
            "skills": skills,
            "experience": experience,
            "source": file_path
        }

    except Exception as e:
        return f"Error parsing {file_path}: {str(e)}"
