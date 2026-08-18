import spacy
import re

nlp = spacy.load("en_core_web_sm")

# ✅ FULL DATASET LIST
SYMPTOMS = [
    "fever","cough","headache","fatigue","chills","malaise","phlegm",
    "throat irritation","redness of eyes","sinus pressure","runny nose",
    "congestion","chest pain","loss of smell","muscle pain",
    "breathlessness","sweating","vomiting","nausea","dizziness",
    "joint pain","skin rash","burning micturition","constipation"
]

MEDICINES = [
    "paracetamol","ibuprofen","aspirin","dolo","crocin"
]

DISEASES = [
    "common cold","pneumonia","heart attack","hypothyroidism",
    "hyperthyroidism","hypoglycemia","arthritis","acne",
    "urinary tract infection","psoriasis","impetigo",
    "flu", "viral fever", "covid", "malaria"
]


def highlight_entities(text):
    result = text

    # -------------------------------
    # ✅ STEP 1: Highlight DISEASES (multi-word safe)
    # -------------------------------
    for disease in DISEASES:
        pattern = re.compile(r'\b' + re.escape(disease) + r'\b', re.IGNORECASE)
        result = pattern.sub(
            lambda x: f"<span class='disease'>{x.group()}</span>",
            result
        )

    # -------------------------------
    # ✅ STEP 2: Highlight MEDICINES
    # -------------------------------
    for med in MEDICINES:
        pattern = re.compile(r'\b' + re.escape(med) + r'\b', re.IGNORECASE)
        result = pattern.sub(
            lambda x: f"<span class='medicine'>{x.group()}</span>",
            result
        )

    # -------------------------------
    # ✅ STEP 3: Highlight SYMPTOMS
    # -------------------------------
    for symptom in SYMPTOMS:
        pattern = re.compile(r'\b' + re.escape(symptom) + r'\b', re.IGNORECASE)
        result = pattern.sub(
            lambda x: f"<span class='symptom'>{x.group()}</span>",
            result
        )

    return result