# Unisce ai dati del sito i 16 comuni cremaschi oltre il Serio. Uso: python3 strumenti/cremasco.py aggiunte.json
# Si può rilanciare: quello che c'è già non si aggiunge due volte. Dopo: comuni.py, campi.py con i 16 nomi e --unisci, terreno.py.
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
A=json.load(open(sys.argv[1]));L=lambda f:json.load(open(f'{R}/{f}.json'))
righe=lambda f,d:open(f'{R}/{f}.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in d)+'\n]')
P=L('punti');v={x['id'] for x in P};n=[x for x in A['punti'] if x['id'] not in v];righe('punti',P+n);print('punti',len(P),'+',len(n))
G=L('rogge');v={x['id']:x for x in G}
for a in A['allunga']:
    x=v[a['id']]
    if a['l'][0] in x['l']:continue
    x['l']+=a['l'];x['km']=round(x['km']+a['km'],1);c=(x.get('cc') or x['c']).split(', ');c+=[k for k in a['cc'] if k not in c]
    if len(c)>1:x['cc']=', '.join(c)
n=[x for x in A['rogge'] if x['id'] not in v];righe('rogge',[x for x in G if not x.get('an')]+[x for x in n if not x.get('an')]+[x for x in G+n if x.get('an')]);print('rogge',len(G),'+',len(n))
b=L('base')
def metti(k,d,ch):
    v={json.dumps(ch(x)) for x in b[k]};n=[x for x in d if json.dumps(ch(x)) not in v];b[k]+=n;print(k,'+',len(n))
metti('strade',A['strade'],lambda x:x);metti('ferrovie',A['ferrovie'],lambda x:x);metti('comuni',A['confini'],lambda x:x);metti('centri',A['centri'],lambda x:x[0]);metti('parchi',A['parchi'],lambda x:x['n']);metti('frazioni',[f[:3] for f in A['frazioni']],lambda x:x[0])
for f in A['fiumi']:
    x=next((x for x in b['fiumi'] if x['n']==f['n']),None)
    if x is None:b['fiumi'].append(f)
    elif f['l'][0] not in x['l']:x['l']+=f['l']
b['frazioni'].sort();json.dump(b,open(R+'/base.json','w'),ensure_ascii=False,separators=(',',':'))
