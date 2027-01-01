// Gerundo, beta. Sito statico: tutto quello che serve sta in questa cartella.
{
const $=i=>document.getElementById(i),esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])),https=u=>/^https:\/\//.test(u||"")?u:"";
const UNO={f:"Fontanile",r:"Roggia",b:"Bosco",c:"Cascina",l:"Luogo",s:"Percorso a piedi",w:"Percorso in bici"};
const TEMI={comuni:"Comuni",acqua:"Acqua",natura:"Natura",storia:"Storia",percorsi:"Percorsi",cucina:"Cucina",pesca:"Pesca"},SUMAPPA=["acqua","natura","storia","percorsi"];
const DI={comune:"comuni",f:"acqua",r:"acqua",b:"natura",c:"storia",l:"storia",s:"percorsi",w:"percorsi"},tema=x=>x.cat&&TEMI[x.cat]?x.cat:DI[x.k],col=x=>`var(--${tema(x)=="comuni"?"comune":tema(x)})`;
const pul=s=>String(s||"").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’'-]/g," ").trim(),via=x=>(x.k=="s"||x.k=="w")&&x.l,ll=p=>[p[1],p[0]];
const PIC=matchMedia("(max-width:800px)");
let PT=[],BY={},PG={},COM=[],VOC=[],CAL=[],base,sel=null,temaS="",quanti=0,filtro=new Set;
// --- foto aeree e testi ricavati dai dati
const AEREE={54:"https://www.cartografia.servizirl.it/arcgis2/rest/services/BaseMap/Lombardia_GAI_UTM32N/MapServer/export",21:"https://www.cartografia.servizirl.it/arcgis2/rest/services/BaseMap/Ortofoto2021/ImageServer/exportImage"},LATO=512,MEZZO=20037508.342789244;
function urlAerea(k,z,x,y,px=LATO){const p=2*MEZZO/(256*2**z)*LATO,x0=-MEZZO+x*p,y1=MEZZO-y*p;return`${AEREE[k]}?bbox=${[x0,y1-p,x0+p,y1].map(v=>v.toFixed(2)).join(",")}&bboxSR=3857&imageSR=3857&size=${px},${px}&format=jpg&f=image`}
// 1954 a colori: tessere nella cartella 54/, stesso schema di urlAerea, livelli 13, 15 e 17. dove54: 0 fuori dalla carta, 1 sul bordo, 2 dentro
const B54=[1050359,5661372,1082594,5707368],url54=(z,x,y)=>`54/${z}/${x}/${y}.webp`;
function dove54(z,x,y){const p=2*MEZZO/(256*2**z)*LATO,a=-MEZZO+x*p,d=MEZZO-y*p,b=d-p,c=a+p;return c<=B54[0]||a>=B54[2]||d<=B54[1]||b>=B54[3]?0:a>=B54[0]&&c<=B54[2]&&b>=B54[1]&&d<=B54[3]?2:1}
const R2=Math.PI/180,km1=(a,b)=>{const x=(b[0]-a[0])*R2*Math.cos((a[1]+b[1])/2*R2),y=(b[1]-a[1])*R2;return Math.hypot(x,y)*6371000};
function dLinea(p,l){let m=1e9;const kx=Math.cos(p[1]*R2)*6371000*R2,ky=6371000*R2;for(const s of l)for(let i=0;i<s.length;i++){const ax=(s[i][0]-p[0])*kx,ay=(s[i][1]-p[1])*ky,q=s[i+1]||s[i],bx=(q[0]-p[0])*kx,by=(q[1]-p[1])*ky,dx=bx-ax,dy=by-ay,n=dx*dx+dy*dy,t=n?Math.max(0,Math.min(1,-(ax*dx+ay*dy)/n)):0;m=Math.min(m,Math.hypot(ax+t*dx,ay+t*dy))}return m}
const verso=(a,b)=>["nord","nord-est","est","sud-est","sud","sud-ovest","ovest","nord-ovest"][Math.round(Math.atan2((b[0]-a[0])*Math.cos(a[1]*R2),b[1]-a[1])/R2/45+8)%8];
const metri=d=>d<950?Math.round(d/50)*50+" m":(d/1000).toLocaleString("it",{maximumFractionDigits:1})+" km";
const tipo=x=>x.k=="b"?"Bosco":x.k=="l"||x.k=="r"||x.agg&&x.t?x.t||UNO[x.k]:UNO[x.k],pulB=s=>(s||"").split(";")[0].replace(/\(.*?\)/g,"").replace(/^.*?intero bene:\s*/,"").replace(/\bsec\. /g,"secolo ").trim();
const BOS={"Robinieto":"È un bosco di robinie. La robinia viene dall'America e cresce in fretta dove il suolo è stato smosso: di solito indica un terreno tornato libero, non un bosco antico.","Saliceto":"È un bosco di salici, fra i primi alberi ad arrivare sulle ghiaie e lungo l'acqua.","Formazione ripariale":"Sono gli alberi della riva, quelli che il fiume o la roggia portano con sé.","Formazioni antropogene":"La carta lo classifica come bosco nato dalla mano dell'uomo, o molto cambiato da lui.","Querceto di farnia":"È un querceto di farnia, la quercia che copriva la pianura prima dei campi. Può essere un resto oppure un impianto più recente: il tipo da solo non lo dice, la foto del 1954 aiuta.","Alneto di ontano nero":"È un bosco di ontano nero, un albero che vive con le radici nell'acqua. Segna quasi sempre un posto rimasto umido.","Rimboschimento recente":"È un bosco piantato da poco.","Latifoglie":"La carta dice soltanto che sono latifoglie: quali, va guardato sul posto.","Bosco non classificato":"La carta non dice di che bosco si tratta: va guardato sul posto."};
function auto(x){const o=[],y=(x.dr||"").slice(-4),rg=x.rg||roggiaVicina(x)?.n;
 if(x.k=="f"){if(y){o.push(`I tecnici della Regione ci passarono nel ${y}`+(x.st=="Non accessibile"?" e non riuscirono a raggiungerlo.":x.st!="Attivo"?" e lo trovarono spento.":/Perman/.test(x.acq)?" e lo trovarono asciutto.":/period/.test(x.acq)?": dava acqua, ma non tutto l'anno.":": l'acqua c'era."));
   const a=[/Tini/i.test(x.al)&&"tini di cemento",/tubi/i.test(x.al)&&"tubi di ferro"].filter(Boolean);if(a.length)o[0]+=` Nel fondo ci sono ${a.join(" e ")}, piantati per aiutare la falda a salire.`;else if(/Polle/.test(x.al))o[0]+=" Sul fondo si vedono le polle, i punti da cui l'acqua sale.";else if(/Infil/.test(x.al))o[0]+=" L'acqua filtra dalle sponde e dal fondo.";
   if(x.ve)o[0]+=x.ve=="Erba"?" Attorno c'era solo erba.":/Alberi/.test(x.ve)?" Attorno crescevano alberi.":" Attorno crescevano arbusti."}
  else if(x.solo)o.push(PG[x.id]?.f?.some(f=>/Amici/.test(f.t))?"Il censimento regionale non lo riporta, quello degli Amici dei Fontanili di Dovera sì.":"Il censimento regionale non lo riporta. Era sulla mappa disegnata a mano da cui è partito questo lavoro, e per ora è tutto quello che se ne sa.");
  if(rg)o.push(`La roggia più vicina con un nome è: ${rg}.`)}
 else if(x.k=="c"){if(x.cat)o.push(`È nel catalogo regionale dei beni culturali${pulB(x.da)?", che la data così: "+pulB(x.da):""}.`);else if(!x.agg)o.push("Le fonti consultate dicono soltanto come si chiama e dove si trova. Chi ci ha vissuto, quando si è svuotata, che cosa si coltivava: è tutto da scrivere.")}
 else if(x.k=="b"){o.push((BOS[x.t]||"")+(x.ha?` Misura ${x.ha.toLocaleString("it")} ettari.`:""))}
 else if(x.k=="r"){if(x.an)o.push(`Nessuna fonte le dà un nome. Forse lo sa ancora chi coltiva lì accanto: basta chiederglielo, e scriverlo qui.`);else o.push(`Percorre circa ${x.km.toLocaleString("it")} chilometri, contando anche i rami${x.cc&&x.cc.includes(",")?", e tocca "+x.cc.replace(/, ([^,]*)$/," e $1"):""}.`);const f=PT.filter(z=>z.k=="f"&&z.rg==x.n);if(f.length)o.push(f.length==1?"Un fontanile nasce vicino al suo corso.":`${f.length} fontanili nascono vicino al suo corso.`)}
 else if(via(x))o.push(`${x.k=="s"?"Si percorre a piedi":"Si percorre in bicicletta"}. Dentro il territorio della mappa è lungo ${x.km.toLocaleString("it")} chilometri.${x.cu?" Se ne occupa: "+x.cu+".":""}`);
 else if(/Santella|Croce/.test(x.t))o.push("Le mappe la segnano con un punto e nient'altro. Chi l'ha voluta, e per quale grazia o quale disgrazia, lo sa soltanto chi abita qui.");
 else if(/Mulino|idraulica/i.test(x.t))o.push(`Dove c'è un mulino c'è un salto d'acqua.${rg?` La roggia più vicina con un nome è: ${rg}.`:""}`);
 else if(x.cat)o.push(`È nel catalogo regionale dei beni culturali${pulB(x.da)?", che lo data così: "+pulB(x.da):""}.`);
 return o.filter(Boolean)}
