from src.generator import generate_picking_power

questions = generate_picking_power()

for i, q in enumerate(questions, 1):
    print(i, q["qid"], q["difficulty"])