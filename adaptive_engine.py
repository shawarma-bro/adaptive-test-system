import random

def update_ability(current_ability, correct):

    if correct:
        current_ability += 0.1
    else:
        current_ability -= 0.1

    current_ability = max(0.1, min(1.0, current_ability))

    return round(current_ability, 2)


def select_next_question(db, ability):

    questions = list(db["questions"].find())

    if not questions:
        return None

    questions.sort(key=lambda q: abs(q["difficulty"] - ability))

    top_questions = questions[:5]

    return random.choice(top_questions)