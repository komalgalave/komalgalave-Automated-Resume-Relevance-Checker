import random
import re
from typing import List, Dict, Tuple

class FakeAIAnalyzer:
    """Simulated AI analyzer for demonstration purposes"""
    
    def __init__(self):
        self.skill_databases = {
            "Software Engineer": {
                "required": ["Python", "JavaScript", "Git", "SQL", "API", "Testing"],
                "preferred": ["React", "Node.js", "Docker", "AWS", "MongoDB", "TypeScript"],
                "advanced": ["Kubernetes", "GraphQL", "Microservices", "Redis", "CI/CD"]
            },
            "Data Scientist": {
                "required": ["Python", "SQL", "Statistics", "Machine Learning", "Pandas"],
                "preferred": ["TensorFlow", "PyTorch", "Jupyter", "R", "Tableau"],
                "advanced": ["MLOps", "Apache Spark", "Deep Learning", "NLP", "Computer Vision"]
            },
            "Product Manager": {
                "required": ["Product Strategy", "Roadmapping", "Stakeholder Management"],
                "preferred": ["Jira", "Analytics", "User Research", "A/B Testing"],
                "advanced": ["Growth Hacking", "Data Analysis", "UX Design", "Agile"]
            }
        }
    
    def analyze_resume_relevance(self, resume_text: str, jd_text: str, job_role: str) -> Dict:
        """Simulate AI analysis of resume relevance"""
        
        # Generate base score with some randomness
        base_score = random.randint(45, 95)
        
        # Simulate keyword matching
        found_keywords = self._simulate_keyword_extraction(resume_text, job_role)
        missing_skills = self._generate_missing_skills(job_role, found_keywords)
        
        # Adjust score based on found keywords
        keyword_boost = min(len(found_keywords) * 3, 15)
        final_score = min(base_score + keyword_boost, 100)
        
        # Generate verdict
        if final_score >= 80:
            verdict = "High"
        elif final_score >= 60:
            verdict = "Medium"
        else:
            verdict = "Low"
        
        # Generate improvements
        improvements = self._generate_improvements(missing_skills, final_score)
        
        return {
            'score': final_score,
            'verdict': verdict,
            'found_keywords': found_keywords,
            'missing_skills': missing_skills,
            'improvements': improvements,
            'keyword_analysis': self._analyze_keyword_density(resume_text, jd_text),
            'ats_score': random.randint(70, 95)
        }
    
    def _simulate_keyword_extraction(self, resume_text: str, job_role: str) -> List[str]:
        """Simulate keyword extraction from resume"""
        skills = self.skill_databases.get(job_role, self.skill_databases["Software Engineer"])
        all_skills = skills["required"] + skills["preferred"] + skills["advanced"]
        
        # Randomly select skills that would be "found" in the resume
        found_count = random.randint(3, min(8, len(all_skills)))
        return random.sample(all_skills, found_count)
    
    def _generate_missing_skills(self, job_role: str, found_keywords: List[str]) -> List[str]:
        """Generate missing skills based on job role"""
        skills = self.skill_databases.get(job_role, self.skill_databases["Software Engineer"])
        all_skills = skills["required"] + skills["preferred"]
        
        # Find skills not in found keywords
        missing = [skill for skill in all_skills if skill not in found_keywords]
        
        # Return 2-5 missing skills
        return random.sample(missing, min(random.randint(2, 5), len(missing)))
    
    def _generate_improvements(self, missing_skills: List[str], score: int) -> List[str]:
        """Generate improvement suggestions"""
        base_improvements = [
            "Add more quantified achievements (e.g., 'Increased efficiency by 25%')",
            "Include relevant certifications for the target role",
            "Optimize resume format for ATS compatibility",
            "Add links to portfolio, GitHub, or relevant work samples",
            "Strengthen the summary section with role-specific keywords",
            "Include more specific project descriptions with technologies used",
            "Add soft skills with concrete examples",
            "Use action verbs to describe accomplishments"
        ]
        
        skill_improvements = [f"Consider gaining experience with {skill}" for skill in missing_skills[:3]]
        
        all_improvements = base_improvements + skill_improvements
        improvement_count = 6 if score < 60 else 4 if score < 80 else 3
        
        return random.sample(all_improvements, min(improvement_count, len(all_improvements)))
    
    def _analyze_keyword_density(self, resume_text: str, jd_text: str) -> Dict:
        """Simulate keyword density analysis"""
        return {
            'keyword_match_rate': random.uniform(0.3, 0.8),
            'keyword_density': random.uniform(0.02, 0.06),
            'top_matched_keywords': ["Python", "JavaScript", "API", "SQL"],
            'recommendations': "Increase keyword density by 15% for better ATS optimization"
        }