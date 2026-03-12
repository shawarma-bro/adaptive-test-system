class Question:
    def __init__(self, question, difficulty, topic, options, correct_answer):
        self.question = question
        self.difficulty = difficulty
        self.topic = topic
        self.options = options
        self.correct_answer = correct_answer

    def to_dict(self):
        return {
            "question": self.question,
            "difficulty": self.difficulty,
            "topic": self.topic,
            "options": self.options,
            "correct_answer": self.correct_answer
        }