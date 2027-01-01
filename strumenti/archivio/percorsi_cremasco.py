import json,math,re,sys,collections,hashlib
sys.path.insert(0,'gerundo/strumenti');import campi
from shapely import wkt,transform
from shapely.geometry import *;from shapely.ops import unary_union,linemerge;from shapely.strtree import STRtree
S='gerundo/sito/dati/';J=lambda f:json.load(open(S+f))
COM=J('comuni.json');PO={c['n']:Polygon(campi.confine(c['n'])).buffer(0) for c in COM};U=unary_union(list(PO.values()));json.dump({k:mapping(v) for k,v in PO.items()},open('dati/comuni63.json','w'))
KX=math.cos(math.radians(45.37))*111320;KY=111320;met=lambda g:transform(g,lambda c:c*[KX,KY])
LS=lambda g:[s for s in(g.geoms if hasattr(g,'geoms') else [g]) if s.geom_type=='LineString' and len(s.coords)>1]
km=lambda g:round(sum(met(s).length for s in LS(g))/1000,1)
O=[{'n':x['n'],'g':wkt.loads(x['g'])} for x in json.load(open('dati/piste_osm.json'))]
PC=J('percorsi.json');E={x['id']:x for x in PC['percorsi']}
P=J('punti.json');R=[x for x in J('rogge.json') if not x.get('an')]
G=[met(Polygon(x['g'][0]).buffer(0)) if x['k']=='b' and x.get('g') else met(Point(x['p'])) for x in P];T=STRtree(G);GR=[met(MultiLineString(x['l'])) for x in R];TR=STRtree(GR)
def scheda(d,g):
    g=linemerge(g) if g.geom_type=='MultiLineString' else g;ord_=sorted(LS(g),key=lambda s:min(s.coords[0][0],s.coords[-1][0]));ord_=[LineString(list(s.coords)[::-1]) if s.coords[0][0]>s.coords[-1][0] else s for s in ord_];g=MultiLineString(ord_) if len(ord_)>1 else ord_[0];gm=met(g);vi=collections.defaultdict(list)
    for i in T.query(gm.buffer(200)):
        k=P[i]['k'];q=G[i].distance(gm)
        if q<=(200 if k=='f' else 100 if k in 'cb' else 80) and not P[i].get('an'):vi[k].append((min((s.distance(G[i]),j,s.project(Point(G[i].centroid))) for j,s in enumerate(LS(gm)))[1:],P[i]['id']))
    big=max(LS(g),key=lambda s:met(s).length);p=big.interpolate(.5,normalized=True)
    co=sorted([(-met(g.intersection(a)).length,n) for n,a in PO.items() if g.intersects(a) and met(g.intersection(a)).length>150]);co=[n for _,n in co]
    for k in('vf','vl','vc','vb','vr','cc'):d.pop(k,None)
    d.update(p=[round(p.x,5),round(p.y,5)],c=co[0],km=km(g));
    if len(co)>1:d['cc']=', '.join(co)
    for k,l in(('vf','f'),('vl','l'),('vc','c'),('vb','b')):
        if vi[l]:d[k]=[i for _,i in sorted(vi[l])]
    r=sorted({R[i]['n'] for i in TR.query(gm.buffer(20)) if GR[i].distance(gm)<20})
    if r:d['vr']=r
    d['l']=[[[round(a,5),round(b,5)] for a,b in s.simplify(.00003).coords] for s in LS(g)]
    return d
SG=json.load(open('dati/ov_segment.json'))
def tratti(n):return unary_union([wkt.loads(x['geometry']) for x in SG if (x.get('names') or {}).get('primary')==n]).intersection(U)
# la ciclabile del Vacchelli finiva al vecchio confine: ora arriva dove la mappa la segue
x=E['s2456777'];v=tratti('Ciclabile del Canale Vacchelli');old=MultiLineString(x['l']);print('Vacchelli prima',x['km'],'OSM',km(v),v.bounds)
new=unary_union([v]+LS(old.difference(v.buffer(.0003))));# la sponda opposta di Spino e Pandino e il ramo verso nord a Izano restano ciclabili di sottofondo, fuori dalla lunghezza
W=LS(linemerge(new));ramo=[s for s in W if met(s).difference(met(unary_union([t for t in W if t is not s])).buffer(40)).length<300 and met(s).length>1000 or max(c[1] for c in s.coords)>45.366 and s.bounds[0]>9.75 and s.bounds[2]<9.77];new=unary_union([s for s in W if s not in ramo]);x=scheda(dict(x),new);x['dove']='Spino d’Adda – Tombe Morte';E[x['id']]=x;print({k:x[k] for k in x if k!='l'},len(x['l']))
for i,n in(('naviglio','Ciclabile del Naviglio Civico di Cremona'),('mirabello','Ciclabile Mirabello - Casalmorano')):
    g=tratti(n)
    if not LS(g) or km(g)<.5:print('no',n,km(g));continue
    d=scheda(dict(id='s'+hashlib.md5(n.encode()).hexdigest()[:8],k='w',n=n.replace(' - ',' – ')),g);E[d['id']]=d;print({k:d[k] for k in d if k!='l'},len(d['l']))
al=unary_union([LineString(s) for s in PC['piste']]+[LineString(s) for y in PC['percorsi'] for s in y['l']]).buffer(.00015)
cy=unary_union([x['g'] for x in O]+ramo).intersection(U).difference(al);cy=linemerge(cy) if cy.geom_type=='MultiLineString' else cy
pi=[[[round(a,5),round(b,5)] for a,b in s.simplify(.00005).coords] for s in LS(cy) if met(s).length>60]
print('piste nuove',len(pi),'km',round(sum(met(LineString(s)).length for s in pi)/1000,1))
Q=sorted(E.values(),key=lambda x:(x['k'],x['n']))
open(S+'percorsi.json','w').write('{"piste":'+json.dumps(PC['piste']+pi,separators=(',',':'))+',\n"percorsi":[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in Q)+'\n]}')
