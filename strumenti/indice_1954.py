# indice_1954.py <cartella 54>
# Scrive C54 per sito/app.js: quali tessere del 1954 a colori esistono e quali sono piene (senza trasparenza).
# Per livello: [prima riga, [righe uguali, prima colonna, ultima, prima piena, ultima piena], ...]. Serve numpy e pillow.
import sys,os,json,collections,numpy as np
from PIL import Image
D=sys.argv[1];O={}
for z in('13','15','17'):
    R=collections.defaultdict(dict)
    for x in os.listdir(f'{D}/{z}'):
        if x.isdigit():
            for f in os.listdir(f'{D}/{z}/{x}'):R[int(f[:-5])][int(x)]=np.asarray(Image.open(f'{D}/{z}/{x}/{f}').convert('RGBA'))[...,3].min()==255
    y0=min(R);assert sorted(R)==list(range(y0,max(R)+1));L=[y0]
    for y in sorted(R):
        t=sorted(R[y]);p=[x for x in t if R[y][x]];assert t==list(range(t[0],t[-1]+1)),(z,y,'buco')
        assert p==(list(range(p[0],p[-1]+1)) if p else []),(z,y,'piene a pezzi')
        v=[t[0],t[-1]]+([p[0],p[-1]] if p else [1,0])
        if len(L)>1 and L[-1][1:]==v:L[-1][0]+=1
        else:L.append([1]+v)
    O[z]=L
print(json.dumps(O,separators=(',',':')))
