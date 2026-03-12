AI Driven Adaptive Test System

Overview
This project implements a simple AI driven adaptive testing system using Python, Flask, and MongoDB. The system dynamically adjusts question difficulty based on the user's performance and generates a personalized study plan.

Features
- Adaptive question selection
- Ability score update after each question
- MongoDB question storage
- REST APIs for test flow
- AI based study plan generation

Tech Stack
Python
Flask
MongoDB

APIs

1. Start Test
GET /start-test

2. Submit Answer
POST /submit-answer

3. Next Question
GET /next-question

Adaptive Algorithm
Initial ability = 0.5

Correct answer → ability +0.1  
Wrong answer → ability -0.1

Ability range is limited between 0.1 and 1.0.

Study Plan
After completing 10 questions the system analyzes weak topics and generates a study plan.

How to Run

1. Start MongoDB
2. Insert questions into the database
3. Run the server

python app.py

4. Run the tester

python auto_test.py