# Predicting Student Depression Risk with Machine Learning

My BSc Computer Science thesis (AHE Łódź, 2026). The project predicts whether a student is at risk of depression from academic stress and lifestyle factors, and serves the model in a simple web app.

## Results
| Model | Accuracy |
|---|---|
| **Logistic Regression** | **97.03%** |
| Random Forest | 94.06% |

Logistic Regression precision: 94.64%. Most important features included age (11.8%) and study satisfaction (11.5%).

## Data
Kaggle Student Depression Dataset (502 rows).

## What's in this repo
- `notebooks/`: data cleaning, exploration and model training
- `app/`: the Flask web app that makes predictions
- `requirements.txt`: Python packages needed

## How to run the app
```bash
pip install -r requirements.txt
python app/app.py
```

## Tools
Python, Pandas, NumPy, scikit-learn, Flask

*This is a research project, not a medical tool.*
