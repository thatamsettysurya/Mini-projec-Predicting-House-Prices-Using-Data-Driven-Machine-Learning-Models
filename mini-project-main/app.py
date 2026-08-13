from flask import Flask, request, jsonify,render_template
import pickle
import pandas as pd
import numpy as np
from datetime import datetime

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Load feature columns
with open("columns.pkl", "rb") as f:
    model_columns = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict-page")
def predict_page():
    return render_template("predict.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        # Convert Year Built → PropertyAge
        current_year = datetime.now().year
        property_age = current_year - int(data["Year Built"])
        data["PropertyAge"] = property_age

        # Remove Year Built
        del data["Year Built"]

        # Convert to DataFrame
        input_df = pd.DataFrame([data])

        # One-hot encoding
        input_df = pd.get_dummies(input_df)

        # Add missing columns (important!)
        for col in model_columns:
            if col not in input_df.columns:
                input_df[col] = 0

        # Ensure correct column order
        input_df = input_df[model_columns]

        # Predict
        prediction = model.predict(input_df)[0]

        return jsonify({
            "predicted_price": round(float(prediction), 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)