import pandas as pd
import random
import time

# produce a small synthetic "packet" table that we will aggregate into flows
rows = []
now = int(time.time())
# create benign traffic from 3 hosts
benign_ips = ["10.0.0.1","10.0.0.2","10.0.0.3"]
for ip in benign_ips:
    for i in range(50):  # 50 packets per host
        rows.append({
            "timestamp": now + i,
            "src_ip": ip,
            "dst_ip": "10.0.0.5",
            "length": random.randint(40,1500),
            "protocol": random.choice([6,17])  # TCP=6 or UDP=17
        })

# create attacker traffic from one host (scanning + small bursts)
attacker = "10.0.0.200"
for i in range(60):
    # mix of short probe packets (scans) and occasional larger packets
    l = random.choice([40,60,80,120,2000])
    rows.append({
        "timestamp": now + i,
        "src_ip": attacker,
        "dst_ip": "10.0.0.5",
        "length": l,
        "protocol": 6
    })

df = pd.DataFrame(rows)
# add a label per packet: 0 benign, 1 attacker
df['label'] = df['src_ip'].apply(lambda x: 1 if x==attacker else 0)
df.to_csv('data/packets_synthetic.csv', index=False)
print('Wrote data/packets_synthetic.csv, rows=', len(df))
