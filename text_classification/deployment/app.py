from pathlib import Path
import sys

import joblib
from flask import Flask, render_template, request

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.config import BASELINE_MODEL_PATH, BEST_MODEL_PATH


def load_model():
    if BEST_MODEL_PATH.exists():
        return joblib.load(BEST_MODEL_PATH), BEST_MODEL_PATH.name
    if BASELINE_MODEL_PATH.exists():
        return joblib.load(BASELINE_MODEL_PATH), BASELINE_MODEL_PATH.name
    raise FileNotFoundError("No model found. Run train.py or tune.py first.")


app = Flask(__name__)
model, model_name = load_model()


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    input_text = ""
    if request.method == "POST":
        input_text = request.form.get("text", "")
        if input_text.strip():
            prediction = model.predict([input_text])[0]
    return render_template("index.html", prediction=prediction, input_text=input_text, model_name=model_name)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
