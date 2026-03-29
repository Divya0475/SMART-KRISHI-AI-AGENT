import pickle

model = pickle.load(open("model.pkl", "rb"))

def predict_crop(data):
    features = [
        data['N'], data['P'], data['K'],
        data['temperature'], data['humidity'],
        data['ph'], data['rainfall']
    ]

    return model.predict([features])[0]