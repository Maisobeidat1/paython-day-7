import os
from dotenv import load_dotenv
import requests
load_dotenv()  # Load environment variables from .env file
API_KEY = os.getenv("API_KEY")
def get_data(city):
    return requests.get(f"https://api.example.com/{city}?key={API_KEY}").json()
