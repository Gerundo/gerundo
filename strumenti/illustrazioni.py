# Prende le illustrazioni da una cartella (nome del file = id della scheda, es. farnia.png), le rimpicciolisce in
# sito/i/ill-*.webp e riscrive natura_immagini.json. Poi: voci.py, natura.py.
# Le tavole antiche hanno autore, anno e fonte in strumenti/tavole.json (id: {a,u,c,t}; t = titolo se diverso dalla scheda; c = ritaglio in frazioni, sinistra
# alto destra basso). Chi non è lì è un'illustrazione generata con AI.
# Uso: python3 strumenti/illustrazioni.py CARTELLA
import sys,os,glob,json
from PIL import Image
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito');R=S+'/dati'
N={v['id'][5:]:v['n'] for u in('natura','voci') for v in json.load(open(f'{R}/{u}.json'))}
ignoti=[]
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tavole.json')))
for f in sorted(glob.glob(os.path.join(sys.argv[1],'*'))) if len(sys.argv)>1 else []:
    i,e=os.path.splitext(os.path.basename(f));i=i.lower().strip()
    if e.lower() not in('.png','.jpg','.jpeg','.webp'):continue
    if i not in N:ignoti.append(i);continue
    im=Image.open(f).convert('RGB');c=T.get(i,{}).get('c')
    if c:im=im.crop([int(v*(im.width,im.height)[k%2]) for k,v in enumerate(c)])
    im.thumbnail((1100,1100));im.save(f'{S}/i/ill-{i}.webp',quality=82)
O={}
for f in sorted(glob.glob(S+'/i/ill-*.webp')):
    i=os.path.basename(f)[4:-5];O[i]={'s':f'i/ill-{i}.webp','t':T.get(i,{}).get('t',N[i]),'a':T[i]['a'] if i in T else 'Illustrazione generata con AI, in attesa di una foto','u':T[i]['u'] if i in T else '','d':list(Image.open(f).size),'ill':1}
json.dump(O,open(R+'/natura_immagini.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(O),'illustrazioni');print('nomi non riconosciuti:',ignoti) if ignoti else None
