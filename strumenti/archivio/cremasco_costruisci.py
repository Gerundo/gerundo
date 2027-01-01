# Aggiunte per i 16 comuni cremaschi: dati/ (strati regionali e OSM via Overture) -> aggiunte.json, poi unite ai file del sito.
import json,re,math,collections,unicodedata,difflib,hashlib,sys,os
from shapely.geometry import *
from shapely.ops import linemerge,unary_union,nearest_points
from shapely.strtree import STRtree
from shapely import wkt
os.environ.setdefault('CAMPI_TMP','/root/lavoro/tmp');sys.path.insert(0,'/root/lavoro/gerundo/strumenti');import campi as cmp
S='/root/lavoro/gerundo/sito/dati/';J=lambda n:[x for x in json.load(open(f'/root/lavoro/dati/{n}.json')) if not isinstance(x,dict) or x.get('geometry') or x.get('g')]
import subprocess
H=lambda n:json.loads(subprocess.run(['git','-C','/root/lavoro/gerundo','show','main:sito/dati/'+n],capture_output=True,text=True).stdout) # il sito com'è oggi
KX=math.cos(math.radians(45.4))*111320;KY=111320
dist=lambda a,b:math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KY);rd=lambda p:[round(p[0],5),round(p[1],5)]
N16=["Camisano","Casaletto di Sopra","Castel Gabbiano","Castelleone","Cumignano sul Naviglio","Fiesco","Genivolta","Gombito","Izano","Madignano","Offanengo","Romanengo","Salvirola","Soncino","Ticengo","Trigolo"]
COM=json.load(open(S+'comuni.json'));com=[(c['n'],Polygon(cmp.confine(c['n'])).buffer(0)) for c in COM]
def comune(p):
    q=Point(p);return next((n for n,g in com if g.contains(q)),'')
b=H('base.json');P=H('punti.json');R0=H('rogge.json')
per=Polygon(b['per']).buffer(0);pb=per.buffer(.0022)
U16=unary_union([g for n,g in com if n in N16])
est=unary_union([g for n,g in com if n in N16 or next(c for c in COM if c['n']==n)['pr']!='Lodi']).intersection(box(9.64,45.22,9.95,45.51))
W=est.difference(pb).buffer(-.00002).buffer(.00002)   # quello che la mappa di oggi non copre
W=unary_union([g for g in(W.geoms if hasattr(W,'geoms') else [W]) if g.area*KX*KY>2e5 and g.centroid.x>9.68 or g.intersects(U16)])
IN=lambda p:W.contains(Point(p))
print('area nuova km2',round(W.area*KX*KY/1e6),'i 16:',round(U16.area*KX*KY/1e6))
src=open('/root/lavoro/gerundo/strumenti/archivio/build.py').read()
exec(src[src.index('def norm(s)'):src.index('rd=lambda')]);
def tt(s):
    s=tit((s or '').replace('` ',"' ").replace('`',"'"));return re.sub(r"\bMolino\b","Molino",s)
hid=lambda k,n,p:k+hashlib.md5(f"{norm(n)}|{p[0]:.4f}|{p[1]:.4f}".encode()).hexdigest()[:8]
old=lambda k,p,n,d=130:any(x['k']==k and dist(x['p'],p)<d and(d<100 or sim(x['n'],n)>.3) for x in P)
new=[]
# --- fontanili: censimento regionale, senza i collegamenti alle foto
nd=lambda v:None if v is None or str(v).strip().lower() in('','no data','nessuno','nessuna','null') else str(v).strip()
low=lambda v:nd(v) and nd(v).capitalize().replace('/',', ').replace('arborea','alberi').replace('arbustiva','arbusti').replace('Arborea','Alberi').replace('Arbustiva','Arbusti').replace('erbacea','erba').replace('Erbacea','Erba')
ids={x['id'] for x in P};nf=0
for f in J('font_sib'):
    a=f['attributes'];p=(f['geometry']['x'],f['geometry']['y'])
    m=re.search(r'/(\d+)[TA]?\.(?:jpg|pdf)',' '.join(str(a.get(k) or '') for k in('LINK_TESTA','LINK_ASTA','LINK_GOOGL')))
    if not IN(p):continue
    cod=int(m[1]) if m else None;i='f'+str(cod) if cod else hid('f',a['NOME_1'] or '',p)
    if i in ids:
        q=next(x for x in P+new if x['id']==i)
        if dist(q['p'],p)<300:continue
        i+='-'+str(1+sum(x.startswith(i+'-') for x in ids)+1)
    ids.add(i);d=(a['DATA_RILIE'] or '').strip();m=re.match(r'(\d\d)/(\d\d)/(\d\d)$',d);d=f'{m[1]}/{m[2]}/20{m[3]}' if m else d
    new.append(dict(k='f',n=tt(a['NOME_1']) or 'Senza nome',p=p,cod=cod,st=low(a['STATO']),dr=d,acq=low(a['DATI_IDRO']),lu=a['LUNG_M_'] or None,al=low(a['ALIMENTAZ']),ve=low(a['VEGETAZION']),us=low(a['DEST_ACQUA']),ac=low(a['ACCESSO']),lo=tt(a['LOCALITA']),id=i));nf+=1
