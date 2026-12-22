import os
from dotenv import load_dotenv

load_dotenv()

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not all([PAGE_ACCESS_TOKEN, VERIFY_TOKEN, GOOGLE_API_KEY]):
    raise ValueError(
        "PAGE_ACCESS_TOKEN, VERIFY_TOKEN এবং GOOGLE_API_KEY "
        "Environment Variables-এ সেট করুন।"
    )
