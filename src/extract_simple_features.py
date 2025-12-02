
import pandas as pd

df = pd.read_csv('data/packets_synthetic.csv')
# group by source IP and compute simple flow-like features
g = df.groupby('src_ip')
rows=[]
for src,grp in g:
    rows.append({
        'src_ip': src,
        'pkt_count': len(grp),
        'total_bytes': int(grp['length'].sum()),
        'mean_len': float(grp['length'].mean()),
        'max_len': int(grp['length'].max()),
        # label: if any packet from this src had label 1 -> attack
        'label': 1 if grp['label'].max()==1 else 0
    })
out = pd.DataFrame(rows)
out.to_csv('data/features_simple.csv', index=False)
print('Wrote data/features_simple.csv with', len(out), 'rows')
