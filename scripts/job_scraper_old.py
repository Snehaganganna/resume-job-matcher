"""
Job Scraper Module
Scrapes real job postings from job portals
"""
import certifi
import ssl

import requests
from bs4 import BeautifulSoup
import json
import time
import re
from typing import List, Dict


# Configure SSL to use certifi certificates
ssl_context = ssl.create_default_context(cafile=certifi.where())


class JobScraper:
    def __init__(self):
        """Initialize the job scraper"""
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Skills database (same as resume_parser)
        self.skills_database = [
            'python', 'java', 'javascript', 'c++', 'c', 'sql', 'r',
            'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch',
            'keras', 'opencv', 'matplotlib', 'seaborn', 'scipy',
            'html', 'css', 'react', 'angular', 'vue', 'node.js',
            'django', 'flask', 'fastapi', 'mysql', 'postgresql',
            'mongodb', 'git', 'docker', 'kubernetes', 'aws', 'azure',
            'machine learning', 'deep learning', 'data analysis',
            'computer vision', 'nlp', 'api', 'rest api'
        ]
    
    def scrape_timesjobs(self, skill, num_pages=2):
        """
        Scrape jobs from TimesJobs (India) - Easy to scrape, no blocking
        """
        print(f"\n🔍 Scraping TimesJobs for '{skill}'...")
        jobs = []
        
        try:
            url = f'https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&txtKeywords={skill}&txtLocation='
            
            response = requests.get(url, headers=self.headers, timeout=10, verify=certifi.where())
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Find job listings
            job_listings = soup.find_all('li', class_='clearfix job-bx wht-shd-bx')
            
            for idx, job in enumerate(job_listings[:15]):  # Get first 15 jobs
                try:
                    # Extract job details
                    company_tag = job.find('h3', class_='joblist-comp-name')
                    company = company_tag.text.strip() if company_tag else 'Unknown Company'
                    
                    title_tag = job.find('h2')
                    if title_tag and title_tag.find('a'):
                        title = title_tag.find('a').text.strip()
                        job_url = title_tag.find('a')['href']
                    else:
                        title = 'Unknown Title'
                        job_url = ''
                    
                    # Experience
                    exp_tag = job.find('li')
                    experience = exp_tag.text.strip() if exp_tag else '0 years'
                    
                    # Skills
                    skills_tag = job.find('span', class_='srp-skills')
                    skills_text = skills_tag.text.strip() if skills_tag else ''
                    
                    # Description (combine available text)
                    desc_tag = job.find('ul', class_='list-job-dtl clearfix')
                    description = desc_tag.text.strip() if desc_tag else ''
                    
                    full_description = f"{title}. {skills_text}. {description}. {experience}"
                    
                    jobs.append({
                        'job_id': len(jobs) + 1,
                        'title': title,
                        'company': company,
                        'description': full_description,
                        'experience': experience,
                        'source': 'TimesJobs',
                        'url': job_url
                    })
                    
                    print(f"  ✓ Scraped: {title} at {company}")
                    
                except Exception as e:
                    print(f"  ✗ Error parsing job: {e}")
                    continue
            
            print(f"✅ Found {len(jobs)} jobs from TimesJobs")
            time.sleep(2)  # Be polite to the server
            
        except Exception as e:
            print(f"❌ Error scraping TimesJobs: {e}")
        
        return jobs
    
    def scrape_indeed_india(self, job_title, location='bangalore', num_jobs=10):
        """
        Scrape jobs from Indeed India
        """
        print(f"\n🔍 Scraping Indeed for '{job_title}' in {location}...")
        jobs = []
        
        try:
            # Indeed India URL
            url = f"https://in.indeed.com/jobs?q={job_title.replace(' ', '+')}&l={location}"
            
            response = requests.get(url, headers=self.headers, timeout=10, verify=certifi.where())
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Find job cards (Indeed's structure)
            job_cards = soup.find_all('div', class_='job_seen_beacon')
            
            for job in job_cards[:num_jobs]:
                try:
                    # Title
                    title_tag = job.find('h2', class_='jobTitle')
                    if title_tag and title_tag.find('span'):
                        title = title_tag.find('span').text.strip()
                    else:
                        continue
                    
                    # Company
                    company_tag = job.find('span', {'data-testid': 'company-name'})
                    company = company_tag.text.strip() if company_tag else 'Unknown'
                    
                    # Description snippet
                    desc_tag = job.find('div', class_='job-snippet')
                    description = desc_tag.text.strip() if desc_tag else ''
                    
                    # Location
                    loc_tag = job.find('div', {'data-testid': 'text-location'})
                    job_location = loc_tag.text.strip() if loc_tag else location
                    
                    full_description = f"{title}. {description}. Location: {job_location}"
                    
                    jobs.append({
                        'job_id': len(jobs) + 1,
                        'title': title,
                        'company': company,
                        'description': full_description,
                        'experience': '0 years',  # Indeed doesn't always show this
                        'source': 'Indeed',
                        'url': 'https://in.indeed.com'
                    })
                    
                    print(f"  ✓ Scraped: {title} at {company}")
                    
                except Exception as e:
                    print(f"  ✗ Error parsing job: {e}")
                    continue
            
            print(f"✅ Found {len(jobs)} jobs from Indeed")
            time.sleep(2)
            
        except Exception as e:
            print(f"❌ Error scraping Indeed: {e}")
        
        return jobs
    
    def extract_skills_from_description(self, description):
        """
        Extract skills from job description
        """
        description_lower = description.lower()
        found_skills = []
        
        for skill in self.skills_database:
            # Use word boundaries to match whole words
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, description_lower):
                found_skills.append(skill)
        
        return list(set(found_skills))  # Remove duplicates
    
    def extract_experience_requirement(self, text):
        """
        Extract years of experience from text
        """
        # Patterns to match experience
        patterns = [
            r'(\d+)[\s-]*(?:\+)?[\s]*(?:to|-)[\s]*(\d+)?[\s]*(?:years?|yrs?)',
            r'(\d+)[\s]*\+?[\s]*(?:years?|yrs?)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text.lower())
            if match:
                return int(match.group(1))
        
        return 0
    
    def process_jobs(self, jobs):
        """
        Process scraped jobs to match JobMatcher format
        """
        print("\n⚙️  Processing jobs...")
        processed_jobs = []
        
        for job in jobs:
            # Extract skills and experience
            required_skills = self.extract_skills_from_description(job['description'])
            min_experience = self.extract_experience_requirement(
                job.get('experience', '') + ' ' + job['description']
            )
            
            processed_jobs.append({
                'job_id': job['job_id'],
                'title': job['title'],
                'company': job['company'],
                'description': job['description'],
                'required_skills': required_skills,
                'min_experience': min_experience,
                'source': job.get('source', 'Unknown'),
                'url': job.get('url', '')
            })
        
        print(f"✅ Processed {len(processed_jobs)} jobs")
        return processed_jobs
    
    def save_jobs(self, jobs, filename='scraped_jobs.json'):
        """
        Save jobs to JSON file
        """
        import os
        
        # Ensure data directory exists
        os.makedirs('../data', exist_ok=True)
        
        filepath = f'../data/{filename}'
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(jobs, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Saved {len(jobs)} jobs to: {filepath}")
    
    def load_jobs(self, filename='scraped_jobs.json'):
        """
        Load previously scraped jobs
        """
        try:
            with open(f'../data/{filename}', 'r', encoding='utf-8') as f:
                jobs = json.load(f)
            print(f"✅ Loaded {len(jobs)} jobs from {filename}")
            return jobs
        except FileNotFoundError:
            print(f"❌ File {filename} not found")
            return []
    
    def scrape_all(self, search_terms, location='bangalore'):
        """
        Main function to scrape from multiple sources
        """
        all_jobs = []
        
        print("="*60)
        print("  🚀 STARTING JOB SCRAPING")
        print("="*60)
        
        # Scrape from TimesJobs
        for term in search_terms:
            timesjobs = self.scrape_timesjobs(term)
            all_jobs.extend(timesjobs)
            time.sleep(3)  # Delay between searches
        
        # Scrape from Indeed
        for term in search_terms:
            indeed_jobs = self.scrape_indeed_india(term, location)
            all_jobs.extend(indeed_jobs)
            time.sleep(3)
        
        print("\n" + "="*60)
        print(f"  ✅ TOTAL JOBS SCRAPED: {len(all_jobs)}")
        print("="*60)
        
        return all_jobs


# Main execution
if __name__ == "__main__":
    scraper = JobScraper()
    
    # Define search terms based on your skills
    search_terms = ['python developer', 'data scientist', 'machine learning engineer']
    location = 'bangalore'
    
    # Scrape jobs
    raw_jobs = scraper.scrape_all(search_terms, location)
    
    # Process jobs
    processed_jobs = scraper.process_jobs(raw_jobs)
    
    # Save to file
    scraper.save_jobs(processed_jobs)
    
    # Display summary
    print("\n📊 JOB SCRAPING SUMMARY:")
    print(f"   Total jobs: {len(processed_jobs)}")
    
    if processed_jobs:
        print("\n📋 Sample Jobs:")
        for job in processed_jobs[:3]:
            print(f"\n  🏢 {job['company']}")
            print(f"     Title: {job['title']}")
            print(f"     Skills: {', '.join(job['required_skills'][:5]) if job['required_skills'] else 'None detected'}")
            print(f"     Experience: {job['min_experience']}+ years")
            print(f"     Source: {job['source']}")