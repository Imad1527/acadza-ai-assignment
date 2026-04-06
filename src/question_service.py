from src.loader import load_questions

questions = load_questions()


def normalize_id(q):
    _id = q.get("_id")

    if isinstance(_id, dict):
        return _id.get("$oid")

    return _id


def get_question(question_id):

    for q in questions:

        # Match qid
        if q.get("qid") == question_id:
            return q

        # Match normalized _id
        if normalize_id(q) == question_id:
            return q

    return {"error": "Question not found"}