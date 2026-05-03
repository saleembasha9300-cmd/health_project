import datetime

print("===== Health Analyzer Started =====")

# ---- USER DETAILS ----
name = input("Enter your name: ")
age = input("Enter your age: ")

# ✅ CREATE UNIQUE PATIENT ID
patient_id = "PID" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")
print("Your Patient ID:", patient_id)

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (cm): "))

# ---- BMI CALCULATION ----
bmi = weight / ((height / 100) ** 2)

print("\nYour BMI is:", round(bmi, 2))

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")

# ---- DISEASE DATABASE ----
disease_data = {
    "Cold / Flu": {
        "symptoms": ["fever", "cough", "cold", "sore throat"],
        "medicine": "Paracetamol, Rest, Drink warm fluids"
    },
    "Viral Fever": {
        "symptoms": ["fever", "headache", "body pain"],
        "medicine": "Paracetamol, Hydration, Rest"
    },
    "Gastric Problem": {
        "symptoms": ["stomach pain", "gas", "bloating"],
        "medicine": "Antacids, Avoid spicy food"
    },
    "Heart Issue": {
        "symptoms": ["chest pain", "breathlessness"],
        "medicine": "⚠ Immediate doctor consultation"
    },
    "Diabetes": {
        "symptoms": ["frequent urination", "increased thirst"],
        "medicine": "Check blood sugar, Consult doctor"
    },
    "Migraine": {
        "symptoms": ["headache", "nausea"],
        "medicine": "Pain relief, Rest in dark room"
    },
    "Allergy": {
        "symptoms": ["sneezing", "itching", "rash"],
        "medicine": "Antihistamines"
    }
}

# ---- SYMPTOM INPUT ----
print("\n--- Smart Symptom Checker ---")
user_input = input("Enter symptoms (comma separated): ").lower()

symptoms = [s.strip() for s in user_input.split(",")]

# ---- SCORE FUNCTION ----
def calculate_score(user_symptoms, disease_symptoms):
    score = 0
    for us in user_symptoms:
        for ds in disease_symptoms:
            if us in ds or ds in us:
                score += 1
    return score

# ---- FIND BEST MATCH ----
best_match = None
max_score = 0

for disease, info in disease_data.items():
    score = calculate_score(symptoms, info["symptoms"])

    if score > max_score:
        max_score = score
        best_match = disease

# ---- OUTPUT RESULT ----
if max_score >= 2:
    print("\nPossible Disease:", best_match)
    print("Suggested Care:", disease_data[best_match]["medicine"])
else:
    print("\nCondition unclear, please consult a doctor")

# ---- SEVERITY ----
if max_score >= 3:
    severity = "High ⚠"
elif max_score == 2:
    severity = "Medium"
elif max_score == 1:
    severity = "Low"
else:
    severity = "Unknown"

print("Severity Level:", severity)

# ---- SAVE DATA ----
file = open("patients.txt", "a")

file.write("\n----- Patient Record -----\n")
file.write("Patient ID: " + patient_id + "\n")
file.write("Name: " + name + "\n")
file.write("Age: " + age + "\n")
file.write("BMI: " + str(round(bmi, 2)) + "\n")
file.write("Symptoms: " + user_input + "\n")

if best_match:
    file.write("Disease: " + best_match + "\n")
    file.write("Severity: " + severity + "\n")

file.close()

print("\nData saved successfully!")