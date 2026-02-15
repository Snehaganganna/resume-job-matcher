"""
Main Application
Complete Resume-Job Matching System
"""

import os
import sys
from resume_parser import ResumeParser
from job_matcher import JobMatcher
import pandas as pd

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_resume_summary(resume_data):
    """Print parsed resume summary"""
    print_header("RESUME ANALYSIS")
    
    print(f"📧 Email: {resume_data.get('email', 'Not found')}")
    print(f"📱 Phone: {resume_data.get('phone', 'Not found')}")
    print(f"💼 Experience: {resume_data.get('experience_years', 0)} years")
    
    print(f"\n🎓 Education:")
    for edu in resume_data.get('education', [])[:3]:
        print(f"   • {edu}")
    
    print(f"\n🛠️  Skills ({len(resume_data.get('skills', []))} found):")
    skills = resume_data.get('skills', [])
    for i in range(0, len(skills), 5):
        print(f"   {', '.join(skills[i:i+5])}")

def print_job_matches(matches_df):
    """Print job matching results"""
    print_header("TOP JOB MATCHES")
    
    for idx, row in matches_df.iterrows():
        print(f"\n🏆 Rank #{idx + 1}")
        print(f"   Job Title: {row['Job Title']}")
        print(f"   Company: {row['Company']}")
        print(f"   Overall Match: {row['Overall Match']}%")
        print(f"   Skill Match: {row['Skill Match']}%")
        print(f"   Experience Required: {row['Required Experience']}")
        print(f"   Experience Match: {row['Experience Match']}")
        
        # Match quality indicator
        if row['Overall Match'] >= 70:
            print(f"   ✅ Excellent Match!")
        elif row['Overall Match'] >= 50:
            print(f"   ⚠️  Good Match")
        else:
            print(f"   ℹ️  Consider improving skills")

def main():
    """Main application function"""
    print_header("RESUME-JOB MATCHER v1.0")
    
    # Initialize components
    parser = ResumeParser()
    matcher = JobMatcher()
    
    # Get resume file path from user
    print("Please provide the path to your resume file (PDF or DOCX):")
    print("Example: ../data/Sneha_CV_India.pdf")
    print("\nOr press Enter to use default sample resume")
    
    file_path = input("\nFile path: ").strip()
    
    if not file_path:
        # Use sample data for demo
        print("\n⚠️  Using sample resume data for demonstration...")
        resume_data = {
            'email': 'gsneha61197@gmail.com',
            'phone': '+91 6361477695',
            'skills': ['python', 'pandas', 'numpy', 'pytorch', 'tensorflow',
                      'opencv', 'machine learning', 'deep learning', 
                      'computer vision', 'data analysis', 'sql'],
            'experience_years': 3.5,
            'education': [
                'M.Sc. in Embedded Systems from Albert Ludwig University',
                'Bachelor of Engineering in Electronics and Instrumentation'
            ],
            'raw_text': """
            Research assistant with expertise in data analysis and computer vision.
            Proficient in Python, deep learning frameworks, and image processing.
            Developed automated analysis pipelines and ML models. Strong background
            in embedded systems and data engineering.
            """
        }
    else:
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"\n❌ Error: File not found at {file_path}")
            return
        
        # Parse the resume
        print("\n📄 Parsing resume...")
        resume_data = parser.parse_resume(file_path)
        
        if 'error' in resume_data:
            print(f"\n❌ Error: {resume_data['error']}")
            return
    
    # Display resume summary
    print_resume_summary(resume_data)
    
    # Match with jobs
    print("\n🔍 Analyzing job matches...")
    # Ask user which jobs to use
    print("\n🔍 Which jobs would you like to match against?")
    print("  1. Sample jobs (5 demo jobs)")
    print("  2. Real scraped jobs (from job portals)")
    choice = input("\nEnter choice (1 or 2): ").strip()

    if choice == '2':
        all_matches = matcher.match_resume_to_jobs(resume_data, use_scraped=True)
    else:
        all_matches = matcher.match_resume_to_jobs(resume_data, use_scraped=False)




    
    # Display top 5 matches
    top_matches = all_matches.head(5)
    print_job_matches(top_matches)
    
    # Save results
    print_header("SAVING RESULTS")
    
    # Create output directory if it doesn't exist
    os.makedirs('../output', exist_ok=True)
    
    # Save detailed results
    all_matches.to_csv('../output/all_job_matches.csv', index=False)
    print("✅ All matches saved to: output/all_job_matches.csv")
    
    # Save resume data
    import json
    with open('../output/parsed_resume.json', 'w') as f:
        # Convert to JSON-serializable format
        resume_export = {k: v for k, v in resume_data.items() if k != 'raw_text'}
        json.dump(resume_export, f, indent=2)
    print("✅ Resume data saved to: output/parsed_resume.json")
    
    print_header("ANALYSIS COMPLETE")
    print("Thank you for using Resume-Job Matcher! 🎉")
    print("\nNext steps:")
    print("1. Check the output folder for detailed results")
    print("2. Review your skill matches")
    print("3. Consider adding missing skills for better matches")
    print("4. Apply to jobs with 70%+ match score!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Application interrupted by user")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        import traceback
        traceback.print_exc()