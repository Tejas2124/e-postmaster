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


label_map = {-1: "negative", 0: "neutral", 1: "Positive"}

def predict_email(text: str):
    processed = preprocess(text)
    x_new = tfidf.transform([processed])
    prediction = model.predict(x_new)[0]
    probas = model.predict_proba(x_new)
    pred_class_indices = np.argmax(probas, axis=1)
    probablity = round(float(probas[0][pred_class_indices])*100,3)
    return label_map.get(prediction, str(prediction)),probablity,probas[0].tolist()