import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Sample dataset
data = {
    "fever": [1, 1, 0, 0],
    "cough": [1, 0, 1, 0],
    "headache": [1, 1, 0, 0],
    "disease": ["Flu", "Cold", "Allergy", "Healthy"]
}

df = pd.DataFrame(data)

X = df[["fever", "cough", "headache"]]
y = df["disease"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved successfully!")