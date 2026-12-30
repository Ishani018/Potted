# contact sheet of the full-grown hanging plants
import json; from PIL import Image
m=json.load(open('hg/meta.json')); W=Image.new('RGB',(1900,560),(214,176,140))
for i,k in enumerate(('petunia','jasmine','bougainvillea','philodendron','stringofpearls')):
    for j,s in enumerate(('b','f')):
        a=m[f'{k}_3'][j]; z=.85
        if a: im=Image.open(f'hg/{k}_3{s}.png'); im=im.resize((int(a['w']*z),int(a['h']*z)),3); W.paste(im,(int(190+i*380-a['ax']*z),int(150-a['ay']*z)),im)
W.save('hv.png')
