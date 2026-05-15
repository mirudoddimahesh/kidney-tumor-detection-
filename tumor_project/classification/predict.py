import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, 'models')

svm = joblib.load(os.path.join(MODEL_DIR, 'svm.pkl'))
rf = joblib.load(os.path.join(MODEL_DIR, 'rf.pkl'))
lr = joblib.load(os.path.join(MODEL_DIR, 'lr.pkl'))


def classify(features):
    p1 = svm.predict_proba([features])[0]
    p2 = rf.predict_proba([features])[0]
    p3 = lr.predict_proba([features])[0]

    tumor_prob = (0.4 * p1[1]) + (0.3 * p2[1]) + (0.3 * p3[1])
    healthy_prob = 1 - tumor_prob

    if tumor_prob > healthy_prob:
        return "Tumor", round(tumor_prob * 100, 2)
    else:
        return "Healthy", round(healthy_prob * 100, 2)