print('fontanili',nf,collections.Counter(x['st'] for x in new))
lontani=[f['attributes']['NOME'] for f in J('font') if IN((f['geometry']['x'],f['geometry']['y'])) and not any(dist(x['p'],(f['geometry']['x'],f['geometry']['y']))<200 for x in new+[y for y in P if y['k']=='f'])];print('solo in altra carta',len(lontani))
# --- architetture
def centro(g):
    if 'x' in g:return g['x'],g['y']
    if 'points' in g:return tuple(sum(q[i] for q in g['points'])/len(g['points']) for i in(0,1))
    c=Polygon(g['rings'][0]).representative_point();return c.x,c.y
arch={}
for a in J('arch')+J('arch2'):
    t=a['attributes'];u=(t['SCHEDA_SIRBEC'] or '').replace('http://','https://').rstrip('/');p=centro(a['geometry'])
    if IN(p):arch.setdefault(u,dict(t=t['OGTD'],n=re.sub(r' - complesso$','',t['OGTN'] or '').replace('Misericorsia','Misericordia'),p=p,u=u))
arch=list(arch.values());print('architetture',[(a['t'],a['n'],comune(a['p'])) for a in arch])
# --- cascine
cas=[]
for f in J('topo'):
    if f['t']!='Cascina':continue
    p=centro(f['g'])
    if not IN(p) or any(dist(c['p'],p)<60 or dist(c['p'],p)<250 and sim(c['n'],tt(f['n']))>.9 for c in cas) or any(x['k']=='c' and (dist(x['p'],p)<100 or dist(x['p'],p)<500 and sim(x['n'],tt(f['n']))>.85) for x in P):continue
    cas.append(dict(k='c',n=tt(f['n']) or 'Cascina senza nome',p=p,src='r'))
for x in J('div'):
    n,p=x[0],(x[3],x[4])
    if n.startswith('Cascina ') and IN(p) and not any(dist(c['p'],p)<130 or dist(c['p'],p)<600 and sim(c['n'],n)>.75 for c in cas+[y for y in P if y['k']=='c']):cas.append(dict(k='c',n=n,p=p,src='o'))
G={"mulino":"Mulino","chiesa":"Chiesa","santuario":"Chiesa","oratorio":"Oratorio","cappella":"Cappella","convento":"Convento","monastero":"Monastero","castello":"Castello","torre":"Torre","casaforte":"Casaforte","villa":"Villa","palazzo":"Palazzo","ponte":"Ponte","mura difensive":"Mura","porta":"Porta"}
lu=[]
for a in arch:
    if a['t']=='cascina':
        c=next((c for c in cas if dist(c['p'],a['p'])<200 or dist(c['p'],a['p'])<700 and sim(c['n'],a['n'])>.7),None)
        if c:c.update(u=a['u'],cat=1)
        else:cas.append(dict(k='c',n=a['n'] or 'Cascina',p=a['p'],src='s',u=a['u'],cat=1))
    elif a['t'] in G:lu.append(dict(k='l',t=G[a['t']],n=a['n'] or G[a['t']],p=a['p'],u=a['u'],cat=1))
L0=[x for x in P if x['k']=='l']
def addl(t,n,p,**k):
    if not IN(p):return
    for l in lu+L0:
        d=dist(l['p'],p)
        if d<60 and l['t']==t or d<250 and sim(l['n'],n)>.7 or d<45 and t in('Chiesa','Cappella','Oratorio','Castello','Villa'):return
    lu.append(dict(k='l',t=t,n=n,p=p,**k))
for x in J('lbl'):
    t=x['attributes'];ty={'torre':'Torre','villa':'Villa','castello':'Castello','chiesa':'Chiesa','santuario':'Chiesa','casaforte':'Casaforte','palazzo':'Palazzo'}.get(t['DEFINIZIONE'])
    if ty:addl(ty,t['DENOMINAZIONE'].replace('Misericorsia','Misericordia'),centro(x['geometry']))
