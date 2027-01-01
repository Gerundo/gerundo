# Nomi delle frazioni, da OpenStreetMap (ODbL). Uso: python3 strumenti/frazioni.py risposta-overpass.json
# Domanda: nwr["place"~"^(village|hamlet|suburb|quarter|neighbourhood)$"]["name"](45.20,9.40,45.56,9.82);out center tags;
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
b=json.load(open(R+'/base.json'));P=b['per'];pul=lambda s:s.replace('’',"'")
comuni={pul(y['n']) for y in json.load(open(R+'/comuni.json'))}|{'Credera'}
FUORI={'Crema Nuova','Le Villette','Revellino','Campo di Marte','Cadilana Alta','Cadilana Bassa','Passarera Corte','San Giorgio in Prato'}
VICINE={'San Bernardino','Castelnuovo','Vergonzana','Vidolasco'} # appena oltre il Serio, nei comuni della mappa
GIUSTO={'San Bartolemeo dei Morti':'San Bartolomeo dei Morti','Cascine bruciate':'Cascine Bruciate'}
def dentro(x,y):
    r=False
    for i in range(len(P)):
        (a,d),(q,w)=P[i],P[i-1]
        if (d>y)!=(w>y) and x<(q-a)*(y-d)/(w-d)+a:r=not r
    return r
O={}
for x in json.load(open(sys.argv[1]))['elements']:
    t=x['tags'];n=pul(t['name']);c=x.get('center',x);p=[round(c['lon'],5),round(c['lat'],5)]
    if t['place'] not in('village','hamlet','suburb','quarter','neighbourhood') or n in comuni or n in FUORI or n.startswith('Cascina '):continue
    if not(dentro(*p) or n in VICINE):continue
    if any(((p[0]-c[0])*78)**2+((p[1]-c[1])*111)**2<.09 for _,c in b['centri']):continue # sotto il nome del comune non si legge
    n=GIUSTO.get(n,n);O[n]=[n,p,1 if t['place'] in('village','suburb') or n in('Azzano','Prada','Vidolasco','Tormo','Barbuzzera') else 2]
# su OpenStreetMap il quartiere manca: il nome va accanto al santuario
s=next((x for x in json.load(open(R+'/punti.json')) if 'Santa Maria della Croce' in x['n'] and x.get('p')),None)
if s and 'Santa Maria della Croce' not in O:O['Santa Maria della Croce']=['Santa Maria della Croce',[round(s['p'][0],5),round(s['p'][1]-.0009,5)],1]
b['frazioni']=sorted(O.values());json.dump(b,open(R+'/base.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(O),[(n,k) for n,_,k in b['frazioni']],s and s['n'])