let nomate=null;function roggiaVicina(x){nomate??=PT.filter(r=>r.k=="r"&&!r.an);if(x.l)return null;let m=400,b=null;for(const r of nomate){const d=dLinea(x.p,r.l);if(d<m){m=d;b=r}}return b&&{...b,d:m}}
function aerea(x){const Q=(p,l)=>{const n=256*2**l,s=Math.sin(p[1]*R2);return[(p[0]+180)/360*n,(.5-Math.log((1+s)/(1-s))/(4*Math.PI))*n]};
 const g=x.l||x.g,P=g?g.flat():[x.p],W=Math.min(1072,innerWidth-32),H=Math.min(560,innerHeight*(innerWidth<860?.52:.64)),bb=P.reduce((b,p)=>[Math.min(b[0],p[0]),Math.min(b[1],p[1]),Math.max(b[2],p[0]),Math.max(b[3],p[1])],[1e9,1e9,-1e9,-1e9]),c=g?[(bb[0]+bb[2])/2,(bb[1]+bb[3])/2]:x.p;
 let lv=16,s=innerWidth<860?1:1.4;if(x.k=="comune")s/=2; // un paese intero, non un punto
 if(g)for(;;){const a=Q([bb[0],bb[3]],lv),b=Q([bb[2],bb[1]],lv),k=Math.min(W*.86/Math.max(1,b[0]-a[0]),H*.86/Math.max(1,b[1]-a[1]));if(k>=.5||lv==12){s=Math.min(1.4,k);break}lv-=2}
 const o=Q(c,lv),T=[];for(let i=Math.floor((o[0]-W/2/s)/LATO);i<=Math.floor((o[0]+W/2/s)/LATO);i++)for(let j=Math.floor((o[1]-H/2/s)/LATO);j<=Math.floor((o[1]+H/2/s)/LATO);j++)T.push([i,j]);
 const pz=(u,i,j,f=1)=>`<img src="${esc(u)}" alt="" draggable="false" style="left:${((i*LATO/f-o[0])*s).toFixed(1)}px;top:${((j*LATO/f-o[1])*s).toFixed(1)}px;width:${(LATO/f*s+.6).toFixed(1)}px;height:${(LATO/f*s+.6).toFixed(1)}px">`,viva=(k,i,j)=>pz(urlAerea(k,lv,i,j,Math.round(LATO*Math.min(1.5,Math.max(1,s)))),i,j);
 // il 1954 usa le tessere del livello più fine; sul bordo della carta, sotto, resta la foto originale della Regione
 const p54=(i,j)=>(dove54(lv,i,j)==2?"":viva(54,i,j))+[0,1].flatMap(a=>[0,1].map(b=>[2*i+a,2*j+b])).filter(([a,b])=>dove54(lv+1,a,b)&&a*LATO/2<o[0]+W/2/s&&(a+1)*LATO/2>o[0]-W/2/s&&b*LATO/2<o[1]+H/2/s&&(b+1)*LATO/2>o[1]-H/2/s).map(([a,b])=>pz(url54(lv+1,a,b),a,b,2)).join("");
 const st=k=>`<div class="str v${k}"><div class="o">${T.map(([i,j])=>k==54?p54(i,j):viva(k,i,j)).join("")}</div></div>`;
 const d=g?g.map(r=>"M"+r.map(p=>{const q=Q(p,lv);return((q[0]-o[0])*s).toFixed(1)+" "+((q[1]-o[1])*s).toFixed(1)}).join("L")+(x.g?"Z":"")).join(""):"";
 return `<figure class="conf"><div class="q" style="--t:${x.k=="comune"?50:36}%">${st(21)}${st(54)}<svg aria-hidden="true">${g?`<path d="${d}" fill="none" stroke="#000" stroke-opacity=".45" stroke-width="6"/><path d="${d}" fill="none" stroke="#ffe14d" stroke-width="3"/>`:x.k=="comune"?"":`<circle r="34" fill="none" stroke="#000" stroke-opacity=".45" stroke-width="6"/><circle r="34" fill="none" stroke="#ffe14d" stroke-width="3"/>`}</svg><b>1954</b><b>2021</b><input type="range" min="2" max="98" value="${x.k=="comune"?50:36}" aria-label="Sposta il confine tra 1954 e 2021"><i class="filo"></i></div><figcaption>Trascina per passare dal 1954 al 2021. La foto del 1954 era in bianco e nero: i colori sono stati aggiunti con l'intelligenza artificiale e sono un'interpretazione. Ortofoto AGEA del 2021 dal servizio di consultazione di Regione Lombardia.</figcaption></figure>`}
