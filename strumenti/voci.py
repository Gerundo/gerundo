# Genera sito/dati/voci.json (piatti, acque, leggende) e calendario.json. Testi riscritti dalle voci di Wikipedia in italiano (CC BY-SA 4.0), lette il 31/12/2026.
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
W='https://it.wikipedia.org/wiki/'
f=lambda t,u:[dict(t='Wikipedia, '+t+' (CC BY-SA)',u=W+u)]
FG=[dict(t='V. Ferrari, Mare Gerundo, Provincia di Cremona, 2022 (gli atti del 1204 e del 1207 a pp. 65-72, le conclusioni a pp. 97-99)',u='https://bibliotecadigitale.provincia.cremona.it/monografie/download/monografia-12.pdf')]
FN=[dict(t="Natura e ambiente nella provincia di Cremona dall'VIII al XIX secolo, 1988",u='https://bibliotecadigitale.provincia.cremona.it/quadernicda/download/natura_e_ambiente4.pdf')]
V=[
dict(id='voce-lago-gerundo',cat='storia',n='Lago Gerundo',d='lag Gierond',a='Il lago che forse non c\'è mai stato',t=[
 "La tradizione racconta un grande lago tra Adda e Serio, con un'isola in mezzo, l'isola Fulcheria, dove nacque Crema. Su quel lago si sarebbero legate le barche, e nelle sue acque sarebbe vissuto un drago.",
 "I documenti sono pochissimi. Il più citato è un atto del 28 settembre 1204: parla di un terreno donato a una chiesa di Lodi e nomina la riva del «mare Gerundo». L'originale non si conosce. Il testo ci arriva da una copia del Seicento, di Defendente Lodi, lo stesso che cita un secondo atto, del 1207.",
 "Per molti quell'atto basta. Valerio Ferrari, che nel 2022 ha riletto le carte una per una, non si fida più: sospetta che il nome sia stato aggiunto dopo, per dare un passato al miracolo di san Cristoforo e del drago. Altri atti degli stessi anni descrivono l'Adda come un fiume qualsiasi. Per lui il lago è un'invenzione, probabilmente del Cinquecento. È la sua tesi, e ammette che qualche incertezza resta.",
 "A stampa il mare Gerundo compare nel 1571, in margine alla seconda edizione della Historia di Crema di Alemanio Fino. Nella prima, del 1566, non c'era.",
 "Anche la terra, per Ferrari, dice di no. La pianura scende verso il Po e un lago così non ci starebbe fermo; già nel 1844 lo notava l'ingegner Lombardini. E ad Arzago, Rivolta e Spino si sono trovate cose dei Galli e dei Romani proprio dove avrebbe dovuto esserci l'acqua.",
 "Resta il nome. Molti lo fanno venire da géra, la ghiaia. Ferrari pensa piuttosto alla curva dei fiumi, in latino gyrus, e ai loro rami abbandonati, che nel Medioevo si chiamavano proprio lacus: laghi ce n'erano, insomma, ma piccoli e tanti. La mappa del grande lago che si vede in giro la disegnò Giuseppe Cugini nel Novecento."],
 q='Da bambino ti hanno mai raccontato del lago?',f=FG+f('Lago Gerundo','Lago_Gerundo'),c=['Crema','Lodi','Chieve','Bagnolo Cremasco','Moscazzano',"Arzago d'Adda","Rivolta d'Adda","Spino d'Adda"]),
dict(id='voce-tarantasio',cat='storia',n='Tarantasio',a='Il drago con il fiato di palude',t=[
 "Viveva nel lago, mangiava i bambini e avvelenava l'aria con il fiato. Una spiegazione c'è: dai fondi melmosi salgono gas che puzzano davvero.",
 "Su chi l'abbia ucciso le versioni litigano. Per alcuni san Cristoforo, per altri il Barbarossa, per altri ancora il primo dei Visconti, che per questo avrebbe messo il biscione nello stemma.",
 "A Lodi, nella chiesa di San Cristoforo, una tavola del 1563 ricordava il miracolo e si conservavano le ossa del drago. Sono scomparse tutte e due.",
 "Di una costola resta la descrizione, in un atto del 15 novembre 1669: era lunga sette piedi. Il naturalista Brocchi la riconobbe per quello che era, l'osso di un cetaceo."],
 q='Nella tua famiglia il drago aveva un altro nome?',f=FG+f('Tarantasio','Tarantasio')+f('Lago Gerundo','Lago_Gerundo'),c=['Lodi']),
dict(id='voce-moso',cat='acqua',n='Il Moso',d='Mós',a='La palude che difendeva Crema',t=[
 "A nord-ovest di Crema il terreno scende fino a quattro metri sotto la pianura. Lì l'acqua delle risorgive ristagnava, e per secoli è rimasta una palude. Il nome viene da una parola germanica, mos, che vuol dire proprio questo.",
 "I monaci bonificarono tutto attorno, ma non il Moso. Poi fu Venezia a non volerlo asciugare: una palude davanti alle mura valeva quanto un esercito. E nel 1628 proibì di ararlo, riservando i suoi alberi alle navi dell'Arsenale.",
 "Nel 1584 ci si contavano circa cinquemila campi, tremila dei quali di tutti. D'inverno, quando gelava, si andava sul ghiaccio a tagliare le canne per il letto delle bestie.",
 "Nell'Ottocento se ne cavò la torba. Lo prosciugò davvero solo il canale Vacchelli, dopo il 1887."],
 q='Chi ricorda la torba del Moso, o qualcuno che la cavava?',f=f('Moso (Crema)','Moso_(Crema)')+FN,c=['Crema','Cremosano','Trescore Cremasco','Bagnolo Cremasco','Vaiano Cremasco']),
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
(1,2,'San Defendente','Nel Cremasco lo si pregava contro i lupi. Ne erano stati consegnati a Crema più di cento in mezzo secolo.','voce-lupo',''),
(6,22,'Le tre notti di San Rocco','Dal 22 al 24 giugno 1524, a Dovera, il santo apparve a un mugnaio addormentato sotto un corniolo.','voce-san-rocco',''),
(6,23,'La notte delle streghe','Tra il 23 e il 24 giugno, la notte di San Giovanni, si colgono le noci ancora verdi.','voce-nocino',''),
(7,30,'Sette lupi in piazza','Il 30 luglio 1487 Gasparino ne consegnò sette in una volta sola, e fu pagato.','voce-lupo',''),
(9,0,'Arrivano i malghesi','Alla fine di settembre scendevano dalle valli bergamasche con le vacche.','voce-malghesi','fine settembre'),
(4,2,'Il delitto del Novelletto','La sera del 2 aprile 1490 Caterina degli Uberti fu ferita nel bosco. Lì oggi c\'è Santa Maria della Croce.','l792aa90c',''),
(4,9,'La pace di Lodi','Il 9 aprile 1454 gli Stati italiani firmarono a Lodi circa quarant\'anni di equilibrio.','comune-lodi',''),
(5,14,'La battaglia di Agnadello','Il 14 maggio 1509 Venezia perse contro i francesi, in questi campi.','comune-agnadello',''),
(6,0,'Panda a Pandino','Un raduno nato da un gioco di parole.','comune-pandino','un giorno di giugno'),
(8,3,'Lodi rinasce','Il 3 agosto 1158 il Barbarossa rifondò la città sull\'Adda.','comune-lodi',''),
(8,0,'I tortelli in piazza','A Ferragosto Crema festeggia il suo piatto: è la Tortellata.','voce-tortelli','nei giorni di Ferragosto',13,'CO28'),
(8,19,'La meteora di Misano','Cadde il 19 agosto 1835, senza grandi danni.','comune-misano-di-gera-d-adda',''),
(9,0,'La sagra della bertolina','A settembre Crema festeggia la sua torta.','voce-bertolina','secondo fine settimana',12,'CO28'),
(9,28,'Il mare Gerundo','Un atto del 28 settembre 1204 nomina la riva del mare Gerundo. L\'originale non si conosce, e c\'è chi pensa a un\'aggiunta più tarda.','voce-lago-gerundo',''),
(11,11,'San Martino a Palazzo Pignano','La sagra del patrono si fa la domenica più vicina.','comune-palazzo-pignano','',0,('https://ilnuovotorrazzo.it/2022/11/13/palazzo-pignano-sagra-san-martino-speciale-taglio-del-nastro/',2022)),
(11,19,'Il parroco di Casaletto','Il 19 novembre 1681 don Crotti tornava da Quintano. Qualcuno lo aspettava.','comune-casaletto-vaprio',''),
# sagre: (mese, giorno fisso o 0, nome, testo, comune, quando, giorno circa per l'ordine, (fonte, anno))
# Le date mobili vanno riviste ogni anno.
(3,0,'La fiera di Santa Maria','Dal 1665, a Santa Maria della Croce. Si mangiano frittelle e bombi.','comune-crema','fine settimana vicino al 25',25,('https://crema-news.it/appuntamenti/cremasco-le-tre-fiere-di-primavera',2026)),
(4,0,'San Giorgio a Chieve','La processione, poi il pranzo insieme: Salva con le tighe e tortelli.','comune-chieve','domenica vicina al 23',23,('https://crema-news.it/cremasco/chieve-in-80-al-pranzo-della-sagra',2026)),
(4,0,'San Giorgio a Casaletto Vaprio','La festa del patrono.','comune-casaletto-vaprio','nei giorni vicini al 23',23,('https://ilnuovotorrazzo.it/2022/04/24/casaletto-vaprio-due-anni-sagra-san-giorgio/',2022)),
(5,0,'San Gottardo a Ripalta Guerina','La festa del paese, con la cuccagna.','comune-ripalta-guerina','intorno al 4',4,('https://ilnuovotorrazzo.it/2026/05/08/ripalta-guerina-festa-con-cuccagna-e-aiuto-alle-famiglie-colpite-dallincendio/',2026)),
(5,26,'L\'apparizione di Caravaggio','Il santuario ricorda l\'apparizione del 1432, dopo nove giorni di preghiera. Alle cinque del pomeriggio c\'è la supplica.','comune-caravaggio','',26,('https://www.diocesidicremona.it/caravaggio-il-26-maggio-il-ricordo-dellapparizione-e-dal-17-maggio-al-via-la-novena-06-05-2024.html',2024)),
(6,10,'San Pantaleone, patrono di Crema','La messa in Duomo, la processione in piazza, la benedizione con la reliquia.','comune-crema','',10,('https://vittorianozanolli.it/crema-culto-di-san-pantaleone-dalle-origini-ai-giorni-nostri/',2024)),
(7,0,'San Materno a Comazzo','La processione con la banda, e il Comazzino d\'oro.','comune-comazzo','fine settimana a metà mese',15,('https://www.ilcittadino.it/eventi/agenda-degli-appuntamenti/dettaglio/incontri/comazzo/il-programma-della-sagra_1075/',2026)),
(7,22,'La Maddalena a Montodine','Il 22 luglio e la domenica vicina, con la statua in processione. Alla Festa della Torta i dolci si regalano in piazza.','comune-montodine','',22,('https://ilnuovotorrazzo.it/2023/07/16/montodine-programma-della-sagra-tanti-gli-eventi/',2023)),
(7,0,'San Nazario e San Celso a Monte','Le statue dei due santi escono in processione, poi la festa in piazza.','comune-monte-cremasco','ultima domenica',28,('https://www.cremaonline.it/cultura/25-07-2026_Monte+Cremasco:+sagra+ricca+di+eventi+per+tutti/',2026)),
(8,0,'Santo Stefano a Bagnolo','La sagra d\'agosto. Il 3 si ricorda il ritrovamento delle reliquie del santo.','comune-bagnolo-cremasco','prima domenica',3,('https://vivicrema.cremaonline.it/Evento/10912/2026-08-03/Bagnolo_Cremasco/Centro/SAGRA_2026.html',2026)),
(8,10,'San Lorenzo ai Sabbioni','Una settimana di festa nel quartiere di Crema, con la processione. In tavola tortelli e Salva con le tighe.','comune-crema','',10,('https://ilnuovotorrazzo.it/2024/08/02/sabbioni-la-festa-patronale-san-lorenzo-un-ricco-programma/',2024)),
(8,16,'San Rocco a Fornovo','Botti di giorno, case addobbate e fuochi.','comune-fornovo-san-giovanni','',16,('https://primatreviglio.it/cronaca/sei-serate-allarea-feste-e-i-fuochi-dartificio-per-san-rocco/',2026)),
(8,0,'San Rocco a Vergonzana','Nella frazione di Crema si benedicono i michì e si gioca la tombolata.','comune-crema','ultima domenica',28,('https://cremasco-news.com/appuntamenti/crema-le-tre-sagre',2025)),
(8,0,'San Pantaleone a Nosadello','Nove giorni di sagra nella frazione di Pandino, con la processione e la cuccagna.','comune-pandino','da fine mese ai primi di settembre',30,('https://crema-news.it/appuntamenti/nosadello-nove-giorni-di-sagra',2026)),
(9,0,'La sagra di Castelnuovo','La festa del quartiere di Crema.','comune-crema','prima settimana',4,('https://cremasco-news.com/appuntamenti/crema-le-tre-sagre',2025)),
(9,0,'La Madonna di Boffalora','La festa patronale del paese.','comune-boffalora-d-adda','prima domenica',4,('https://eventi-italiani.it/eventi/feste-e-sagre/festa-patronale-nativita-di-maria-a-boffalora-dadda/',2025)),
(9,0,'La sagra di Pieranica','La messa, poi la processione con la statua della Madonna.','comune-pieranica','prima domenica',4,('https://cremasco-news.com/appuntamenti/giornata-di-sagre-e-feste',2026)),
(9,0,'La Madonna delle Fontane','A Casaletto Ceredano la statua resta ospite di una famiglia, poi torna al santuario in processione. Con tortelli e bertolina.','comune-casaletto-ceredano','intorno all\'8',8,('https://ilnuovotorrazzo.it/2024/08/31/casaletto-ceredano-pronti-per-la-festa-della-madonna-delle-fontane/',2024)),
(9,0,'La sagra di San Bernardino','La festa del quartiere di Crema, con la cucina aperta.','comune-crema','verso metà mese',12,('https://cremasco-news.com/appuntamenti/crema-le-tre-sagre',2025)),
(9,0,'La sagra di Tormo','Nella frazione di Crespiatica, per la Madonna Addolorata: una camminata nel Parco e il fritto.','comune-crespiatica','verso metà mese',15,('https://www.eventiesagre.it/Eventi_Feste/21053384_La+Sagra+del+Tormo.html',2022)),
(9,0,'San Cornelio e San Cipriano a Vaiano','La sagra del paese, per i due patroni.','comune-vaiano-cremasco','terza domenica',18,('https://www.cremaonline.it/economia/19-09-2022_Vaiano+Cremasco,+giovani,+musica+e+drink+per+la+sagra+/',2022)),
(9,0,'La sagra di Mozzanica','Con la cuccagna. Il lunedì dopo c\'è la Sagretta.','comune-mozzanica','quarta domenica',25,('https://primatreviglio.it/tempo-libero/sagre-e-feste/si-festeggia-la-sagra-tutti-gli-eventi-sino-alla-sagretta-e-oltre/',2024)),
(10,0,'La Madonna del Rosario ad Agnadello','Le contrade si sfidano. Poi il corteo, la cuccagna e i fuochi.','comune-agnadello','prima domenica',4,('https://www.cremaoggi.it/2025/10/09/agnadello-si-chiude-con-successo-la-sagra-della-madonna-del-rosario/',2025)),
(10,0,'La Madonna in barca a Montodine','La processione del Rosario si fa in barca sul Serio, tra i lumini.','comune-montodine','prima domenica',4,('https://cremasco-news.com/appuntamenti/gli-appuntamenti-nel-cremasco-4',2026)),
(10,0,'La sagra di Pianengo','Tortelli, tombola e bocce.','comune-pianengo','prima domenica',4,('https://cremasco-news.com/cremasco/pianengo-tempo-di-sagra',2025)),
(10,0,'La Madonna del Rosario a Gradella','Caldarroste, torte e cuccagna nel borgo di Pandino. Il lunedì è per i defunti.','comune-pandino','seconda domenica',11,('https://crema-news.it/cronaca/gradella-sagra-nel-borgo-pi-bello',2026)),
(10,0,'San Naborre e San Felice a Postino','Nella frazione di Dovera: processione, cuccagna e fuochi.','comune-dovera','seconda domenica',11,('https://crema-news.it/cremasco/postino-e-qui-la-sagra',2026)),
(10,0,'La Sagra d\'Utobre','A Ripalta Arpina si fa la castagnata e si visita il museo etnografico.','comune-ripalta-arpina','quarta domenica',25,('https://crema-news.it/cremasco/ripalta-arpina-sagra-d-utobre',2026)),
(10,0,'Sant\'Orsola a Casaletto Ceredano','Tortelli, foiolo, brasato con la polenta, caldarroste. E la cuccagna.','comune-casaletto-ceredano','quarta domenica',25,('https://crema-news.it/cremasco/casaletto-ceredano-sagra-di-sant-orsola',2026)),
(11,0,'San Martino a Capergnanica','La lanternata, la processione, la cuccagna, le castagne.','comune-capergnanica','domenica vicina all\'11',11,('https://vivicrema.cremaonline.it/Evento/7132/2026-11-15/Capergnanica/piazza_della_Chiesa/SAGRA_di_SAN_MARTINO_2026.html',2026)),
(12,0,'Santa Lucia a Crema','Le bancarelle in piazza Duomo.','comune-crema','11 e 12',12,'CO28'),
]
CO28=('https://www.cremaonline.it/economia/28-12-2025_Crema,+tutte+le+fiere+e+le+sagre+del+2026/',2026)
GIORNALI={'www.cremonaoggi.it':'CremonaOggi','www.cremaoggi.it':'CremaOggi','www.mentelocale.it':'Mentelocale','www.ilturista.info':'Il Turista','it.wikipedia.org':'Wikipedia','www.inprimapagina.com':'InPrimaPagina','www.bergamonews.it':'BergamoNews','www.mpasceri.it':'Elenco dei patroni, mpasceri.it','www.santodelgiorno.it':'Santo del giorno','www.parrocchiabariano.it':'Parrocchia di Bariano','www.ilgiorno.it':'Il Giorno','crema-news.it':'Crema News','ilnuovotorrazzo.it':'Il Nuovo Torrazzo','www.diocesidicremona.it':'Diocesi di Cremona','vittorianozanolli.it':'Vittoriano Zanolli','www.ilcittadino.it':'Il Cittadino','www.cremaonline.it':'CremaOnline','vivicrema.cremaonline.it':'ViviCrema','primatreviglio.it':'Prima Treviglio','cremasco-news.com':'Cremasco News','eventi-italiani.it':'Eventi Italiani','www.eventiesagre.it':'Eventi e Sagre','www.cremaoggi.it':'CremaOggi'}
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.dont_write_bytecode=True
from sagre_altre import ALTRE,DA
C+=[a[:4]+('comune-'+a[4],)+a[5:8] for a in ALTRE+DA]
DC={a[2] for a in DA}
# nome: (paese o frazione, dedica, uso di un tempo, scheda dell'Atlante Demologico Lombardo che lo racconta)
ADL='http://www.demologia.it/cremona/calendario/locale/%dcal.htm'
S={
'La fiera di Santa Maria':('Santa Maria della Croce, Crema',''),
'San Giorgio a Chieve':('Chieve','San Giorgio'),
'San Giorgio a Casaletto Vaprio':('Casaletto Vaprio','San Giorgio'),
'San Gottardo a Ripalta Guerina':('Ripalta Guerina','San Gottardo'),
"L'apparizione di Caravaggio":('Caravaggio, al santuario','Madonna di Caravaggio'),
'San Pantaleone, patrono di Crema':('Crema','San Pantaleone'),
'San Materno a Comazzo':('Comazzo','San Materno'),
'La Maddalena a Montodine':('Montodine','Santa Maria Maddalena'),
'San Nazario e San Celso a Monte':('Monte Cremasco','Santi Nazario e Celso'),
'Santo Stefano a Bagnolo':('Bagnolo Cremasco','Santo Stefano','Un tempo si invitavano i parenti a mangiare i tortelli dolci. In piazza c\'era la cuccagna.',5),
'I tortelli in piazza':('Crema',''),
'San Lorenzo ai Sabbioni':('Sabbioni, Crema','San Lorenzo'),
'San Rocco a Fornovo':('Fornovo San Giovanni','San Rocco'),
'San Rocco a Vergonzana':('Vergonzana, Crema','San Rocco'),
'San Pantaleone a Nosadello':('Nosadello, Pandino','San Pantaleone'),
'La sagra di Castelnuovo':('Castelnuovo, Crema',''),
'La Madonna di Boffalora':("Boffalora d'Adda",'Natività di Maria'),
'La sagra di Pieranica':('Pieranica',''),
'La Madonna delle Fontane':('Casaletto Ceredano','Madonna delle Fontane'),
'La sagra di San Bernardino':('San Bernardino, Crema',''),
'La sagra della bertolina':('Crema',''),
'La sagra di Tormo':('Tormo, Crespiatica','Beata Vergine Addolorata'),
'San Cornelio e San Cipriano a Vaiano':('Vaiano Cremasco','Santi Cornelio e Cipriano','Un tempo le statue dei due santi uscivano in processione, poi c\'era la cuccagna, con polli e salumi in palio. In casa si mangiavano i tortelli dolci, le lipe.',111),
'La sagra di Mozzanica':('Mozzanica',''),
'La Madonna del Rosario ad Agnadello':('Agnadello','Madonna del Rosario'),
'La Madonna in barca a Montodine':('Montodine','Madonna del Rosario'),
'La sagra di Pianengo':('Pianengo',''),
'La Madonna del Rosario a Gradella':('Gradella, Pandino','Madonna del Rosario'),
'San Naborre e San Felice a Postino':('Postino, Dovera','Santi Naborre e Felice','Verso il 2002 c\'era anche una gara di torte.',41),
"La Sagra d'Utobre":('Ripalta Arpina',''),
"Sant'Orsola a Casaletto Ceredano":('Casaletto Ceredano',"Sant'Orsola"),
'San Martino a Palazzo Pignano':('Palazzo Pignano','San Martino'),
'San Martino a Capergnanica':('Capergnanica','San Martino'),
'Santa Lucia a Crema':('Crema, piazza Duomo','Santa Lucia'),
}
S.update({a[2]:(a[8],a[9]) for a in ALTRE+DA})
# come si faceva una volta, dall'Atlante
S['San Biagio a Izano']+=("Un tempo si baciava la reliquia, e sul viale della chiesa c'erano le bancarelle con i dolci e le castagne secche.",54)
S['La sagra di Salvirola']+=("Verso il 2002 si correva un palio a dorso d'asino, rione contro rione.",87)
S['Il falò di Castelleone']+=("Se ne trova traccia già nel 1435. Da come cadeva il palo in mezzo al fuoco si indovinava il raccolto.",25)
def sagra(n):
    s=S.get(n)
    if not s:return {}
    import re,unicodedata
    i=re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',n.lower()).encode('ascii','ignore').decode()).strip('-')
    return {'i':'sagra-'+i,**({'co':'comune-crema'} if s[0]=='Crema' else {}),'z':s[0],**({'dc':1} if n in DC else {}),**({'s':s[1]} if s[1] else {}),**({'v':s[2],'f2':{'t':f"Atlante Demologico Lombardo, rilevato verso il 2002, per «{n}»",'u':ADL%s[3]}} if len(s)>2 else {})}
