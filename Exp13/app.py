from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "House Price Prediction API is running"
    })

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        area = float(data["area"])
        bedrooms = int(data["bedrooms"])
        age = float(data["age"])

        input_data = pd.DataFrame({
            "area": [area],
            "bedrooms": [bedrooms],
            "age": [age]
        })

        prediction = model.predict(input_data)

        return jsonify({
            "area": area,
            "bedrooms": bedrooms,
            "age": age,
            "predicted_price": round(float(prediction[0]), 2)
        })

    except (KeyError, TypeError, ValueError) as e:
        return jsonify({
            "error": str(e)
        }), 400

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)