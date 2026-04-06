from src.loader import load_questions

questions = load_questions()


def filter_by_subject(subject):
    return [q for q in questions if q.get("subject") == subject]


def filter_by_difficulty(difficulty):
    return [q for q in questions if q.get("difficulty") == difficulty]


def filter_by_topic(topic):
    return [q for q in questions if q.get("topic") == topic]


def filter_by_type(question_type):
    return [q for q in questions if q.get("questionType") == question_type]