for x in J('ov_building'):
    n=(x['names'] or {}).get('primary')
    if x['class'] in('church','chapel','monastery','shrine') and n and not re.search('Geova|Casa Parr|^Chiesa$|^Cappella$',n):
        c=wkt.loads(x['geometry']).representative_point();n=n.replace('’',"'").replace('santa maria nascente','Santa Maria Nascente')
        addl('Oratorio' if n.startswith('Oratorio') else 'Cappella' if n.startswith('Cappell') else 'Monastero' if x['class']=='monastery' else 'Chiesa',n,(c.x,c.y))
for x in J('ov_infrastructure'):
    n=(x['names'] or {}).get('primary');t=dict(x['source_tags'] or [])
    if not n:continue
    c=wkt.loads(x['geometry']).representative_point();h=t.get('historic')
    ty='Torre' if x['class'] in('tower','bell_tower') and h or n in('Torre medievale','Torre civica','Torre Civica') else 'Mura' if h=='citywalls' else 'Opera idraulica' if x['class'] in('weir','dam') else None
    if ty:addl(ty,n,(c.x,c.y))
for c in cas:c['id']=hid('c',c['n'],c['p'])
for l in lu:l['id']=hid('l',l['t']+l['n'],l['p'])
print('cascine',len(cas),'luoghi',len(lu),collections.Counter(l['t'] for l in lu));print([(l['t'],l['n'],comune(l['p'])) for l in lu])
new+=cas+lu
# --- boschi
T={'Alneti di ontano nero':'Alneto di ontano nero','Formazioni antropogene non robinieti':'Formazioni antropogene','Robinieti puri o misti':'Robinieto','Rimboschimenti recenti':'Rimboschimento recente','Rimboschimenti recenti DUSAF':'Rimboschimento recente','Altre formazioni particolari':'Altre formazioni','Arbusteti':'Altre formazioni','Saliceti':'Saliceto','Aree boscate non classificate':'Bosco non classificato','Formazioni ripariali DUSAF':'Formazione ripariale','Latifoglie DUSAF':'Latifoglie','Misti DUSAF':'Bosco non classificato','Querceti di farnia':'Querceto di farnia','Querco-carpineti':'Querco-carpineto'}
print('tipi di oggi',collections.Counter(x['t'] for x in P if x['k']=='b'))
bo=collections.defaultdict(list)
for f in J('bosco'):
    if f['t'] not in T:continue
    rr=f['g'].get('rings')
    g=Polygon(rr[0]).buffer(0)
    for r in rr[1:]:
        q=Polygon(r).buffer(0);g=g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    if W.intersects(g) and IN(g.representative_point().coords[0]) and g.area*KX*KY>=2500:bo[T[f['t']]].append(g)
nb=0
for t,l in bo.items():
    u=unary_union([g.buffer(.00006) for g in l]).buffer(-.00006)
    for g in(u.geoms if hasattr(u,'geoms') else [u]):
        ha=g.area*KX*KY/1e4
        if ha<.3:continue
        c=g.representative_point();p=(c.x,c.y);s=g.simplify(.00005);s=max(s.geoms,key=lambda z:z.area) if hasattr(s,'geoms') else s
        new.append(dict(k='b',t=t,n=t,p=p,ha=round(ha,1),pr=1 if t in('Querco-carpineto','Querceto di farnia','Alneto di ontano nero') else 0,g=[[rd(q) for q in s.exterior.coords]],id=hid('b',t,p)));nb+=1
print('boschi',nb)
for x in new:x['c']=comune(x['p']);x['p']=rd(x['p'])
new=[{k:v for k,v in x.items() if v not in(None,'',0)} for x in new]
c_=collections.Counter(x['id'] for x in P+new);vis=collections.Counter()
for x in new:
    if c_[x['id']]>1:
        vis[x['id']]+=1;o=x['id']
        while x['id'] in {y['id'] for y in P} or vis[o]>1:x['id']=f'{o}-{vis[o]+1}';break
