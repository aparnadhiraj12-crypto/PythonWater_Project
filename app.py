from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load trained model
model = pickle.load(open("water_model.pkl", "rb"))

# Dummy data for visualization (you can replace with real sensor data)
weekly_usage = [120, 150, 130, 200, 180, 170, 220]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    message = None

    if request.method == "POST":
        flow = float(request.form["flow"])
        duration = float(request.form["duration"])
        hour = float(request.form["hour"])

        # compute a simple usage metric (e.g. litres)
        usage_value = flow * duration

        # append new point for the chart (use hour as label)
        weekly_usage.append(usage_value)
        days.append(f"Hour {int(hour)}")

        sample = np.array([[flow, duration, hour]])

        result = model.predict(sample)

        if result[0] == -1:
            prediction = "Leak / Abnormal Usage"
            message = "⚠️ Possible water leak detected!"
        else:
            prediction = "Normal Usage"
            message = "✅ Water usage is normal."

    return render_template(
        "index.html",
        prediction=prediction,
        message=message,
        usage=weekly_usage,
        days=days
    )


# API for chart data (optional)
@app.route("/usage-data")
def usage_data():
    return jsonify({
        "days": days,
        "usage": weekly_usage
    })


if __name__ == "__main__":
    app.run(debug=True)