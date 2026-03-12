import requests
import random

BASE_URL = "http://127.0.0.1:5000"

response = requests.get(f"{BASE_URL}/start-test").json()

session_id = response["session_id"]
question = response["question"]

print("Test Started")
print("Session:", session_id)

for i in range(10):

    print("\nQuestion:", question["question"])

    answer = random.choice(question["options"])

    payload = {
        "session_id": session_id,
        "question_id": question["_id"],
        "answer": answer
    }

    response = requests.post(f"{BASE_URL}/submit-answer", json=payload).json()

    if response.get("test_complete"):
        print("\nTEST COMPLETE")
        print("Final Ability:", response["final_ability"])
        print("Study Plan:", response["study_plan"])
        break

    print("Correct:", response["correct"])
    print("Ability:", response["ability"])

    question = response["next_question"]