from flask import Flask, render_template, request
import os

import joblib
import numpy as np

app = Flask(__name__)

# Load the saved model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, '..', 'data', 'depression_model.pkl'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Get values from the form
    gender = int(request.form['gender'])
    age = int(request.form['age'])
    academic_pressure = int(request.form['academic_pressure'])
    study_satisfaction = int(request.form['study_satisfaction'])
    sleep_duration = int(request.form['sleep_duration'])
    dietary_habits = int(request.form['dietary_habits'])
    suicidal_thoughts = int(request.form['suicidal_thoughts'])
    study_hours = int(request.form['study_hours'])
    financial_stress = int(request.form['financial_stress'])
    family_history = int(request.form['family_history'])

    # Make prediction
    features = np.array([[gender, age, academic_pressure, study_satisfaction,
                          sleep_duration, dietary_habits, suicidal_thoughts,
                          study_hours, financial_stress, family_history]])
    
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1] * 100

    if prediction == 1:
        result = "HIGH RISK — This student shows indicators of depression risk"
        color = "red"
    else:
        result = "LOW RISK — This student does not show strong indicators of depression risk"
        color = "green"

    return render_template('index.html', 
                         result=result, 
                         color=color,
                         probability=round(probability, 1))

if __name__ == '__main__':
    app.run(debug=True)
    