import sys
import os
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

# Fix path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import ML functions
from utils.text_generation import generate_text
from utils.disease_prediction import predict_disease
from utils.outcome_prediction import predict_outcome

# ✅ EXISTING
from utils.recommendation import generate_recommendations

# ✅ NEW (ENTITY HIGHLIGHTER)
from utils.entity_highlighter import highlight_entities

app = Flask(__name__)
CORS(app)

# -------------------------------
# DATABASE SAVE FUNCTION
# -------------------------------
def save_to_db(text, generated, disease, risk, symptoms):
    with sqlite3.connect("database.db", timeout=10) as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input TEXT,
            generated TEXT,
            disease TEXT,
            risk INTEGER,
            symptoms TEXT,
            created_at TEXT
        )
        """)

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO history (input, generated, disease, risk, symptoms, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (text, generated, disease, risk, symptoms, now)
        )

        conn.commit()

# -------------------------------
# 1. TEXT GENERATION API
# -------------------------------
@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    user_input = data.get("text")

    result = generate_text(user_input)

    return jsonify({"generated_note": result})

# -------------------------------
# 2. DISEASE PREDICTION API
# -------------------------------
@app.route("/predict-disease", methods=["POST"])
def disease():
    data = request.get_json()
    text = data.get("text")

    result = predict_disease(text)

    return jsonify({"predicted_disease": result})

# -------------------------------
# 3. OUTCOME PREDICTION API
# -------------------------------
@app.route("/predict-outcome", methods=["POST"])
def outcome():
    data = request.get_json()
    text = data.get("text")

    result = predict_outcome(text)

    return jsonify({"risk_level": int(result)})

# -------------------------------
# 4. FULL ANALYSIS API ⭐
# -------------------------------
@app.route("/full-analysis", methods=["POST"])
def full_analysis():
    try:
        data = request.get_json()
        text = data.get("text")

        generated = generate_text(text)

        # ✅ NEW: ENTITY HIGHLIGHTING
        highlighted = highlight_entities(generated)

        disease = predict_disease(text)
        risk = predict_outcome(text)

        try:
            risk = int(risk)
        except:
            risk = 0

        # -------------------------------
        # SMART SYMPTOM DETECTION
        # -------------------------------
        common_symptoms = [
            "fever", "cough", "headache", "cold",
            "pain", "fatigue", "breathlessness",
            "vomiting", "dizziness"
        ]

        text_lower = text.lower()
        symptom_list = []

        for symptom in common_symptoms:
            if f" {symptom} " in f" {text_lower} ":
                symptom_list.append(symptom)

        if not symptom_list and text_lower.strip():
            symptom_list = [text_lower.strip()]

        symptoms_dict = {symptom: 1 for symptom in symptom_list}

        # ✅ EXISTING
        recommendations = generate_recommendations(disease, risk)

        # Save to DB
        save_to_db(text, generated, disease, risk, json.dumps(symptoms_dict))

        return jsonify({
            "generated_note": generated,
            "highlighted_note": highlighted,  # ✅ NEW FIELD
            "predicted_disease": disease,
            "risk_level": int(risk),
            "recommendations": recommendations
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "generated_note": "Error",
            "predicted_disease": "Error",
            "risk_level": "Error"
        })

# -------------------------------
# 5. GET HISTORY API
# -------------------------------
@app.route("/get-history", methods=["GET"])
def get_history():
    with sqlite3.connect("database.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM history ORDER BY id DESC")
        rows = cursor.fetchall()

    history_list = []

    for row in rows:
        history_list.append({
            "id": row[0],
            "input": row[1],
            "generated": row[2],
            "disease": row[3],
            "risk": row[4],
            "symptoms": json.loads(row[5]) if row[5] else {},
            "created_at": row[6]
        })

    return jsonify(history_list)

# -------------------------------
# 6. GET TREND API
# -------------------------------
@app.route("/get-trend", methods=["GET"])
def get_trend():
    with sqlite3.connect("database.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT created_at, risk, symptoms FROM history ORDER BY created_at ASC")
        rows = cursor.fetchall()

    trend = {
        "dates": [],
        "risk_levels": [],
        "symptoms": {}
    }

    for row in rows:
        date, risk, symptoms_json = row
        trend["dates"].append(date)
        trend["risk_levels"].append(risk)

        symptoms = json.loads(symptoms_json) if symptoms_json else {}

        for s in symptoms.keys():
            if s not in trend["symptoms"]:
                trend["symptoms"][s] = []

    for s in trend["symptoms"]:
        for row in rows:
            symptoms = json.loads(row[2]) if row[2] else {}
            trend["symptoms"][s].append(symptoms.get(s, 0))

    return jsonify(trend)

# -------------------------------
# RUN
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)