from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["adaptive_test"]

questions = [

{
"question":"What is 2 + 2?",
"options":["1","2","3","4"],
"correct_answer":"4",
"difficulty":0.1,
"topic":"Arithmetic",
"tags":["addition"]
},

{
"question":"What is 5 × 6?",
"options":["11","30","60","25"],
"correct_answer":"30",
"difficulty":0.2,
"topic":"Arithmetic",
"tags":["multiplication"]
},

{
"question":"What is 9 + 10?",
"options":["17","18","19","20"],
"correct_answer":"19",
"difficulty":0.2,
"topic":"Arithmetic",
"tags":["addition"]
},

{
"question":"What is √64?",
"options":["6","7","8","9"],
"correct_answer":"8",
"difficulty":0.3,
"topic":"Algebra",
"tags":["square-root"]
},

{
"question":"Solve: 2x = 10",
"options":["2","3","5","8"],
"correct_answer":"5",
"difficulty":0.4,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"Solve: x + 7 = 12",
"options":["3","4","5","6"],
"correct_answer":"5",
"difficulty":0.4,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"What is 12²?",
"options":["124","144","164","154"],
"correct_answer":"144",
"difficulty":0.5,
"topic":"Arithmetic",
"tags":["square"]
},

{
"question":"What is 15% of 200?",
"options":["20","25","30","35"],
"correct_answer":"30",
"difficulty":0.6,
"topic":"Arithmetic",
"tags":["percentage"]
},

{
"question":"Solve: 3x + 2 = 11",
"options":["2","3","4","5"],
"correct_answer":"3",
"difficulty":0.6,
"topic":"Algebra",
"tags":["linear-equation"]
},

{
"question":"What is 9³?",
"options":["729","81","512","243"],
"correct_answer":"729",
"difficulty":0.7,
"topic":"Arithmetic",
"tags":["power"]
},

{
"question":"If x² = 49, x = ?",
"options":["6","7","8","9"],
"correct_answer":"7",
"difficulty":0.7,
"topic":"Algebra",
"tags":["square"]
},

{
"question":"Solve: 4x - 8 = 0",
"options":["1","2","3","4"],
"correct_answer":"2",
"difficulty":0.7,
"topic":"Algebra",
"tags":["equation"]
},

{
"question":"What is log10(100)?",
"options":["1","2","10","100"],
"correct_answer":"2",
"difficulty":0.8,
"topic":"Algebra",
"tags":["log"]
},

{
"question":"Solve: x² + 1 = 10",
"options":["2","3","4","5"],
"correct_answer":"3",
"difficulty":0.8,
"topic":"Algebra",
"tags":["quadratic"]
},

{
"question":"Derivative of x²?",
"options":["2x","x","x²","3x"],
"correct_answer":"2x",
"difficulty":0.9,
"topic":"Calculus",
"tags":["derivative"]
},

{
"question":"Integral of 1 dx?",
"options":["x","1","x²","2x"],
"correct_answer":"x",
"difficulty":0.9,
"topic":"Calculus",
"tags":["integral"]
},

{
"question":"Derivative of sin(x)?",
"options":["cos(x)","sin(x)","tan(x)","-cos(x)"],
"correct_answer":"cos(x)",
"difficulty":1.0,
"topic":"Calculus",
"tags":["trigonometry"]
},

{
"question":"Integral of x dx?",
"options":["x²/2","x","2x","x³"],
"correct_answer":"x²/2",
"difficulty":1.0,
"topic":"Calculus",
"tags":["integral"]
}

]

db.questions.insert_many(questions)

print("Questions inserted successfully")