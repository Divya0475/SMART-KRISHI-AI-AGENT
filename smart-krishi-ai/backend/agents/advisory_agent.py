def generate_advice(crop, weather, price):
    temp = weather['temperature']
    humidity = weather['humidity']

    advice = f"Recommended crop is {crop}. "

    if temp > 30:
        advice += "High temperature, water crops frequently. "
    else:
        advice += "Normal temperature, moderate watering is enough. "

    if humidity > 70:
        advice += "High humidity, risk of fungal disease. "
    else:
        advice += "Humidity level is safe. "

    if price > 3000:
        advice += "Market price is high, good time to sell."
    else:
        advice += "Market price is average, you can wait."

    return advice