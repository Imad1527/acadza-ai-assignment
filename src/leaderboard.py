from src.loader import load_student_performance
from src.analyzer import analyze_student

students = load_student_performance()


def calculate_score(analysis):

    avg = analysis.get("average_score", 0)
    weak = len(analysis.get("weak_chapters", []))
    
    # scoring formula
    score = avg - (weak * 2)

    return round(score, 2)


def generate_leaderboard():

    leaderboard = []

    for student in students:

        student_id = student["student_id"]

        analysis = analyze_student(student_id)

        score = calculate_score(analysis)

        leaderboard.append({
            "student_id": student_id,
            "score": score,
            "strengths": analysis.get("strong_chapters"),
            "weakness": analysis.get("weak_chapters")
        })

    leaderboard = sorted(
        leaderboard,
        key=lambda x: x["score"],
        reverse=True
    )

    return leaderboard