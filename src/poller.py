
#!/usr/bin/env python3

import time
import os
import glob
import joblib
import pandas as pd
import subprocess

MODEL_PATH = 'models/rf_simple.pkl'
SCALER_PATH = 'models/scaler_simple.pkl'
WATCH_DIR = 'live_in'
PROCESSED = set()
THRESH = 0.7   # attack threshold

def load_models():
    clf = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return clf, scaler

def trigger_block(ip, score):
    cmd = f'./attacks/block_ip_demo.sh {ip} auto_rf rf {score:.3f}'
    try:
        out = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, universal_newlines=True)
        print(out.strip())
    except subprocess.CalledProcessError as e:
        print("Error running containment script:", e.output)

def process_file(path, clf, scaler):
    print("Processing:", path)
    df = pd.read_csv(path)
    feature_cols = ['pkt_count','total_bytes','mean_len','max_len']

    if not all(c in df.columns for c in feature_cols):
        print("Missing feature columns, skipping:", path)
        return

    X = df[feature_cols].values
    X_scaled = scaler.transform(X)
    probs = clf.predict_proba(X_scaled)[:,1]

    for i, row in df.iterrows():
        src = row['src_ip']
        score = float(probs[i])
        print(f" src={src}  score={score:.3f}")

        with open('results/alerts.log','a') as f:
            f.write(f"{time.time():.3f}, {src}, {score:.3f}\n")

        if score >= THRESH:
            print("  -> threshold exceeded! Blocking", src)
            trigger_block(src, score)

def main():
    os.makedirs(WATCH_DIR, exist_ok=True)
    print("Poller watching folder:", WATCH_DIR)
    clf, scaler = load_models()

    while True:
        files = sorted(glob.glob(os.path.join(WATCH_DIR, '*.csv')))
        for f in files:
            if f not in PROCESSED:
                process_file(f, clf, scaler)
                PROCESSED.add(f)

        time.sleep(1)

if __name__ == '__main__':
    main()
