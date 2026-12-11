from pymongo import MongoClient
from .config import settings
client = MongoClient(settings.mongodb_url, serverSelectionTimeoutMS=3000)
db = client[settings.database_name]
users = db.users
resumes = db.resumes
cover_letters = db.cover_letters
resume_analyses = db.resume_analyses
try:
    users.create_index("email", unique=True)
    resumes.create_index([("user_id", 1), ("updated_at", -1)])
    cover_letters.create_index([("user_id", 1), ("created_at", -1)])
    resume_analyses.create_index([("user_id", 1), ("created_at", -1)])
except Exception:
    pass