// --- testi
// immagini: file locali in i/, con autore, licenza e fonte accanto a ognuna. h=1 d'epoca, d larghezza e altezza
const foto_=x=>PG[x.id]?.im||[],prima=x=>foto_(x).find(i=>!i.h)||foto_(x)[0],fig=(i,pigra=1)=>`<img src="${esc(i.s)}" alt="${esc(i.t)}" width="${i.d[0]}" height="${i.d[1]}"${pigra?' loading="lazy"':""}${i.h?' class="epoca"':""}>`;
const cred=i=>`<a href="${esc(i.u)}">${esc(i.a)}</a>`,cap=i=>`<figcaption>${esc(i.t)}<small>${cred(i)}</small></figcaption>`,muro=l=>`<div class="muro${l.length==1?" uno":""}">${l.map(i=>`<figure>${fig(i)}${cap(i)}</figure>`).join("")}</div>`;
// la foto di un comune è quella di un suo luogo: prima castelli, palazzi e chiese con un racconto, poi gli altri
const FC=new Map,conFoto=c=>{if(!FC.has(c.id)){const o=["Castello","Palazzo","Chiesa"],v=y=>(foto_(y).every(i=>i.h)?100:0)+(storia(y)?0:10)+(o.indexOf(y.t)+1||9);FC.set(c.id,PT.filter(y=>foto_(y).length&&inCom(y,c)).sort((a,b)=>v(a)-v(b)||(a.id<b.id?-1:1)))}return FC.get(c.id)};
const volto=x=>{if(x.k!="comune"){const i=prima(x);return i&&{i,y:x}}const y=conFoto(x)[0];return y&&{i:prima(y),y}};
const eVoce=x=>x.id.startsWith("voce-"),proprio=x=>x.t&&Array.isArray(x.t)?x.t:PG[x.id]?.t,storia=x=>(proprio(x)||[]).some(Boolean),testo=x=>storia(x)?proprio(x):auto(x);
const tipoDi=x=>x.k=="comune"?`Comune, provincia di ${x.pr}`:eVoce(x)?TEMI[x.cat]:tipo(x)+(x.k=="b"&&x.ha?`, ${x.ha.toLocaleString("it")} ha`:"");
const comDi=x=>COM.find(c=>pul(c.n)==pul(x.c)),nome=x=>x.an?"Roggia senza nome":x.n,titolo=x=>x.a||nome(x);
const inCom=(x,c)=>pul(x.c)==pul(c.n)||(x.cc||"").split(", ").some(n=>pul(n)==pul(c.n));
const breveT=(t,n=170)=>t.length<=n?t:t.slice(0,t.lastIndexOf(" ",n))+"…";
// --- mini mappe disegnate dai dati
const css=n=>{const d=document.createElement("i");d.style.color=`var(--${n})`;document.body.append(d);const c=getComputedStyle(d).color;d.remove();return c};
let C={};const colori=()=>{const s=document.documentElement.dataset.theme,d=s?s=="dark":matchMedia("(prefers-color-scheme:dark)").matches;C={d,terra:d?"#10242b":"#fbfcf6",bosco:d?"#28583a":"#a5cfae",fiume:d?"#3f97d1":"#2f8fce",rog:d?"#2f6f9b":"#7dbbe2",min:d?"#234c60":"#cbe1ea",str:d?"#38505a":"#e3dac3",com:d?"#36524f":"#c3cfcc",...Object.fromEntries(["comune","acqua","natura","storia","percorsi"].map(k=>[k,css(k)])),bg:css("bg")}};
const rett=x=>{const P=x.l?x.l.flat():x.g?x.g.flat():[x.p];return P.reduce((b,p)=>[Math.min(b[0],p[0]),Math.min(b[1],p[1]),Math.max(b[2],p[0]),Math.max(b[3],p[1])],[1e9,1e9,-1e9,-1e9])};
function disegna(cv,x,km){const w=cv.clientWidth,h=cv.clientHeight;if(!w||!base)return;const r=Math.min(2,devicePixelRatio||1);cv.width=w*r;cv.height=h*r;const g=cv.getContext("2d");g.scale(r,r);
 const b=rett(x),c=[(b[0]+b[2])/2,(b[1]+b[3])/2],kx=Math.cos(c[1]*R2),dg=km/111.2;let s=w/(dg/kx);s=Math.min(s,w*.8/Math.max(1e-6,b[2]-b[0]),h*.8*kx/Math.max(1e-6,b[3]-b[1]));
 const X=p=>w/2+(p[0]-c[0])*s,Y=p=>h/2-(p[1]-c[1])*s/kx,v=[c[0]-w/2/s,c[1]-h/2/s*kx,c[0]+w/2/s,c[1]+h/2/s*kx],vis=q=>q[2]>v[0]&&q[0]<v[2]&&q[3]>v[1]&&q[1]<v[3];
 const li=(l,co,wd,da)=>{g.strokeStyle=co;g.lineWidth=wd;g.setLineDash(da||[]);g.beginPath();for(const q of l)q.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.stroke()};
 g.lineJoin=g.lineCap="round";g.fillStyle=C.terra;g.fillRect(0,0,w,h);
 for(const y of PT)if(y.g&&vis(y.bb)){g.fillStyle=y.id==x.id?C.natura:C.bosco;g.beginPath();for(const q of y.g){q.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.closePath()}g.fill()}
 for(const q of base.strade)li(q[1],C.str,q[0]==1?3:1.6);
 for(const y of PT)if(y.k=="r"&&y.id!=x.id&&vis(y.bb))li(y.l,y.an?C.min:C.rog,y.an?1:2);
 for(const q of base.fiumi)li(q.l,C.fiume,/^(Adda|Serio)$/.test(q.n)?7:3);
 const pt=(p,co,a)=>{g.setLineDash([]);g.beginPath();g.arc(X(p),Y(p),a,0,7);g.fillStyle=co;g.fill();g.lineWidth=a>5?3:1;g.strokeStyle=C.terra;g.stroke()};
 if(111.2*w/s*kx<12)for(const y of PT)if("fl".includes(y.k)&&vis(y.bb)&&y.id!=x.id)pt(y.p,y.k=="f"?C.acqua:C.storia,3);
 if(x.l)li(x.l,x.k=="r"?C.acqua:C.percorsi,5,x.k=="s"?[9,8]:null);else if(!x.g&&x.p)pt(x.p,x.k=="comune"?C.comune:C[tema(x)]||C.storia,9)}
