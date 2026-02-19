import os
import requests
from langchain_core.tools import tool # Updated import path
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load API keys
load_dotenv()
WEATHER_KEY = os.getenv("WEATHER_API_KEY")
EVENTBRITE_KEY = os.getenv("EVENTBRITE_API_KEY")

# ----------------------
# Tool 1: Weather Forecast
# ----------------------
@tool
def weather_tool(city: str, date_str: str):
    """Returns weather forecast for a city on a specific date (format: YYYY-MM-DD)."""
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={WEATHER_KEY}&units=metric"
    try:
        response = requests.get(url).json()
        forecast = "No data available for that specific time."
        for item in response.get("list", []):
            if date_str in item["dt_txt"]:
                forecast = f"{item['weather'][0]['description']}, Temp: {item['main']['temp']}°C"
                break
        return forecast
    except Exception as e:
        return f"Error fetching weather: {e}"

# ----------------------
# Tool 2: Event Finder
# ----------------------
@tool
def event_tool(city: str, preferences: str, start_date: str, end_date: str):
    """Find events in a city within a date range based on user preferences (e.g., 'music, food')."""
    # Mock events (Since Eventbrite API can be tricky to set up)
    mock_events = [
        {"name": "Jazz Night", "type": "music", "date": "2026-12-26", "cost": 40},
        {"name": "Food Festival", "type": "food", "date": "2026-12-27", "cost": 30},
        {"name": "Family Park Day", "type": "family", "date": "2026-12-28", "cost": 20},
    ]
    
    prefs_list = [p.strip().lower() for p in preferences.split(",")]
    filtered = [e for e in mock_events if e["type"] in prefs_list]
    
    if not filtered:
        return "No events found matching those preferences."
    return str(filtered)

# ----------------------
# Tool 3: Budget Calculator
# ----------------------
@tool
def budget_tool(event_list_str: str):
    """Estimates total trip cost from a list of events. Input should be the event data string."""
    import re
    # Extract costs using regex since the input will be a string representation of a list
    costs = re.findall(r"'cost': (\d+)", event_list_str)
    total_cost = sum(int(c) for c in costs)
    return f"The estimated total cost for these events is ${total_cost}."