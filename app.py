# app.py
from flask import Flask, render_template, request
import pandas as pd
from cleaner import clean_csv

app = Flask(__name__)

# Load and clean data
df = clean_csv()

@app.route("/", methods=["GET"])
def index():
    # Get filters from query parameters
    degree_filter = request.args.get("degree", "").lower()
    location_filter = request.args.get("location", "").lower()
    funding_filter = request.args.get("funding", "").lower()

    filtered = df.copy()

    if degree_filter:
        filtered = filtered[filtered['degree'].str.lower().str.contains(degree_filter, na=False)]
    if location_filter:
        filtered = filtered[filtered['location'].str.lower().str.contains(location_filter, na=False)]
    if funding_filter:
        filtered = filtered[filtered['funding'].str.lower().str.contains(funding_filter, na=False)]


    # Sort by upcoming deadline
    filtered = filtered.sort_values(by="deadline")

    return render_template("index.html", scholarships=filtered.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