const occhio=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){const x=BY[e.target.dataset.id];if(x)disegna(e.target,x,+e.target.dataset.km||3);occhio.unobserve(e.target)}},{rootMargin:"300px"});
const guarda=r=>r.querySelectorAll("canvas[data-id]").forEach(c=>occhio.observe(c));
// --- mappa
const map=L.map("mappa",{preferCanvas:true,zoomControl:false,minZoom:10,maxZoom:18,zoomSnap:.5,attributionControl:false});
L.control.attribution({position:"bottomleft",prefix:false}).addAttribution('© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, Regione Lombardia').addTo(map);L.control.zoom({position:"bottomright",zoomInTitle:"Ingrandisci",zoomOutTitle:"Riduci"}).addTo(map);
map.createPane("fondo").style.zIndex=300;map.createPane("cose").style.zIndex=420;
const cF=L.canvas({pane:"fondo"}),cC=L.canvas({pane:"cose",tolerance:matchMedia("(pointer:coarse)").matches?14:5}),gF=L.layerGroup().addTo(map),gC=L.layerGroup().addTo(map),gN=L.layerGroup().addTo(map);let gS=L.layerGroup().addTo(map),io=null;
// Sfondo: la foto aerea regionale del 2021 è quella predefinita, il disegno si sceglie col pulsante e il browser se lo ricorda.
let sat=1;try{sat=localStorage.getItem("gerundo-sfondo")!="disegno"}catch{}
const VIVI={acqua:"#5fc3ff",natura:"#7fe39a",storia:"#ff9c78",percorsi:"#ffb84d",rog:"#5fc3ff",min:"#9fdcff",bosco:"#7fe39a",terra:"#10242b"},K=()=>sat?{...C,...VIVI}:C;
const Foto=L.GridLayer.extend({createTile(p,fatto){const i=document.createElement("img");i.alt="";i.onload=()=>{foto.arrivate=1;fatto(null,i)};i.onerror=()=>{fatto(Error("foto"),i);if(!foto.arrivate&&++foto.perse>=4&&sat){sfondo(0);$("stato").textContent="La foto aerea della Regione non risponde: ti mostro il disegno."}};i.src=urlAerea(21,p.z,p.x,p.y,devicePixelRatio>1?768:LATO);return i}});
const foto=new Foto({tileSize:LATO,minZoom:10,maxZoom:18,keepBuffer:1,updateWhenZooming:false,attribution:"Ortofoto 2021"});foto.perse=0;
function sfondo(v){sat=v;foto.perse=foto.arrivate=0;$("mappa").classList.toggle("sat",!!v);$("strato").textContent=v?"Disegno":"Satellite";$("strato").title=v?"Passa alla mappa disegnata":"Passa alla foto aerea";if(v)foto.addTo(map);else foto.remove();fondo();if(pronta)cose()}
$("strato").onclick=()=>{sfondo(sat?0:1);try{localStorage.setItem("gerundo-sfondo",sat?"satellite":"disegno")}catch{}};
function fondo(){gF.clearLayers();const o=x=>({renderer:cF,interactive:false,...x}),li=(l,x)=>L.polyline(l.map(s=>s.map(ll)),o(x)).addTo(gF);
 if(sat){li(base.comuni,{color:"#fff",opacity:.55,weight:1,dashArray:"4 4"});return}
 L.polygon(base.per.map(ll),o({stroke:false,fillColor:C.terra,fillOpacity:1})).addTo(gF);li(base.comuni,{color:C.com,weight:1,dashArray:"4 4"});
 li(base.strade.filter(s=>s[0]==2).flatMap(s=>s[1]),{color:C.str,weight:1.5});li(base.strade.filter(s=>s[0]==1).flatMap(s=>s[1]),{color:C.str,weight:3});
 for(const r of base.fiumi)li(r.l,{color:C.fiume,weight:/^(Adda|Serio)$/.test(r.n)?6:2.4})}
const accesa=t=>!filtro.size||filtro.has(t);
function sceglie(x,z){const t=tema(x);if(!accesa(t))return 0;const solo=filtro.has(t),s=storia(x);
 if(x.k=="r")return x.an?z>=14||solo&&z>=12.5:1;if(x.k=="b")return 1;if(via(x))return solo||z>=13;
 return z>=13.5||s&&(z>=11.5||solo)||solo&&z>=12||solo&&x.k=="f"}
let zPrima=0;function cose(){const C=K(),z=map.getZoom(),vb=map.getBounds().pad(.3);gC.clearLayers();let n=0,tot=0;const big=z<11.5?3.6:z<13?5:z<15?7:9;
 const met=(l,x)=>l.on("click",e=>{L.DomEvent.stop(e);apri(x)}).addTo(gC);
 for(const x of PT){if(!accesa(tema(x)))continue;tot++;if(!sceglie(x,z))continue;n++;const b=x.bb;if(b[2]<vb.getWest()||b[0]>vb.getEast()||b[3]<vb.getSouth()||b[1]>vb.getNorth())continue;
  if(x.k=="b")met(L.polygon(x.g.map(r=>r.map(ll)),{renderer:cC,stroke:!!sat,color:C.natura,weight:filtro.has("natura")?2.5:1.2,fillColor:filtro.has("natura")?C.natura:C.bosco,fillOpacity:sat?(filtro.has("natura")?.4:.18):filtro.has("natura")?.75:.8}),x);
  else if(x.l)met(L.polyline(x.l.map(s=>s.map(ll)),{renderer:cC,color:via(x)?C.percorsi:x.an?C.min:filtro.has("acqua")?C.acqua:C.rog,weight:via(x)?4:x.an?1.6:z<12?1.6:3,dashArray:x.k=="s"?"8 7":null}),x)}
 for(const x of PT)if(!x.l&&!x.g&&accesa(tema(x))&&sceglie(x,z)&&vb.contains(ll(x.p)))met(L.circleMarker(ll(x.p),{renderer:cC,radius:storia(x)?big*1.15:big*.8,color:C.terra,weight:storia(x)?2:1,fillColor:C[tema(x)],fillOpacity:sat||storia(x)?1:.6}),x);
 $("stato").textContent=n<tot&&z<13.5?"Avvicinati per vedere tutti i luoghi":"";
 if(Math.floor(z*2)!=zPrima){zPrima=Math.floor(z*2);nomi(z)}evid()}
function nomi(z){gN.clearLayers();const gr=["Crema","Lodi","Pandino","Caravaggio","Rivolta d'Adda","Montodine","Mozzanica"],m=(p,h,c)=>L.marker(ll(p),{icon:L.divIcon({className:"nc "+c,html:h}),keyboard:false,interactive:c!="fi"}).addTo(gN);
 for(const c of COM){const g=gr.includes(c.n);if(g||z>=(PIC.matches?12:11.5))m(c.p,`<a href="#${esc(c.id)}" data-c="${esc(c.id)}">${esc(c.n)}</a>`,g?"gr":"")}
 m([9.462,45.375],"<span>Adda</span>","fi");m([9.726,45.425],"<span>Serio</span>","fi")}
$("mappa").addEventListener("click",e=>{const a=e.target.closest("[data-c]");if(a){e.preventDefault();e.stopPropagation();apri(BY[a.dataset.c])}},true);
function evid(){gS.clearLayers();if(!sel||!sel.p&&!sel.l)return;for(const [color,piu] of[["#0b0b0b",4],["#fff",0]]){const o={renderer:cC,interactive:false,color,weight:5+piu,fill:false};if(sel.l){L.polyline(sel.l.map(s=>s.map(ll)),{...o,weight:10+piu}).addTo(gS);if(!piu)L.polyline(sel.l.map(s=>s.map(ll)),{...o,color:K()[tema(sel)],weight:4,dashArray:sel.k=="s"?"8 7":null}).addTo(gS)}else if(sel.g)L.polygon(sel.g.map(r=>r.map(ll)),o).addTo(gS);else L.circleMarker(ll(sel.p),{...o,radius:sel.k=="comune"?26:14}).addTo(gS)}}
const tutto=()=>{const b=base.per;map.fitBounds(L.latLngBounds(b.map(ll)),{paddingTopLeft:[10,60],paddingBottomRight:[10,10],animate:false})};
function porta(x){const P=PIC.matches?{paddingTopLeft:[30,70],paddingBottomRight:[30,300]}:{paddingTopLeft:[430,80],paddingBottomRight:[60,60]};const an={animate:!matchMedia("(prefers-reduced-motion:reduce)").matches,...P};
 if(x.l||x.g)map.fitBounds(L.latLngBounds((x.l||x.g).flat().map(ll)),{...an,maxZoom:15.5});else map.fitBounds(L.latLngBounds([ll(x.p),ll(x.p)]),{...an,maxZoom:Math.max(map.getZoom(),x.k=="comune"?13:14.5)})}
