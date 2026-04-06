from src.generator import generate_practice_assignment

assignment = generate_practice_assignment()

for i, q in enumerate(assignment, 1):
    print(f"Question {i}: {q['qid']} ({q['questionType']})")