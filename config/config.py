
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
BASE_URL = os.getenv(
    "BASE_URL",
    "https://restful-booker.herokuapp.com"
)

TIMEOUT = int(os.getenv("TIMEOUT", 10))

# Authentication Configuration
AUTH_USERNAME = os.getenv("AUTH_USERNAME", "admin")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "password123")

# API Endpoints
AUTH_ENDPOINT = "/auth"
BOOKING_ENDPOINT = "/booking"
