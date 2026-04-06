import os
import json

from src.loader import load_student_performance
from src.analyzer import analyze_student
from src.recommender import recommend

students = load_student_performance()

OUTPUT_DIR = "sample_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


for student in students:

    student_id = student["student_id"]

    analysis = analyze_student(student_id)
    recommendation = recommend(student_id)

    output = {
        "student_id": student_id,
        "analysis": analysis,
        "recommendation": recommendation
    }

    file_path = os.path.join(OUTPUT_DIR, f"{student_id}.json")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

print("Sample outputs generated successfully!")