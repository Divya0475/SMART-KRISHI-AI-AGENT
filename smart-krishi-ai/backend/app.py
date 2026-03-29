from flask import Flask, request, jsonify
from flask_cors import CORS

from agents.crop_agent import predict_crop
from agents.weather_agent import fetch_weather
from agents.market_agent import get_market_price
from agents.advisory_agent import generate_advice
from agents.guardrail_agent import validate_advice

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Smart Krishi AI Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    crop = predict_crop(data)
    weather = fetch_weather(data['city'])
    price = get_market_price(crop)
    advice = generate_advice(crop, weather, price)
    safe_advice = validate_advice(advice)

    return jsonify({
        "crop": crop,
        "weather": weather,
        "market_price": price,
        "advice": safe_advice
    })

if __name__ == '__main__':
    app.run(debug=True)