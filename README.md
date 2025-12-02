# Automated Intrusion Detection and Containment — Preliminary Implementation 

## Overview
This repository contains the prototype implementation for the course project “Automated Intrusion Detection and Containment.”

The system demonstrates a working end-to-end IDS + automated containment pipeline:

- Synthetic traffic generation or (future) pcap-based conversion,
- Feature aggregation per source IP,
- A trained Random Forest detection model,
- A real-time Poller service watching a directory for incoming feature CSVs,
- Automated containment (safe demo script) triggered on high anomaly scores,
- Structured alert and containment logs.

This is a preliminary prototype, designed for controlled environments.  
A full multi-VM deployment (SEED lab) can extend this pipeline by feeding real packet captures into the Poller.

---

## Repository Structure

```
project_ids/
 ├── src/
 │    ├── make_synthetic.py
 │    ├── extract_simple_features.py
 │    ├── data_prep_simple.py
 │    ├── train_rf_simple.py
 │    ├── predict_demo.py
 │    ├── poller.py
 │    ├── convert_pcap_to_features.py      (optional, for real packets)
 │    └── capture_and_convert.sh           (optional)
 │
 ├── attacks/
 │    └── block_ip_demo.sh                # safe containment script
 │
 ├── models/
 │    ├── rf_simple.pkl                   # trained ML model
 │    └── scaler_simple.pkl               # feature scaler
 │
 ├── data/
 │    ├── packets_synthetic.csv
 │    ├── features_simple.csv
 │    ├── X_train_simple.csv
 │    ├── X_test_simple.csv
 │    ├── y_train_simple.csv
 │    └── y_test_simple.csv
 │
 ├── live_in/                             # watched by poller
 ├── results/
 │    ├── alerts.log                      # detection log
 │    └── containment_demo.log            # containment actions
 │
 ├── main.pdf                              # final report
 └── README.md
```

---

## Quick Start (Linux/macOS)

### 1. Activate virtual environment
```bash
cd ~/Documents/SNS_Project/project_ids
source venv/bin/activate
```

### 2. (Optional) Regenerate synthetic data
```bash
python src/make_synthetic.py
python src/extract_simple_features.py
python src/data_prep_simple.py
```

### 3. Train the Random Forest model
```bash
python src/train_rf_simple.py
```

### 4. Start the real-time Poller (Terminal 1)
```bash
python src/poller.py
```

You should see:
```
Poller watching folder: live_in
```

### 5. Trigger detection using a test batch (Terminal 2)
```bash
cd ~/Documents/SNS_Project/project_ids
source venv/bin/activate
cp data/features_simple.csv live_in/test_batch.csv
```

### 6. View logs
```bash
cat results/alerts.log
cat results/containment_demo.log
```

Example log entry:
```
BLOCKED 10.0.0.200  reason=auto_rf  model=rf  score=0.740
```

---

## Safety Warnings
- Do NOT run attack or flood scripts on real networks.
- The containment script in this prototype is non-destructive (just logs).
- Real containment (iptables) must only be executed inside an isolated Linux VM.

---

## Notes for SEED Lab Integration (Future work)
A monitor VM could:
1. Capture traffic (`tcpdump -w capture.pcap`)
2. Convert packets → CSV (`tshark`)
3. Convert CSV → features (`convert_pcap_to_features.py`)
4. Export the features CSV into `live_in/`  
   → The Poller and ML model remain unchanged.
