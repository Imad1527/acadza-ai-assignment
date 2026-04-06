from src.loader import load_student_performance, load_config
import random

student_data = load_student_performance()
config = load_config()

def get_weak_topics():
    
    weak_topics = []
    
    for student in student_data:
        attempts = student.get("attempts", [])
        
        for attempt in attempts:
            
            marks = attempt.get("marks")
            chapters = attempt.get("chapters", [])
            
            # Convert marks to number
            score = 0
            
            if isinstance(marks, int):
                score = marks
            
            elif isinstance(marks, str):
                # extract number from string
                import re
                numbers = re.findall(r'\d+', marks)
                if numbers:
                    score = int(numbers[0])
            
            # consider weak if marks < 40
            if score < 40:
                weak_topics.extend(chapters)
    
    # remove duplicates
    weak_topics = list(set(weak_topics))
    
    return weak_topics

def generate_revision_plan():
    
    weak_topics = get_weak_topics()
    
    revision_config = config["revision"]["params"]
    
    days = revision_config["alloted_days"]["default"]
    
    plan = {}
    
    random.shuffle(weak_topics)
    
    topics_per_day = max(1, len(weak_topics) // days)
    
    for day in range(days):
        
        start = day * topics_per_day
        end = start + topics_per_day
        
        plan[f"Day {day+1}"] = weak_topics[start:end]
    
    return plan