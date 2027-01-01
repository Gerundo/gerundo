# Campi, case e filari veri per il Disegno della mappa, a riquadri: sito/dati/campi/.
# Fonti, Regione Lombardia, CC BY 4.0: forma dei campi e case dal Database topografico regionale (rilievo 2006 nel Cremasco);
# prato o seminativo e filari dal DUSAF 8.0 (2024). Modifiche nostre: forme semplificate, classi riunite in poche.
# Uso: python3 strumenti/campi.py tutti, oppure i nomi dei comuni. Le risposte del servizio restano in una cartella di lavoro fuori dal sito (CAMPI_TMP).
import json,os,sys,math,time,gzip,hashlib,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter,defaultdict
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati');T=os.environ['CAMPI_TMP'];os.makedirs(T,exist_ok=True)
S='https://www.cartografia.servizirl.it/arcgis1/rest/services/territorio/';U=5e-6;Z=13
def leggi(u,q):
    u=S+u+'?'+urllib.parse.urlencode(q);f=os.path.join(T,hashlib.sha1(u.encode()).hexdigest()+'.json')
    if os.path.exists(f):return json.load(open(f))
    for k in range(4):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (mappa)'}),timeout=60))
            if 'error' in d:raise RuntimeError(str(d['error'])[:200])
            json.dump(d,open(f,'w'));return d
        except Exception as e:
            if k==3:raise
            time.sleep(2*(k+1))
def tutte(u,q):
    o=leggi(u,q);n=len(o['features']);k=o
    while k.get('exceededTransferLimit'):
        k=leggi(u,{**q,'resultOffset':n});assert k['features'];n+=len(k['features']);o={'features':o['features']+k['features']}
    return o
def dentro(p,rr):
    c=False
    for r in rr:
        j=len(r)-1
        for i in range(len(r)):
            a,b=r[i],r[j]
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:c=not c
            j=i
    return c
# lo stesso conto, veloce: i lati sono divisi in fasce di circa 50 m, si guarda solo la fascia del punto
class Forma:
    def __init__(s,rr):
        s.F=defaultdict(list)
        for r in rr:
            for a,b in zip(r,r[1:]+r[:1]):
                for k in range(math.floor(min(a[1],b[1])/5e-4),math.floor(max(a[1],b[1])/5e-4)+1):s.F[k].append((a,b))
    def __contains__(s,p):
        c=False
        for a,b in s.F.get(math.floor(p[1]/5e-4),()):
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:c=not c
        return c
area=lambda r:sum(r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1] for i in range(len(r)))/2
def confine(n):
    p=next(c['p'] for c in json.load(open(R+'/comuni.json')) if c['n']==n)
    f=leggi('limiti_amministrativi_dbt_2023/MapServer/identify',{'geometry':f'{p[0]},{p[1]}','geometryType':'esriGeometryPoint','sr':4326,'layers':'all:4','tolerance':0,'mapExtent':'9.3,45.2,9.8,45.6','imageDisplay':'1000,1000,96','returnGeometry':'true','f':'json'})['results']
    return max(f[0]['geometry']['rings'],key=lambda r:abs(area(r)))
# --- semplifica (Douglas-Peucker, in metri)
KX,KY=78200,111150
def dp(l,t):
    if len(l)<3:return l
    a,b=l[0],l[-1];dx,dy=(b[0]-a[0])*KX,(b[1]-a[1])*KY;n=math.hypot(dx,dy);m,k=0,0
    for i in range(1,len(l)-1):
        px,py=(l[i][0]-a[0])*KX,(l[i][1]-a[1])*KY;d=abs(px*dy-py*dx)/n if n else math.hypot(px,py)
        if d>m:m,k=d,i
    return dp(l[:k+1],t)[:-1]+dp(l[k:],t) if m>t else [a,b]
def anello(r,t):
    r=r[:-1] if r[0]==r[-1] else r
    if len(r)<4:return r
    k=max(range(len(r)),key=lambda i:math.hypot((r[i][0]-r[0][0])*KX,(r[i][1]-r[0][1])*KY));return dp(r[:k+1],t)[:-1]+dp(r[k:]+r[:1],t)[:-1]
def cifre(l):
    o=[];x=y=0
    for p in l:
        a,b=round((p[0]-9)/U),round((p[1]-45)/U)
        if o and (a,b)==(x,y):continue
        o+=[a-x,b-y];x,y=a,b
    return o
