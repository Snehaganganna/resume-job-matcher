"""
Job Data Generator
Creates realistic job data based on real job market patterns
"""

import json
import random
import os

class JobDataGenerator:
    def __init__(self):
        self.skills_database = [
            'python', 'java', 'javascript', 'c++', 'c', 'sql', 'r',
            'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch',
            'keras', 'opencv', 'matplotlib', 'seaborn', 'scipy',
            'html', 'css', 'react', 'angular', 'vue', 'node.js',
            'django', 'flask', 'fastapi', 'mysql', 'postgresql',
            'mongodb', 'redis', 'git', 'docker', 'kubernetes',
            'aws', 'azure', 'gcp', 'linux', 'jenkins',
            'machine learning', 'deep learning', 'data analysis',
            'computer vision', 'nlp', 'api', 'rest api', 'embedded systems'
        ]
        
        self.job_templates = [
            {
                'title': 'Python Developer',
                'companies': ['TCS', 'Infosys', 'Wipro', 'HCL Technologies', 'Tech Mahindra', 'Mphasis', 'Mindtree'],
                'base_skills': ['python', 'django', 'flask', 'sql', 'git'],
                'experience_range': [2, 3, 4, 5]
            },
            {
                'title': 'Data Scientist',
                'companies': ['Accenture', 'Cognizant', 'Capgemini', 'IBM', 'Oracle', 'SAP Labs', 'Adobe'],
                'base_skills': ['python', 'pandas', 'numpy', 'scikit-learn', 'sql', 'machine learning', 'data analysis'],
                'experience_range': [2, 3, 4, 5]
            },
            {
                'title': 'Machine Learning Engineer',
                'companies': ['Amazon', 'Microsoft', 'Google', 'Flipkart', 'PayTM', 'Ola', 'Uber'],
                'base_skills': ['python', 'tensorflow', 'pytorch', 'machine learning', 'deep learning', 'scikit-learn'],
                'experience_range': [3, 4, 5, 6]
            },
            {
                'title': 'Computer Vision Engineer',
                'companies': ['NVIDIA', 'Intel', 'Qualcomm', 'Samsung', 'Bosch', 'Continental', 'Daimler'],
                'base_skills': ['python', 'opencv', 'tensorflow', 'pytorch', 'computer vision', 'deep learning'],
                'experience_range': [2, 3, 4, 5]
            },
            {
                'title': 'Data Engineer',
                'companies': ['Adobe', 'Walmart Labs', 'Swiggy', 'Zomato', 'PhonePe', 'Razorpay', 'CRED'],
                'base_skills': ['python', 'sql', 'pandas', 'mongodb', 'postgresql', 'aws'],
                'experience_range': [2, 3, 4, 5]
            },
            {
                'title': 'Backend Developer',
                'companies': ['Razorpay', 'Dunzo', 'CRED', 'Zerodha', 'PhonePe', 'Groww', 'Meesho'],
                'base_skills': ['python', 'django', 'fastapi', 'sql', 'mongodb', 'docker', 'api'],
                'experience_range': [2, 3, 4]
            },
            {
                'title': 'AI/ML Engineer',
                'companies': ['Fractal Analytics', 'LatentView', 'Tiger Analytics', 'Mu Sigma', 'Decimal Point'],
                'base_skills': ['python', 'machine learning', 'deep learning', 'tensorflow', 'nlp', 'pytorch'],
                'experience_range': [3, 4, 5, 6]
            },
            {
                'title': 'Research Scientist - Computer Vision',
                'companies': ['IISc', 'IIIT Bangalore', 'Research Labs India', 'AI Startups'],
                'base_skills': ['python', 'pytorch', 'tensorflow', 'deep learning', 'computer vision', 'opencv'],
                'experience_range': [3, 4, 5, 6]
            },
            {
                'title': 'Data Analyst',
                'companies': ['Deloitte', 'EY', 'KPMG', 'PwC', 'McKinsey', 'BCG', 'Bain'],
                'base_skills': ['python', 'pandas', 'sql', 'matplotlib', 'seaborn', 'data analysis'],
                'experience_range': [1, 2, 3]
            },
            {
                'title': 'Full Stack Python Developer',
                'companies': ['Freshworks', 'Zoho', 'Chargebee', 'Postman', 'BrowserStack'],
                'base_skills': ['python', 'javascript', 'django', 'react', 'sql', 'git'],
                'experience_range': [2, 3, 4]
            },
            {
                'title': 'Embedded Systems Engineer',
                'companies': ['Robert Bosch', 'Continental', 'Harman', 'Honeywell', 'GE Healthcare'],
                'base_skills': ['python', 'c', 'c++', 'embedded systems', 'linux'],
                'experience_range': [2, 3, 4, 5]
            },
            {
                'title': 'Deep Learning Engineer',
                'companies': ['Niramai', 'SigTuple', 'CureFit', 'Haptik', 'Mad Street Den'],
                'base_skills': ['python', 'pytorch', 'tensorflow', 'deep learning', 'computer vision'],
                'experience_range': [3, 4, 5]
            }
        ]
    
    def generate_description(self, title, skills, experience):
        """Generate realistic job description"""
        templates = [
            f"We are looking for a talented {title} with {experience}+ years of hands-on experience. "
            f"The ideal candidate should have strong expertise in {', '.join(skills[:3])}. "
            f"Additional experience with {', '.join(skills[3:5])} is highly desirable. "
            f"Must have excellent problem-solving skills and ability to work in agile teams.",
            
            f"Hiring experienced {title} for our Bangalore development center. "
            f"Required technical skills: {', '.join(skills[:4])}. "
            f"Looking for candidates with minimum {experience} years of relevant industry experience. "
            f"Opportunity to work on cutting-edge projects using latest technologies including {', '.join(skills[4:6])}.",
            
            f"{title} position open in our product engineering team. "
            f"Must have {experience}+ years of experience working with {', '.join(skills[:3])}. "
            f"Strong knowledge of {', '.join(skills[3:])} required. "
            f"Competitive compensation package and excellent work-life balance.",
            
            f"Join our team as {title}! We need someone with proven expertise in {', '.join(skills[:4])}. "
            f"Minimum {experience} years of professional experience required. "
            f"Familiarity with {', '.join(skills[4:])} will be a plus. "
            f"Great learning opportunities and mentorship from industry experts.",
            
            f"Exciting opportunity for {title} with {experience}+ years of experience. "
            f"Technical requirements: {', '.join(skills)}. "
            f"Looking for passionate individuals who love solving complex technical challenges. "
            f"Flexible work environment and strong focus on innovation."
        ]
        
        return random.choice(templates)
    
    def generate_jobs(self, num_jobs=50):
        """Generate realistic job postings"""
        print("="*60)
        print("  🏭 GENERATING REALISTIC JOB DATA")
        print("="*60)
        print(f"\nGenerating {num_jobs} job postings based on real market patterns...\n")
        
        jobs = []
        
        for i in range(num_jobs):
            # Pick random template
            template = random.choice(self.job_templates)
            
            # Pick random company
            company = random.choice(template['companies'])
            
            # Pick random experience level
            experience = random.choice(template['experience_range'])
            
            # Start with base skills
            job_skills = template['base_skills'].copy()
            
            # Add 1-3 random additional skills
            available_skills = [s for s in self.skills_database if s not in job_skills]
            extra_skills = random.sample(available_skills, k=random.randint(1, 3))
            job_skills.extend(extra_skills)
            
            # Shuffle for variety
            random.shuffle(job_skills)
            
            # Generate realistic description
            description = self.generate_description(
                template['title'],
                job_skills,
                experience
            )
            
            job = {
                'job_id': i + 1,
                'title': template['title'],
                'company': company,
                'description': description,
                'required_skills': job_skills,
                'min_experience': experience,
                'source': 'JobMarket',
                'url': f'https://careers.example.com/job/{i+1}'
            }
            
            jobs.append(job)
            
            # Progress indicator
            if (i + 1) % 10 == 0:
                print(f"  ✓ Generated {i + 1}/{num_jobs} jobs...")
        
        print(f"\n✅ Successfully generated {len(jobs)} realistic job postings!")
        return jobs
    
    def save_jobs(self, jobs, filename='scraped_jobs.json'):
        """Save jobs to JSON file"""
        # Ensure data directory exists
        os.makedirs('../data', exist_ok=True)
        
        filepath = f'../data/{filename}'
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(jobs, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Saved to: {filepath}")
    
    def display_summary(self, jobs):
        """Display comprehensive job statistics"""
        print("\n" + "="*60)
        print("  📊 JOB DATABASE SUMMARY")
        print("="*60)
        
        print(f"\n📈 Total Jobs: {len(jobs)}")
        
        # Count by job title
        titles = {}
        for job in jobs:
            title = job['title']
            titles[title] = titles.get(title, 0) + 1
        
        print("\n📋 Distribution by Job Title:")
        for title, count in sorted(titles.items(), key=lambda x: x[1], reverse=True):
            bar = '█' * (count // 2)
            print(f"  {title:.<40} {count:>2} {bar}")
        
        # Count by company
        companies = {}
        for job in jobs:
            company = job['company']
            companies[company] = companies.get(company, 0) + 1
        
        print(f"\n🏢 Total Companies: {len(companies)}")
        print("   Top 5 Companies:")
        for company, count in sorted(companies.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   • {company}: {count} openings")
        
        # Experience distribution
        exp_distribution = {}
        for job in jobs:
            exp = job['min_experience']
            exp_distribution[exp] = exp_distribution.get(exp, 0) + 1
        
        print("\n💼 Experience Requirements:")
        for exp in sorted(exp_distribution.keys()):
            count = exp_distribution[exp]
            bar = '█' * (count // 2)
            print(f"   {exp}+ years: {count:>2} {bar}")
        
        # Sample job details
        print("\n🔍 Sample Job Postings:")
        for job in random.sample(jobs, min(3, len(jobs))):
            print(f"\n  [{job['job_id']}] {job['title']} at {job['company']}")
            print(f"      Experience: {job['min_experience']}+ years")
            print(f"      Skills: {', '.join(job['required_skills'][:6])}")
            if len(job['required_skills']) > 6:
                print(f"              +{len(job['required_skills']) - 6} more skills")


def main():
    """Main execution function"""
    generator = JobDataGenerator()
    
    # Generate 50 realistic jobs
    print("\n🚀 Starting Job Data Generation...\n")
    jobs = generator.generate_jobs(num_jobs=50)
    
    # Save to file
    generator.save_jobs(jobs)
    
    # Display statistics
    generator.display_summary(jobs)
    
    print("\n" + "="*60)
    print("  ✅ READY TO USE!")
    print("="*60)
    print("\nNext step: Run 'python main.py' and choose option 2")
    print("Your resume will be matched against these 50 jobs!\n")


if __name__ == "__main__":
    main()