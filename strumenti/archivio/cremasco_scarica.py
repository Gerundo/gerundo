# strati regionali nel rettangolo dei 16 comuni
import json,urllib.request,urllib.parse,concurrent.futures as cf
B='https://www.cartografia.servizirl.it/';BB='9.64,45.22,9.95,45.51'
def g(u,q):
    for k in range(4):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(B+u+'?'+urllib.parse.urlencode(q),headers={'User-Agent':'Mozilla/5.0'}),timeout=50))
            if 'error' in d:raise RuntimeError(str(d['error'])[:200])
            return d
        except Exception as e:err=e
    raise err
def tutto(n,u):
    try:
        q=dict(geometry=BB,geometryType='esriGeometryEnvelope',inSR=4326,outSR=4326,spatialRel='esriSpatialRelIntersects',f='json',geometryPrecision=6)
        ids=g(u+'/query',{**q,'returnIdsOnly':'true'})['objectIds'] or [];o=[]
        for i in range(0,len(ids),150):o+=g(u+'/query',dict(objectIds=','.join(map(str,ids[i:i+150])),outFields='*',outSR=4326,geometryPrecision=6,f='json'))['features']
        json.dump(o,open(f'dati/{n}.json','w'),ensure_ascii=False);return n,len(ids),len(o),(str(o[0]['attributes'])[:700] if o else '')
    except Exception as e:return n,'KO',str(e)[:200]
T='arcgis1/rest/services/territorio/'
L={'font':'arcgis2/rest/services/protciv/Geo_idrografia/MapServer/4','font_sib':T+'SIBITER/MapServer/0','r_sib':T+'SIBITER/MapServer/4','r_rip':T+'ReticoloIdrografico_RIRU/MapServer/3','r_rim':T+'ReticoloIdrografico_RIRU/MapServer/7','r_rib':T+'ReticoloIdrografico_RIRU/MapServer/8','arch':'arcgis/rest/services/sirbec/BeniCulturali/MapServer/0','arch2':'arcgis/rest/services/sirbec/BeniCulturali/MapServer/1','lbl':'arcgis2/rest/services/cultura/LBL_GEO/MapServer/0','bosco':'arcgis2/rest/services/agricoltura/carta_reali_forestali/MapServer/0','plis':'arcgis2/rest/services/ambiente/AreeProtette/MapServer/11','parchi':'arcgis2/rest/services/ambiente/AreeProtette/MapServer/9','riserve':'arcgis2/rest/services/ambiente/AreeProtette/MapServer/4','monum':'arcgis2/rest/services/ambiente/AreeProtette/MapServer/2'}
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda k:tutto(k,L[k]),L):print(*r,flush=True)
