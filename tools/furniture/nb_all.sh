#!/bin/zsh
cd /private/tmp/claude-501/s/121676348360/scratchpad/fu
L=bath,toilet,basin,towelrail,bathmirror,hood,wallshelf,ladder,worktop
for t in green purple red cream; do ./run.sh nb_$t $t $L r0,r1,r2,r3,r4,r5,r6,r7 2 > nb_$t.txt 2>&1; ../v/bin/python heal.py nb_$t $t; ../v/bin/python ink2.py nb_$t qnb_$t; echo THEME_OK $t $(ls qnb_$t | wc -l); done
