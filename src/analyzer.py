from src.loader import load_student_performance
import re

student_data = load_student_performance()


def normalize_marks(marks):
    
    if isinstance(marks, int):
        return marks
    
    if isinstance(marks, str):
        numbers = re.findall(r'\d+', marks)
        if numbers:
            return int(numbers[0])
    
    return 0

def analyze_student(student_id):
    
    student = None
    
    for s in student_data:
        if s["student_id"] == student_id:
            student = s
            break
    
    if not student:
        return {"error": "Student not found"}
    
    attempts = student.get("attempts", [])
    
    total_marks = 0
    total_attempts = len(attempts)
    
    chapter_stats = {}
    
    for attempt in attempts:
        
        marks = normalize_marks(attempt.get("marks"))
        total_marks += marks
        
        chapters = attempt.get("chapters", [])
        
        for chapter in chapters:
            
            if chapter not in chapter_stats:
                chapter_stats[chapter] = []
            
            chapter_stats[chapter].append(marks)
    
    # Calculate averages
    chapter_avg = {
        chapter: sum(scores)/len(scores)
        for chapter, scores in chapter_stats.items()
    }
    
    # Weak & strong chapters
    weak = [c for c, v in chapter_avg.items() if v < 40]
    strong = [c for c, v in chapter_avg.items() if v >= 60]
    
    avg_score = total_marks / total_attempts if total_attempts else 0
    
    return {
        "student_id": student_id,
        "average_score": avg_score,
        "weak_chapters": weak,
        "strong_chapters": strong,
        "chapter_performance": chapter_avg
    }