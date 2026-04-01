from flask import Flask, request, render_template
import pickle

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        area = float(request.form["area"])
        bedrooms = int(request.form["bedrooms"])
        bathrooms = int(request.form["bathrooms"])
        stories = int(request.form["stories"])
        mainroad = 1 if request.form["mainroad"] == "yes" else 0
        guestroom = 1 if request.form["guestroom"] == "yes" else 0
        basement = 1 if request.form["basement"] == "yes" else 0
        hotwaterheating = 1 if request.form["hotwaterheating"] == "yes" else 0
        airconditioning = 1 if request.form["airconditioning"] == "yes" else 0
        parking = int(request.form["parking"])
        prefarea = 1 if request.form["prefarea"] == "yes" else 0

        furnishing = request.form["furnishingstatus"]
        if furnishing == "furnished":
            furnishing = 2
        elif furnishing == "semi-furnished":
            furnishing = 1
        else:
            furnishing = 0

        features = [[area, bedrooms, bathrooms, stories,
                     mainroad, guestroom, basement,
                     hotwaterheating, airconditioning,
                     parking, prefarea, furnishing]]

        prediction = model.predict(features)

        return render_template(
            "index.html",
            prediction_text=f"Predicted Price: ₹ {round(prediction[0], 2)}"
        )

    except:
        return render_template("index.html", prediction_text="Invalid Input!")

# Run app (for local + deployment)
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)