def riquadro(p):return int((p[0]+180)/360*2**Z),int((1-math.asinh(math.tan(math.radians(p[1])))/math.pi)/2*2**Z)
def campioni(rr):
    F=Forma(rr)
    r=rr[0];x0,x1=min(p[0] for p in r),max(p[0] for p in r);y0,y1=min(p[1] for p in r),max(p[1] for p in r)
    return [q for i in range(6) for j in range(6) if (q:=(x0+(x1-x0)*(i+.5)/6,y0+(y1-y0)*(j+.5)/6)) in F]
# la parte di un campo che nel 2024 è ancora coltivata: celle di 2 m, una riga = un numero in binario, poi si ricalca il contorno.
# Le strisce più strette di una quindicina di metri si tolgono: sono bordi che non combaciano tra le due fonti, non campi.
def righe(rr,x0,y0,nx,ny,M=2):
    o=[0]*ny
    X=[[] for _ in o]
    for r in rr:
        for a,b in zip(r,r[1:]+r[:1]):
            if a[1]==b[1]:continue
            if a[1]>b[1]:a,b=b,a
            for j in range(max(0,math.ceil((a[1]-y0)*KY/M-.5)),min(ny,math.ceil((b[1]-y0)*KY/M-.5))):X[j].append((a[0]+(y0+(j+.5)*M/KY-a[1])*(b[0]-a[0])/(b[1]-a[1])-x0)*KX/M)
    for j,l in enumerate(X):
        l.sort()
        for a,b in zip(l[::2],l[1::2]):
            i,k=max(0,math.ceil(a-.5)),min(nx,math.ceil(b-.5))
            if k>i:o[j]|=(1<<k)-(1<<i)
    return o
def passo(R,f):
    R=[f(f(m,m<<1),m>>1) for m in R];n=len(R)
    return [f(f(m,R[j-1] if j else 0),R[j+1] if j<n-1 else 0) for j,m in enumerate(R)]
def resto(rr,usi,M=2,minimo=1000):
    x0,y0=min(p[0] for p in rr[0])-10/KX,min(p[1] for p in rr[0])-10/KY;nx,ny=int((max(p[0] for p in rr[0])-x0)*KX/M)+6,int((max(p[1] for p in rr[0])-y0)*KY/M)+6
    c=righe(rr,x0,y0,nx,ny);v=[0]*ny
    for u in usi:v=[a|b for a,b in zip(v,righe(u,x0,y0,nx,ny))]
    v=w=[a&b for a,b in zip(c,v)]
    for _ in range(3):w=passo(w,int.__and__)
    for _ in range(5):w=passo(w,int.__or__)
    return contorni([a&b for a,b in zip(v,w)],x0,y0,nx,M,minimo)
