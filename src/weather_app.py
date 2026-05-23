"""
Weather Application - Fetch current weather and announce via voice
"""
import os
import json
import requests
import pyttsx3
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
API_KEY = os.getenv('WEATHER_API_KEY')
BASE_URL = "http://api.weatherapi.com/v1/current.json"
SPEECH_RATE = 150
VOLUME = 1.0

def get_weather(city):
    """
    Fetch weather data for a given city
    
    Args:
        city (str): City name
        
    Returns:
        dict: Weather data or None if error
    """
    if not API_KEY:
        print("Error: WEATHER_API_KEY not found in environment variables")
        return None
    
    try:
        params = {
            'key': API_KEY,
            'q': city,
            'aqi': 'no'
        }
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def announce_weather(city, temp_c):
    """
    Announce weather using text-to-speech
    
    Args:
        city (str): City name
        temp_c (float): Temperature in Celsius
    """
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', SPEECH_RATE)
        engine.setProperty('volume', VOLUME)
        text = f"The current temperature in {city} is {temp_c} degree celsius"
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error with text-to-speech: {e}")

def main():
    """Main application function"""
    city = input("Enter city name:\n").strip()
    
    if not city:
        print("Error: Please enter a valid city name")
        return
    
    weather_data = get_weather(city)
    
    if weather_data is None:
        print("Could not fetch weather data. Please check the city name.")
        return
    
    try:
        temp_c = weather_data['current']['temp_c']
        location = weather_data['location']['name']
        country = weather_data['location']['country']
        condition = weather_data['current']['condition']['text']
        
        print(f"\n{'='*50}")
        print(f"Weather in {location}, {country}")
        print(f"Temperature: {temp_c}°C")
        print(f"Condition: {condition}")
        print(f"{'='*50}\n")
        
        announce_weather(location, temp_c)
    except KeyError as e:
        print(f"Error parsing weather data: {e}")

if __name__ == "__main__":
    main()
