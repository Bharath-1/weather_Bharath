import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key securely from environment variable
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Validate API key exists
if not API_KEY:
    raise ValueError("API key not found. Please set OPENWEATHER_API_KEY in .env file.")

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    """
    Fetch weather data for a given city.
    Includes proper error handling and privacy-safe practices.
    """

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)

        # Task 2 — Handle Rate Limiting
        if response.status_code == 429:
            print("⚠️ Rate limit exceeded. Please wait a minute before trying again.")
            return

        # Handle invalid city or API errors
        elif response.status_code != 200:
            print(f"⚠️ API Error: {response.status_code}")
            return

        data = response.json()

        temperature = data["main"]["temp"]
        weather = data["weather"][0]["description"]

        print(f"Temperature: {temperature}°C")
        print(f"Condition: {weather}")

    except requests.exceptions.RequestException:
        print("⚠️ Network error occurred. Please check your internet connection.")


if __name__ == "__main__":

    city = input("Enter city name: ")

    # Task 3 — Privacy Protection
    # NOTE:
    # We do NOT log user city names.
    # Logging location data without necessity may violate privacy regulations
    # such as GDPR (General Data Protection Regulation) and principles of
    # data minimization and user privacy protection.

    get_weather(city)