def fonte(f,n):
    if f=='CO28':f=CO28
    if isinstance(f,int):return {'t':f"Atlante Demologico Lombardo, rilevato verso il 2002, per «{n}»",'u':ADL%f}
    return {'t':f"{GIORNALI[f[0].split('/')[2]]}, {f[1] or 'senza anno'}, per «{n}»",'u':f[0]}
IM=json.load(open(R+'/natura_immagini.json')) if os.path.exists(R+'/natura_immagini.json') else {}
for v in V:
    if v['id'][5:] in IM:v['im']=[IM[v['id'][5:]]]
json.dump(V,open(R+'/voci.json','w'),ensure_ascii=False,indent=0)
json.dump([{**dict(zip(('m','g','n','t','id','q'),c)),**({'k':c[6]} if len(c)>6 and c[6] else {}),**({'f':fonte(c[7],c[2]),**sagra(c[2])} if len(c)>7 else {})} for c in C],open(R+'/calendario.json','w'),ensure_ascii=False,indent=0)
ids={c['id'] for c in json.load(open(R+'/comuni.json'))}|{v['id'] for v in V}|{p['id'] for p in json.load(open(R+'/punti.json'))}
ids|={v['id'] for v in json.load(open(R+'/natura.json'))} if os.path.exists(R+'/natura.json') else set()
for c in C: assert c[4] in ids,c[4]
print(len(V),'voci',len(C),'date')
