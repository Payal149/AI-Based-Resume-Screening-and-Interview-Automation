# schedule_interview.py
import datetime

def schedule_interview(candidate_name, job_title, date=None):
    if date is None:
        date = datetime.datetime.now().strftime("%Y-%m-%d")
    
    print(f"✅ Interview scheduled for {candidate_name} on {date} for {job_title}!")
    return f"Interview scheduled for {candidate_name} on {date}"
