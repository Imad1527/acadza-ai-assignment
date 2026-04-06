import json
import os

DATA_FOLDER = os.path.join(os.path.dirname(__file__), "..", "data")


def load_json(file_name):
    file_path = os.path.join(DATA_FOLDER, file_name)
    
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_questions():
    return load_json("question_bank.json")


def load_config():
    return load_json("dost_config.json")


def load_student_performance():
    return load_json("student_performance.json")