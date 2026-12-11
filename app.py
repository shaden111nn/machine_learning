# Task 4: Model Deployment

import joblib
import pandas as pd
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load the saved models (each one is a full Pipeline: preprocessing + model)
regression_model = joblib.load("models/best_regression_model.pkl")
gear_model = joblib.load("models/best_gear_model.pkl")

NUMERIC_FEATURES = ["Year", "Engine_Size", "Mileage"]


def prepare_input(model):
    """Read the JSON body and convert it to a DataFrame with the model's columns."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return None, "Request body must be a JSON object"

    features = list(model.feature_names_in_)
    missing = [col for col in features if col not in data]
    if missing:
        return None, f"Missing features: {missing}"

    df = pd.DataFrame([{col: data[col] for col in features}])

    try:
        df[NUMERIC_FEATURES] = df[NUMERIC_FEATURES].astype(float)
    except (ValueError, TypeError):
        return None, f"These features must be numbers: {NUMERIC_FEATURES}"

    return df, None


@app.route("/")
def home():
    return jsonify({"message": "API is running",
                    "endpoints": ["/predict_price", "/predict_gear"]})


# Route 1: best regression model (MLP)
@app.route("/predict_price", methods=["POST"])
def predict_price():
    df, error = prepare_input(regression_model)
    if error:
        return jsonify({"error": error}), 400

    price = float(regression_model.predict(df)[0])
    app.logger.warning("Predicted price: %.2f", price)
    return jsonify({"predicted_price": round(price, 2)})


# Route 2: best classification model (Random Forest - Gear_Type)
@app.route("/predict_gear", methods=["POST"])
def predict_gear():
    df, error = prepare_input(gear_model)
    if error:
        return jsonify({"error": error}), 400

    gear = str(gear_model.predict(df)[0])
    app.logger.warning("Predicted gear type: %s", gear)
    return jsonify({"predicted_gear_type": gear})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
