from flask import Flask, render_template, request
from model import predict_disease

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    name = request.form.get('name')
    age = request.form.get('age')
    symptoms = request.form.getlist('symptoms')

    result = predict_disease(symptoms)

    return render_template(
        'result.html',
        name=name,
        age=age,
        symptoms=symptoms,
        result=result
    )


if __name__ == '__main__':
    app.run(debug=True)