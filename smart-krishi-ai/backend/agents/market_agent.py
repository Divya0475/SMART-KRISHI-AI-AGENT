def get_market_price(crop):
    prices = {
        "rice": 2200,
        "wheat": 2100,
        "maize": 1800,
        "cotton": 6000
    }

    return prices.get(crop.lower(), 2000)