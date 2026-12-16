import logging
import os

BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "15"))
USERNAME = os.getenv("API_USERNAME", "admin")
PASSWORD = os.getenv("API_PASSWORD", "password123")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