assert len({x['id'] for x in P+new})==len(P+new)
# --- rogge, stesso metodo di archivio/build_rogge.py, solo nell'area nuova
s2=open('/root/lavoro/gerundo/strumenti/archivio/build_rogge.py').read()
FZ={1:'DI BONIFICA',2:'IRRIGUO',3:'PREVALENTEMENTE DI BONIFICA',4:'PREVALENTEMENTE IRRIGUO',5:'PROMISCUO'};EN={94:'NAVIGLIO CIVICO DI CREMONA',4:'MEDIA PIANURA BERGAMASCA',5:'DUGALI, NAVIGLIO, ADDA SERIO',6:'OGLIO MELLA',117:'CIIC',2:'EST TICINO VILLORESI',3:'MUZZA BASSA LODIGIANA'}
J0=J
def J(f):
    f=f.replace('.json','')
    if f=='per':return mapping(W)
    if f=='r_sib':
        o=J0(f)
        for x in o:a=x['attributes'];a['FUNZIONE']=FZ.get(a['FUNZIONE']);a['GESTORE']=EN.get(a['ID_ENTE_GESTORE'])
        return o
    if f in('acque_osm','fiumi'):
        o=[]
        for x in J0('ov_water'):
            g=wkt.loads(x['geometry']);n=(x['names'] or {}).get('primary')
            if g.geom_type!='LineString':continue
            geo=[dict(lon=a,lat=c) for a,c in g.coords]
            if f=='fiumi':
                if x['class']=='river' and re.fullmatch(r'(Fiume )?(Adda|Serio|Oglio)',n or ''):o.append(dict(tags=dict(name=n.replace('Fiume ','')),geometry=geo))
            elif x['class'] in('canal','ditch','drain','stream','river') and not re.fullmatch(r'(Fiume )?(Adda|Serio|Oglio)',n or ''):o.append(dict(tags={k:v for k,v in dict(name=n,waterway=x['class']).items() if v},geometry=geo))
        return dict(elements=o)
    return J0(f)
c=s2[s2.index('def m(g)'):s2.index('base=J(')].replace('in("Adda","Serio")','in("Adda","Serio","Oglio")').replace('(adda|serio)','(adda|serio|oglio)')
ns=dict(globals());ns.update(pb=W,per=W);exec(c,ns);RG=[r for r in ns['R'] if not r.get('an') or r['km']>=.25]
for r in RG:
    if 'Serio Morto' in r['n']:r['n']='Serio Morto'
    if "Citta' di Cremona" in r['n']:r['n']='Naviglio Civico di Cremona'
    r['n']=r['n'].replace('(naviglio di Cremona)','').strip()
nrm=ns['nrm'];lines=ns['lines'];m=ns['m']
i=s2.index('T=lambda n');ns2=dict(ns);exec(s2[i:s2.index('out=[]',i)],ns2);TT=ns2['T']
nuove=[];allunga=[];ix=set(x['id'] for x in R0);R0b=[(x,MultiLineString([l for l in x['l'] if len(l)>1])) for x in R0]
for r in sorted(RG,key=lambda r:(bool(r.get('an')),-r['km'])):
    g=r['g'].simplify(.00004);ls=[[rd(q) for q in s.coords] for s in lines(g)];ls=[l for l in ls if len(l)>1]
    if not ls:continue
    co=collections.Counter()
    for s in lines(r['g']):
        for f_ in(.1,.5,.9):q=s.interpolate(f_,normalized=True);co[comune((q.x,q.y))]+=s.length
    cs=[c for c,_ in co.most_common() if c]
    if not r.get('an'):
        # la stessa roggia continua di qua dal vecchio bordo: stesso nome e capi a meno di 120 m
        v=[x for x,h in R0b if not x.get('an') and nrm(x['n'])==nrm(r['n']) and h.distance(r['g'])<.0013]
        if v:allunga.append(dict(id=v[0]['id'],l=ls,km=round(r['km'],1),cc=cs));continue
    big=max(lines(r['g']),key=lambda s:s.length);p=big.interpolate(.5,normalized=True)
    d='r'+hashlib.md5(f"{nrm(r['n'])}|{p.x:.3f}|{p.y:.3f}".encode()).hexdigest()[:8];k=1;e=d
    while e in ix:k+=1;e=f'{d}-{k}'
    ix.add(e);x=dict(id=e,k='r',t='Roggia' if r.get('an') else TT(r['n']),n=r['n'],n2=r.get('n2'),p=rd((p.x,p.y)),c=cs[0] if cs else '',cc=', '.join(cs) if len(cs)>1 else None,km=round(r['km'],1) or .1,fu=r.get('fu'),ge=r.get('ge'),an=r.get('an'),l=ls);nuove.append({k:v for k,v in x.items() if v not in(None,'')})
