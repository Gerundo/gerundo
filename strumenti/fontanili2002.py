# Unisce il censimento provinciale (rilievi 1998-2004) ai fontanili della mappa: misure e piante comuni.
# Le specie rare o protette non entrano mai: passa solo quello che sta in COMUNI.
# uso: python3 strumenti/fontanili2002.py <fontanili2002.json estratto dal libro>
import json,sys,re,math,difflib,os,unicodedata
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
L=json.load(open(sys.argv[1]));P=[x for x in json.load(open(R+'/punti.json')) if x['k']=='f'];COM={c['n'] for c in json.load(open(R+'/comuni.json'))}
COMUNI=['Quercus robur','Alnus glutinosa','Salix alba','Ulmus minor','Acer campestre','Robinia pseudoacacia','Platanus hybrida','Prunus avium','Cornus sanguinea','Sambucus nigra','Corylus avellana','Crataegus monogyna','Prunus spinosa','Rubus ulmifolius','Ligustrum vulgare','Iris pseudacorus','Nasturtium officinale','Humulus lupulus','Populus nigra','Viburnum opulus','Typha latifolia','Euonymus europaeus','Morus alba','Hedera helix','Clematis vitalba','Frangula alnus','Juglans regia','Ailanthus altissima']
def piante(t):
    t=re.sub(r'(?<=[a-z])/(?=[a-z])','l',t); t=re.sub(r'\bCornus(?=s)','Cornus ',t)
    w=re.findall(r'([A-Z][a-z]{3,})\.? \(?([a-z]{4,})',t); o=[]
    for s in COMUNI:
        g,e=s.split()
        if any(difflib.SequenceMatcher(None,a,g).ratio()>=.8 and difflib.SequenceMatcher(None,b,e).ratio()>=.78 for a,b in w):o.append(s)
    return o
nm=lambda s:re.sub(r'^(del|dei|della|delle|di|dal|il|la|le|i|el) ','',re.sub(r'[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip()).strip()
def dist(a,b):return math.hypot((a[0]-b[0])*math.cos(math.radians(a[1]))*111320,(a[1]-b[1])*111320)
num=lambda s:float(s.replace(',','.')) if s and re.fullmatch(r'\d+(,\d+)?',s) else None
C=[]
for i,y in enumerate(L):
    if y['c'] not in COM:continue
    for x in P:
        d=dist(y['p'],x['p']) if y.get('p') else None
        n=difflib.SequenceMatcher(None,nm(y['n']),nm(x['n'])).ratio()
        if d is not None and d<60: C.append((d-100*n,i,x['id'],d,n))
        elif d is not None and d<250 and n>.75: C.append((d,i,x['id'],d,n))
        elif (d is None or d>2000) and n>.88 and x.get('c')==y['c']: C.append((300,i,x['id'],d,n))
C.sort();u=set();v=set();o={};dubbi=[]
for s,i,k,d,n in C:
    if i in u or k in v:continue
    u.add(i);v.add(k);y=L[i];a=y.get('data','').split('/')
    an=int(a[-1]) if a[-1].isdigit() else None; an=an and (an+1900 if an>90 and an<100 else an+2000 if an<10 else None)
    e={'pg':y['pg'],'n':y['n'].title()}
    if an:e['a']=an
    for q,mx in(('lar',40),('scavo',8),('acqua',3)):
        z=num(y.get(q)); 
        if z and z<=mx:e[q]=z
    z=y.get('forma','').lower()
    z=next((b for a,b in(('diverticol','ramo laterale della roggia'),('dendrit','ramificata'),('ombrello',"a manico d'ombrello"),('y','a Y'),('rettang','rettangolare, allungata'),('t"','a T'),('l','a L'),('i.','a L')) if a in z.replace('allungala','allungata') and not(a=='l' and ('goccia' in z or 'irreg' in z or 'quadr' in z or 'falc' in z))),None)
    if z:e['fo']=z
    p=piante(y['veg'])
    if p:e['ve']=p
    o[k]=e
    if n<.6:dubbi.append((y['n'],next(x['n'] for x in P if x['id']==k),round(d)))
json.dump(o,open(R+'/fontanili2002.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(o),'abbinati su',sum(y['c'] in COM for y in L));print('nomi diversi',dubbi)
print('fuori',[(y['n'],y['c']) for i,y in enumerate(L) if y['c'] in COM and i not in u])
from collections import Counter
print(Counter(p for e in o.values() for p in e.get('ve',[])));print(Counter(e.get('fo') for e in o.values()));print(Counter(e.get('a') for e in o.values()),sum('acqua' in e for e in o.values()),sum('scavo' in e for e in o.values()),sum('lar' in e for e in o.values()))
print([e.get('acqua') for e in o.values()])
