def predict_disease(symptoms):

    if not symptoms:
        return {
            "disease": "No symptoms selected",
            "treatment": "Please select symptoms",
            "food": "Healthy diet",
            "severity": "Low",
            "doctor": "Not required"
        }

    if "fever" in symptoms and "cough" in symptoms:
        return {
            "disease": "Flu",
            "treatment": "Rest and paracetamol",
            "food": "Warm fluids, fruits",
            "severity": "Medium",
            "doctor": "Recommended"
        }

    if "headache" in symptoms:
        return {
            "disease": "Migraine",
            "treatment": "Pain relief medicine",
            "food": "Avoid stress, caffeine",
            "severity": "Low",
            "doctor": "Optional"
        }

    return {
        "disease": "General Checkup Needed",
        "treatment": "Consult doctor",
        "food": "Healthy diet",
        "severity": "Low",
        "doctor": "Recommended"
    }