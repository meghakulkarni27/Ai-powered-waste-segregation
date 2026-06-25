import datetime
import io
import torch
from PIL import Image
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

DATETIME_FORMAT = "%Y-%m-%d_%H-%M-%S-%f"


@app.route("/", methods=["GET", "POST"])
def home():
    global model

    if request.method == "POST":

        if "file" not in request.files:
            return redirect(request.url)

        file = request.files["file"]

        if file.filename == "":
            return redirect(request.url)

        img_bytes = file.read()
        img = Image.open(io.BytesIO(img_bytes))

        results = model([img])
        results.render()

        now_time = datetime.datetime.now().strftime(DATETIME_FORMAT)
        img_savename = f"static/{now_time}.png"

        Image.fromarray(results.ims[0]).save(img_savename)

        prediction = "Waste not detected"
        confidence = 0
        recommendation = "Please upload a valid waste image."

        if len(results.pandas().xyxy[0]) > 0:

            row = results.pandas().xyxy[0].iloc[0]

            prediction = row["name"]

            if prediction.lower() == "organik":
                prediction = "Organic"
            elif prediction.lower() == "anorganik":
                prediction = "Inorganic"

            confidence = round(row["confidence"] * 100, 2)

            if prediction == "Organic":
                recommendation = "Dispose in Green Bin (Compost)"
            else:
                recommendation = "Dispose in Blue Bin (Recycle)"

        return render_template(
            "index.html",
            image=img_savename,
            prediction=prediction,
            confidence=confidence,
            recommendation=recommendation
        )

    return render_template(
        "index.html",
        image=None,
        prediction=None,
        confidence=None,
        recommendation=None
    )


@app.route('/detection', methods=["POST"])
def predict():

    global model

    if request.files.get("image"):

        image_file = request.files["image"]

        image_bytes = image_file.read()

        img = Image.open(io.BytesIO(image_bytes))

        results = model(img, size=640)

        results.render()

        now_time = datetime.datetime.now().strftime(DATETIME_FORMAT)

        img_savename = f"static/{now_time}.png"

        Image.fromarray(results.ims[0]).save(img_savename)

        gambar = {"image": img_savename}

        hasil = results.pandas().xyxy[0].to_dict(orient="records")

        hasil.insert(0, gambar)

        return hasil


if __name__ == "__main__":
    model = torch.hub.load(
        "yolov5",
        "custom",
        path="model/model.pt",
        source="local"
    )

    app.run(host="0.0.0.0", port=5000)