import requests
import json
import sqlite3
from datetime import datetime

# Create database
conn = sqlite3.connect('weather_data.db')
c = conn.cursor()

# Create table
c.execute('''
          CREATE TABLE IF NOT EXISTS weather(
            id INTEGER PRIMARY KEY,
            timestamp TEXT,
            temperature REAL,
            wind_speed REAL
          )
          ''')

# Fetch weather data from open-meteo (no API needed)
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 51.5074,  # Latitude for London
    "longitude": -0.1278,  # Longitude for London
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "auto"
}

response = requests.get(url, params=params)
data = response.json()

# Extract and store data
current = data['current']
timestamp = current['time']
temperature = current['temperature_2m']
wind = current['wind_speed_10m']

# Store data in database
c.execute('''
          INSERT INTO weather(timestamp, temperature, wind_speed)
          VALUES (?, ?, ?)
          ''', (timestamp, temperature, wind))

conn.commit()

print(f"Stored: {timestamp}, Temperature: {temperature}°C, Wind Speed: {wind} km/h")
print("Data saved to weather_data.db")

conn.close()