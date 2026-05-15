import numpy as np
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import joblib

X = np.load("X.npy")
y = np.load("y.npy")

svm = SVC(probability=True)
rf = RandomForestClassifier(n_estimators=100)
lr = LogisticRegression(max_iter=1000)

svm.fit(X, y)
rf.fit(X, y)
lr.fit(X, y)

joblib.dump(svm, "svm.pkl")
joblib.dump(rf, "rf.pkl")
joblib.dump(lr, "lr.pkl")

print("Models trained and saved successfully")
