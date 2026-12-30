import json,os,hanging as hang
from multiprocessing import Pool
def job(a): return hang.make(*a)
if __name__=='__main__':
    with Pool(4) as p: m=dict(p.map(job,[(n,s,d,'hg') for n in hang.PAL for s in(1,2,3) for d in(False,True)],chunksize=1))
    json.dump(m,open('hg/meta.json','w')); print(len(m))
