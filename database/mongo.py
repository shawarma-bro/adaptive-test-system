from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create database
db = client["adaptive_test_db"]

# Collections
questions_collection = db["questions"]
sessions_collection = db["sessions"]