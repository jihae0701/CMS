#!/bin/sh
# CLIMATH(C) 확률과 통계 앞표지를 처음부터 끝까지: 검은 글씨(자리 DX) → 오른쪽 아래 명도 +8 → 위아래 선 → 색 경계 가운데
# sh climath_cover_c_prob_all.sh <표지> <임시 폴더> <나갈 그림>   (환경 변수 DX=제목 옮김 px, 기본 -8.4)
set -e; T=$(dirname "$0")
OUT=$2/1.png python3 $T/climath_cover_c_prob_black.py $1
python3 $T/climath_cover_c_prob_light.py $2/1.png $2/2.png 8
python3 $T/climath_cover_c_prob_line.py $2/2.png $2/3.png $1/시안/이전_CLIMATH_c_미적분2_앞표지_각진선.png
python3 $T/climath_cover_c_split.py 확률과통계 $2/3.png $3
