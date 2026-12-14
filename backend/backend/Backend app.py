
from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

# Load trained ML model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "agrimind_crop_model.pkl")

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Input feature order must match training
FEATURES = [
    "N", "P", "K", "temperature",
    "humidity", "ph", "rainfall"
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to AgriMind API!",
        "status": "Backend is running"
    })

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Input data is required"}), 400

        values = {}

        for feature in FEATURES:
            if feature not in data:
                return jsonify({
                    "error": f"Missing input: {feature}"
                }), 400

            values[feature] = float(data[feature])

        input_data = pd.DataFrame([values], columns=FEATURES)

        prediction = model.predict(input_data)[0]

        return jsonify({
            "success": True,
            "recommended_crop": str(prediction)
        })

    except (ValueError, TypeError):
        return jsonify({"error": "Please enter valid numeric values"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
      
