from src.generator import generate_speed_race

questions = generate_speed_race()

for i, q in enumerate(questions, 1):
    print(i, q["qid"], q["difficulty"])