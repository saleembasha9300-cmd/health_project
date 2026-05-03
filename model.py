def predict_disease(symptoms):

    s = [x.lower() for x in symptoms]

    if "fever" in s and "cough" in s:
        return {
            "disease": "Flu",
            "treatment": "Rest, Paracetamol",
            "food": "Soup, fruits",
            "severity": "Medium",
            "doctor": "If 3+ days"
        }

    elif "cough" in s and "sore_throat" in s:
        return {
            "disease": "Cold",
            "treatment": "Steam, Warm water",
            "food": "Ginger tea",
            "severity": "Low",
            "doctor": "Not required"
        }

    elif "vomiting" in s:
        return {
            "disease": "Food Poisoning",
            "treatment": "ORS",
            "food": "Banana, rice",
            "severity": "High",
            "doctor": "Required"
        }

    elif "headache" in s:
        return {
            "disease": "Headache",
            "treatment": "Rest",
            "food": "Hydration",
            "severity": "Low",
            "doctor": "Not required"
        }

    else:
        return {
            "disease": "General Checkup Needed",
            "treatment": "Consult doctor",
            "food": "Healthy diet",
            "severity": "Low",
            "doctor": "Recommended"
        }