from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# MongoDB Connection
MONGO_URI = os.getenv("MONGODB_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

# Create Client
client = AsyncIOMotorClient(MONGO_URI)

# Select Database
db = client[DATABASE_NAME]


# Collections

user_collection = db["users"]
job_collection = db["jobs"]
candidate_collection = db["candidates"]
resume_collection = db["resumes"]
parsed_resume_collection = db["parsed_resume_data"]
screening_result_collection = db["screening_results"]
notification_collection = db["notifications"]
activity_log_collection = db["activity_logs"]