import os
from dotenv import load_dotenv

load_dotenv()

JWT_SECRET=os.getenv("JWT_SECRET")
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")