from sklearn.tree import DecisionTreeClassifier
import numpy as np

# ---------------- TRAINING DATA ---------------- #

# [marks, attendance]

X = np.array([
    [95, 95],
    [85, 90],
    [75, 80],
    [65, 78],
    [50, 60],
    [35, 50],
    [20, 40]
])

# Labels

y = np.array([
    "Excellent",
    "Excellent",
    "Good",
    "Good",
    "Average",
    "At Risk",
    "At Risk"
])

# ---------------- MODEL ---------------- #

model = DecisionTreeClassifier()

model.fit(X, y)

# ---------------- PREDICTION FUNCTION ---------------- #

def predict_student(marks, attendance):

    prediction = model.predict(
        [[marks, attendance]]
    )

    return prediction[0]