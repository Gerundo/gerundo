# Il fondo del Disegno, uguale da lontano e da vicino: sito/dati/terreno.json. Campi tutti uguali, abitato tutto uguale, il resto neutro.
# Fonte: Regione Lombardia, DUSAF 8.0 (2024), CC BY 4.0. Modifiche nostre: classi riunite in due, macchie sotto i 2 ettari tolte, contorni semplificati.
# Uso: python3 strumenti/terreno.py, dopo campi.py (stessa cartella di lavoro CAMPI_TMP).
import json,sys,gzip,math
from concurrent.futures import ThreadPoolExecutor
import campi as c
sys.setrecursionlimit(20000);M=20;P=.0125
CF=[c.confine(x['n']) for x in json.load(open(c.R+'/comuni.json'))]
CF.append(json.load(open(c.R+'/base.json'))['per']) # anche i ritagli tra un comune e l'altro, dentro il contorno della mappa
def usi(k):
    g=','.join(f'{v:.4f}' for v in(k[0]*P,k[1]*P,(k[0]+1)*P,(k[1]+1)*P))
    return c.tutte('dusaf8/MapServer/1/query',{'geometry':g,'geometryType':'esriGeometryEnvelope','inSR':4326,'outSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'*','geometryPrecision':6,'f':'json'})['features']
with ThreadPoolExecutor(5) as ex:D={x['attributes']['OBJECTID']:x for l in ex.map(usi,sorted(c.quadri(CF))) for x in l}
T=[p for r in CF for p in r];x0,y0=min(p[0] for p in T)-100/c.KX,min(p[1] for p in T)-100/c.KY;nx,ny=int((max(p[0] for p in T)-x0)*c.KX/M)+6,int((max(p[1] for p in T)-y0)*c.KY/M)+6
def unisci(L):
    o=[0]*ny
    for rr in L:
        # solo la fascia di righe che serve
        a=max(0,int((min(p[1] for p in rr[0])-y0)*c.KY/M)-1);b=min(ny,int((max(p[1] for p in rr[0])-y0)*c.KY/M)+2)
        if b>a:
            for j,m in enumerate(c.righe(rr,x0,y0+a*M/c.KY,nx,b-a,M)):o[a+j]|=m
    return o
E,O=int.__and__,int.__or__
# chiude i buchi stretti e toglie le strisce: strade, fossi, bordi
def pulisci(w,chiudi,apri):
    for f,n in((O,chiudi),(E,chiudi+apri),(O,apri)):
        for _ in range(n):w=c.passo(w,f)
    return w
tipo=lambda f,g=lambda x:0:unisci([x['geometry']['rings'] for x in D.values() if f(x['attributes']['COD_TOT']) or g(x)])
# parchi e impianti sportivi: quelli piccoli stanno dentro i paesi, quelli grandi (golf, parchi) non sono abitato
verde=lambda x:x['attributes']['COD_TOT'][:2]=='14' and x['attributes']['COD_TOT']!='1412' and abs(c.area(x['geometry']['rings'][0]))*c.KX*c.KY<1e5
U=unisci([[r] for r in CF]);col=tipo(lambda k:k[:1]=='2')
ab=tipo(lambda k:k[:2] in('11','12') or k[:3]=='133',verde)
ab=[a&u for a,u in zip(pulisci(ab,1,1),U)]
al=[u&~a&~b for u,a,b in zip(U,pulisci(col,1,0),ab)];al=[a&u for a,u in zip(pulisci(al,0,1),U)]
n=lambda w:sum(m.bit_count() for m in w)*M*M/1e4
print('usi',len(D),'ettari: territorio',round(n(U)),'coltivato DUSAF',round(n([a&b for a,b in zip(col,U)])),'abitato',round(n(ab)),'altro',round(n(al)),'coltivato disegnato',round(n([u&~a&~b for u,a,b in zip(U,ab,al)])))
def forme(w,mi):return [g for z in c.contorni(w,x0,y0,nx,M,mi,2e4) if (g:=[l for r in z if len(l:=c.cifre(c.anello(r,M*.9)))>=6])]
o={'campi':forme(U,2e4),'altro':forme(al,2e4),'abitato':forme(ab,2e4)}
s=json.dumps(o,separators=(',',':'));open(c.R+'/terreno.json','w').write(s);print({k:len(v) for k,v in o.items()},'KB',len(s)//1024,'compresso',len(gzip.compress(s.encode(),6))//1024)
