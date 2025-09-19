from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model
with open("outputs/house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    area = bedrooms = bathrooms = ""

    if request.method == "POST":
        # Get form values
        area = request.form.get("area")
        bedrooms = request.form.get("bedrooms")
        bathrooms = request.form.get("bathrooms")

        # Convert and predict
        features = np.array([[float(area), int(bedrooms), int(bathrooms)]])
        prediction = model.predict(features)[0]

    # Pass both prediction and form values to template
    return render_template("index.html",
                           prediction=prediction,
                           area=area,
                           bedrooms=bedrooms,
                           bathrooms=bathrooms)

if __name__ == "__main__":
    app.run(debug=True)
