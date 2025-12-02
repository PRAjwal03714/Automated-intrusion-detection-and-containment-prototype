
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# load scaled train/test
X_train = pd.read_csv('data/X_train_simple.csv').values
y_train = pd.read_csv('data/y_train_simple.csv').values.ravel()
X_test = pd.read_csv('data/X_test_simple.csv').values
y_test = pd.read_csv('data/y_test_simple.csv').values.ravel()

clf = RandomForestClassifier(n_estimators=50, random_state=42)
clf.fit(X_train, y_train)
joblib.dump(clf, 'models/rf_simple.pkl')
print('Saved model to models/rf_simple.pkl')

y_pred = clf.predict(X_test)
print('Test classification report:')
print(classification_report(y_test, y_pred))