print('rogge nuove',len(nuove),'con nome',sum(not x.get('an') for x in nuove),'allungate',len(allunga));print([(x['n'],x['km'],x['c']) for x in nuove if not x.get('an')][:60])
print('allungate',[(next(x['n'] for x in R0 if x['id']==a['id']),a['km']) for a in allunga][:40])
# roggia più vicina a ogni fontanile
TN=[(x['n'],MultiLineString(x['l'])) for x in nuove+R0 if not x.get('an')]
for a in allunga:TN.append((next(x['n'] for x in R0 if x['id']==a['id']),MultiLineString(a['l'])))
tr=STRtree([g for _,g in TN])
for x in new:
    if x['k']=='f':
        q=Point(x['p']);i=tr.nearest(q);a=nearest_points(TN[i][1],q)[0]
        if dist((a.x,a.y),x['p'])<150:x['rg']=TN[i][0]
# --- sfondo
BB=U16.union(W).buffer(.012);OV=per.buffer(.012)
def clip(g,tol,z=BB,meno=OV):
    g=g.intersection(z).difference(meno).simplify(tol);return [[rd(q) for q in s.coords] for s in(g.geoms if hasattr(g,'geoms') else [g]) if s.geom_type=='LineString' and len(s.coords)>1]
st=[];fe=[]
for x in J0('ov_segment'):
    g=wkt.loads(x['geometry'])
    if not g.intersects(BB):continue
    if x['class'] in('motorway','trunk','primary','secondary','tertiary'):
        c=clip(g,.0001)
        if c:st.append([1 if x['class'] in('motorway','trunk','primary') else 2,c])
    elif x['subtype']=='rail' and x['class']!='subway':fe+=clip(g,.0001)
fi=collections.defaultdict(list)
for x in J('fiumi')['elements']:fi[x['tags']['name']].append(LineString([(q['lon'],q['lat']) for q in x['geometry']]))
fiu=[dict(n=n,l=clip(unary_union(l),.00005)) for n,l in fi.items()];fiu=[f for f in fiu if f['l']]
vec=unary_union([LineString(l) for l in b['comuni'] if len(l)>1]).buffer(.0012);cf=[]
cf=clip(linemerge(unary_union([g.boundary for n,g in com if n in N16])),.0001,meno=vec)
cf=[l for l in cf if sum(dist(a,c) for a,c in zip(l,l[1:]))>150]
cen=[];tp=[x for x in J0('div') if x[1]=='locality']
for n in N16:
    x=next(x for x in tp if x[0]==n);cen.append([n,[x[3],x[4]]]);assert comune((x[3],x[4]))==n,n
FUORI={'Cascina'};fr=[]
VIA=re.compile(r'^(Cascina|Piazza|Largo|Via|Sagrato|Villa )')
for x in J0('div'):
    n=x[0].replace('Cà Nove','Cà Nove');p=(x[3],x[4]);c=comune(p)
    if c not in N16 or n in N16 or x[1]=='microhood' or VIA.match(n) or n in {f[0] for f in b['frazioni']}:continue
    fr.append([n,rd(p),1 if x[2]=='village' else 2,c])
par=[]
for l,f,k in(('Riserve naturali regionali','riserve','NOME_RS'),('Parchi regionali','parchi','NOME_PA'),('Parchi locali di interesse sovracomunale','plis','NOME_PLIS')):
    for x in J0(f):
        n=x['attributes'][k];g=unary_union([Polygon(r).buffer(0) for r in x['geometry']['rings'] if len(r)>3])
        if g.intersection(U16).area*KX*KY<1e4:continue
        print('parco',n,round(g.intersection(U16).area*KX*KY/1e4),'ha nei 16')
        if any(q['n'].lower()==n.lower() for q in b['parchi']):continue
        g=g.simplify(.0001);par.append(dict(n=n,l=l,g=[[rd(z) for z in s.exterior.coords] for s in(g.geoms if hasattr(g,'geoms') else [g])]))
json.dump(dict(punti=new,rogge=nuove,allunga=allunga,strade=st,ferrovie=fe,fiumi=fiu,confini=cf,centri=cen,frazioni=fr,parchi=par),open('/root/lavoro/aggiunte.json','w'),ensure_ascii=False,separators=(',',':'))
print('strade',len(st),'ferrovie',len(fe),'fiumi',[(f['n'],len(f['l'])) for f in fiu],'confini',len(cf),'parchi',[p['n'] for p in par]);print('frazioni',fr)
print(collections.Counter((x['c'],x['k']) for x in new if x['c'] in N16))
