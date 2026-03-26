import os
import pickle
from flask import Flask, render_template, request

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")
VECT_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")
DATA_PATH = os.path.join(BASE_DIR, "spam.csv")

app = Flask(__name__)
model = None
vectorizer = None


def prepare_model():
    """Ensure vectorizer/model exist; train and save if not."""
    global model, vectorizer

    os.makedirs(MODEL_DIR, exist_ok=True)

    if os.path.isfile(MODEL_PATH) and os.path.isfile(VECT_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        with open(VECT_PATH, "rb") as f:
            vectorizer = pickle.load(f)
        return

    if not os.path.isfile(DATA_PATH):
        raise FileNotFoundError(
            f"Data file not found at {DATA_PATH}, please ensure spam.csv is present."
        )

    df = pd.read_csv(DATA_PATH, encoding="latin-1", on_bad_lines='skip')
    df = df[["v1", "v2"]].dropna()
    df.columns = ["label", "text"]
    df["label_num"] = df["label"].apply(lambda x: 1 if x.strip().lower() == "spam" else 0)

    # Keep TF-IDF settings identical to your notebook for consistency
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(df["text"])
    y = df["label_num"]

    # Balanced class weights for better spam recall without over-triggering
    model = LogisticRegression(class_weight="balanced", random_state=42, max_iter=1000)
    model.fit(X, y)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    with open(VECT_PATH, "wb") as f:
        pickle.dump(vectorizer, f)


@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/checker", methods=["GET", "POST"])
def checker():
    result_message = ""
    email_text = ""
    spam_probability = None
    threshold = 0.50

    if request.method == "POST":
        email_text = (request.form.get("email_text", "") or "").strip()

        if not email_text:
            result_message = "Please enter the email body before checking."
        else:
            try:
                transformed = vectorizer.transform([email_text])
                spam_probability = model.predict_proba(transformed)[0][1]

                if spam_probability >= threshold:
                    result_message = "Spam ❌"
                else:
                    result_message = "Not Spam ✅"

            except Exception as exc:
                result_message = f"Prediction failed: {exc}"

    return render_template(
        "index.html",
        result=result_message,
        email_text=email_text,
        spam_probability=spam_probability,
        threshold=threshold,
    )


if __name__ == "__main__":
    prepare_model()
    app.run(host="0.0.0.0", port=5000, debug=True)
