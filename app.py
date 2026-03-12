from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId
from adaptive_engine import update_ability, select_next_question
from ai_study_plan import generate_study_plan

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["adaptive_test"]

questions_collection = db["questions"]
sessions_collection = db["sessions"]


@app.route("/")
def home():
    return "Adaptive Test System Running"


# START TEST
@app.route("/start-test", methods=["GET"])
def start_test():

    session = {
        "ability": 0.5,
        "questions_answered": 0,
        "history": []
    }

    result = sessions_collection.insert_one(session)
    session_id = str(result.inserted_id)

    question = select_next_question(db, 0.5)

    if question:
        question["_id"] = str(question["_id"])

    return jsonify({
        "session_id": session_id,
        "ability": 0.5,
        "question": question
    })


# SUBMIT ANSWER
@app.route("/submit-answer", methods=["POST"])
def submit_answer():

    data = request.json

    session_id = data["session_id"]
    question_id = data["question_id"]
    user_answer = data["answer"]

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})
    question = questions_collection.find_one({"_id": ObjectId(question_id)})

    correct = user_answer == question["answer"]

    ability = update_ability(session["ability"], correct)

    new_count = session["questions_answered"] + 1

    sessions_collection.update_one(
        {"_id": ObjectId(session_id)},
        {
            "$set": {
                "ability": ability,
                "questions_answered": new_count
            },
            "$push": {
                "history": {
                    "question": question["question"],
                    "topic": question["topic"],
                    "difficulty": question["difficulty"],
                    "correct": correct
                }
            }
        }
    )

    # TEST COMPLETE
    if new_count >= 10:

        session = sessions_collection.find_one({"_id": ObjectId(session_id)})
        history = session["history"]

        study_plan = generate_study_plan(history)

        return jsonify({
            "test_complete": True,
            "final_ability": ability,
            "study_plan": study_plan
        })

    # NEXT QUESTION
    next_question = select_next_question(db, ability)

    if next_question:
        next_question["_id"] = str(next_question["_id"])

    return jsonify({
        "correct": correct,
        "ability": ability,
        "next_question": next_question
    })


# GET NEXT QUESTION
@app.route("/next-question", methods=["GET"])
def next_question():

    session_id = request.args.get("session_id")

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})

    question = select_next_question(db, session["ability"])

    if question:
        question["_id"] = str(question["_id"])

    return jsonify({
        "ability": session["ability"],
        "question": question
    })


if __name__ == "__main__":
    app.run(debug=True)