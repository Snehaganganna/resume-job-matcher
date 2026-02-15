"""
Job Matcher Module
Matches resumes with job descriptions using ML
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict
import json

class JobMatcher:
    def __init__(self):
        """Initialize the job matcher"""
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )
    
    def create_sample_jobs(self) -> List[Dict]:
        """Create sample job descriptions for testing"""
        jobs = [
            {
                "job_id": 1,
                "title": "Data Scientist",
                "company": "Tech Corp",
                "description": """
                Looking for a Data Scientist with strong Python skills.
                Required: pandas, numpy, scikit-learn, machine learning, SQL.
                Experience with deep learning and computer vision is a plus.
                Bachelor's or Master's degree in Computer Science or related field.
                3+ years of experience in data analysis and modeling.
                """,
                "required_skills": ["python", "pandas", "numpy", "machine learning", "sql"],
                "min_experience": 3
            },
            {
                "job_id": 2,
                "title": "Computer Vision Engineer",
                "company": "AI Innovations",
                "description": """
                Seeking Computer Vision Engineer with expertise in deep learning.
                Required: Python, PyTorch/TensorFlow, OpenCV, image processing.
                Experience with object detection, segmentation, and CNN architectures.
                Master's degree preferred. 2-5 years of experience.
                """,
                "required_skills": ["python", "pytorch", "opencv", "deep learning", "computer vision"],
                "min_experience": 2
            },
            {
                "job_id": 3,
                "title": "Python Developer",
                "company": "Web Solutions Inc",
                "description": """
                Python Developer needed for backend development.
                Required: Python, Django/Flask, REST API, SQL databases.
                Experience with Git, Docker, and cloud platforms (AWS/Azure).
                Bachelor's degree required. 2+ years of experience.
                """,
                "required_skills": ["python", "django", "flask", "sql", "api"],
                "min_experience": 2
            },
            {
                "job_id": 4,
                "title": "Machine Learning Engineer",
                "company": "Data Dynamics",
                "description": """
                ML Engineer to build and deploy ML models in production.
                Required: Python, scikit-learn, TensorFlow, MLOps, cloud deployment.
                Experience with model optimization and scalability.
                Advanced degree in CS/ML preferred. 4+ years of experience.
                """,
                "required_skills": ["python", "machine learning", "tensorflow", "scikit-learn"],
                "min_experience": 4
            },
            {
                "job_id": 5,
                "title": "Data Engineer",
                "company": "BigData Solutions",
                "description": """
                Data Engineer for building ETL pipelines and data infrastructure.
                Required: Python, SQL, pandas, data warehousing, ETL tools.
                Experience with Spark, Airflow, and cloud platforms.
                Bachelor's degree required. 3+ years of experience.
                """,
                "required_skills": ["python", "sql", "pandas", "data analysis"],
                "min_experience": 3
            }
        ]
        return jobs
    
    def load_scraped_jobs(self, filename='scraped_jobs.json'):
        """
        Load jobs from scraped JSON file
        """
        import json
        import os
        
        filepath = f'../data/{filename}'
        
        if not os.path.exists(filepath):
            print(f"⚠️  Scraped jobs file not found. Using sample jobs.")
            return self.create_sample_jobs()
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                jobs = json.load(f)
            print(f"✅ Loaded {len(jobs)} real jobs from {filename}")
            return jobs
        except Exception as e:
            print(f"❌ Error loading scraped jobs: {e}")
            return self.create_sample_jobs()
        
    def calculate_skill_match(self, resume_skills: List[str], 
                             required_skills: List[str]) -> float:
        """Calculate percentage of required skills present in resume"""
        if not required_skills:
            return 0.0
        
        resume_skills_lower = [skill.lower() for skill in resume_skills]
        required_skills_lower = [skill.lower() for skill in required_skills]
        
        matched_skills = set(resume_skills_lower) & set(required_skills_lower)
        match_percentage = (len(matched_skills) / len(required_skills_lower)) * 100
        
        return match_percentage
    
    def calculate_text_similarity(self, resume_text: str, 
                                  job_description: str) -> float:
        """Calculate similarity between resume and job description using TF-IDF"""
        try:
            # Combine texts for vectorization
            texts = [resume_text, job_description]
            
            # Create TF-IDF vectors
            tfidf_matrix = self.vectorizer.fit_transform(texts)
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            return similarity * 100  # Convert to percentage
        except:
            return 0.0
    
    def match_resume_to_jobs(self, resume_data: Dict, 
                             jobs: List[Dict] = None, use_scraped=False) -> pd.DataFrame:
        if jobs is None:
            if use_scraped:
                jobs = self.load_scraped_jobs()
            else:
                jobs = self.create_sample_jobs()

        
        results = []
        
        for job in jobs:
            # Calculate skill match
            skill_match = self.calculate_skill_match(
                resume_data.get('skills', []),
                job['required_skills']
            )
            
            # Calculate text similarity
            text_similarity = self.calculate_text_similarity(
                resume_data.get('raw_text', ''),
                job['description']
            )
            
            # Check experience requirement
            experience_match = resume_data.get('experience_years', 0) >= job['min_experience']
            experience_score = 100 if experience_match else 50
            
            # Calculate overall match score (weighted average)
            overall_score = (
                skill_match * 0.5 +          # 50% weight to skills
                text_similarity * 0.3 +      # 30% weight to overall similarity
                experience_score * 0.2       # 20% weight to experience
            )
            
            results.append({
                'Job ID': job['job_id'],
                'Job Title': job['title'],
                'Company': job['company'],
                'Overall Match': round(overall_score, 2),
                'Skill Match': round(skill_match, 2),
                'Text Similarity': round(text_similarity, 2),
                'Experience Match': 'Yes' if experience_match else 'No',
                'Required Experience': f"{job['min_experience']}+ years"
            })
        
        # Create DataFrame and sort by overall match
        df = pd.DataFrame(results)
        df = df.sort_values('Overall Match', ascending=False)
        df = df.reset_index(drop=True)
        
        return df
    
    def get_top_matches(self, resume_data: Dict, top_n: int = 3) -> pd.DataFrame:
        """Get top N job matches for a resume"""
        all_matches = self.match_resume_to_jobs(resume_data)
        return all_matches.head(top_n)
    
    def save_results(self, results_df: pd.DataFrame, filename: str = "job_matches.csv"):
        """Save matching results to CSV file"""
        results_df.to_csv(f"../output/{filename}", index=False)
        print(f"Results saved to output/{filename}")


# Test the matcher
if __name__ == "__main__":
    # Sample resume data for testing
    sample_resume = {
        'skills': ['python', 'pandas', 'numpy', 'pytorch', 'opencv', 
                   'machine learning', 'deep learning', 'computer vision'],
        'experience_years': 3.5,
        'raw_text': """
        Experienced data scientist with expertise in machine learning and computer vision.
        Proficient in Python, PyTorch, and various ML libraries. Worked on image segmentation
        and deep learning projects. Strong background in data analysis and visualization.
        """
    }
    
    matcher = JobMatcher()
    results = matcher.match_resume_to_jobs(sample_resume)
    
    print("\n=== JOB MATCHING RESULTS ===\n")
    print(results.to_string())
    
    matcher.save_results(results)