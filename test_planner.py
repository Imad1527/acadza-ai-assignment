from src.planner import generate_revision_plan

plan = generate_revision_plan()

for day, topics in plan.items():
    print(day, ":", topics)