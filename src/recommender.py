from src.analyzer import analyze_student
from src.generator import generate_test


def recommend(student_id):
    
    analysis = analyze_student(student_id)
    
    weak = analysis.get("weak_chapters", [])
    strong = analysis.get("strong_chapters", [])
    
    steps = []
    
    # Step 1: Revision for weak topics
    if weak:
        steps.append({
            "step": 1,
            "dost": "revision",
            "chapters": weak,
            "reason": "Weak chapters need revision first",
            "message": "Let's revise weak areas first"
        })
    
    # Step 2: Practice assignment
    steps.append({
        "step": 2,
        "dost": "practiceAssignment",
        "chapters": weak[:2],
        "reason": "Practice weak chapters",
        "questions": generate_test("practiceAssignment")[:10],
        "message": "Practice weak topics"
    })
    
    # Step 3: Speed race
    steps.append({
        "step": 3,
        "dost": "speedRace",
        "reason": "Improve speed",
        "questions": generate_test("speedRace"),
        "message": "Improve solving speed"
    })
    
    return {
        "student_id": student_id,
        "recommendation": steps
    }