from src.generator import generate_practice_test

test = generate_practice_test(subject="Physics", difficulty=3, num_questions=5)

for i, q in enumerate(test, 1):
    print(f"\nQuestion {i}:")
    print(q["qid"])