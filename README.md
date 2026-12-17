# Predicting Student Depression Risk with Machine Learning

My BSc Computer Science thesis (AHE Łódź, 2026). The project predicts whether a student is at risk of depression from academic stress and lifestyle factors, and serves the model in a simple Flask web app.

## Results
Tested on 101 students held back from training (20% of the data).

| Model | Accuracy | F1 score |
|---|---|---|
| **Logistic Regression** | **97.03%** | **97.25%** |
| Random Forest | 94.06% | 94.64% |

Logistic Regression caught every student with depression in the test set (recall 1.00) with 0.95 precision.

![Confusion matrix](data/confusion_matrix.png)

![Feature importance](data/feature_importance.png)

## Data
[Kaggle Student Depression Dataset](https://www.kaggle.com/), 502 students, 10 features: gender, age, academic pressure, study satisfaction, sleep duration, dietary habits, suicidal thoughts, study hours, financial stress and family history of mental illness. The classes are balanced (252 with depression, 250 without).

## What's in this repo
- `notebooks/01_data_exploration.ipynb`: data checks, charts, cleaning, model training and evaluation
- `app/`: the Flask web app (`app.py` and the `templates/index.html` form)
- `data/`: the dataset, saved models (`depression_model.pkl` is the Logistic Regression used by the app) and charts
- `requirements.txt`: Python packages needed

## How to run the app
```bash
pip install -r requirements.txt
python app/app.py
```
Then open http://127.0.0.1:5000 in your browser.

## Tools
Python, Pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Flask

*This is a research project, not a medical or diagnostic tool.*