function apri(x){sel=x;const c=comDi(x),F=volto(x),t=testo(x)[0]||"";const B=$("breve");B.style.setProperty("--c",col(x));
 B.innerHTML=`<button class="chiudi" aria-label="Chiudi">×</button><p class="tipo" style="font:600 15px Overpass,sans-serif">${esc(tipoDi(x))}${c&&x.k!="comune"?`, <a href="#${esc(c.id)}">${esc(c.n)}</a>`:x.c?`, ${esc(x.c)}`:""}</p><h2>${esc(nome(x))}</h2>${x.d?`<div class="dia">${esc(x.d)}</div>`:""}${F?`<div class="mini">${fig(F.i,0)}<p class="cr">${F.y!=x?esc(nome(F.y))+". ":""}${cred(F.i)}</p></div>`:""}<p style="margin-top:8px">${esc(breveT(t,220))}</p><div class="riga"><a class="btn primo" href="#${esc(x.id)}">Apri la pagina</a><button class="rac">Aggiungi qualcosa</button></div>`;
 B.hidden=false;B.scrollTop=0;B.querySelector(".chiudi").onclick=chiudi;B.querySelector(".rac").onclick=()=>racconta(x);evid()}
function chiudi(){sel=null;$("breve").hidden=true;evid()}
map.on("click",chiudi);let tm;map.on("moveend zoomend",()=>{clearTimeout(tm);tm=setTimeout(cose,40)});
const punto=k=>`<i class="pt" style="--c:var(--${k=="comuni"?"comune":k})"></i>`;
function filtri(){$("filtri").innerHTML=SUMAPPA.map(k=>`<button class="chip" style="--c:var(--${k})" data-k="${k}" aria-pressed="${filtro.has(k)}">${punto(k)}${TEMI[k]}</button>`).join("")+(filtro.size?'<button class="chip" data-k="">Mostra tutto</button>':"")}
$("filtri").onclick=e=>{const b=e.target.closest("button");if(!b)return;const k=b.dataset.k;if(!k)filtro.clear();else filtro.has(k)?filtro.delete(k):filtro.add(k);const s=$("filtri").scrollLeft;filtri();$("filtri").scrollLeft=s;cose()};
$("qui").onclick=()=>{const no=()=>{$("stato").textContent="Il telefono non mi dà la posizione. Controlla il permesso nel browser."};if(!navigator.geolocation)return no();navigator.geolocation.getCurrentPosition(p=>{const q=[p.coords.latitude,p.coords.longitude];io?.remove();io=L.circleMarker(q,{radius:9,color:"#fff",weight:3,fillColor:"#0b0b0b",fillOpacity:1,interactive:false}).addTo(map);if(L.latLngBounds(base.per.map(ll)).pad(.2).contains(q))map.setView(q,15);else $("stato").textContent="Sei fuori dal territorio della mappa."},no,{enableHighAccuracy:true,timeout:9000})};
// --- ricerca
let IDX=[],su=-1;function trova(q){const w=pul(q).split(/\s+/).filter(Boolean);if(!w.length)return[];const r=[];for(const [x,n,t] of IDX){if(!w.every(k=>t.includes(k)))continue;const a=pul(q);r.push([x,(n==a?100:n.startsWith(a)?50:n.includes(a)?25:0)+(x.k=="comune"?20:eVoce(x)?15:storia(x)?8:0)-(x.an?40:0)])}return r.sort((a,b)=>b[1]-a[1]).slice(0,12).map(a=>a[0])}
const voce=(x,s)=>`<a href="#${esc(x.id)}">${punto(tema(x))}<span>${esc(nome(x))}<small>${esc(s??[tipoDi(x),x.c].filter(Boolean).join(", "))}</small></span></a>`;
function esiti(){const q=$("cerca").value.trim(),r=trova(q),E=$("esiti");su=-1;E.hidden=!q;$("cerca").setAttribute("aria-expanded",!!q);E.innerHTML=r.length?r.map(x=>`<li role="option">${voce(x)}</li>`).join(""):`<p>Niente con questo nome. Se il posto esiste, manca alla mappa: <button class="rac">Raccontalo tu</button></p>`}
$("cerca").oninput=esiti;$("cerca").onfocus=()=>$("cerca").value&&esiti();
$("cerca").onkeydown=e=>{const a=[...$("esiti").querySelectorAll("a")];if(e.key=="Escape"){$("esiti").hidden=true;return}if(e.key=="ArrowDown"||e.key=="ArrowUp"){e.preventDefault();su=(su+(e.key=="ArrowDown"?1:-1)+a.length)%Math.max(1,a.length);a.forEach((n,i)=>n.classList.toggle("su",i==su));a[su]?.scrollIntoView({block:"nearest"})}if(e.key=="Enter"&&a.length){e.preventDefault();(a[su]||a[0]).click()}};
$("esiti").onclick=e=>{if(e.target.closest(".rac")){racconta(null,$("cerca").value);$("esiti").hidden=true;return}const a=e.target.closest("a");if(!a)return;$("esiti").hidden=true;$("cerca").value="";$("cerca").setAttribute("aria-expanded",false);$("cerca").blur();const x=BY[a.getAttribute("href").slice(1)];if(!$("vMappa").hidden&&x?.p&&!eVoce(x)){e.preventDefault();apri(x);porta(x)}};
document.addEventListener("pointerdown",e=>{if(!e.target.closest("#cercaBox"))$("esiti").hidden=true});
// --- scopri
const seme=s=>{let h=2166136261;for(const c of s)h=Math.imul(h^c.charCodeAt(0),16777619);return(h>>>0)/4294967296},oggi=()=>{const d=new Date;return d.getFullYear()+"-"+d.getMonth()+"-"+d.getDate()};
const scheda=x=>{const c=comDi(x),t=testo(x)[0]||"";const F=volto(x),testi=`<p class="tipo">${esc(x.k=="comune"?x.n:eVoce(x)?`${TEMI[x.cat]}, ${x.n}`:[tipo(x),c?.n||x.c].filter(Boolean).join(", "))}</p><h3>${esc(titolo(x))}</h3><p class="tx">${esc(breveT(t))}</p>`;
 if(F)return`<div class="sch"><a href="#${esc(x.id)}" tabindex="-1">${fig(F.i)}</a><p class="cr">${F.y!=x?esc(nome(F.y))+". ":""}${cred(F.i)}</p><a href="#${esc(x.id)}">${testi}</a></div>`;
 return`<a class="sch" href="#${esc(x.id)}">${x.p||x.l?`<canvas data-id="${esc(x.id)}" data-km="${x.k=="comune"?5:x.l?4:2.4}" aria-hidden="true"></canvas>`:`<div class="tav" aria-hidden="true">${esc(x.d||x.n)}</div>`}${testi}</a>`};
const domanda=x=>`<div class="dom"><p>${esc(x.n)}</p><h3>${esc(x.q)}</h3><button data-rac="${esc(x.id)}">Io lo so</button></div>`;
const MESI="gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(" ");
function prossimi(){const d=new Date,o=d.getMonth()*31+d.getDate();return CAL.map(c=>{const k=(c.m-1)*31+(c.g||28);return{...c,o:(k-o+372)%372}}).sort((a,b)=>a.o-b.o).slice(0,8)}
function fila(t){const r=x=>seme(x.id+oggi()),tutti=[...COM,...VOC,...PT].filter(x=>storia(x)&&(!t||tema(x)==t)).sort((a,b)=>r(a)-r(b));if(t)return t=="natura"?PT.filter(x=>x.k=="b"&&x.pr).sort((a,b)=>r(a)-r(b)):t=="percorsi"?PT.filter(via).sort((a,b)=>r(a)-r(b)):tutti;
 const g=["comuni","storia","cucina","acqua","comuni","storia","percorsi","pesca"].map((k,i,a)=>k=="percorsi"?PT.filter(via).sort((p,q)=>r(p)-r(q)):tutti.filter(x=>tema(x)==k&&(k!="comuni"||x.a!="Una pagina da scrivere"))),o=[],v=new Set;for(let n=0;o.length<16&&n<6;n++)for(const l of g){const x=l.find(y=>!v.has(y.id));if(x&&o.length<16){v.add(x.id);o.push(x)}}return o}
