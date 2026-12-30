#!/bin/zsh
# one.sh ENV=VAL script [arg]
cd /private/tmp/claude-501/s/121676348360/scratchpad/sh; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; export "$1"
nice -n 5 ../v/bin/python $2.py $3 > "log/$2_$3_${1//=/_}.txt" 2>&1 || echo "FAIL $*"
