from flask import Flask, render_template, request
from model import predict_disease

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        name = request.form.get('name')
        age = request.form.get('age')
        symptoms = request.form.getlist('symptoms')

        # DEBUG (see in terminal)
        print("Name:", name)
        print("Age:", age)
        print("Symptoms:", symptoms)

        # Validation
        if not name or not age:
            return "⚠ Please enter name and age!"

        if not symptoms:
            symptoms = ["none"]

        # Prediction
        result = predict_disease(symptoms)

        return render_template(
            'result.html',
            name=name,
            age=age,
            symptoms=", ".join(symptoms),
            disease=result["disease"],
            treatment=result["treatment"],
            food=result["food"],
            severity=result["severity"],
            doctor=result["doctor"]
        )

    except Exception as e:
        return f"❌ Error: {str(e)}"


if __name__ == "__main__":
    app.run(debug=True)