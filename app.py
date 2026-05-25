from flask import Flask, render_template, request
import os
from predict import predict_digit

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    confidence = None
    error = None

    if request.method == "POST":

        # Check if image exists
        if "image" not in request.files:

            error = "No image uploaded"

            return render_template(
                "index.html",
                error=error
            )

        file = request.files["image"]

        # Check empty filename
        if file.filename == "":

            error = "No file selected"

            return render_template(
                "index.html",
                error=error
            )

        # Save image
        path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        file.save(path)

        # Predict
        prediction, confidence = predict_digit(path)

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)