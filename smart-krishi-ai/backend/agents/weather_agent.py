def fetch_weather(city):
    weather_data = {
        "hyderabad": {"temperature": 30, "humidity": 60},
        "vijayawada": {"temperature": 32, "humidity": 70},
        "delhi": {"temperature": 25, "humidity": 50}
    }

    return weather_data.get(city.lower(), {"temperature": 28, "humidity": 65})