function scopri(){const V=$("vScopri"),F=fila(temaS),lim=temaS?12+quanti:16,D=COM.filter(c=>c.q).sort((a,b)=>seme(a.id+"q"+oggi())-seme(b.id+"q"+oggi()));
 const sc=F.slice(0,lim).map(scheda);if(!temaS){sc.splice(4,0,domanda(D[0]));sc.splice(11,0,domanda(D[1]))}else if(sc.length)sc.splice(Math.min(3,sc.length),0,domanda((temaS=="comuni"?D:F.filter(x=>x.q)).at(0)||{id:"",n:TEMI[temaS],q:temaS=="natura"?"Quali alberi, uccelli o fiori mancano a questa pagina?":temaS=="percorsi"?"Qual è la strada che faresti fare a un amico?":"Che cosa sai che qui ancora non c'è?"}));
 V.innerHTML=`${temaS?"":`<div class="testa"><canvas id="lago" aria-hidden="true"></canvas><div><h1>Il lago che forse non c'è mai stato</h1><p>Tra Adda e Serio si racconta di un'acqua sparita, di un'isola e di un drago. Da qui si comincia a conoscere il territorio.</p><a class="btn" href="#voce-lago-gerundo">Leggi del Gerundo</a></div></div>`}
 <div id="arg" class="fascia scorri" role="group" aria-label="Argomenti"><button class="chip" style="--c:var(--ink)" data-t="" aria-pressed="${!temaS}">Per oggi</button>${Object.entries(TEMI).map(([k,n])=>`<button class="chip" style="--c:var(--${k=="comuni"?"comune":k})" data-t="${k}" aria-pressed="${temaS==k}">${punto(k)}${n}</button>`).join("")}</div>
 ${temaS?"":`<div class="fascia"><h2>Prossimamente nel calendario</h2><div class="scorri date">${prossimi().map(c=>`<a href="#${esc(c.id)}"><b>${esc(c.g?c.g+" "+MESI[c.m-1]:MESI[c.m-1])}</b><h3>${esc(c.n)}</h3><p>${esc(c.t)}</p></a>`).join("")}</div></div>`}
 <div class="fascia"><h2>${temaS?esc(TEMI[temaS]):"Da leggere oggi"}</h2><div class="griglia">${sc.join("")}</div>${temaS&&F.length>lim?`<button id="altre" style="margin-top:26px">Mostra altre ${Math.min(12,F.length-lim)} di ${F.length-lim}</button>`:""}</div>
 <div class="fascia fine"><h2>Per oggi basta così</h2><p>Il resto è fuori. Scegli un posto vicino a casa e vai a vedere se c'è ancora.</p><a class="btn" href="#mappa">Apri la mappa</a><details class="nota" style="margin-top:34px"><summary>Da dove vengono i dati</summary><p>Acque, strade, cascine, luoghi e percorsi: © collaboratori di <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> (ODbL) e banche dati della Regione Lombardia. I fontanili vengono dal censimento regionale 2009-2011, di cui non abbiamo trovato la licenza. Le storie dei comuni sono riscritte a partire da Wikipedia (<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.it">CC BY-SA 4.0</a>) e restano sotto la stessa licenza; in ogni pagina trovi le fonti. Le immagini dei luoghi vengono da Wikimedia Commons: autore, licenza e fonte stanno accanto a ognuna.</p><p>È una versione di prova, senza fini commerciali. Se trovi un errore, scrivilo con il pulsante Racconta.</p></details></div>`;
 guarda(V);if(!temaS)lago();const A=$("altre");if(A)A.onclick=()=>{const s=V.scrollTop;quanti+=12;scopri();V.scrollTop=s}}
$("vScopri").addEventListener("click",e=>{const b=e.target.closest("[data-t]"),r=e.target.closest("[data-rac]");if(r)return racconta(BY[r.dataset.rac]);if(!b)return;const giu=$("arg").offsetTop,s=$("arg").scrollLeft;temaS=b.dataset.t;quanti=0;scopri();$("vScopri").scrollTop=temaS?0:giu;$("arg").scrollLeft=s});
// il disegno d'apertura: le acque vere del territorio, tutte insieme
function lago(){const cv=$("lago");if(!cv||!cv.clientWidth)return;const w=cv.clientWidth,h=cv.clientHeight,r=Math.min(2,devicePixelRatio||1);cv.width=w*r;cv.height=h*r;const g=cv.getContext("2d");g.scale(r,r);const b=rett({g:[base.per]}),k=Math.cos(45.4*R2),st=w>800,s=(st?w*.56:w*1.25)/(b[2]-b[0]),cx=st?w*.7:w*.55,cy=st?h*.5:h*.4,X=p=>cx+(p[0]-(b[0]+b[2])/2)*s,Y=p=>cy-(p[1]-45.40)*s/k;
 const li=(l,c,wd)=>{g.strokeStyle=c;g.lineWidth=wd;g.beginPath();for(const q of l)q.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.stroke()};g.lineCap=g.lineJoin="round";
 for(const x of PT)if(x.k=="r")li(x.l,x.an?"#6a6a6a":"#fff",x.an?.7:1.3);for(const f of base.fiumi)li(f.l,"#d3121e",/^(Adda|Serio)$/.test(f.n)?5:1.6);
 g.fillStyle="#fff";for(const x of PT)if(x.k=="f"){g.beginPath();g.arc(X(x.p),Y(x.p),st?2.2:1.8,0,7);g.fill()}
 const v=st?g.createLinearGradient(0,0,w*.62,0):g.createLinearGradient(0,h,0,h*.1);v.addColorStop(0,"#0b0b0b");v.addColorStop(st?.5:.55,"#0b0b0bd9");v.addColorStop(1,"#0b0b0b00");g.fillStyle=v;g.fillRect(0,0,w,h)}
// --- pagine
const lista=(t,a,s,n=12)=>a.length?`<h2>${t}</h2><ul class="voci">${a.slice(0,n).map(x=>`<li>${voce(...[x].concat(s?[s(x)]:[]))}</li>`).join("")}</ul>${a.length>n?`<details><summary>Mostra gli altri ${a.length-n}</summary><ul class="voci">${a.slice(n).map(x=>`<li>${voce(...[x].concat(s?[s(x)]:[]))}</li>`).join("")}</ul></details>`:""}`:"";
function vicini(x){if(x.l){if(via(x)){const m=k=>(x[k]||[]).map(i=>BY[i]).filter(Boolean);return lista("Lungo la strada",[...m("vf"),...m("vl"),...m("vc")])}return lista("Lungo il suo corso",PT.filter(y=>"flc".includes(y.k)&&dLinea(y.p,x.l)<150))}
 const v=PT.filter(y=>y.id!=x.id&&"flc".includes(y.k)).map(y=>[y,km1(x.p,y.p)]).filter(a=>a[1]<2500).sort((a,b)=>a[1]-b[1]).slice(0,9),m=new Map(v),r=roggiaVicina(x);
 const w=PT.filter(via).filter(y=>dLinea(x.p,y.l)<350).slice(0,6);return lista("Qui intorno",[...(r?[BY[r.id]]:[]),...v.map(a=>a[0])],y=>m.has(y)?`${tipo(y)}, ${m.get(y)<25?"qui accanto":metri(m.get(y))+" a "+verso(x.p,y.p)}`:`${y.t||"Roggia"}, a ${metri(r.d)}`)+lista("Percorsi che passano di qui",w,y=>`${UNO[y.k]}, ${y.km.toLocaleString("it")} km`)}
