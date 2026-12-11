#!/bin/bash
# 확통 수식 처리 한 단원: kh/k${i}_b.hwpx → kh/k${i}_c.hwpx
set -e
i=$1
cd /tmp/claude-0/s/369925512117/scratchpad/w
python3 kh_merge.py kh/k${i}_b.hwpx kh/k${i}_m.hwpx > kh/merge$i.log
python3 kh_merge.py kh/k${i}_m.hwpx kh/k${i}_m.hwpx > kh/merge${i}b.log
python3 kh_fix.py $i kh/k${i}_m.hwpx kh/k${i}_f.hwpx > kh/fix$i.log
python3 kh_text.py kh/k${i}_f.hwpx kh/k${i}_t.hwpx kh/text$i.log > kh/text${i}.out
python3 kh_merge.py kh/k${i}_t.hwpx kh/k${i}_c.hwpx > kh/merge${i}c.log
python3 new_rules.py d 0 kh/k${i}_c.hwpx kh/k${i}_c.hwpx > kh/nr$i.log
python3 nr/fin2.py kh/k${i}_c.hwpx > kh/fin$i.log
python3 nr/fix3.py d 0 kh/k${i}_c.hwpx kh/k${i}_c.hwpx > kh/fix3_$i.log
python3 kh_eq.py kh/k${i}_c.hwpx kh/k${i}_c.hwpx > kh/kheq$i.log


python3 kh_eq2.py kh/k${i}_c.hwpx kh/k${i}_c.hwpx > kh/kheq2_$i.log
python3 kh_ids.py kh/k${i}_c.hwpx kh/k${i}_c.hwpx > kh/ids$i.log
python3 dumpq.py kh/k${i}_c.hwpx > kh/k${i}.txt 2>/dev/null
echo "unit $i done"
