import os
import httpx
import logging

logger = logging.getLogger("agropilot.weather_tool")

# Mock weather data for Sindh and Punjab cities for testing/fallback
MOCK_WEATHER = {
    "hyderabad": {
        "temp": 36.5,
        "humidity": 62,
        "description": "mostly sunny and hot",
        "wind_speed": 18.5,
        "forecast": "No rain expected in the next 24 hours. Ideal for pesticide spray.",
        "uv_index": 9.0
    },
    "karachi": {
        "temp": 32.0,
        "humidity": 75,
        "description": "humid and partly cloudy",
        "wind_speed": 22.0,
        "forecast": "Light coastal drizzle expected early morning. Postpone fertilizer application if applying dry granules.",
        "uv_index": 8.0
    },
    "multan": {
        "temp": 39.0,
        "humidity": 45,
        "description": "dry and clear",
        "wind_speed": 12.0,
        "forecast": "Dry winds and high evapotranspiration. Increase irrigation frequency for cotton crops.",
        "uv_index": 10.0
    },
    "lahore": {
        "temp": 34.5,
        "humidity": 55,
        "description": "warm and haze",
        "wind_speed": 10.0,
        "forecast": "Isolated thundershowers expected in 48 hours. Clear drainage channels in fields.",
        "uv_index": 7.5
    },
    "sukkur": {
        "temp": 41.2,
        "humidity": 38,
        "description": "extreme heat",
        "wind_speed": 15.0,
        "forecast": "Extreme heat wave alert. Irrigate sugarcane fields in early morning or late evening.",
        "uv_index": 11.0
    }
}

DEFAULT_MOCK = {
    "temp": 30.0,
    "humidity": 60,
    "description": "clear sky",
    "wind_speed": 10.0,
    "forecast": "Fair weather conditions. Continue regular farming operations.",
    "uv_index": 8.0
}

def get_weather(city: str) -> dict:
    """
    Fetches the current weather for a city using OpenWeatherMap API.
    If the API key is not available or if the request fails, returns
    realistic farming-oriented mock data for Pakistani cities.
    """
    if not city:
        return DEFAULT_MOCK

    city_clean = city.strip().lower()
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        logger.info(f"OpenWeather API key not found. Using mock weather data for city: '{city_clean}'")
        return MOCK_WEATHER.get(city_clean, DEFAULT_MOCK)

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }
        response = httpx.get(url, params=params, timeout=10.0)
        
        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            desc = data["weather"][0]["description"]
            wind = data["wind"]["speed"]
            
            # Formulate farming-oriented advice based on simple weather conditions
            forecast_adv = "Stable conditions. Standard schedules apply."
            if "rain" in desc or "drizzle" in desc or "thunderstorm" in desc:
                forecast_adv = "Rain forecast. Postpone scheduled sprays and fertilizers. Ensure field drainage."
            elif temp > 35:
                forecast_adv = "High heat conditions. Avoid midday irrigation to prevent water evaporation and root shock."
            elif wind > 15:
                forecast_adv = "High wind speed. Avoid spraying pesticides or liquid fertilizers to prevent drift."
                
            return {
                "temp": temp,
                "humidity": humidity,
                "description": desc,
                "wind_speed": wind,
                "forecast": forecast_adv,
                "uv_index": 8.0  # Simple mock UV index
            }
        else:
            logger.warning(f"Weather API returned status {response.status_code}. Falling back to mock data.")
            return MOCK_WEATHER.get(city_clean, DEFAULT_MOCK)
            
    except Exception as e:
        logger.error(f"Error fetching weather: {e}. Falling back to mock data.")
        return MOCK_WEATHER.get(city_clean, DEFAULT_MOCK)
