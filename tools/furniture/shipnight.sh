#!/bin/zsh
# shipnight.sh THEME... : shadows, the clear-topped tables take over the old names, then into the game
cd /private/tmp/claude-501/s/121676348360/scratchpad/fu
P=/Users/ishani/Desktop/Projects/potted; O=$PWD/shipout; mkdir -p $O; rm -f $O/*.webp(N)
a=(); for t in $@; do a+=(nn_${t}:qnn_${t}); done
OUT=$O ../v/bin/python floor.py $a || exit 1
../v/bin/python - $O <<'Y'
import json,os,sys
O=sys.argv[1]; M=json.load(open('merge.json')); N={}; sw={'coffeebare':'coffeetable','roundbare':'roundtable','sidebare':'sidetable','consolebare':'console'}
for n,v in M.items():
    t,ty,r=n.split('_'); nn=f'{t}_{sw.get(ty,ty)}_{r}'
    if nn!=n: os.replace(f'{O}/{n}.webp',f'{O}/{nn}.webp')
    N[nn]=v
json.dump(N,open('merge.json','w')); print(len(N),sorted({k.split("_")[1] for k in N}))
Y
cp $O/*.webp $P/assets/furn/ && ../v/bin/python $P/tools/furniture/ship.py $PWD/merge.json
