class Session:
    def __init__(self, session_id, ability_score=0.5):
        self.session_id = session_id
        self.ability_score = ability_score
        self.questions_answered = []
        self.correct = 0
        self.incorrect = 0

    def to_dict(self):
        return {
            "session_id": self.session_id,
            "ability_score": self.ability_score,
            "questions_answered": self.questions_answered,
            "correct": self.correct,
            "incorrect": self.incorrect
        }