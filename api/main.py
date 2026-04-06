from fastapi import FastAPI
from enum import Enum
from src.generator import generate_test
from src.planner import generate_revision_plan
from src.analyzer import analyze_student
from src.recommender import recommend
from src.question_service import get_question
from src.leaderboard import generate_leaderboard

app = FastAPI(
    title="Dost AI Test Generator",
    description="Adaptive Test Generator for Students",
    version="1.0.0"
)


# Dropdown for Mode
class Mode(str, Enum):
    practiceTest = "practiceTest"
    practiceAssignment = "practiceAssignment"
    speedRace = "speedRace"
    pickingPower = "pickingPower"


# Dropdown for Subject
class Subject(str, Enum):
    Physics = "Physics"
    Chemistry = "Chemistry"
    Mathematics = "Mathematics"


# Dropdown for Difficulty
class Difficulty(int, Enum):
    easy = 1
    medium = 2
    hard = 3


@app.get("/")
def home():
    return {"message": "Dost AI Test Generator API"}


@app.get("/generate")
def generate(
    mode: Mode,
    subject: Subject = Subject.Physics,
    difficulty: Difficulty = None,
    num_questions: int = 10
):
    
    questions = generate_test(
        mode=mode,
        subject=subject,
        difficulty=difficulty,
        num_questions=num_questions
    )
    
    return {
        "mode": mode,
        "subject": subject,
        "difficulty": difficulty,
        "num_questions": num_questions,
        "questions": questions
    }


@app.get("/revision")
def revision():
    
    plan = generate_revision_plan()
    
    return {
        "revision_plan": plan
    }

@app.post("/analyze/{student_id}")
def analyze(student_id: str):
    
    result = analyze_student(student_id)
    
    return {
        "status": "success",
        "analysis": result
    }

@app.post("/recommend/{student_id}")
def recommend_student(student_id: str):
    
    result = recommend(student_id)
    
    return {
        "status": "success",
        "recommendation": result
    }

@app.get("/question/{question_id}")
def question(question_id: str):
    
    result = get_question(question_id)
    
    return {
        "status": "success",
        "question": result
    }

@app.get("/leaderboard")
def leaderboard():

    result = generate_leaderboard()

    return {
        "status": "success",
        "leaderboard": result
    }