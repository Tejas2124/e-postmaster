import sys
import os
import  numpy as np
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import joblib
from  pipeline.preprocessing import  preprocess

# ---------------- Load model & vectorizer ----------------
tfidf = joblib.load("models/tfidf.pkl")     # fitted TF-IDF from training
rf_model = joblib.load("models/randomforest_model.pkl") # trained RandomForest
xgboostmodel = joblib.load("models/xgb_model.pkl")


model = rf_model


label_map = {0: "Neutral", 1: "Positive", -1: "Negative"}

def predict_email(text: str):
    processed = preprocess(text)
    X_new = tfidf.transform(processed)
    prediction= model.predict(X_new)[0]
    probas = model.predict_proba(X_new)
    pred_class_indices = np.argmax(probas, axis=1)
    predicted_classes = model.classes_[pred_class_indices]
    return label_map.get(prediction, str(prediction))