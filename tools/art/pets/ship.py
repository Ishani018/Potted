import cv2,re,json,os,glob
from concurrent.futures import ThreadPoolExecutor as T
P='/Users/ishani/Desktop/Projects/potted/'; O=P+'assets/pets2/'; os.makedirs(O,exist_ok=True); M=340
s=open(P+'src/engine/petAnim.js').read(); i=s.index('PET_POSES'); fr={m[1]:{int(a):b for a,b in re.findall(r"(\d+): \{ src: require\('../../assets/petsheets/(\w+)\.png'\)",m[2])} for m in re.finditer(r"^  (\w+): \{\n(.*?)^  \}",s[:i],re.M|re.S)}
po=json.loads(re.search(r"PET_POSES = (\{.*\});",s,re.S)[1]); used={}
def add(path,name): used[name]=path; im=cv2.imread(path,-1); assert im is not None,path; return im.shape[1],im.shape[0]
def fig(path,name,r=None,base=None):
    w,h=add(path,name); return dict(n=name,r=round(h/base if r is None else r,3),a=round(w/h,3))
E={}; kinds=dict(storm='dog',brownie='dog',aki='dog',cherry='dog')
for k,p in po.items():
    f=fr[k]; q=lambda n:f'trace/t3/{f[n]}.png'; b=cv2.imread(q(p['sit'][0]),-1).shape[0]; E[k]=dict(kind=kinds.get(k,'cat'),nap=k in('koazy','ebonyandivory'),poses={po_:[fig(q(n),f[n],base=b) for n in p[po_]] for po_ in('sit','stand','walk','groom','stretch','rest','sleep')})
E['oreo']['poses']['stand']=E['oreo']['poses']['stand'][:0]; E['milk']['poses']['stand']=[]
st=lambda n:f'trace/t2/{n}.png'
for k,pose,n,r in (('aki','sit','aki',1.),('brownie','stand','brownie',1.0),('cherry','sleep','cherry',.56),('george','groom','george',1.02),('koazy','sleep','koazysleeping',.56),('milk','stretch','milk',1.22),('oreo','rest','oreo',.50),('storm','sit','storm',1.02),('tiger','sit','tiger',1.)): E[k]['poses'][pose].insert(0,fig(st(n),'my_'+n,r))
e=fig(st('ebonyandivory'),'my_ebonyandivory',.80); E['ebonyandivory']['poses']=dict(sleep=[e]); E['martin']=dict(kind='cat',nap=False,poses=dict(sit=[fig(st('martin'),'my_martin',1.12)]))
F=lambda n:f'trace/t3/{n}.png'
for k,kind,nap,ps in (('biscuit','dog',0,dict(sit=[('biscuit',1)],sleep=[('biscuitsleep',.60)])),('marmalade','cat',0,dict(sit=[('marmalade',1)])),('honey','cat',0,dict(sit=[('marmaladealt',1)])),('soot','dog',0,dict(stretch=[('soot',.95)])),('cloud','dog',0,dict(sit=[('cloud',1)])),('smoky','cat',1,dict(sleep=[('smoky',.72)])),('maple','dog',0,dict(sit=[('maple',1)])),('clover','rabbit',0,dict(sit=[('clover',1.05)])),('pudding','dog',0,dict(rest=[('pudding',.62)])),('whisper','cat',0,dict(rest=[('whisper',.66)])),('inky','cat',1,dict(sleep=[('inky',.62)])),('mocha','dog',0,dict(sit=[('mocha',.85)]))): E[k]=dict(kind=kind,nap=bool(nap),poses={a:[fig(F(n),n,r) for n,r in b] for a,b in ps.items()})
def w(kv):
    n,p=kv; im=cv2.imread(p,-1); z=min(1,M/max(im.shape[:2])); im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_AREA) if z<1 else im; cv2.imwrite(O+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,92]); return os.path.getsize(O+n+'.webp')
with T(4) as ex: tot=sum(ex.map(w,used.items()))
order=('sit','stand','rest','stretch','groom','sleep','walk'); L=["// The pets: Potted's own drawings, traced with smooth edges (tools/art/pets). Written by tools/art/pets/ship.py.","// Each picture: src, r = its height when the pet sitting is 1, a = width / height.","const S = {"]+[f"  {n}: require('../../assets/pets2/{n}.webp')," for n in sorted(used)]+["};","const f = (n, r, a) => ({ src: S[n], r, a });","export const PET_ART = {"]
still={}
for k,e in E.items():
    ps={p:e['poses'][p] for p in order if e['poses'].get(p)}; L.append(f"  {k}: {{ kind: '{e['kind']}', nap: {str(e['nap']).lower()}, poses: {{ "+', '.join(p+': ['+', '.join(f"f('{q['n']}', {q['r']}, {q['a']})" for q in v)+']' for p,v in ps.items())+' } },')
    mine=[q['n'] for v in ps.values() for q in v if q['n'].startswith('my_')]; still[k]=mine[0] if mine else next(iter(ps.values()))[0]['n']
L+=["};","// one picture of each pet, for cards, books and lists","export const PET_STILLS = {"]+[f"  {k}: S.{n}," for k,n in still.items()]+["};",""]; open(P+'src/engine/petFrames.js','w').write('\n'.join(L)); print(len(E),'pets',len(used),'pictures',tot//1024,'KB')
