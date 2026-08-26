import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:3333/api")
API_EMAIL = os.getenv("API_EMAIL", "admin@exemplo.com")
API_PASSWORD = os.getenv("API_PASSWORD", "admin123")
