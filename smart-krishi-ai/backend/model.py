import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

print("🚀 Starting model training...")

# Load dataset
data = pd.read_csv("crop_data.csv")

print("✅ Dataset loaded successfully")

# Features and label
X = data[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
y = data['label']

print("⚙️ Training model...")

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("🎉 Model trained and saved as model.pkl")