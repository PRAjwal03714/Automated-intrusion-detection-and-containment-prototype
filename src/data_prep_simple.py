import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os
import numpy as np

# Load features
df = pd.read_csv('data/features_simple.csv')

# Select feature columns (these must match extract_simple_features output)
feature_cols = ['pkt_count','total_bytes','mean_len','max_len']
if not all(c in df.columns for c in feature_cols):
    raise SystemExit(f"Missing expected feature columns. Found: {list(df.columns)}")

X = df[feature_cols].values
y = df['label'].values

# Check class counts to decide whether to stratify
(unique, counts) = np.unique(y, return_counts=True)
class_counts = dict(zip(unique, counts))
print("Class counts:", class_counts)

# If any class has fewer than 2 samples, do NOT stratify (safe for tiny toy data)
stratify_arg = y if all(c >= 2 for c in counts) else None
if stratify_arg is None:
    print("Dataset too small for stratified split; performing simple random split.")
else:
    print("Using stratified split.")

# split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.4, random_state=42, stratify=stratify_arg
)

# scale
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

os.makedirs('models', exist_ok=True)
joblib.dump(scaler, 'models/scaler_simple.pkl')

pd.DataFrame(X_train_s, columns=feature_cols).to_csv('data/X_train_simple.csv', index=False)
pd.DataFrame(X_test_s, columns=feature_cols).to_csv('data/X_test_simple.csv', index=False)
pd.Series(y_train).to_csv('data/y_train_simple.csv', index=False)
pd.Series(y_test).to_csv('data/y_test_simple.csv', index=False)

print('Prepared scaled train/test and saved scaler to models/scaler_simple.pkl')
print('Files created:')
print(' - data/X_train_simple.csv')
print(' - data/X_test_simple.csv')
print(' - data/y_train_simple.csv')
print(' - data/y_test_simple.csv')
