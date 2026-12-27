# Predicting Student Depression Risk with Machine Learning

**Try the live app: https://student-risk-checker.streamlit.app**

My BSc Computer Science thesis (AHE Łódź, 2026), extended into a live web app. A model estimates a student's risk of depression from study pressure, sleep, money stress and daily habits.

## Results
I tested Logistic Regression with 5-fold cross-validation, so every student was used for testing once.

| Model | Average accuracy |
|---|---|
| With the suicidal thoughts question | 97.8% |
| **Without it (used in the live app)** | **79.3%** |

**What I learned:** the high score relied heavily on one question, about suicidal thoughts, which is closely tied to depression itself. The live app leaves that question out. The score is lower, but it shows what can be predicted from study and daily life.

In the original thesis I used one test group of 101 students. Logistic Regression scored 97.03% and Random Forest scored 94.06%, both with the suicidal thoughts question included.

## Limits
- The data is one dataset of 502 students, so the model has not been tested on new groups.
- This is a student project, not a medical or diagnostic tool.

## Data
Student Depression Dataset from Kaggle: 502 students, 10 questions, with almost equal numbers with and without depression (252 and 250).

## What's in this repo
- `student-risk-app/`: the live Streamlit app and its model
- `notebooks/`: data checks, charts, training and testing
- `app/`: the first version of the app, built with Flask for the thesis
- `data/`: the dataset, thesis models and charts

## Run the app on your computer
```bash
pip install -r student-risk-app/requirements.txt
streamlit run student-risk-app/app.py
```

## Tools
Python, Pandas, scikit-learn, Streamlit, Flask, Matplotlib, Seaborn
