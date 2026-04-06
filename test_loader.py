from src.loader import load_questions, load_config, load_student_performance

questions = load_questions()
config = load_config()
student = load_student_performance()

print("Questions Loaded:", len(questions))
print("Config Loaded:", config.keys())
print("Student Data Loaded:", student)