"""
Resume Parser Module
Extracts information from PDF/DOCX resumes
"""

import PyPDF2
import docx
import re
import nltk
from typing import Dict, List

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class ResumeParser:
    def __init__(self):
        """Initialize the resume parser"""
        self.skills_database = [
            # Programming Languages
            'python', 'java', 'javascript', 'c++', 'c', 'sql', 'r', 
            'typescript', 'go', 'rust', 'php', 'swift', 'kotlin',
            
            # Data Science & ML
            'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch',
            'keras', 'opencv', 'matplotlib', 'seaborn', 'scipy',
            
            # Web Development
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 
            'django', 'flask', 'fastapi', 'spring boot',
            
            # Databases
            'mysql', 'postgresql', 'mongodb', 'redis', 'sqlite',
            
            # Tools & Technologies
            'git', 'docker', 'kubernetes', 'aws', 'azure', 'gcp',
            'linux', 'jenkins', 'tableau', 'power bi',
            
            # Other Skills
            'machine learning', 'deep learning', 'data analysis',
            'computer vision', 'nlp', 'api', 'rest api', 'agile'
        ]
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file"""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""
    
    def extract_text_from_docx(self, docx_path: str) -> str:
        """Extract text from DOCX file"""
        try:
            doc = docx.Document(docx_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            print(f"Error reading DOCX: {e}")
            return ""
    
    def extract_email(self, text: str) -> str:
        """Extract email address from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else "Not found"
    
    def extract_phone(self, text: str) -> str:
        """Extract phone number from text"""
        # Pattern for various phone formats including Indian numbers
        phone_patterns = [
            r'\+\d{1,3}[\s-]?\d{10}',  # +91 1234567890
            r'\d{10}',  # 1234567890
            r'\d{5}[\s-]?\d{5}',  # 12345 67890
            r'\(\d{3}\)[\s-]?\d{3}[\s-]?\d{4}'  # (123) 456-7890
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                return phones[0]
        return "Not found"
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        text_lower = text.lower()
        found_skills = []
        
        for skill in self.skills_database:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text_lower):
                found_skills.append(skill)
        
        return list(set(found_skills))  # Remove duplicates
    
    def extract_education(self, text: str) -> List[str]:
        """Extract education information using simple pattern matching"""
        education_keywords = [
            r'bachelor.*?(?:engineering|science|arts|technology)',
            r'master.*?(?:science|engineering|arts|technology)',
            r'phd|ph\.d',
            r'b\.tech|btech|b\.e\.|be\b',
            r'm\.tech|mtech|m\.e\.|me\b',
            r'b\.sc|bsc|m\.sc|msc',
            r'mba|diploma'
        ]
        
        education = []
        sentences = text.split('\n')
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            for pattern in education_keywords:
                if re.search(pattern, sentence_lower):
                    # Clean and add the sentence
                    cleaned = sentence.strip()
                    if cleaned and len(cleaned) > 10:
                        education.append(cleaned)
                        break
        
        # Remove duplicates while preserving order
        seen = set()
        unique_education = []
        for edu in education:
            if edu not in seen:
                seen.add(edu)
                unique_education.append(edu)
        
        return unique_education[:3]  # Return top 3 education entries
    
    def calculate_experience_years(self, text: str) -> float:
        """Estimate years of experience from resume"""
        # Look for patterns like "5 years", "3+ years", etc.
        pattern = r'(\d+)[\+]?\s*(?:years?|yrs?)'
        matches = re.findall(pattern, text.lower())
        
        if matches:
            years = [int(m) for m in matches]
            return max(years)  # Return the maximum mentioned
        
        # Alternative: count date ranges
        date_pattern = r'(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{4}'
        dates = re.findall(date_pattern, text.lower())
        
        # Rough estimate: 2 dates = 1 job period
        if len(dates) >= 2:
            return len(dates) / 2
        
        return 0.0
    
    def parse_resume(self, file_path: str) -> Dict:
        """
        Main function to parse resume and extract all information
        """
        # Extract text based on file type
        if file_path.endswith('.pdf'):
            text = self.extract_text_from_pdf(file_path)
        elif file_path.endswith('.docx'):
            text = self.extract_text_from_docx(file_path)
        else:
            return {"error": "Unsupported file format. Please use PDF or DOCX"}
        
        if not text:
            return {"error": "Could not extract text from file"}
        
        # Extract all information
        resume_data = {
            "email": self.extract_email(text),
            "phone": self.extract_phone(text),
            "skills": self.extract_skills(text),
            "education": self.extract_education(text),
            "experience_years": self.calculate_experience_years(text),
            "raw_text": text[:500]  # First 500 characters for preview
        }
        
        return resume_data


# Test the parser
if __name__ == "__main__":
    parser = ResumeParser()
    
    # Test with sample text
    sample_text = """
    Sneha Ganganna
    gsneha61197@gmail.com | +91 6361477695
    
    Education:
    M.Sc. in Embedded Systems from Albert Ludwig University
    Bachelor of Engineering in Electronics and Instrumentation
    
    Skills: Python, pandas, NumPy, PyTorch, TensorFlow, OpenCV, Machine Learning
    
    Experience: 3 years of work in data analysis and computer vision.
    """
    
    # Parse sample
    print("=== TESTING RESUME PARSER ===\n")
    
    # For actual file, use this:
    # result = parser.parse_resume("../data/your_resume.pdf")
    
    print("Parser initialized successfully!")
    print(f"Skills database contains {len(parser.skills_database)} skills")