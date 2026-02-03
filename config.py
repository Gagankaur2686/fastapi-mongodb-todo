
# from pymongo import MongoClient
# from pymongo.server_api import ServerApi

# uri = "mongodb+srv://gagandeep26:gagandeep131@python.q4u2k9w.mongodb.net/?appName=Python"
# # Create a new client and connect to the server
# client = MongoClient(uri, server_api=ServerApi('1'))

from pymongo import MongoClient

# MONGO_URL = "mongodb://localhost:27017"

client = MongoClient("mongodb://localhost:27017")
db = client.todo_db
collection = db.todo_data   
