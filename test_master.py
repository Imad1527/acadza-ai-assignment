from src.generator import generate_test

questions = generate_test("speedRace")

for q in questions:
    print(q["qid"])