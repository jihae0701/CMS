#!/bin/bash
cd /tmp/claude-0/s/369925512117/scratchpad/w
for i in "$@"; do
  echo "=== unit $i $(date +%T)"
  bash pipe.sh um/m${i}_a.hwpx um/m${i}_b.hwpx ../um/m$i > um/m${i}_pipe.log 2>&1; tail -1 um/m${i}_pipe.log
  python3 autoconv.py um/m${i}_b.hwpx um/m${i}_c.hwpx um/m${i}_conv.txt 2>&1 | tail -2
  python3 autofix2.py um/m${i}_c.hwpx 2>&1 | tail -2
  python3 autofix2.py --latex um/m${i}_c.hwpx 2>&1 | tail -2
  python3 fix_lsa.py um/m${i}_c.hwpx um/m${i}_c.hwpx 2>&1 | tail -1
  python3 tools/eqcheck.py um/m${i}_c.hwpx | tail -1
  echo "done $i $(date +%T)"
done
