import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModelForSequenceClassification
import joblib

# -------------------------------
# 1. GPT-2 TEXT GENERATION TEST
# -------------------------------
tokenizer_gpt = AutoTokenizer.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\text generator")
model_gpt = AutoModelForCausalLM.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\text generator")

# avoid padding warning
tokenizer_gpt.pad_token = tokenizer_gpt.eos_token

input_text = "fever and cough"
inputs = tokenizer_gpt(input_text, return_tensors="pt")
outputs = model_gpt.generate(**inputs, max_length=50)

print("GPT-2 generated text:")
print(tokenizer_gpt.decode(outputs[0], skip_special_tokens=True))


# -------------------------------
# 2. BIOBERT DISEASE PREDICTION TEST
# -------------------------------
tokenizer_bio = AutoTokenizer.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease classifer")
model_bio = AutoModelForSequenceClassification.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease classifer")
label_encoder = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\disease classifer\label_encoder.pkl")

inputs = tokenizer_bio("fever, headache", return_tensors="pt")

with torch.no_grad():
    logits = model_bio(**inputs).logits

pred_class = torch.argmax(logits, dim=1).item()
print("Predicted disease:", label_encoder.inverse_transform([pred_class])[0])


# -------------------------------
# 3. OUTCOME PREDICTION TEST
# -------------------------------
vectorizer = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\outcome prediction\vectorizer.pkl")
clf = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\outcome prediction\outcome_model.pkl")

X_test_vect = vectorizer.transform(["fever, headache"])
pred_risk = clf.predict(X_test_vect)

print("Predicted risk level:", pred_risk[0])

