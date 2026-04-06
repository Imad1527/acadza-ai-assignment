from src.filters import filter_by_subject, filter_by_type
from src.loader import load_config
import random

config = load_config()


def generate_practice_test(subject="Physics", difficulty=None, num_questions=10):
    
    # Step 1: Get questions by subject
    questions = filter_by_subject(subject)
    
    # Step 2: Filter by difficulty if provided
    if difficulty:
        questions = [q for q in questions if q.get("difficulty") == difficulty]
    
    # Step 3: Shuffle questions
    random.shuffle(questions)
    
    # Step 4: Pick required number
    selected_questions = questions[:num_questions]
    
    return selected_questions


def generate_practice_assignment(difficulty=None):
    
    # Extract type split properly
    assignment_config = config["practiceAssignment"]["params"]["type_split"]["default"]
    
    final_questions = []
    
    # mapping config names to dataset names
    type_mapping = {
        "scq": "scq",
        "mcq": "mcq",
        "integer": "integerQuestion"
    }
    
    for qtype, count in assignment_config.items():
        
        mapped_type = type_mapping.get(qtype)
        
        questions = filter_by_type(mapped_type)
        
        # Filter by difficulty if provided
        if difficulty:
            questions = [q for q in questions if q.get("difficulty") == difficulty]
        
        random.shuffle(questions)
        
        selected = questions[:count]
        
        final_questions.extend(selected)
    
    # Shuffle final assignment
    random.shuffle(final_questions)
    
    return final_questions


def generate_speed_race(subject="Physics", num_questions=10):
    
    questions = filter_by_subject(subject)
    
    # Handle missing difficulty safely
    questions = sorted(
        questions,
        key=lambda x: x.get("difficulty") if isinstance(x.get("difficulty"), int) else 3
    )
    
    selected = questions[:num_questions]
    
    random.shuffle(selected)
    
    return selected


def generate_picking_power(subject="Physics", num_questions=10):
    
    questions = filter_by_subject(subject)
    
    # Pick medium difficulty questions
    medium_questions = [
        q for q in questions
        if isinstance(q.get("difficulty"), int) and q.get("difficulty") in [2, 3]
    ]
    
    # fallback if not enough medium questions
    if len(medium_questions) < num_questions:
        medium_questions = questions
    
    random.shuffle(medium_questions)
    
    selected = medium_questions[:num_questions]
    
    return selected

def generate_test(mode, subject="Physics", difficulty=None, num_questions=10):
    
    if mode == "practiceTest":
        return generate_practice_test(subject, difficulty, num_questions)
    
    elif mode == "practiceAssignment":
        return generate_practice_assignment(difficulty)
    
    elif mode == "speedRace":
        return generate_speed_race(subject, num_questions)
    
    elif mode == "pickingPower":
        return generate_picking_power(subject, num_questions)
    
    else:
        raise ValueError("Invalid mode")