def contorni(w,x0,y0,nx,M,minimo,buco=100):
    S={(i,j) for j,m in enumerate(w) for i in range(nx) if m>>i&1};pezzi=[]
    while S:
        q=[S.pop()];C=set(q)
        while q:
            i,j=q.pop()
            for n in((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if n in S:S.remove(n);C.add(n);q.append(n)
        if len(C)*M*M<minimo:continue
        E=defaultdict(list)
        for i,j in C:
            for n,a,b in(((i,j-1),(i,j),(i+1,j)),((i+1,j),(i+1,j),(i+1,j+1)),((i,j+1),(i+1,j+1),(i,j+1)),((i-1,j),(i,j+1),(i,j))):
                if n not in C:E[a].append(b)
        an=[]
        while E:
            a=p=next(iter(E));l=[];d=None
            while p in E:
                t=E[p];k=min(t,key=lambda b:0 if d is None else (b[0]-p[0],b[1]-p[1])==d) if len(t)>1 else t[0]
                t.remove(k)
                if not t:del E[p]
                l.append(p);d=(k[0]-p[0],k[1]-p[1]);p=k
                if p==a:break
            an.append([(x0+i*M/KX,y0+j*M/KY) for i,j in l])
        an.sort(key=lambda r:-abs(area(r)));pezzi.append([an[0]]+[r for r in an[1:] if abs(area(r))*KX*KY>buco])
    return pezzi
def quadri(CF,P=.0125):
    celle=set()
    for r in CF:
        V={(int(p[0]/P),int(p[1]/P)) for p in r}
        for i in range(int(min(p[0] for p in r)/P),int(max(p[0] for p in r)/P)+1):
            for j in range(int(min(p[1] for p in r)/P),int(max(p[1] for p in r)/P)+1):
                if (i,j) in V or dentro(((i+.5)*P,(j+.5)*P),[r]):celle.add((i,j))
    return celle
RIM=[]
def main(nomi):
    CF=[confine(n) for n in nomi];celle=quadri(CF);P=.0125
    print(len(nomi),'comuni, km2',sum([round(abs(area(r))*KX*KY/1e6,1) for r in CF]),'celle',len(celle))
    def una(c):
        g=','.join(f'{v:.4f}' for v in(c[0]*P,c[1]*P,(c[0]+1)*P,(c[1]+1)*P));q={'geometry':g,'geometryType':'esriGeometryEnvelope','inSR':4326,'outSR':4326,'spatialRel':'esriSpatialRelIntersects','outFields':'*','geometryPrecision':6,'f':'json'}
        a=leggi('dbtr_identify/MapServer/identify',{'geometry':g,'geometryType':'esriGeometryEnvelope','sr':4326,'layers':'all:14','tolerance':0,'mapExtent':g,'imageDisplay':'1000,1000,96','returnGeometry':'true','geometryPrecision':6,'f':'json'})
        n=tutte('dbtr_identify/MapServer/14/query',{**{k:v for k,v in q.items() if k not in('outFields','outSR','geometryPrecision')},'outFields':'OBJECTID','returnGeometry':'false'})['features']
        b,f,d=[tutte(l+'/query',q) for l in('dbtr_identify/MapServer/15','dusaf8/MapServer/0','dusaf8/MapServer/1')]
        for x in(b,f,d):assert not x.get('exceededTransferLimit'),c
        return a['results'],n,b['features'],f['features'],d['features']
    A,B,F,D={},{},{},{};N=set()
    with ThreadPoolExecutor(5) as ex:
        for a,n,b,f,d in ex.map(una,sorted(celle)):
            N|={x['attributes']['OBJECTID'] for x in n}
            for x in a:A[x['attributes']['OBJECTID']]=x
            for x in b:B[x['attributes'].get('dbtr_vs_cr_edf_is.OBJECTID') or x['attributes'].get('OBJECTID')]=x
            for x in f:F[x['attributes']['OBJECTID']]=x
            for x in d:D[x['attributes']['OBJECTID']]=x
    print('letti: campi',len(A),'(nel conteggio ma senza forma:',len(N-{int(k) for k in A}),') case',len(B),'filari',len(F),'usi',len(D))
    print('tipi campi',Counter(x['attributes']['TIPO'] for x in A.values()));print('date campi',Counter(x['attributes'].get('DATA DI RILIEVO') for x in A.values()))
    print('date case',Counter(time.strftime('%Y',time.gmtime((x['attributes'].get('dbtr_vs_cr_edf_is.md_upd_dt') or 0)/1000)) for x in B.values()))
    us=[]
    for x in D.values():
        rr=x['geometry']['rings'];us.append((min(p[0] for p in rr[0]),min(p[1] for p in rr[0]),max(p[0] for p in rr[0]),max(p[1] for p in rr[0]),Forma(rr),x['attributes']['COD_TOT'],x['attributes']['DESCRIZIONE'],rr))
    nomiU={u[5]:u[6] for u in us}
    # griglia da circa 200 m: si confronta solo con gli usi vicini
    GR=defaultdict(list);H=.0025
    for u in us:
        for i in range(int(u[0]/H),int(u[2]/H)+1):
            for j in range(int(u[1]/H),int(u[3]/H)+1):GR[i,j].append(u)
    def uso(p):return next((u[5] for u in GR[int(p[0]/H),int(p[1]/H)] if u[0]<=p[0]<=u[2] and u[1]<=p[1]<=u[3] and p in u[4]),'')
    Q=defaultdict(lambda:{'p':[],'s':[],'a':[],'c':[],'f':[],'d':[]});AN=defaultdict(Counter);conta=Counter();codici=Counter();ha=[0];tolti=[0,0]
    LC=[(min(p[0] for p in r),min(p[1] for p in r),max(p[0] for p in r),max(p[1] for p in r),Forma([r])) for r in CF];sta=lambda p:any(a<=p[0]<=c and b<=p[1]<=d and p in r for a,b,c,d,r in LC)
    for x in A.values():
        rr=x['geometry']['rings']
        if not any(a<=max(p[0] for p in rr[0]) and c>=min(p[0] for p in rr[0]) and b<=max(p[1] for p in rr[0]) and d>=min(p[1] for p in rr[0]) for a,b,c,d,_ in LC):continue
        C=campioni(rr) or [rr[0][0]];m=C[len(C)//2]
        if not sta(m):continue
        ha[0]+=abs(area(rr[0]))*KX*KY/1e4
        cod=Counter(uso(p) for p in C).most_common(1)[0][0];codici[cod+' '+nomiU.get(cod,'')]+=1
        if cod[:1] in('1','3','5') :
            # costruito per la maggior parte: si tiene solo il pezzo ancora coltivato
            b=(min(p[0] for p in rr[0]),min(p[1] for p in rr[0]),max(p[0] for p in rr[0]),max(p[1] for p in rr[0]));vic={id(u):u for i in range(int(b[0]/H),int(b[2]/H)+1) for j in range(int(b[1]/H),int(b[3]/H)+1) for u in GR[i,j] if u[5][:1]=='2' and u[0]<=b[2] and u[2]>=b[0] and u[1]<=b[3] and u[3]>=b[1]}
            Z2=resto(rr,[u[7] for u in vic.values()]) if vic else []
            if not Z2:conta['campi tolti, nel 2024 non sono più campi']+=1;tolti[0]+=abs(area(rr[0]))*KX*KY/1e4;continue
            conta['campi costruiti in parte, rimesso il resto']+=1
            for z in Z2:
                cc=Counter(uso(p) for p in campioni(z));cz=next((a for a,_ in cc.most_common() if a[:1]=='2'),'2')
                k='p' if cz[:3]=='231' else 's' if cz[:3]=='211' else 'a';g=[c for w in z if len(c:=cifre(anello(w,2.5)))>=6];m=z[0][0]
                if g:Q[riquadro(m)][k].append(g);conta[k]+=1;conta['pezzi rimessi']+=1;tolti[1]+=(abs(area(z[0]))-sum(abs(area(w)) for w in z[1:]))*KX*KY/1e4;AN[riquadro(m)][x['attributes']['DATA DI RILIEVO'][-4:]]+=1;RIM.append((z,rr))
            continue
        k='p' if cod[:3]=='231' else 's' if cod[:3] in('211','') else 'a'
        g=[c for i,r in enumerate(rr) if (not i or abs(area(r))*KX*KY>100) and len(c:=cifre(anello(r,1.5)))>=6]
        if g:Q[riquadro(m)][k].append(g);conta[k]+=1;AN[riquadro(m)][x['attributes']['DATA DI RILIEVO'][-4:]]+=1
    for x in B.values():
        rr=x['geometry']['rings'];m=rr[0][0]
        if not sta(m):continue
        if abs(area(rr[0]))*KX*KY<20:conta['case sotto 20 m2 tolte']+=1;continue
        g=[c for r in rr if len(c:=cifre(anello(r,.6)))>=6]
        if g:Q[riquadro(m)]['c'].append(g);conta['c']+=1;AN[riquadro(m)][time.strftime('%Y',time.gmtime(x['attributes']['dbtr_vs_cr_edf_is.md_upd_dt']/1000))]+=1
    for x in F.values():
        k='f' if x['attributes']['SCLASSE']==1 else 'd'
        for l in x['geometry']['paths']:
            if sta(l[len(l)//2]):Q[riquadro(l[len(l)//2])][k].append(cifre(dp(l,1)));conta[k]+=1
    print('ettari di coltura nel rilievo',round(ha[0]),'su',round(sum(abs(area(r)) for r in CF)*KX*KY/1e4))
    print('ettari tolti del tutto',round(tolti[0]),'ettari rimessi',round(tolti[1]));print(dict(conta));print('usi dei campi',codici.most_common(12))
    os.makedirs(R+'/campi',exist_ok=True);tot=tz=0
    for (x,y),q in Q.items():
        q['y']=sorted(int(a) for a,n in AN[x,y].items() if n>=.02*sum(AN[x,y].values())) # anni del rilievo, senza i casi isolati
        s=json.dumps(q,separators=(',',':'));open(f'{R}/campi/{x}-{y}.json','w').write(s);tot+=len(s);z=len(gzip.compress(s.encode(),6));tz+=z;print(x,y,{k:len(v) for k,v in q.items()},len(s)//1024,'KB, compresso',z//1024)
    json.dump([f'{x}-{y}' for x,y in sorted(Q)],open(R+'/campi/indice.json','w'),separators=(',',':'))
    print('totale KB',tot//1024,'compresso',tz//1024)
if __name__=='__main__':main([c['n'] for c in json.load(open(R+'/comuni.json'))] if sys.argv[1:]==['tutti'] else sys.argv[1:])
