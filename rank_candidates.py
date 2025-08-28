# rank_candidates.py
import json

def rank_candidates(candidates, job_skills):
    ranked = []
    for cand in candidates:
        match_count = sum(1 for skill in job_skills if skill in cand["skills"])
        ranked.append({
            "name": cand["name"],
            "match_count": match_count,
            "skills": cand["skills"]
        })
    
    ranked.sort(key=lambda x: x["match_count"], reverse=True)
    return ranked

# Example job skills (you can change this!)
job_skills = ["Python", "AI", "Machine Learning", "Data Science"]
