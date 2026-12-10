#!/bin/bash
# 사용: pipe.sh 입력.hwpx 출력.hwpx 접두
set -e
cd /tmp/claude-0/s/369925512117/scratchpad/w
cp "$1" "$2"; F="$2"; P="$3"
python3 eqauto.py $F u/${P}_eq.json; python3 fracfix.py $F u/${P}_frac.json; python3 glue2.py $F; python3 emptygrp.py $F; python3 eqauto.py $F u/${P}_eq2.json; python3 negsub.py $F; python3 symfix.py $F; python3 supfix.py $F; python3 setglue.py $F; python3 space_before_eq.py $F; python3 wordfix.py $F; python3 fix_lsa.py $F $F
python3 tools/eqcheck.py $F | tail -1
