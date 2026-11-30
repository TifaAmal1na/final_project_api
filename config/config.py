import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL").rstrip("/")
API_EMAIL = os.getenv("API_EMAIL")
API_PASSWORD = os.getenv("API_PASSWORD")
API_TOKEN = os.getenv("API_TOKEN")