
#!/bin/bash
IP="$1"
REASON="$2"
MODEL="$3"
SCORE="$4"

mkdir -p results
echo "$(date '+%Y-%m-%d %H:%M:%S')  BLOCKED ${IP}  reason=${REASON}  model=${MODEL}  score=${SCORE}" >> results/containment_demo.log
echo "Demo block executed for ${IP} (logged to results/containment_demo.log)"
