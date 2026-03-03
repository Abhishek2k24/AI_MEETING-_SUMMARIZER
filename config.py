import os

class Config:
    SECRET_KEY = "supersecretkey"
    MONGO_URI = "mongodb://localhost:27017/"
    DATABASE_NAME = "ai_meeting_platform"
    UPLOAD_FOLDER = "uploads/audio_files"
    SUMMARY_FOLDER = "uploads/summaries"