# -------------------------------
# AI-DRIVEN RECOMMENDATION SYSTEM
# (Disease + Risk Based)
# -------------------------------

# -------------------------------
# 1. DISEASE-BASED RECOMMENDATIONS
# -------------------------------
def get_disease_recommendations(disease):
    recommendations = {
        "Fungal infection": [
            "Keep affected area clean and dry",
            "Use antifungal creams",
            "Avoid tight clothing",
            "Consult dermatologist if severe"
        ],
        "Diabetes": [
            "Monitor blood sugar regularly",
            "Follow low sugar diet",
            "Exercise daily",
            "Consult endocrinologist"
        ],
        "Heart attack": [
            "Seek emergency medical help immediately",
            "Avoid physical exertion",
            "Take prescribed medication",
            "Regular cardiac checkups"
        ],
        "Flu": [
            "Take rest",
            "Drink warm fluids",
            "Use paracetamol for fever",
            "Consult doctor if symptoms worsen"
        ]
    }

    return recommendations.get(disease, ["Consult a general physician"])


# -------------------------------
# 2. RISK-BASED RECOMMENDATIONS
# -------------------------------
def get_risk_recommendations(risk):
    risk = int(risk)

    if risk == 0:
        return ["Low risk – maintain healthy lifestyle"]

    elif risk == 1:
        return [
            "Moderate risk – monitor symptoms",
            "Take precautions",
            "Consult doctor if needed"
        ]

    elif risk >= 2:
        return [
            "High risk – seek medical attention immediately",
            "Do not ignore symptoms",
            "Consider diagnostic tests"
        ]


# -------------------------------
# 3. STRUCTURED MEDICAL ADVICE
# -------------------------------
def get_structured_advice(risk):
    risk = int(risk)

    if risk >= 7:
        return {
            "advice": "Immediate medical attention required",
            "tests": ["Blood Test", "CT Scan"],
            "care": ["Do not ignore symptoms", "Visit hospital immediately"]
        }

    elif risk >= 4:
        return {
            "advice": "Consult a doctor soon",
            "tests": ["Basic Blood Test"],
            "care": ["Take rest", "Monitor symptoms"]
        }

    else:
        return {
            "advice": "No serious risk",
            "tests": ["No tests needed"],
            "care": ["Drink fluids", "Take proper rest"]
        }


# -------------------------------
# 4. MAIN FUNCTION (FINAL OUTPUT)
# -------------------------------
def generate_recommendations(disease, risk):
    disease_rec = get_disease_recommendations(disease)
    risk_rec = get_risk_recommendations(risk)
    structured = get_structured_advice(risk)

    return {
        "disease_recommendations": disease_rec,
        "risk_recommendations": risk_rec,
        "advice": structured["advice"],
        "tests": structured["tests"],
        "care": structured["care"]
    }


# -------------------------------
# TESTING (OPTIONAL)
# -------------------------------
if __name__ == "__main__":
    result = generate_recommendations("Flu", 2)

    print("Disease Recommendations:", result["disease_recommendations"])
    print("Risk Recommendations:", result["risk_recommendations"])
    print("Advice:", result["advice"])
    print("Tests:", result["tests"])
    print("Care:", result["care"])