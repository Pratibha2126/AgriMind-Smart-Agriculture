
from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd
import os

app = Flask(__name__)
CORS(app)

# Load trained ML model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(
    BASE_DIR, "..", "models", "agrimind_crop_model.pkl"
)

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

print("AgriMind ML Model Loaded Successfully!")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to AgriMind API",
        "status": "Backend Running Successfully"
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No input data provided"}), 400

        # Get the exact features used during training
        if not hasattr(model, "feature_names_in_"):
            return jsonify({
                "error": "Model does not contain feature names"
            }), 500

        features = list(model.feature_names_in_)

        missing = [f for f in features if f not in data]

        if missing:
            return jsonify({
                "error": "Missing input features",
                "missing_features": missing
            }), 400

        input_data = pd.DataFrame(
            [[data[f] for f in features]],
            columns=features
        )

        prediction = model.predict(input_data)

        return jsonify({
            "success": True,
            "recommended_crop": str(prediction[0])
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
  
