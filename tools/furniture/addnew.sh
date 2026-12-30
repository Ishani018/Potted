#!/bin/zsh
# addnew.sh theme... : take finished new pieces (qnb_theme) into the game: soft shadow, picture, sizes
cd /private/tmp/claude-501/s/121676348360/scratchpad/fu; T=~/Desktop/Projects/potted/tools/furniture; rm -rf shin_n shout_n; mkdir shin_n shout_n
../v/bin/python - $* <<'P'
import json,glob,sys
from PIL import Image
out={}
for t in sys.argv[1:]:
    m=json.load(open(f'qnb_{t}/meta.json')); org={}
    for f in glob.glob(f'nb_{t}/meta_*.json'): org.update(json.load(open(f)))
    miss=[n for n in m if n not in org]; print(t,len(m),'no anchor for',miss)
    for n,q in m.items():
        if n in org: o=org[n]; out[n]=[q['w'],q['h'],round(o['cx']-q['x0']),round(o['cy']-q['y0']),q['ox'],q['oy'],q['mw'],q['mh']]; Image.open(f'qnb_{t}/{n}.png').save(f'shin_n/{n}.webp',quality=95,method=4,exact=True)
json.dump(out,open('merge.json','w'))
P
cp shin_n/*.webp ~/Desktop/Projects/potted/assets/furn/; ../v/bin/python $T/shadow.py shin_n ~/Desktop/Projects/potted/assets/furn; python3 $T/ship.py merge.json
