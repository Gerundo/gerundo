# Il territorio intorno alla mappa, per il Disegno: sito/dati/intorno.json. Tinte tenui e niente nomi, perché la mappa non finisca nel vuoto.
# Fonte: Regione Lombardia, DUSAF 8.0 (2024), CC BY 4.0. Modifiche nostre: quattro classi sole, celle di 90 metri, macchie piccole tolte, contorni semplificati.
# Si chiede al servizio un'immagine per classe e se ne ricalcano i contorni. Uso: python3 strumenti/intorno.py (cartella di lavoro CAMPI_TMP; serve Pillow).
import json,sys,os,io,gzip,hashlib,urllib.request,urllib.parse
from PIL import Image
import campi as c
sys.setrecursionlimit(20000);M=90;X0,Y0,X1,Y1=8.65,44.95,10.57,45.9
nx,ny=round((X1-X0)*c.KX/M),round((Y1-Y0)*c.KY/M)
def maschera(cond):
    u=c.S+'dusaf8/MapServer/export?'+urllib.parse.urlencode({'bbox':f'{X0},{Y0},{X1},{Y1}','bboxSR':4326,'imageSR':4326,'size':f'{nx},{ny}','layers':'show:1','layerDefs':json.dumps({'1':cond}),'transparent':'true','format':'png32','dpi':96,'f':'image'})
    f=os.path.join(c.T,hashlib.sha1(u.encode()).hexdigest()+'.png')
    if not os.path.exists(f):
        d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (mappa)'}),timeout=110).read();assert d[:4]==b'\x89PNG',d[:200];open(f,'wb').write(d)
    a=Image.open(f).convert('RGBA').getchannel('A').point(lambda v:255 if v>127 else 0).convert('1');assert a.size==(nx,ny),a.size
    b=a.tobytes();L=(nx+7)//8
    # la prima riga dell'immagine è a nord; il primo bit di ogni riga è a ovest
    return [int(format(int.from_bytes(b[j*L:(j+1)*L],'big')>>(L*8-nx),f'0{nx}b')[::-1],2) for j in range(ny-1,-1,-1)]
E,O=int.__and__,int.__or__
def chiudi(w):return c.passo(c.passo(w,O),E)
def forme(w,mi,t=1):return [g for z in c.contorni(w,X0,Y0,nx,M,mi,mi) if (g:=[l for r in z if len(l:=c.cifre(c.anello(r,M*t)))>=6])]
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:tutto,ab,bo,ac=ex.map(maschera,["COD_TOT LIKE '%'","COD_TOT LIKE '11%' OR COD_TOT LIKE '12%'","COD_TOT LIKE '3%'","COD_TOT LIKE '5%'"])
    print('celle',nx,ny,{k:round(sum(m.bit_count() for m in w)*M*M/1e6) for k,w in(('tutto',tutto),('abitato',ab),('boschi',bo),('acque',ac))},'km2')
    o={'campi':forme(chiudi(tutto),1e7,2),'bosco':forme(chiudi(bo),6e5,1.6),'abitato':forme(ab,4e5,1.6),'acqua':forme(chiudi(ac),3e5,1.1)}
    s=json.dumps(o,separators=(',',':'));open(c.R+'/intorno.json','w').write(s);print({k:(len(v),sum(len(r)//2 for g in v for r in g)) for k,v in o.items()},'KB',len(s)//1024,'compresso',len(gzip.compress(s.encode(),6))//1024)
