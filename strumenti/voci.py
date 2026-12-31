# Genera sito/dati/voci.json (piatti, acque, leggende) e calendario.json. Testi riscritti dalle voci di Wikipedia in italiano (CC BY-SA 4.0), lette il 31/12/2026.
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
W='https://it.wikipedia.org/wiki/'
f=lambda t,u:[dict(t='Wikipedia, '+t+' (CC BY-SA)',u=W+u)]
V=[
dict(id='voce-lago-gerundo',cat='storia',n='Lago Gerundo',d='lag Gierond',a='Il lago che forse non c\'è mai stato',t=[
 "La tradizione racconta un grande lago tra Adda e Serio, con un'isola in mezzo, l'isola Fulcheria, dove nacque Crema. Su quel lago si sarebbero legate le barche, e nelle sue acque sarebbe vissuto un drago.",
 "I documenti sono molto più avari. Finora se ne conosce uno solo che nomini il «mare Gerundo»: è del 28 settembre 1204, e parla della riva a proposito di un terreno donato a una chiesa di Lodi. La geologia lo ammette in età preistorica; in tempi storici qui ci furono piene, paludi e soprattutto ghiaia.",
 "Forse il nome dice proprio questo. Molti lo fanno venire da géra, la ghiaia, la stessa della Gera d'Adda. Altri pensano al greco gyrus, la curva dei fiumi. C'è anche chi lo lega ad Acheronte, il fiume dei morti."],
 q='Da bambino ti hanno mai raccontato del lago?',f=f('Lago Gerundo','Lago_Gerundo'),c=['Crema','Lodi','Chieve','Bagnolo Cremasco','Moscazzano']),
dict(id='voce-tarantasio',cat='storia',n='Tarantasio',a='Il drago con il fiato di palude',t=[
 "Viveva nel lago, mangiava i bambini e avvelenava l'aria con il fiato. Una spiegazione c'è: dai fondi melmosi salgono gas che puzzano davvero.",
 "Su chi l'abbia ucciso le versioni litigano. Per alcuni san Cristoforo, per altri il Barbarossa, per altri ancora il primo dei Visconti, che per questo avrebbe messo il biscione nello stemma.",
 "A Lodi, nella chiesa di San Cristoforo, una tavola del 1563 ricordava il miracolo e si conservavano le ossa del drago. Sono scomparse tutte e due."],
 q='Nella tua famiglia il drago aveva un altro nome?',f=f('Tarantasio','Tarantasio')+f('Lago Gerundo','Lago_Gerundo'),c=['Lodi']),
dict(id='voce-moso',cat='acqua',n='Il Moso',d='Mós',a='La palude che difendeva Crema',t=[
 "A nord-ovest di Crema il terreno scende fino a quattro metri sotto la pianura. Lì l'acqua delle risorgive ristagnava, e per secoli è rimasta una palude. Il nome viene da una parola germanica, mos, che vuol dire proprio questo.",
 "I monaci bonificarono tutto attorno, ma non il Moso. Poi fu Venezia a non volerlo asciugare: una palude davanti alle mura valeva quanto un esercito.",
 "Nell'Ottocento se ne cavò la torba. Lo prosciugò davvero solo il canale Vacchelli, dopo il 1887."],
 q='Chi ricorda la torba del Moso, o qualcuno che la cavava?',f=f('Moso (Crema)','Moso_(Crema)'),c=['Crema','Cremosano','Trescore Cremasco','Bagnolo Cremasco','Vaiano Cremasco']),
dict(id='voce-pesci-vacchelli',cat='pesca',n='I pesci del Vacchelli',d='Canal Marsà',a='Trote marmorate in un canale dritto',t=[
 "È un'opera del 1887-1892: 35 chilometri quasi tutti rettilinei, dall'Adda fino alle Tombe Morte, per irrigare la campagna cremonese. Eppure l'acqua è rimasta abbastanza buona da ospitare trote marmorate, temoli, cavedani, carpe e qualche raro luccio italiano.",
 "Questa pagina racconta quali pesci ci vivono. Per sapere dove e quando si può pescare vale solo quello che dice la Regione: le norme sono cambiate a novembre 2026."],
 q='Che cosa si prendeva nel Vacchelli quando eri ragazzo?',f=f('Canale Vacchelli','Canale_Vacchelli')+[dict(t='Regione Lombardia, norme sulla pesca',u='https://www.regione.lombardia.it/agricoltura/esercizio-della-pesca--normativa-e-regolamentazione')],m='rd18183d8',c=["Spino d'Adda",'Pandino','Palazzo Pignano','Vaiano Cremasco','Trescore Cremasco','Crema']),
dict(id='voce-tortelli',cat='cucina',n='Tortelli cremaschi',d='turtèi cremàsch',a='Un ripieno dolce, forse arrivato con Venezia',t=[
 "Nel ripieno ci sono amaretti, uva passa, cedro candito, spezie. Roba da mercanti, non da contadini: per questo si pensa che siano nati sotto Venezia, che per secoli tenne in mano quei commerci. Si fanno ancora quasi solo nei paesi che allora erano veneziani.",
 "La pasta è un disco piegato a mezzaluna, chiuso a mano pizzicando il bordo in cinque creste. Le macchine non ci sono mai riuscite senza cambiare la ricetta.",
 "Sono il piatto delle sagre e dei matrimoni. Ogni paese ha le sue proporzioni, e ogni famiglia è sicura delle proprie."],
 q='Che cosa mette la tua famiglia nel ripieno che le altre non mettono?',f=f('Tortelli cremaschi','Tortelli_cremaschi')+[dict(t='Comune di Crema, scheda del tortello cremasco De.Co.',u='https://crema-api.municipiumapp.it/s3/2438/allegati/scheda-identificativa-tortello-cremasco-1.pdf')],c=['Crema']),
dict(id='voce-bertolina',cat='cucina',n='Bertolina',d='bertulina',a='La torta che sa di uva fragola',t=[
 "È la torta di settembre: farina bianca e gialla, burro, uova e uva fragola, che in cottura riempie la casa di profumo.",
 "Non può essere antichissima. L'uva fragola viene dall'America e qui se ne parla solo dall'inizio dell'Ottocento."],
 q='C\'è ancora una pergola di uva fragola vicino a te?',f=f('Torta bertolina','Torta_bertolina'),c=['Crema']),
dict(id='voce-spongarda',cat='cucina',n='Spongarda',a='Un dolce da banchetto del 1526',t=[
 "Bassa, compatta, traforata sopra e pizzicata ai lati. Dentro ci sono miele, mandorle, noci, canditi e spezie; qualcuno ci sbriciola il mostaccino, il biscotto che si usa anche nei tortelli.",
 "Il nome è nei documenti dal 1755. Di solito la si fa risalire a un banchetto del 1526, descritto dallo storico Pietro Terni: ma quella era una torta morbida, spugnosa, e forse le due cose hanno in comune solo il nome."],
 q='La fai in casa? Con quali noci?',f=f('Spongarda','Spongarda'),c=['Crema']),
dict(id='voce-pipeto',cat='cucina',n='Pipèto',d='pipèto, o nusèt',a='La verza che si disfa sulla stufa',t=[
 "Verze, burro, aglio, formaggio o pangrattato, noce moscata: un piatto povero, da mettere accanto al maiale.",
 "I due nomi dicono come si fa. Pipà è cuocere piano, come si faceva lasciando la verza sulla stufa per ore; nusèt viene da nùs, la noce moscata."],
 q='In casa tua si dice pipèto o nusèt?',f=f('Pipèto','Pip%C3%A8to'),c=['Crema']),
dict(id='voce-treccia',cat='cucina',n="Treccia d'oro",a='Una torta che non si trova più',t=[
 "La inventò un pasticciere, Gironda, tra il 1936 e il 1937. Il suo garzone, Vittorio Maccalli, la portò nella pasticceria di piazza Garibaldi, aperta nel 1954 con lo stesso nome della torta.",
 "Nell'aprile 2024 la pasticceria ha chiuso, e nessuno ha preso la ricetta."],
 q='Qualcuno a Crema sa ancora farla?',f=f("Treccia d'oro",'Treccia_d%27oro'),c=['Crema']),
]
nomi={c['n'] for c in json.load(open(R+'/comuni.json'))}
for v in V: assert set(v['c'])<=nomi,v['c']
# calendario: m mese, g giorno (0 = tutto il mese), fine: testo sul quando
C=[
(2,0,'La fiera di Sant\'Apollonia','A Rivolta, la seconda domenica di febbraio e il lunedì dopo: bestiame, merci, artigianato.','comune-rivolta-d-adda','seconda domenica'),
(4,2,'Il delitto del Novelletto','La sera del 2 aprile 1490 Caterina degli Uberti fu ferita nel bosco. Lì oggi c\'è Santa Maria della Croce.','l67e560ce',''),
(4,9,'La pace di Lodi','Il 9 aprile 1454 gli Stati italiani firmarono a Lodi circa quarant\'anni di equilibrio.','comune-lodi',''),
(5,14,'La battaglia di Agnadello','Il 14 maggio 1509 Venezia perse contro i francesi, in questi campi.','comune-agnadello',''),
(6,0,'Panda a Pandino','Un raduno nato da un gioco di parole.','comune-pandino','un giorno di giugno'),
(8,3,'Lodi rinasce','Il 3 agosto 1158 il Barbarossa rifondò la città sull\'Adda.','comune-lodi',''),
(8,0,'I tortelli in piazza','Ad agosto Crema festeggia il suo piatto.','voce-tortelli','ad agosto'),
(8,19,'La meteora di Misano','Cadde il 19 agosto 1835, senza grandi danni.','comune-misano-di-gera-d-adda',''),
(9,0,'La sagra della bertolina','A settembre, in piazza Duomo a Crema, la torta con l\'uva fragola.','voce-bertolina','a settembre'),
(9,28,'Il mare Gerundo','Il 28 settembre 1204 un atto di donazione nomina il lago. È l\'unico documento conosciuto.','voce-lago-gerundo',''),
(11,11,'San Martino a Palazzo Pignano','È il patrono del paese che, prima di Crema, contava più di tutti.','comune-palazzo-pignano',''),
(11,19,'Il parroco di Casaletto','Il 19 novembre 1681 don Crotti tornava da Quintano. Qualcuno lo aspettava.','comune-casaletto-vaprio',''),
]
json.dump(V,open(R+'/voci.json','w'),ensure_ascii=False,indent=0)
json.dump([dict(zip(('m','g','n','t','id','q'),c)) for c in C],open(R+'/calendario.json','w'),ensure_ascii=False,indent=0)
ids={c['id'] for c in json.load(open(R+'/comuni.json'))}|{v['id'] for v in V}|{p['id'] for p in json.load(open(R+'/punti.json'))}
for c in C: assert c[4] in ids,c[4]
print(len(V),'voci',len(C),'date')
