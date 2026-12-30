#!/bin/zsh
cd /private/tmp/claude-501/s/121676348360/scratchpad/sh; J=3
go(){ xargs -P $J -L 1 ./one.sh; }
for x in 1k 1t 2k 2t 3k 3t 3l; do echo "X=1 homes $x"; done | go
for x in 1b 2b 3b; do echo "X=1 homes $x"; done | go
for x in 1 2 3; do echo "X=1 homes $x"; done | go
echo FLATS_BASE
for x in home lobby landing cafe foster counter nursery street trade pantry; do echo "X=1 $x"; done | go
echo ROOMS_DONE
for st in "1k 1t 2k 2t 3k 3t 3l" "1b 2b 3b" "1 2 3"; do for p in sprig stripe peony damask gingham swallow lemon night; do for r in ${=st}; do echo "PAPER=$p homes $r"; done; [[ $st == "1 2 3" ]] && echo "PAPER=$p home"; done | go; echo "STAGE $st"; done
echo ALL_DONE
