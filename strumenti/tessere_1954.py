# tessere_1954.py <mosaico.vrt> <uscita> <qualita> [campione]
# Ritaglia il 1954 a colori in tessere webp da 512 px, schema di urlAerea in sito/app.js. Serve rasterio, numpy e pillow.
# Il sito usa solo i livelli 13, 15 e 17, con qualita 60: python3 tessere_1954.py mosaico.vrt sito/54 60
import sys,os,io,math,json,numpy as np,rasterio
import rasterio.warp
from rasterio.vrt import WarpedVRT
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from multiprocessing import Pool
from PIL import Image
V=sys.argv[1]
OUT=sys.argv[2];Q=int(sys.argv[3]);CAMP=len(sys.argv)>4;USATI={13,15,17}
M=20037508.342789244;ZM,ZB=17,14
W=lambda z:2*M/(256*2**z)*512
def salva(a,z,x,y):
    if z not in USATI or not a[...,3].any():return 0
    im=Image.fromarray(a if a[...,3].min()<255 else a[...,:3]);d=f"{OUT}/{z}/{x}";os.makedirs(d,exist_ok=True)
    im.save(f"{d}/{y}.webp",quality=Q,method=4);return os.path.getsize(f"{d}/{y}.webp")
def meta(c):
    gx,gy=c;n=2**(ZM-ZB);r=W(ZM)/512;S=512*n
    with rasterio.open(V) as s, WarpedVRT(s,crs="EPSG:3857",transform=from_origin(-M+gx*W(ZB),M-gy*W(ZB),r,r),width=S,height=S,resampling=Resampling.cubic,add_alpha=True) as v: a=np.moveaxis(v.read(),0,2)
    t={};k=a
    for z in range(ZM,ZB-1,-1):
        n=2**(z-ZB);t[z]=sum(salva(k[j*512:j*512+512,i*512:i*512+512],z,gx*n+i,gy*n+j) for i in range(n) for j in range(n))
        if z>ZB:k=np.asarray(Image.fromarray(k).reduce(2))
    return c,t,(k if k[...,3].any() else None)
if __name__=="__main__":
    with rasterio.open(V) as s:b=rasterio.warp.transform_bounds(s.crs,"EPSG:3857",*s.bounds,densify_pts=50)
    w=W(ZB);C=[(x,y) for x in range(int((b[0]+M)//w),int((b[2]+M)//w)+1) for y in range(int((M-b[3])//w),int((M-b[1])//w)+1)]
    if CAMP:C=C[len(C)//5::max(1,len(C)//4)][:4]
    tot={};L={}
    with Pool(8) as p:
        for c,t,k in p.imap_unordered(meta,C):
            for z in t:tot[z]=tot.get(z,0)+t[z]
            if k is not None:L[c]=k
    for z in range(ZB-1,12,-1):
        if CAMP:break
        N={}
        for (x,y),k in L.items():
            g=N.setdefault((x//2,y//2),np.zeros((1024,1024,4),'u1'));g[(y%2)*512:(y%2)*512+512,(x%2)*512:(x%2)*512+512]=k
        L={c:np.asarray(Image.fromarray(g).reduce(2)) for c,g in N.items()}
        tot[z]=sum(salva(k,z,*c) for c,k in L.items())
    print(f"q{Q}",len(C),"blocchi",{z:round(v/1e6,2) for z,v in sorted(tot.items())},"MB tot",round(sum(tot.values())/1e6,1))
