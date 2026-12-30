"""write src/engine/furniture.js from meta.json (every piece, every turn) and the pictures in assets/furn.
ship.py [MERGE.json]  -- MERGE.json: entries of newly drawn views {theme_type_rK: [w,h,cx,cy,ox,oy,mw,mh]}; everything else is kept."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../../'; m=json.load(open(H+'/meta.json'))
if len(sys.argv)>1: m.update(json.load(open(sys.argv[1]))); json.dump(m,open(H+'/meta.json','w'),separators=(',',':'))
M={}
for n,v in m.items():
    th,ty,r=n.split('_'); assert os.path.exists(f'{P}assets/furn/{n}.webp'),'no picture for '+n; M.setdefault(th,{}).setdefault(ty,{})[int(r[1])]=(n,*v)
for th in M:
    for ty,v in M[th].items(): assert len(v) in(1,8) and sorted(v)==list(range(len(v))),f'{th} {ty} has only turns {sorted(v)}'
o=["// Made by tools/furniture (render.py, post.py, ship.py). Do not edit by hand.","// Each piece has 8 pictures, one per eighth of a turn (wall pieces have 1): [picture, w, h, x and y of its middle on the floor, then the solid part's x, y, w, h], in pixels (120 = 1 metre).","export const FURN = {"]
for th in M:
    o.append(f"  {th}: {{"); o+=[f"    {ty}: ["+', '.join(f"[require('../../assets/furn/{a[0]}.webp'), {', '.join(map(str,a[1:]))}]" for k,a in sorted(v.items()))+"]," for ty,v in sorted(M[th].items())]; o.append("  },")
o.append("};"); open(P+'src/engine/furniture.js','w').write('\n'.join(o)+'\n'); print({t:len(v) for t,v in M.items()},len(m),'pictures')
