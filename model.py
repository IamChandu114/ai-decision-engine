import numpy as np
from sklearn.linear_model import LogisticRegression

# Dummy training data
# [income, credit_score, loan_amount]
X = np.array([
    [30000, 650, 100000],
    [50000, 720, 200000],
    [20000, 600, 150000],
    [80000, 780, 300000],
    [25000, 580, 120000]
])

# 1 = good, 0 = bad
y = np.array([0, 1, 0, 1, 0])

model = LogisticRegression()
model.fit(X, y)

def predict_risk(data):
    prediction = model.predict_proba([data])[0][1]
    return prediction
