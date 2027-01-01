import pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.fs as fs,collections,json
import shapely
s=fs.S3FileSystem(anonymous=True,region='us-west-2')
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=transportation/type=segment/',filesystem=s,format='parquet')
b=pc.field('bbox');f=(pc.field('bbox','xmin')<9.95)&(pc.field('bbox','xmax')>9.68)&(pc.field('bbox','ymin')<45.50)&(pc.field('bbox','ymax')>45.22)
t=d.to_table(columns=['id','class','routes','names','geometry'],filter=f).to_pylist();c=collections.Counter()
o=[]
for x in t:
    for r in x['routes'] or []:c[(r.get('name'),r.get('network'),r.get('ref'))]+=1
    if x['class'] in('cycleway',):o.append({'n':(x['names'] or {}).get('primary'),'g':shapely.from_wkb(x['geometry']).wkt})
print(len(t),c.most_common(40));print(len(o),collections.Counter(x['n'] for x in o).most_common(30));json.dump(o,open('dati/piste_osm.json','w'))