function pagina(x){const P=$("vPagina"),c=comDi(x),t=testo(x).filter(Boolean),pg=PG[x.id]||{},f=x.f&&Array.isArray(x.f)?x.f:pg.f||[];P.style.setProperty("--c",col(x));
 const F=[...f,...(!f.length&&https(x.u)?[{t:"Lombardia Beni Culturali, scheda del bene",u:x.u}]:[]),...(x.k=="f"&&x.cod?[{t:"Censimento dei fontanili, Regione Lombardia, 2009-2011"}]:[]),...(x.k=="b"?[{t:"Carta forestale, Regione Lombardia"}]:[]),...(x.k=="r"?[{t:"Reticolo idrico dei consorzi e dei Comuni, rete SIBITeR, OpenStreetMap"}]:[]),...(https(x.w)?[{t:"Pagina del percorso",u:x.w}]:[]),...("clsw".includes(x.k)&&x.k!="comune"&&!x.cat?[{t:"OpenStreetMap e database topografico regionale"}]:[])];
 let corpo="",conti="";
 if(x.k=="comune"){const Q=PT.filter(y=>inCom(y,x)),n=(k,a,b)=>{const m=Q.filter(y=>k.includes(y.k)&&!y.an).length;return m?`<li><b>${m}</b>${m==1?a:b}</li>`:""};conti=`<ul class="conti">${n("f","fontanile","fontanili")}${n("r","roggia con un nome","rogge con un nome")}${n("c","cascina","cascine")}${n("l","luogo antico","luoghi antichi")}${n("b","bosco","boschi")}</ul>`;
  const con=Q.filter(storia),V=VOC.filter(v=>v.c.includes(x.n)),D=CAL.filter(d=>d.id==x.id),z=COM.filter(y=>y!=x).map(y=>[y,km1(x.p,y.p)]).sort((a,b)=>a[1]-b[1]).slice(0,6),zz=new Map(z);
  const cf=conFoto(x);corpo=(cf.length?`<h2>Immagini</h2><div class="scorri imm">${cf.map(y=>{const i=prima(y);return`<figure><a href="#${esc(y.id)}">${fig(i)}<b>${esc(nome(y))}</b></a><small>${cred(i)}</small></figure>`}).join("")}</div>`:"")+(D.length?`<h2>Nel calendario</h2><div class="scorri date">${D.map(d=>`<div><a href="#${esc(d.id)}"><b>${d.g?d.g+" ":""}${MESI[d.m-1]}</b><h3>${esc(d.n)}</h3><p>${esc(d.t)}</p></a></div>`).join("")}</div>`:"")+lista("Le sue storie",[...V,...con],y=>eVoce(y)?y.a:tipo(y),12)+lista("Tutto il resto",Q.filter(y=>!storia(y)&&!y.an&&y.k!="b").sort((a,b)=>"flrc".indexOf(a.k)-"flrc".indexOf(b.k)),y=>tipo(y),9)+lista("I paesi vicini",z.map(a=>a[0]),y=>`${y.d}, a ${metri(zz.get(y))}`)}
 else if(eVoce(x)){corpo=lista("I paesi che c'entrano",x.c.map(n=>COM.find(c=>c.n==n)),y=>y.a)+lista("Leggi anche",VOC.filter(v=>v!=x).sort((a,b)=>(b.cat==x.cat)-(a.cat==x.cat)).slice(0,6),y=>y.a)}
 else corpo=vicini(x);
 const im=foto_(x),ora=im.filter(i=>!i.h),sto=im.filter(i=>i.h),F0=x.k=="comune"?volto(x):ora[0]&&{i:ora[0],y:x},luogo=x.k!="comune"&&!eVoce(x),r=(a,b)=>b?`<dt>${a}</dt><dd>${esc(b)}</dd>`:"";
 const dati=luogo?`<dl class="dati">${r("Lunghezza",x.km?x.km.toLocaleString("it")+" km":"")}${r("Attraversa",x.cc)}${via(x)?r("Tra",x.dove)+r("Lo cura",x.cu):""}${r("Funzione",x.fu)}${r("Gestore",x.ge)}${r("Località",x.lo&&x.lo!="N.D"&&pul(x.lo)!=pul(x.n)?x.lo:"")}${r(x.dr?"Nel "+x.dr.slice(-4):"",x.dr&&x.st)}${r("Acqua",x.acq)}${r("Come sale l'acqua",x.al)}${r("Vegetazione",x.ve)}${r("Come ci si arriva",x.ac)}${r("Tipo di bosco",x.k=="b"?x.t:"")}${r("Superficie",x.ha?x.ha.toLocaleString("it")+" ettari":"")}${r("Datazione",pulB(x.da))}${r("Conservazione",pulB(x.sc).replace(/^[\d/]+\s*/,""))}${r("Uso",x.k!="f"?pulB(x.us):"")}${r("Note del censimento",x.k=="f"?x.nt:"")}${r("Coordinate",x.p?x.p[1].toFixed(5)+", "+x.p[0].toFixed(5):"")}</dl>`:"";
 const suM=x.m?BY[x.m]:x.p?x:null,ae=eVoce(x)?"":aerea(x);
 P.innerHTML=`<div class="pg"><div class="riga"><button class="ind">Indietro</button>${suM?`<button class="mp">Vedi sulla mappa</button>`:""}</div><p class="tipo" style="margin-top:26px">${esc(tipoDi(x))}${c&&x.k!="comune"&&!eVoce(x)?`, <a href="#${esc(c.id)}">${esc(c.n)}</a>`:""}</p><h1>${esc(nome(x))}</h1>${x.d?`<div class="dia">${esc(x.d)}${x.k=="comune"?", come si dice qui":""}</div>`:""}${x.n2?`<p class="nota" style="margin:6px 0 0">Detto anche ${esc(x.n2)}</p>`:""}
 ${F0?`<figure class="eroe">${fig(F0.i,0)}${F0.y==x?cap(F0.i):`<figcaption>Nella foto: <a href="#${esc(F0.y.id)}">${esc(nome(F0.y))}</a><small>${cred(F0.i)}</small></figcaption>`}</figure>`:""}
 <div class="due"><div>${x.a&&x.a!="Una pagina da scrivere"?`<p class="tit">${esc(x.a)}</p>`:""}<div class="prosa">${t.map(p=>`<p>${esc(p)}</p>`).join("")}</div>${storia(x)||x.k=="comune"?"":`<p class="nota">Questo testo è ricavato dai dati. La storia vera la sa chi ci abita.</p>`}${luogo&&x.p?`<p><a class="btn" href="https://www.google.com/maps/dir/?api=1&destination=${x.p[1]},${x.p[0]}">Portami lì</a></p>`:""}</div><div>${suM?`<canvas class="cm" data-id="${esc(suM.id)}" data-km="${x.k=="comune"?7:3}" role="img" aria-label="Mappa di ${esc(nome(x))} e dintorni"></canvas>`:""}${conti}${dati}
 ${F.length?`<div class="fonti" style="margin-top:16px"><b>Fonti</b><ul>${F.map(q=>`<li>${https(q.u)?`<a href="${esc(q.u)}">${esc(q.t)}</a>`:esc(q.t)}</li>`).join("")}</ul></div>`:""}</div></div>
 ${sto.length||pg.st?`<h2>Com'era</h2>${sto.length?muro(sto):""}${pg.st?`<ul class="nota">${pg.st.map(i=>`<li><a href="${esc(i.u)}">${esc(i.t)}</a>, ${esc(i.a)}</li>`).join("")}</ul>`:""}`:""}
 ${luogo&&ora.length>1?`<h2>Altre foto</h2>${muro(ora.slice(1))}`:""}
 ${ae?`<div id="aer"><h2>Dall'alto, nel 1954 e oggi</h2>${ae}</div>`:""}
 <div class="inv"><h2>${esc(x.q||(storia(x)?"Hai sentito raccontare altro?":"Che cosa sai di questo posto?"))}</h2><button class="primo rac">Racconta</button></div>${corpo}
 ${"fbcl".includes(x.k)?`<p class="nota" style="margin-top:40px">Molti luoghi sono su terreno privato: resta sulle strade aperte.</p>`:""}</div>`;
 P.scrollTop=0;P.querySelector(".ind").onclick=()=>visti>1?history.back():(location.hash=ultima);if(suM)P.querySelector(".mp").onclick=()=>{if(x.m||x.k)filtro.clear();filtri();location.hash="mappa";setTimeout(()=>{apri(suM);porta(suM)},60)};P.querySelector(".rac").onclick=()=>racconta(x);
 const A=$("aer");if(A){const im=[...A.querySelectorAll("img")];let ko=0;im.forEach(i=>i.onerror=()=>{i.remove();if(++ko==im.length)A.remove()});const R=A.querySelector("input");R.oninput=()=>A.querySelector(".q").style.setProperty("--t",R.value+"%")}
 guarda(P);P.focus({preventScroll:true})}
// --- racconta: prepara una proposta, non la spedisce da sola
function racconta(x,q){const D=$("dlg"),po=window.GERUNDO?.posta||[],mail=po.every(Boolean)&&po.length==2;
 D.innerHTML=`<form id="fR"><h2 id="dlgT">${x?`Racconta: ${esc(nome(x))}`:"Racconta un posto, un piatto, un nome"}</h2>${x?.q?`<p class="nota">${esc(x.q)}</p>`:""}
 ${x?"":`<label for="rC">Di che cosa si tratta?</label><input id="rC" required maxlength="120" value="${esc(q||"")}" placeholder="Il nome, e in che paese">`}
 <label for="rT">Che cosa sai?</label><textarea id="rT" required maxlength="4000"></textarea><label for="rF">Da dove viene la notizia?</label><input id="rF" required maxlength="300" placeholder="Un libro, un documento, me l'ha detto mio nonno"><label for="rN">Come vuoi firmarti? (facoltativo)</label><input id="rN" maxlength="80">
 <p class="nota" style="margin-top:12px">Chiedi il permesso prima di fare il nome di persone viventi, e non copiare testi di altri.</p><div class="riga"><button class="primo">Prepara il messaggio</button><button type="button" class="no">Annulla</button></div></form>`;
 D.querySelector(".no").onclick=()=>D.close();
 $("fR").onsubmit=e=>{e.preventDefault();const T=`Gerundo, una proposta\n\nDove: ${x?`${nome(x)} (${x.id})`:$("rC").value.trim()}\nRacconto: ${$("rT").value.trim()}\nFonte: ${$("rF").value.trim()}${$("rN").value.trim()?`\nFirma: ${$("rN").value.trim()}`:""}`;
  D.innerHTML=`<h2 id="dlgT">Il messaggio è pronto</h2><p>${mail?"Non è ancora partito: aprilo nella posta, aggiungi le foto e invialo.":"Non è ancora partito: copialo e mandalo a chi ti ha fatto vedere la mappa. Puoi aggiungere le foto."}</p><pre id="rP"></pre><div class="riga">${mail?`<a class="btn primo" id="rM">Apri la posta</a>`:""}<button id="rK" class="${mail?"":"primo"}">Copia il testo</button><button class="no">Chiudi</button></div>`;
  $("rP").textContent=T;if(mail)$("rM").href=`mailto:${po.join("@")}?subject=${encodeURIComponent("Gerundo: "+(x?nome(x):"nuova proposta"))}&body=${encodeURIComponent(T)}`;D.querySelector(".no").onclick=()=>D.close();
  $("rK").onclick=async()=>{try{await navigator.clipboard.writeText(T);$("rK").textContent="Copiato"}catch{getSelection().selectAllChildren($("rP"));$("rK").textContent="Selezionato: copialo tu"}}};
 if(!D.open)D.showModal();(x?$("rT"):$("rC")).focus()}
$("piu").onclick=()=>racconta(!$("vPagina").hidden?BY[location.hash.slice(1)]:null);
// --- indirizzi
let visti=0,ultima="mappa",pronta=0;
function vai(){let h="";try{h=decodeURIComponent(location.hash.slice(1))}catch{}
 if(h=="l67e560ce")return location.replace("#l792aa90c"); // vecchio doppione del santuario di Santa Maria della Croce
 const x=BY[h],v=x?"vPagina":h=="scopri"?"vScopri":"vMappa";visti++;if(!x)ultima=h=="scopri"?"scopri":"mappa";
 for(const i of["vMappa","vScopri","vPagina"])$(i).hidden=i!=v;document.querySelectorAll("#viste a").forEach(a=>a.getAttribute("href")=="#"+ultima?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current"));
 document.title=(x?nome(x)+", ":"")+"Gerundo, mappa viva";
 if(x)pagina(x);else if(v=="vScopri"){if(!$("vScopri").innerHTML)scopri()}else{map.invalidateSize({animate:false});if(!pronta){pronta=1;tutto()}cose()}}
const J=u=>fetch("dati/"+u+".json").then(r=>{if(!r.ok)throw Error(u);return r.json()});
(async()=>{try{const [b,p,r,pc,pg,co,vo,ca]=await Promise.all(["base","punti","rogge","percorsi","pagine","comuni","voci","calendario"].map(J));base=b;PG=pg;COM=co;VOC=vo;CAL=ca;PT=[...p,...r,...pc.percorsi]}catch{$("stato").textContent="Non riesco a caricare i dati: ricarica la pagina.";return}
 for(const x of PT)x.bb=rett(x);for(const x of[...PT,...COM,...VOC])BY[x.id]=x;IDX=[...COM,...VOC,...PT].map(x=>[x,pul(nome(x)),pul([nome(x),x.n2,x.d,x.lo,x.k=="r"?"":x.c,eVoce(x)?x.cat:UNO[x.k]].join(" "))]);
 colori();sfondo(sat);filtri();vai();addEventListener("hashchange",vai);
 const tinta=()=>{colori();fondo();if(!$("vMappa").hidden)cose();scopriRifai();if(!$("vPagina").hidden)$("vPagina").querySelectorAll("canvas[data-id]").forEach(c=>occhio.observe(c))},scopriRifai=()=>{const V=$("vScopri");if(V.hidden)V.innerHTML="";else{const s=V.scrollTop;scopri();V.scrollTop=s}};
 matchMedia("(prefers-color-scheme:dark)").addEventListener("change",tinta);const mT=new MutationObserver(tinta);mT.observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]});
 let lw=innerWidth,tr;addEventListener("resize",()=>{if(innerWidth==lw)return;lw=innerWidth;clearTimeout(tr);tr=setTimeout(()=>{map.invalidateSize();if(!$("vScopri").hidden)scopriRifai()},200)})})();
}
