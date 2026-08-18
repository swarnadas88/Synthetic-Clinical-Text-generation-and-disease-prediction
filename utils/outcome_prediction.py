import joblib

vectorizer = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\outcome prediction\vectorizer.pkl")
clf = joblib.load(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\outcome prediction\outcome_model.pkl")

def predict_outcome(text):
    X_vect = vectorizer.transform([text])
    return clf.predict(X_vect)[0]

# TEST THE FUNCTION
if __name__ == "__main__":
    result = predict_outcome("fever and headache for 3 days")
    print("Predicted outcome:", result)

