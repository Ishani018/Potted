"""the GPU now and then drops a material and leaves a pure black patch: find those views and draw them again. heal.py DIR theme"""
import cv2,glob,sys,re,subprocess,collections
d,th=sys.argv[1:3]; last={}
for go in range(4):
    bad=collections.defaultdict(list)
    for f in glob.glob(f'{d}/{th}_*_c.png'):
        i=cv2.imread(f,-1); n=int(((i[...,3]>250)&(i[...,:3].max(2)<3)).sum()); k=re.search(th+r'_(\w+?)_(r\d)_c',f).groups()
        if n>800 and last.get(k)!=n: bad[k[1]].append(k[0]); last[k]=n
    print(go,dict(bad),flush=True)
    if not bad: break
    for v,ts in bad.items(): subprocess.run(['./run.sh',d,th,','.join(ts),v,'3'],stdout=subprocess.DEVNULL)
