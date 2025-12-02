
import joblib
import pandas as pd

# Load scaler and model
scaler = joblib.load('models/scaler_simple.pkl')
clf = joblib.load('models/rf_simple.pkl')

# Load test rows
X_test = pd.read_csv('data/X_test_simple.csv')
y_test = pd.read_csv('data/y_test_simple.csv').values.ravel()

# Predict
probs = clf.predict_proba(X_test)[:,1]
preds = clf.predict(X_test)

# Output nicely
out = X_test.copy()
out['pred'] = preds
out['prob_attack'] = probs
out['label'] = y_test

print(out)
