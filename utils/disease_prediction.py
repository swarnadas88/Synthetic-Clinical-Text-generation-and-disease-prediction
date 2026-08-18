import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import joblib

tokenizer = AutoTokenizer.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease classifer")
model = AutoModelForSequenceClassification.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease classifer")
label_encoder = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease_classifier\label_encoder.pkl")

def predict_disease(text):
    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        logits = model(**inputs).logits
    pred_class = torch.argmax(logits, dim=1).item()
    return label_encoder.inverse_transform([pred_class])[0]
