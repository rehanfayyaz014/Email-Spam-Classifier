import os
import pickle
import pandas as pd
from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Paths setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")
VECT_PATH = os.path.join(MODEL_DIR, "vectorizer.pkl")
DATA_PATH = os.path.join(BASE_DIR, "spam.csv")

app = Flask(__name__)
model = None
vectorizer = None

def prepare_model():
    global model, vectorizer
    os.makedirs(MODEL_DIR, exist_ok=True)

    # 1. Try to load existing model
    if os.path.isfile(MODEL_PATH) and os.path.isfile(VECT_PATH):
        try:
            with open(MODEL_PATH, "rb") as f:
                model = pickle.load(f)
            with open(VECT_PATH, "rb") as f:
                vectorizer = pickle.load(f)
            print("Model loaded successfully from files!")
            return
        except Exception as e:
            print(f"Loading failed, retraining... {e}")

    # 2. If files don't exist, Train from CSV
    if not os.path.isfile(DATA_PATH):
        print("CRITICAL: spam.csv not found!")
        return

    print("Training model from CSV...")
    df = pd.read_csv(DATA_PATH, encoding="latin-1", on_bad_lines='skip')
    df = df[["v1", "v2"]].dropna()
    df.columns = ["label", "text"]
    df["label_num"] = df["label"].apply(lambda x: 1 if x.strip().lower() == "spam" else 0)

    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(df["text"])
    y = df["label_num"]

    model = LogisticRegression(class_weight="balanced", random_state=42, max_iter=1000)
    model.fit(X, y)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    with open(VECT_PATH, "wb") as f:
        pickle.dump(vectorizer, f)

# --- YE CHANGE HAI ---
# Isey function ke bahar call karein taake Vercel isey har haal mein chalaye
prepare_model()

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
        elif vectorizer is None or model is None: # Extra check for safety
            result_message = "Error: AI Model not loaded on server."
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

# Local testing ke liye
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

# Vercel requirements
app = app