# Genera sito/dati/natura.json: piante, animali, pesci, parole, con i legami tra loro e con i luoghi.
# I testi sono riscritti dai libri elencati in LIBRI; ogni scheda dice libro e pagina stampata.
import json,os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
B='https://bibliotecadigitale.provincia.cremona.it/'
LIBRI={
'alb':("V. Ferrari, Gli alberi, Provincia di Cremona, 1993",''),
'arb':("V. Ferrari, Gli arbusti e le lianose, Provincia di Cremona, 1994",B+'quadernicda/download/Gli_arbusti_e_le_lianose2.pdf'),
'les':("V. Ferrari, Lessico zoologico popolare della provincia di Cremona, 2010",B+'monografie/download/monografia10_basso.pdf'),
'anf':("R. M. Schiavo, Gli anfibi in provincia di Cremona, 2001",B+'quadernicda/download/Gli_anfibi_in_provincia_di%20_Cremona3.pdf'),
'rap':("I rapaci in provincia di Cremona, Provincia di Cremona, 1996",B+'quadernicda/download/I%20rapaci%20in%20provincia%20di%20Cremona2.pdf'),
'nat':("Natura e ambiente nella provincia di Cremona dall'VIII al XIX secolo, 1988",B+'quadernicda/download/natura_e_ambiente4.pdf'),
'fpr':("E. Frattini, Flora spontanea protetta, Provincia di Cremona, 1990",B+'quadernicda/download/Flora%20_spontanea_%20protetta2.pdf'),
'fcr':("F. Giordana, Contributo alla conoscenza della flora cremasca, 1995",B+'monografie/download/flora%20cremasca%20basso.pdf'),
'fon':("S. D'Auria e F. Zavagno, I fontanili della provincia di Cremona, 2005",''),
'fun':("I funghi in provincia di Cremona, Provincia di Cremona, 1991",B+'quadernicda/download/i%20funghi%20in%20provincia%20di%20Cremona2.pdf'),
'pas':("G. Colombo, Passerere, rondonaie e colombare, 2025",B+'monografie/download/monografia-13.pdf'),
'pra':("V. Ferrari e F. Leandri, I prati del Pandinasco, 2008",''),
'roc':("San Rocco di Dovera, Ecomuseo della provincia di Cremona, 2006",'https://ecomuseo.provincia.cremona.it/quaderni/pdf/quaderno3.pdf'),
'chi':("V. Ferrari, Toponomastica di Chieve, 1999",B+'toponomastica/download/Toponomastica_di_Chieve.pdf'),
'rip':("V. Ferrari, Toponomastica di Ripalta Arpina, 1995",B+'toponomastica/download/Ripalta_Arpina_n_3.pdf'),
'fiu':("Il fiume e il suo ambiente, Provincia di Cremona",B+'quadernicda/download/il_fiume_ed_il_suo_ambiente2.pdf'),
'cas':("V. Ferrari, in Antiche cascine e nuovi paesaggi agrari, Camera di Commercio di Cremona, 2013",''),
'sie':("Le siepi, Provincia di Cremona, 1995",''),
'cav':("Le cave, Provincia di Cremona, 1996",''),
'voc':("B. Samarani, Vocabolario cremasco-italiano, Crema, 1852",''),
'bro':("Parco del Tormo, opuscolo del parco, senza data",''),
}
V=[]
def s(id,cat,n,lat,d,a,t,f,c=(),l=(),m=(),q='',im=None,fl=None,**k):
    V.append(dict(id='voce-'+id,cat=cat,n=n,lat=lat,d=d,a=a,t=list(t),f=f,c=list(c),l=list(l),m=[list(x) for x in m],q=q,im=im,fl=fl,**k))
RI,SP,PA,DO,CR,AG,VA="Rivolta d'Adda","Spino d'Adda",'Pandino','Dovera','Crema','Agnadello','Vailate'
MC,RA,CC,TR,CS,BA,CP='Moscazzano','Ripalta Arpina','Casaletto Ceredano','Trescore Cremasco','Cremosano','Bagnolo Cremasco','Capergnanica'
CB='Credera Rubbiano'
# ---------------- alberi
s('farnia','piante','Farnia','Quercus robur','lùer, rùer','La quercia che copriva la pianura',[
"Prima dei campi, qui c'era soprattutto lei, insieme al carpino. Oggi si incontra nei boschi lungo l'Adda e, da sola, in mezzo ai campi: quelle grandi querce isolate sono sempre più rare.",
"Le ghiande ingrassavano i maiali. In cremasco giànda vuol dire sia il frutto sia l'albero, e il maiale, per scherzo, era il canarì da giànda: il canarino della quercia."],
[('alb','50-53'),('les','35')],[RI,SP,CB],['carpino','passerere'],[[10,11,'cadono le ghiande']],"Conosci una quercia rimasta sola in mezzo a un campo?",('alb',48),'Quercus robur')
s('carpino','piante','Carpino bianco','Carpinus betulus','càrpen','Il legno dei manici',[
"Duro, pesante, tenace: se ne facevano manici per mazze, picconi e scuri. Ed era tra le legna da ardere più stimate.",
"Con la farnia formava il bosco antico della pianura. Ne resta poco, quasi tutto verso l'Adda."],
[('alb','41-43')],[RI,SP,AG],['farnia','nocciolo'],[],'',('alb',40))
s('ontano-nero','piante','Ontano nero','Alnus glutinosa','unéss, unìss','L\'albero che non marcisce sott\'acqua',[
"Vive con le radici nell'acqua. Un tempo i boschi di ontano nero accompagnavano tutta la fascia dei fontanili; nel 1993 ne restavano verso Montodine, Moscazzano, Credera, Casaletto Ceredano e dove c'era il Moso.",
"Tagliato, il legno diventa rosso. All'aria dura poco, ma sotto l'acqua resiste come pochi altri: per questo finiva nelle palificazioni. Brucia senza fare fumo, e lo cercavano vetrai e fornai."],
[('alb','38-40')],['Montodine',MC,CB,CC,CR],['frangola','moso','salice-bianco'],[[2,3,'fiorisce, prima delle foglie']],"Ce n'è ancora uno lungo la tua roggia?",('alb',36),'Alnus glutinosa')
s('salice-bianco','piante','Salice bianco','Salix alba','sàless, sàlesa','Tagliato alla testa per fare pali',[
"Lungo rogge e fossi lo si tagliava sempre alla stessa altezza, a capitozza: dalla testa ricrescevano pali e pertiche. Le sue radici, intanto, tenevano ferma la riva.",
"La varietà dai rami gialli si chiama strupèi: serviva per legare le viti e intrecciare i cesti."],
[('alb','14-16')],[],['ontano-nero','vimini','vite-selvatica'],[[1,2,'si tagliano le capitozze'],[3,4,'fiorisce']],"Chi fa ancora la capitozza, dalle tue parti?",('alb',12),'Salix alba')
s('vimini','piante','Vimine','Salix viminalis','péndol','I rami preferiti dai cestai',[
"Lo si coltivava basso e si tagliava ogni anno: i rami lunghi e flessibili erano i migliori per i cesti.",
"Legati in fascine, servivano anche a un lavoro più grosso: deviare la corrente dei fiumi e difendere le rive. Nel 1994 era già poco comune o raro."],
[('arb','18-20')],[],['salice-bianco','sanguinello','ligustro'],[],"In casa hai ancora un cesto fatto da qualcuno di famiglia?",('arb',16))
s('pioppo-nero','piante','Pioppo nero','Populus nigra','albera, piòpa','Quello vero, sempre più raro',[
"I pioppi in fila nei campi sono quasi sempre ibridi venuti dal Canada, piantati per la carta e il compensato. Il pioppo nero di qui lo si trova ancora lungo i fiumi, e nel 1993 era già in diminuzione.",
"Il pioppo cipressino, alto e stretto, è una sua varietà: in cremasco, pieréra."],
[('alb','24-30')],[],['pioppo-tremulo','pioppino'],[[3,4,'fiorisce, prima delle foglie']],"Dalle tue parti c'è ancora un viale di pioppi cipressini?",('alb',24))
s('pioppo-tremulo','piante','Pioppo tremulo','Populus tremula','tìdol, alberèla','Un nome scritto già nel 1492',[
"Basta un filo d'aria e le foglie tremano tutte. In cremasco si chiama tìdol, e un posto detto al Tìdolo compare a Casaletto Vaprio in una carta del 1492.",
"È raro in tutta la provincia. Nel 1993 se ne segnalava un gruppo a Bagnolo, lungo il canale Vacchelli, ma probabilmente qualcuno ce l'aveva piantato."],
[('alb','21-22'),('nat','41')],['Casaletto Vaprio',BA],['pioppo-nero','pesci-vacchelli'],[[3,5,'fiorisce']],'',('alb',20))
s('olmo','piante','Olmo campestre','Ulmus minor','ulmo, ulme','Reggeva le viti, poi si ammalò',[
"Si piantava nei campi per appoggiarci la vite. I carradori ne facevano ruote e carri.",
"Una malattia portata da un fungo, la grafiosi, ha ucciso quasi tutti gli esemplari grandi. Resistono i giovani, nelle siepi: nel 2002 era ancora tra gli alberi più comuni attorno ai fontanili."],
[('alb','54-56'),('fon','57-180')],[],['acero-campestre','vite-selvatica'],[[2,3,'fiorisce, prima delle foglie']],"Ricordi un olmo grande, prima che morissero?",('alb',52),'Ulmus minor')
s('acero-campestre','piante','Acero campestre','Acer campestre','òpe','Il palo vivo della vite',[
"Per secoli è stato il sostegno della vite. Nel 1432, a Cremosano, un contratto d'affitto obbligava a piantarne.",
"Sta bene nelle siepi, si accontenta di poco, e in autunno diventa giallo acceso. Le fronde si davano alle bestie."],
[('alb','95-97'),('nat','48')],[CS],['olmo','vite-selvatica'],[[10,11,'diventa giallo']],"In famiglia si dice ancora òpe?",('alb',94),'Acer campestre')
s('gelso','piante','Gelso','Morus alba','mur, murù','Foglie per i bachi da seta',[
"Il gelso bianco viene dalla Cina. Arrivò in Italia dopo il 1300 e si diffuse per una sola ragione: le sue foglie sono il cibo del baco da seta, il caalér. Il gelso nero era qui da prima, per i frutti.",
"Le file di gelsi tagliati a capitozza segnano ancora qualche confine di campo."],
[('alb','63-68'),('les','32-33')],[],['baco-da-seta'],[[5,5,'si sfrondava per i bachi'],[6,7,'maturano le more']],"Dove c'è ancora un filare di gelsi?",('alb',64))
s('noce','piante','Noce','Juglans regia','nuss','Le noci verdi di San Giovanni',[
"Arrivò con i romani. Il legno è tra i più belli da lavorare.",
"Per il nocino le noci si colgono acerbe, e una notte sola è quella giusta: San Giovanni, tra il 23 e il 24 giugno, la notte delle streghe."],
[('alb','31-32')],[],['nocino','raganella'],[[6,6,'si colgono le noci verdi'],[9,10,'cadono le noci']],"Chi ti ha insegnato a fare il nocino?",('alb',30))
s('robinia','piante','Robinia','Robinia pseudoacacia','rübì','Americana, ormai di casa',[
"Venne dal Nord America dopo la metà del Seicento, e da allora non si è più fermata. Cresce dove la terra è stata smossa: sulla mappa è il tipo di bosco più frequente.",
"I fiori di maggio danno un miele chiaro. Il legno resiste bene all'umido, e se ne fanno pali."],
[('alb','89-91')],[],['ailanto','farnia'],[[5,5,'fiorisce']],"Si mangiano ancora i fiori di robinia fritti, in casa tua?",('alb',88),'Robinia pseudoacacia')
s('ailanto','piante','Ailanto','Ailanthus altissima','mèrda da gatt','Il nome dice già l\'odore',[
"Viene dalla Cina, arrivò dopo la metà del Settecento. Basta spezzare una foglia per capire il nome che gli hanno dato i cremaschi.",
"Attenzione a tagliarlo: la linfa può irritare la pelle. Cresce in fretta e prende il posto degli altri."],
[('alb','92-94')],[],['robinia'],[],'',('alb',90))
s('platano','piante','Platano','Platanus hybrida','plàten, plàtena','Tiene in piedi le rive',[
"In fila lungo i canali, tagliato basso o a capitozza: le radici impediscono alla riva di franare. Si diffuse soprattutto dalla seconda metà dell'Ottocento.",
"Nel 2002 i censitori dei fontanili lo trovarono in due schede su tre."],
[('alb','74-76'),('fon','57-180')],[],['ontano-nero'],[],'',('alb',72),'Platanus hybrida')
s('bagolaro','piante','Bagolaro','Celtis australis','ermiglia, remiglia','Si mangiava per gioco',[
"Lo si vede spesso nei viali. I frutti sono piccoli, scuri, dolciastri: quasi tutto nocciolo, e li si mangiava per passatempo.",
"Lo chiamano anche spaccasassi, perché le radici entrano nelle fessure."],
[('alb','57-59')],[RA],[],[[9,10,'maturano i frutti']],"Da bambino li mangiavi, o li tiravi con la cerbottana?",('alb',56))
s('ciliegio-selvatico','piante','Ciliegio selvatico','Prunus avium','serésa salvadega, fransiga','Bianco lungo i fontanili',[
"Cresce sulle rive dei fontanili, dove la mano dell'uomo si è fatta sentire meno. È la pianta su cui si innestano i ciliegi da frutto.",
"Nel 1144, a Chieve, una terra era detta Clerasus. Forse è un ciliegio scritto male dal notaio: chi ha studiato i nomi del paese lo propone senza esserne sicuro."],
[('alb','81-83'),('chi','72')],['Chieve'],['prugnolo'],[[4,4,'fiorisce']],'',('alb',80),'Prunus avium')
s('castagno','piante','Castagno','Castanea sativa','castègna','C\'era anche in pianura',[
"Oggi sembra un albero di montagna. Nel Medioevo invece cresceva in tutta la provincia, e nell'Ottocento nel Cremasco se ne facevano ancora pali per le viti.",
"Restano i nomi: ad Castagnetum a Trescore nel 1227, lo Castagna alle Cascine Capri nel 1505, e a Chieve un campo che si chiama ancora castègna."],
[('alb','44-46'),('nat','36'),('chi','52')],[TR,'Palazzo Pignano','Chieve'],['cade3c8d1','farnia'],[[10,10,'maturano le castagne']],"Sai di un castagno ancora vivo in pianura?",('alb',42))
s('frassino','piante','Frassino e orniello','Fraxinus excelsior, Fraxinus ornus','fràssèn','Due alberi, un nome solo',[
"Il dialetto non li distingue. Il frassino maggiore è alto e diritto; l'orniello è più piccolo e a maggio si riempie di fiori bianchi.",
"Nel 1993 si trovavano soprattutto verso l'Adda e nel Pandinasco."],
[('alb','102-106')],[RI,SP,PA],['carpino'],[[4,5,'l\'orniello fiorisce']],'',('alb',100))
s('spino-di-giuda','piante','Spino di Giuda','Gleditsia triacanthos','spì del Signùr','Le spine della corona',[
"Ha spine lunghe, a tre punte, che escono dal tronco. Il popolo ci ha visto la corona di Cristo: spì del Signùr.",
"Eppure viene dall'America, e in Italia arrivò nel Settecento. Lo si usava per siepi che nessuno poteva attraversare."],
[('alb','86-88')],[],['robinia','biancospino'],[],'',('alb',84))
# ---------------- arbusti e rampicanti
s('corniolo','piante','Corniolo','Cornus mas','curnàl','Denti di legno per i mulini',[
"Il suo legno è così duro che ci si facevano i denti degli ingranaggi. Per questo accanto ai mulini se ne piantavano sempre alcuni.",
"Lo racconta a modo suo anche la leggenda di San Rocco di Dovera: un mugnaio si addormenta sotto un corniolo, il santo gli appare tre volte e gli mette un seme della pianta sotto la pelle della mano.",
"Fiorisce giallo quando intorno è ancora tutto spoglio. I frutti rossi si mangiano."],
[('arb','89-91'),('roc','22-24')],[DO],['san-rocco','l777bfe68','sanguinello'],[[3,4,'fiorisce giallo'],[8,9,'maturano le corniole']],"Vicino a un mulino che conosci ce n'è ancora uno?",('arb',88))
s('sanguinello','piante','Sanguinello','Cornus sanguinea','sànguen, sanguanì','Rosso d\'inverno, scopa tutto l\'anno',[
"D'inverno lo riconosci dai rami rossi, in autunno dalle foglie. È ovunque: nelle siepi, lungo i fossi, attorno ai fontanili.",
"Con i rami giovani si facevano le scope per l'aia, i cesti, le fascine per accendere il forno. E le bacchette con cui si correggevano i bambini."],
[('arb','86-88')],[],['corniolo','sambuco'],[[4,6,'fiorisce'],[9,10,'a volte rifiorisce'],[12,2,'si vedono i rami rossi']],"Ti ricordi le scope di sanguinello?",('arb',84),'Cornus sanguinea')
s('sambuco','piante','Sambuco','Sambucus nigra','sambüch, schitàcc','Cerbottane e fischietti',[
"Togli il midollo a un ramo giovane e hai una cerbottana. Generazioni di bambini hanno cominciato così, oppure da un fischietto.",
"Il legno vecchio invece è duro, e ci si facevano i manici dei badili. Con i frutti, cotti, si fa la marmellata."],
[('arb','101-103')],[],['merlo','sanguinello'],[[5,6,'fiorisce'],[8,9,'maturano le bacche']],"Sai ancora fare un fischietto di sambuco?",('arb',100),'Sambucus nigra')
s('nocciolo','piante','Nocciolo','Corylus avellana','nissóla','Dove cresce, c\'era un bosco',[
"Quando lo trovi lungo un fosso, spesso è quello che resta di un bosco che non c'è più.",
"Fiorisce in pieno inverno, quando pare tutto fermo. Le nocciole sfamano molti animali, e uno ne porta il nome: il moscardino, nisulì."],
[('arb','33-35')],[],['moscardino','scoiattolo'],[[1,2,'pendono i fiori gialli'],[8,9,'maturano le nocciole']],'',('arb',32),'Corylus avellana')
s('biancospino','piante','Biancospino','Crataegus monogyna','spì bianc, marendina','Le bacche che sfamano gli uccelli',[
"Le siepi di una volta erano fatte soprattutto di lui. Bianco ad aprile, rosso corallo in autunno.",
"Le bacche, pierète, sono farinose e non sanno di niente. Per gli uccelli, però, sono la dispensa dell'inverno."],
[('arb','52-54')],[],['prugnolo','spino-di-giuda','pettirosso'],[[4,5,'fiorisce'],[10,12,'le bacche sono rosse']],"Dove c'è ancora una siepe vecchia, di quelle fitte?",('arb',50),'Crataegus monogyna')
s('prugnolo','piante','Prugnolo','Prunus spinosa','brügnól','Fiorisce prima di mettere le foglie',[
"A marzo le siepi spoglie diventano bianche: è lui. Un mese dopo tocca al biancospino, che però ha già le foglie. È il modo più semplice per distinguerli.",
"Ha spine robuste e radici che ricacciano, quindi tiene fermi i terreni che franano."],
[('arb','49-51')],[],['biancospino'],[[3,4,'fiorisce'],[9,11,'le prugnole sono blu']],"Con le prugnole si faceva il liquore anche da te?",('arb',48),'Prunus spinosa')
s('rosa-selvatica','piante','Rosa selvatica','Rosa canina','ròsa salvàdega, ròsa da séss','I frutti hanno un nome che fa ridere',[
"Cresce nelle siepi: séss, appunto. Fiorisce tra maggio e luglio.",
"I frutti rossi sono i gratacüi: chi ha provato a mangiarli con i peli che hanno dentro sa perché. Puliti, se ne fanno marmellata e tisane."],
[('arb','46-48')],[],['biancospino','rovo'],[[5,7,'fiorisce'],[10,12,'i frutti sono rossi']],'',('arb',44))
s('rovo','piante','Rovo','Rubus ulmifolius','rüìde, raìde','More per tutti',[
"Attorno ai fontanili ce ne sono di due tipi, e insieme compaiono in quasi tutte le schede del censimento.",
"Marmellata, sciroppo, o mangiate lì, con le mani graffiate."],
[('arb','42-45'),('fon','57-180')],[],['rosa-selvatica','scricciolo'],[[5,8,'fiorisce'],[8,9,'maturano le more']],"Qual è il posto delle more che non dici a nessuno?",('arb',40),'Rubus ulmifolius')
s('vitalba','piante','Vitalba','Clematis vitalba','ligabósch, idàlba, rampeghina','Lega il bosco',[
"Ligabósch: si arrampica fino in cima agli alberi e li lega insieme. Nel groviglio fanno il nido gli uccelli e il moscardino.",
"Con i fusti si intrecciavano cesti e museruole per le bestie. In certi posti se ne mangiano i germogli, ma è una pianta velenosa in tutte le sue parti, e a contatto può dare vesciche."],
[('arb','36-38')],[],['moscardino','edera'],[[5,8,'fiorisce'],[10,1,'ha i ciuffi bianchi']],'',('arb',34))
s('edera','piante','Edera','Hedera helix','carampàna, ligabósch','Non succhia niente agli alberi',[
"Ha cattiva fama, ma non è un parassita: le radici lungo il fusto servono solo ad aggrapparsi.",
"Fiorisce a fine estate e matura d'inverno, al contrario di quasi tutti. Così, quando non c'è più niente, gli uccelli trovano le sue bacche. Per noi sono velenose."],
[('arb','92-94')],[],['vitalba','pettirosso'],[[6,9,'fiorisce'],[12,3,'le bacche sfamano gli uccelli']],'',('arb',90))
s('vite-selvatica','piante','Vite inselvatichita','Vitis','ida, öa salvàdega','Quello che resta delle vigne',[
"Nelle siepi e sugli alberi si arrampicano ancora viti che nessuno pota più. Il Cremasco aveva le sue uve: öa de Sant'Ana, öa russéra, öàdega.",
"Poi arrivarono dall'America malattie e rimedi. Uno dei rimedi è l'uva fragola, öa americana, quella della bertolina."],
[('arb','82-83')],[CR],['bertolina','olmo','acero-campestre','moscardino'],[[9,9,'matura l\'uva fragola']],"Che uva c'era nel tuo cortile?")
s('ligustro','piante','Ligustro','Ligustrum vulgare','martèll sélvàdègh, martelina','Inchiostro, cesti, polvere da sparo',[
"Nelle siepi dei giardini ci sono i cugini asiatici. Questo è quello di qui, e come il nocciolo segnala un vecchio bosco.",
"Dalle bacche si ricavava una tinta nera, dai rami i cesti, dal carbone la polvere da sparo."],
[('arb','95-97')],[],['frangola','nocciolo'],[[5,6,'fiorisce']],'',('arb',94),'Ligustrum vulgare')
s('frangola','piante','Frangola','Frangula alnus','pütìne, unesìna','Il cespuglio della farfalla gialla',[
"Unesìna, piccolo ontano: gli assomiglia e cresce negli stessi posti umidi.",
"Sulle sue foglie vivono i bruchi della cedronella, che da adulta ha le ali giallo limone. Il carbone di questo legno finiva nella polvere da sparo. Le bacche sono velenose."],
[('arb','76-78')],[],['ontano-nero','ligustro'],[[5,7,'fiorisce']],'',('arb',74))
s('fusaggine','piante','Fusaggine','Euonymus europaeus','berète dal pret, capèl del pret','Il cappello del prete',[
"In autunno i frutti si aprono in quattro spicchi rosa: sono il berretto del prete, e il nome è rimasto.",
"Col legno si facevano i fusi, e bruciandolo al chiuso il carboncino da disegno. I frutti sono tossici."],
[('arb','69-71')],[],['frangola'],[[9,11,'i frutti sono rosa']],'',('arb',68))
s('lantana','piante','Lantana','Viburnum lantana','antàna','A Rivolta e Pandino ha un altro nome',[
"In cremasco è antàna. A Rivolta e a Pandino invece la chiamano mèrda de gat, come altrove l'ailanto: lo stesso nome per due piante che non si somigliano.",
"I rami, lunghi e tenaci, servivano per i cesti."],
[('arb','104-106')],[RI,PA],['ailanto','palla-di-neve'],[[4,5,'fiorisce']],"E nel tuo paese come si chiama?",('arb',102))
s('palla-di-neve','piante','Palla di neve','Viburnum opulus','sambüch d\'aqua, sambüsina','Il sambuco d\'acqua',[
"Non è un sambuco, ma gli somiglia e sta con i piedi nell'umido, lungo i fontanili.",
"I frutti rossi restano sui rami anche quando le foglie sono cadute. Sono velenosi per noi, non per tutti gli animali."],
[('arb','107-109')],[],['lantana','sambuco'],[[5,6,'fiorisce'],[9,12,'i frutti sono rossi']],'',('arb',106),'Viburnum opulus')
s('caprifoglio','piante','Caprifoglio','Lonicera caprifolium','ligabósch','Due caprifogli, uno di qui e uno no',[
"Quello di qui, la madreselva, è poco comune: nel 1994 era segnalato a Rivolta, Spino, Credera, Ricengo e Capralba.",
"L'altro viene dal Giappone ed è scappato dai giardini: caprefòi, o ciöciacuco. Dove attecchisce copre tutto. Le bacche di tutti e due non si mangiano."],
[('arb','112-116')],[RI,SP,CB,'Ricengo','Capralba'],['vitalba'],[[5,6,'fiorisce']],'',('arb',112))
s('pungitopo','piante','Pungitopo','Ruscus aculeatus','spinaràt','Serviva davvero contro i topi',[
"Si legava ai piedi di tavoli e credenze, perché i topi non riuscissero a salire. Il nome cremasco dice la stessa cosa: spina-ratto.",
"Cresce solo dove il bosco è rimasto bosco, e da queste parti è rarissimo. È protetto: niente rametti per Natale."],
[('arb','117-118'),('fpr','46')],[RI],['farnia'],[[2,4,'fiorisce'],[12,1,'ha le bacche rosse']],'',('fpr',46))
# ---------------- fiori e piante d'acqua
s('anemone','piante','Anemone dei boschi','Anemone nemorosa','','Bianca prima che torni l\'ombra',[
"A marzo il bosco non ha ancora le foglie e la luce arriva fino a terra. Lei ne approfitta: fiorisce, e quando gli alberi si chiudono ha già finito.",
"È protetta, ed è anche tossica: chi la coglie rischia le vesciche sulle mani."],
[('fpr','16')],[],['campanellino','farnia'],[[3,4,'fiorisce']],'',('fpr',16))
s('campanellino','piante','Campanellino di primavera','Leucojum vernum','','Il bucaneve con il puntino verde',[
"Somiglia al bucaneve, ma ha sei petali uguali, ognuno con una macchia verde in punta. Fiorisce nei boschi umidi quando fa ancora freddo.",
"In pianura è diventato piuttosto raro, ed è protetto. Se lo trovi, non dire in giro dove: raccontaci solo che c'è ancora."],
[('fpr','40')],[],['anemone'],[[2,3,'fiorisce']],'',('fpr',40))
s('ninfea','piante','Ninfea e nannufero','Nymphaea alba, Nuphar lutea','','I fiori delle paludi scomparse',[
"Bianca la prima, gialla e più piccola l'altra. Fino all'Ottocento erano comuni nelle paludi della provincia.",
"Poi le bonifiche e l'acqua sporca. Nel 1990 la ninfea era rimasta in pochi punti, e il nannufero era quasi scomparso. Sono protetti tutti e due."],
[('fpr','42-44')],[],['moso','castagna-dacqua','tifa'],[[5,9,'fiorisce la ninfea']],"Ricordi uno stagno con le ninfee, e dov'era?",('fpr',44))
s('castagna-dacqua','piante','Castagna d\'acqua','Trapa natans','','Si mangiava, e forse ha dato il nome a una roggia',[
"Galleggia nelle acque ferme e fa un frutto spinoso che si mangia. Nell'Ottocento il Sanseverino la segnalava come pianta tipica del Moso.",
"Nel 1474, a Cremosano, un corso d'acqua si chiamava Castegnolo. In mezzo a una palude gli alberi di castagno non c'entrano: con ogni probabilità è lei."],
[('nat','50')],[CS,CR],['moso','ninfea','castagno'],[],"Qualcuno in famiglia ha mai raccontato di averla mangiata?")
s('iris-giallo','piante','Iris giallo','Iris pseudacorus','','Il giallo lungo i fossi',[
"Cresce con le radici nel fango, sulle rive dei fontanili e dei fossi lenti. Nel 2002 i censitori lo trovarono in un fontanile su cinque."],
[('fon','57-180')],[],['crescione','tifa'],[[4,6,'fiorisce']],'',('fpr',68),'Iris pseudacorus')
s('tifa','piante','Mazzasorda','Typha latifolia','','Il sigaro delle paludi',[
"Dove c'è lei, l'acqua di solito è profonda meno di mezzo metro. Resiste quasi a tutto, anche all'acqua sporca.",
"Se oggi è meno comune è perché mancano le paludi, non perché sia delicata."],
[('fpr','70')],[],['ninfea','iris-giallo'],[[5,7,'fiorisce']],'',('fpr',70))
s('crescione','piante','Crescione','Nasturtium officinale','','Vuole acqua pulita che corre',[
"A metà degli anni Novanta chi studiava la flora cremasca lo trovava spesso, e a volte abbondantissimo, nelle acque correnti e pulite. Nel 2002 era in quasi metà dei fontanili della provincia.",
"Raccoglierlo per mangiarlo è un'altra faccenda: dove pascolano le bestie può portare parassiti, e da un fosso non si capisce."],
[('fcr','30-42'),('fon','57-180')],[],['sanguinerola','iris-giallo'],[],"Nei fontanili vicino a te c'è ancora?",None,'Nasturtium officinale')
s('luppolo','piante','Luppolo','Humulus lupulus','','Ovunque, soprattutto sui fontanili',[
"Si arrampica su tutto, ed è stato trovato in due fontanili su tre. Nel 1995 era diffuso in ogni angolo del Cremasco, e già doveva difendersi da un cugino orientale, il luppolo giapponese, che si stava espandendo."],
[('fcr','30'),('fon','57-180')],[],['vitalba'],[[3,4,'spuntano i germogli']],"Come chiamate i germogli di luppolo, e come li cucinate?",None,'Humulus lupulus')
s('pioppino','piante','Pioppino','Agrocybe aegerita','','Un buon fungo di cui molti non si fidano',[
"Spunta a mazzi sui ceppi di pioppo, salice, gelso e sambuco, lungo i fossi e nei filari, e torna per anni sullo stesso ceppo finché non l'ha consumato.",
"È commestibile, eppure in molti posti della pianura nessuno lo raccoglieva: lo credevano velenoso. Prima di mangiare un fungo fallo controllare all'ATS, che lo fa gratis."],
[('fun','56-57')],[],['pioppo-nero','gelso','sambuco'],[[5,6,'spunta'],[9,10,'spunta di nuovo']],"Da te si raccoglie o si lascia lì?")
s('chiodino','piante','Chiodino','Armillaria mellea','','Il più cercato, e da crudo fa male',[
"Cresce a mazzi sui ceppi e al piede di robinie, platani e gelsi. In provincia è il fungo più popolare.",
"Crudo o poco cotto è tossico. Prima di mangiare un fungo fallo controllare all'ATS, che lo fa gratis."],
[('fun','60-61')],[],['robinia','gelso','pioppino'],[[10,11,'spunta']],"In quale mese li trovi, dalle tue parti?")
s('fungo-dellolmo','piante',"Fungo dell'olmo",'Flammulina velutipes','','Spunta sotto la neve',[
"Quando gli altri funghi sono finiti, arriva lui: in pieno inverno, sui tronchi di olmi, platani, salici e gelsi. Resiste al gelo, e lo si può trovare sotto la neve."],
[('fun','46')],[],['olmo','gelso','salice-bianco'],[[12,2,'è il suo momento']],"L'hai mai visto con la neve addosso?")
s('falloide','piante','Amanita falloide','Amanita phalloides','','Il fungo mortale c\'è anche in pianura',[
"Si pensa che stia solo in montagna. Invece vive anche in pianura, nei pochi boschi rimasti lungo i fiumi, sotto le farnie e i noccioli. Nel 1991 la si segnalava ogni anno in alcuni boschi dell'Oglio.",
"Uccide. Il prezzemolo, la moneta d'argento e il latte non dicono niente. L'unico controllo che vale è quello dell'ispettorato micologico dell'ATS."],
[('fun','14-15, 83-85')],[],['farnia','nocciolo'],[[9,11,'spunta']],"Quale prova ti avevano insegnato, per riconoscere i funghi buoni?")
# ---------------- animali
s('lupo','animali','Lupo','Canis lupus','lùf','Centoquattordici lupi portati in piazza',[
"Tra il 1451 e il 1496 a Crema furono consegnati almeno 114 lupi, adulti e cuccioli. Gli statuti fissavano il premio: cinquanta soldi per un adulto vivo, quaranta se morto, dieci per un cucciolo. Il 30 luglio 1487 un certo Gasparino ne portò sette in una volta, forse un'intera cucciolata.",
"Nell'inverno del 1660 il freddo e la fame li spinsero nei paesi. Nel 1807 ne viveva ancora qualcuno nei boschi lungo l'Adda, oltre Spino. Poi più niente.",
"C'era chi ne faceva quasi un mestiere: un certo Pettino ne consegnò otto tra il 1477 e il 1489. A febbraio arrivavano in piazza gli adulti, a luglio i cuccioli.",
"Contro i lupi si pregava san Defendente: lo si trova affrescato a Crema, in Santa Maria delle Grazie. E i campi del lupo sono rimasti sulle mappe, ad Agnadello come a Ripalta Arpina."],
[('nat','113-126'),('les','71'),('rip','74')],[CR,SP,AG,RA,MC,CP],['malghesi','cinghiale','lontra'],[[1,1,'il 2 è san Defendente, che proteggeva dai lupi']],"C'è un campo del lupo nel tuo comune?")
s('cinghiale','animali','Cinghiale','Sus scrofa','','Le cacce di Bernabò Visconti a Pandino',[
"Nel 1361 Bernabò Visconti scriveva al signore di Mantova, Ugolino Gonzaga, delle cacce di Pandino. Gli mandava in dono cinghiali presi lì, e in cambio voleva cani buoni per quella caccia.",
"Il castello nacque anche per questo: attorno c'erano boschi abbastanza grandi da nascondere bestie così."],
[('nat','116')],[PA],['lupo','farnia'],[],'')
s('lontra','animali','Lontra','Lutra lutra','lùdria, lódria','Cacciata fino a sparire',[
"Nuotava nei canali e nelle acque morte della provincia fino alla metà del secolo scorso. Le si diede una caccia senza tregua, per la pelliccia e perché mangiava il pesce, e in pochi anni scomparve.",
"Le testimonianze certe vengono da più a est, lungo il Serio Morto e il Naviglio di Melotta. Ma qualcuna resisteva anche qui: un libro del 1988 racconta che pochi anni prima, nell'alto Cremasco, due lontre erano state uccise illegalmente."],
[('les','71'),('nat','168')],[],['lupo','luccio'],[],"I tuoi nonni hanno mai parlato della lùdria?")
s('scoiattolo','animali','Scoiattolo','Sciurus vulgaris','schiràt','Nel 1807 si mangiava',[
"All'inizio dell'Ottocento i boschi dell'Adda sopra Spino ne erano pieni: lo racconta Giuseppe Sonsis, che li vedeva passare da un albero all'altro quasi volando, e aggiunge che la gente di campagna li cucinava.",
"Nel Novecento sembrava sparito. Nel 2010 era in piena ripresa, e risaliva la provincia seguendo gli alberi lungo i fiumi."],
[('nat','105'),('les','121')],[SP,RI],['nocciolo','moscardino'],[],"Dove l'hai visto l'ultima volta?")
s('moscardino','animali','Moscardino','Muscardinus avellanarius','nisulì','Il topo delle nocciole',[
"È grande come un pollice, arancione, e vive sui cespugli. Il nome cremasco viene dalle nocciole, nissóle, che sono il suo cibo preferito.",
"Fa il nido nei grovigli di vitalba e di vite selvatica. Le siepi tolte sono case tolte: nel 2010 era sempre meno frequente."],
[('les','83'),('arb','37-83')],[],['nocciolo','vitalba','vite-selvatica'],[[11,3,'dorme']],'')
s('riccio','animali','Riccio','Erinaceus europaeus','rés, rés-purchì','Porcellino di spine',[
"Il nome più usato non è rés ma rés-purchì, riccio porcellino.",
"Appallottolarsi funziona contro una volpe, non contro un'automobile. Il traffico è il suo nemico peggiore."],
[('les','110')],[],['volpe'],[[11,3,'dorme']],'')
s('donnola','animali','Donnola','Mustela nivalis','bènula','La bellina che svuotava i pollai',[
"Nei pollai faceva strage, a volte uccidendo più galline di quante ne potesse mangiare. Eppure la chiamavano bènula, la bellina.",
"Chi studia i dialetti ci vede un modo antico di tenersi buono un animale che si teme: non lo si offende, gli si fa un complimento."],
[('les','24')],[],['tritone','volpe'],[],'')
s('volpe','animali','Volpe','Vulpes vulpes','ùlp','La v si è persa per strada',[
"Il cremasco butta via la v all'inizio delle parole: vulp diventa ùlp, come vite diventa ìda. È una delle cose che lo distinguono dal cremonese."],
[('les','141'),('arb','82')],[],['riccio','donnola','vite-selvatica'],[],"Quali altre parole hanno perso la v?")
s('barbagianni','animali','Barbagianni','Tyto alba','balandràna, barbagià','Sempre in giro come una balandràna',[
"Vola di notte, basso e senza rumore, e se una luce lo prende appare bianco all'improvviso. Balandràna, in dialetto, era la donna che sta sempre fuori casa: ìse sémper en gìr cumè 'na balandràna.",
"Vive nei fienili e nelle soffitte delle cascine. Mangia topi, e a una cascina fa soltanto bene.",
"Caccia volando basso sui prati. Nel mais alto non può, e con più di dieci centimetri di neve non trova più niente. Per questo nel 1996 stava meglio nel nord della provincia, dove c'erano ancora prati stabili."],
[('les','19-20'),('rap','68-71')],[],['civetta','passerere'],[],"C'è una cascina dove di notte si sente ancora?",('rap',64))
s('civetta','animali','Civetta','Athene noctua','sièta','La più facile da vedere',[
"È piccola, e a differenza degli altri rapaci notturni si fa vedere anche di giorno, ferma su un comignolo o un palo.",
"D'inverno caccia anche nelle ore chiare, e la si può trovare sul ramo di una robinia vicino a una cascina."],
[('les','121'),('rap','72-74')],[],['barbagianni','gheppio'],[],'',('rap',69))
s('gheppio','animali','Gheppio','Falco tinnunculus','falchèt da tór','Il falchetto dei campanili',[
"È quello che resta fermo in aria battendo le ali. Faceva il nido nei buchi dei campanili, e da lì viene il nome.",
"Comune fino alla guerra, poi quasi sparito. Chi studiava i rapaci negli anni Novanta ricordava qualche coppia estiva anche a Rivolta."],
[('rap','59-61'),('les','48')],[RI],['barbagianni','passerere'],[],"Sul tuo campanile c'è?",('rap',55))
s('poiana','animali','Poiana','Buteo buteo','pujàna','Corri, che brucia la tua tana',[
"È il rapace grande e fermo che d'inverno vedi sui pali, guardando fuori dal finestrino. Qualcuna arriva da lontano: una, trovata nel Soncinasco nel 1990, aveva l'anello messo in Slovenia.",
"Quando girava alta sopra i polli, i bambini delle cascine avevano il compito di gridarle: pujàna, cór che brüsa la tò tàna! Erano sicuri che se ne sarebbe andata."],
[('les','102'),('rap','30-32')],[],['gheppio','barbagianni'],[[10,3,'è sui pali, lungo le strade']],"Anche a te facevano gridare alla poiana?")
s('allocco','animali','Allocco','Strix aluco','','L\'ululato di fine inverno',[
"È spezzato, tremolante, un po' lugubre da lontano. Comincia quando fa ancora freddo, perché l'allocco fa il nido presto: a fine gennaio c'è già chi cova.",
"I piccoli escono dal nido prima di saper volare, e li si trova a terra come batuffoli. Non sono abbandonati. Si mettono su un ramo, nello stesso posto, e si va via.",
"A Castelleone ne hanno visto uno cacciare i pipistrelli attorno ai fari del Torrazzo."],
[('rap','38-41')],[],['barbagianni','civetta','gufo-comune'],[[1,3,'canta di notte']],"Dove lo senti?")
s('gufo-comune','animali','Gufo comune','Asio otus','göf','D\'inverno dormono insieme',[
"Ha due ciuffi sulla testa e gli occhi arancioni. Di giorno sta immobile in mezzo all'edera o ai rovi, e si confonde con i rami.",
"Nella stagione fredda si radunano sugli stessi alberi, anche a decine. Nell'inverno 1993-94, nel solo comune di Castelleone, ce n'erano una settantina in tre dormitori. Se ne scopri uno, guardalo da lontano."],
[('rap','41-44'),('les','64')],[],['allocco','edera','rovo'],[[11,2,'dormono in gruppo']],'')
s('assiolo','animali','Assiolo','Otus scops','','Un gufo che si è spento con i grilli',[
"È grande come una civetta, e di notte ripete a lungo una nota sola: chiù. A inizio Novecento in provincia era comune.",
"Dagli anni Cinquanta è quasi scomparso. Mangia grilli, falene e coleotteri grossi, e la chimica usata nei campi glieli ha tolti. Nel 1995 una coppia ha forse fatto il nido a Madignano."],
[('rap','36-38')],[],['civetta','grillo','maggiolino'],[],"Di notte lo senti ancora? Registralo.")
s('lodolaio','animali','Lodolaio','Falco subbuteo','','Il falco che insegue le rondini',[
"In volo sembra un rondone. Cattura libellule e uccelli piccoli, e gli insetti spesso li mangia senza posarsi.",
"Alla fine dell'estate segue le rondini e i balestrucci che si radunano lungo i fiumi prima di partire. Nel 1996 era l'unico rapace diurno in buone condizioni in provincia, e si vedeva anche lungo l'Adda. Per fare il nido usa quelli vecchi delle cornacchie."],
[('rap','33-35')],[],['rondine','rondone','gheppio'],[[8,10,'segue le rondini']],'')
s('airone','animali','Airone cenerino','Ardea cinerea','smargù','Il grande smargo',[
"In cremasco smàrga è la garzetta, piccola e bianca. Smargù vuol dire quindi smargo grosso: l'airone grigio fermo nel campo. Quello rosso è lo smargòt rós.",
"D'inverno li vedi dietro l'aratro e lungo le rogge, in attesa."],
[('les','129')],[],['cutrettola','tinca'],[],'')
s('upupa','animali','Upupa','Upupa epops','böba, reböba','Bella, ma se te lo dicono non è un complimento',[
"Arriva in primavera con la cresta a ventaglio. Il nome imita il suo verso.",
"Dare della böba a qualcuno vuol dire che non è un'aquila."],
[('les','28-29')],[],['cuculo'],[[4,8,'è qui']],'')
s('cuculo','animali','Cuculo','Cuculus canorus','cucù','Si sente, non si vede',[
"Il nome è il suo canto, uguale in mezza Europa. Lo si ascolta da aprile a inizio estate, nelle campagne e lungo i fiumi."],
[('les','43')],[],['upupa','caprifoglio'],[[4,6,'canta']],"Quando senti il primo, ogni anno?")
s('rondine','animali','Rondine','Hirundo rustica','rundàna','Se vola bassa, piove',[
"Toccarle il nido non si poteva: era un animale rispettato. E guardarla serviva, perché quando passa rasoterra il tempo sta per cambiare.",
"Fa il nido nelle stalle e sotto i portici. Meno stalle aperte, meno rondini."],
[('les','113')],[],['rondone','raganella'],[[3,4,'torna'],[9,9,'parte']],"Nella tua stalla o nel tuo portico tornano ancora?")
s('rondone','animali','Rondone','Apus apus','rundù','Aveva una casa fatta apposta',[
"Sta in aria quasi sempre e scende solo per il nido. Nelle torri e nei muri delle cascine gli si preparavano i buchi: non per affetto, ma perché i piccoli si mangiavano.",
"Arriva ad aprile, alleva due piccoli e a metà estate è già ripartito. A Vailate, nel 2025, chi li conta da anni ne stimava una dozzina di coppie."],
[('pas','26-72'),('les','114')],[VA,TR,'Ricengo'],['passerere','rondine'],[[4,7,'è qui']],"Sotto quale tetto hanno il nido?",('pas',65))
s('passera-mattugia','animali','Passera mattugia','Passer montanus','ciribiciàcula','Uno scioglilingua con cento piccoli',[
"È il passero con la guancia macchiata di nero, e chiacchiera senza smettere. Da lì il nome, e da lì lo scioglilingua:",
"An sö la tór da la ciribiciàcula gh'era cént-cìnch ciribiciaculì; gh'è gulàt véa la ciribiciàcula e gh'è restàt lé i cént-cìnch ciribiciaculì."],
[('les','40')],[CR],['passerere','rondone'],[],"Riesci a dirlo tre volte di fila? In famiglia come finiva?")
s('merlo','animali','Merlo','Turdus merula','canarì da fòs','Il canarino di fosso',[
"Canta sui rami che sporgono sulle rogge, e la sera ci dorme, al sicuro sopra l'acqua.",
"Non tanto al sicuro. D'estate, di notte, si risaliva la roggia a piedi con una lampada ad acetilene: il primo lo abbagliava e lo colpiva con una paletta di legno, il secondo lo ripescava. Oggi sarebbe bracconaggio."],
[('les','35')],[],['sambuco','polenta-uccelli'],[[2,7,'canta']],"Qualcuno in famiglia andava per merli con la lampada?")
s('pettirosso','animali','Pettirosso','Erithacus rubecula','pecèt, picèt','Petto in fuori',[
"Pecèt viene da pèc, il petto, che gonfia davanti a chiunque entri nel suo pezzo di siepe.",
"D'inverno è più facile vederlo: scende vicino alle case, da solo, perché non sopporta i vicini."],
[('les','90')],[],['edera','scricciolo'],[[10,3,'è vicino alle case']],'')
s('scricciolo','animali','Scricciolo','Troglodytes troglodytes','trentapés','Trenta pesi per dieci grammi',[
"È tra gli uccelli più piccoli d'Europa, pesa una decina di grammi. In dialetto si chiama trentapés: trenta pesi. Un peso erano circa otto chili: fanno più di due quintali. È una presa in giro."],
[('les','137-140')],[],['pettirosso','rovo'],[],"Conosci altri nomi dati per scherzo?")
s('cutrettola','animali','Cutrettola','Motacilla flava','buarìna','La piccola bovara',[
"Gialla, con la coda sempre in movimento. Seguiva le mandrie al pascolo per prendere gli insetti che alzavano, e così è diventata buarìna, la piccola bovara."],
[('les','30')],[],['malghesi','airone'],[[4,9,'è qui']],'')
s('gruccione','animali','Gruccione','Merops apiaster','','È arrivato da poco, e scava',[
"Ha i colori di un uccello dei tropici. Nel 2010 si scriveva che solo da qualche decennio era salito fin qui a fare il nido.",
"Scava gallerie nelle rive ripide di terra, come il topino e il martin pescatore. Una riva crollata, per loro, è una casa."],
[('les','114'),('fiu','30-45')],[],['rondine'],[[5,8,'è qui']],'')
s('raganella','animali','Raganella','Hyla intermedia','ranèla dal Signùr, ràna de San Giuàn','Canta, e si prepara l\'acqua',[
"È la più piccola delle rane, verde lucida, e sale sulle foglie. Quando canta di pomeriggio o verso sera, si dice che stia per piovere.",
"I nomi sono da processione: rana del Signore, rana di San Giovanni. Forse perché la si sentiva proprio nei giorni delle rogazioni, quando si chiedeva la pioggia.",
"Uno studio di inizio anni Novanta, tra Brescia, Cremona e Mantova, ha visto che la raganella non depone mai le uova dove ci sono pesci. Nello stagno del giardino, meglio non metterne."],
[('les','106-107'),('anf','38-41, 85')],[],['rospo','rondine','noce'],[[4,7,'canta']],"Da te la si sente ancora?",('anf',40))
s('rospo','animali','Rospo comune','Bufo bufo','sàt, fàda','Un\'anima del Purgatorio, o il diavolo',[
"I più grossi, larghi come una mano, venivano disseppelliti lavorando l'orto. Si chiamavano fàda, fata, ma nel senso di strega: lo storico del dialetto Bombelli scrive che si credeva ci abitasse un'anima del Purgatorio, o il demonio.",
"In realtà mangia lumache e insetti, ed è il miglior aiutante dell'ortolano. Se arriva la biscia si gonfia e si alza sulle zampe, per sembrare troppo grande da inghiottire."],
[('les','49-50'),('anf','47-51')],[],['salamandra','raganella','biscia-dacqua'],[[4,5,'scende all\'acqua per le uova']],"Che cosa ti dicevano dei rospi?",('anf',50))
s('rana-verde','animali','Rana verde','Pelophylax','ràna','Nei fossi, e nel piatto',[
"È quella che salta in acqua quando arrivi. I girini in cremasco sono i ranabòs.",
"Per secoli è stata carne di chi non ne aveva. Oggi la Regione ne regola la raccolta: prima di pensarci, guarda le norme."],
[('les','106-107'),('anf','64-67')],[],['raganella','biscia-dacqua'],[[4,9,'canta']],"In casa si mangiavano fritte o in umido?",('anf',66))
s('rana-di-lataste','animali','Rana di Lataste','Rana latastei','sàt campér, pesacà','Vive quasi solo nella nostra pianura',[
"È una rana rossa, piccola, con una T chiara rovesciata sulla gola. Fuori dalla pianura padana e veneta la si trova soltanto nel Canton Ticino e in Istria. Ad Agnadello la chiamano pesacà.",
"Era una rana dei boschi. Finiti i boschi, si è adattata ai fossi: depone già a metà febbraio, e preferisce quelli puliti e al sole, dove l'acqua si scalda prima. Nel 2001 in provincia era in aumento."],
[('anf','62-64'),('les','94')],[AG],['rana-verde','raganella'],[[2,3,'depone le uova nei fossi']],"Hai visto uova di rana in un fosso, a febbraio?")
s('tritone','animali','Tritone','Triturus carnifex, Lissotriton vulgaris','barbagiuanì, giuanì','Lo zio Giovannino',[
"Sembra un piccolo drago, e vive nell'acqua ferma e pulita. In cremasco è barbagiuanì: bàrba è lo zio, Giuanì il suo nome.",
"Non è affetto. Agli animali che facevano paura si dava un nome di famiglia, per rispetto e per prudenza.",
"D'inverno può finire in cantina: ci passa il freddo al riparo, e in primavera torna all'acqua. Se lo trovi lì, non sta facendo danni."],
[('les','20'),('anf','27-33')],[],['donnola','salamandra','tarantasio'],[[3,6,'è in acqua']],"Hai mai visto un barbagiuanì?",('anf',32))
s('salamandra','animali','Salamandra','Salamandra salamandra','besgiabò','Avvelena i buoi',[
"Il nome dice tutto: besgià è il morso della biscia, bò sono i buoi. Si credeva che bastasse la sua presenza nell'erba per avvelenare il prato, e le bestie che ci pascolavano.",
"È un animale di collina. Nel 2001 in provincia se ne conoscevano solo esemplari isolati, lungo l'Adda e il Serio: forse portati giù dalle piene, o nascosti in un carico di legna. Quasi sempre, quando da noi qualcuno dice di aver visto una salamandra, ha visto un tritone crestato."],
[('les','26-27'),('nat','165'),('anf','23-24, 29')],[],['tritone','rospo'],[],"Se l'hai fotografata qui, è una notizia.")
s('ramarro','animali','Ramarro','Lacerta bilineata','salvòm, ligurù','Salva l\'uomo',[
"Verde, lungo, veloce. Si raccontava che avvertisse chi dormiva nei campi quando si avvicinava la vipera: salvòm, salva uomo.",
"Di vipere in pianura ce ne sono pochissime. Ma la fama gli ha risparmiato parecchie bastonate."],
[('les','116')],[],['biacco'],[[4,9,'si scalda al sole']],"Hai sentito raccontare di un ramarro che ha svegliato qualcuno?")
s('biacco','animali','Biacco','Hierophis viridiflavus','bés miló','Un serpente in frac',[
"Nero, lungo, elegante: bés miló, il serpente milord. La parola inglese è arrivata fin nei fossi.",
"Scappa in fretta, e se lo prendi morde, ma non ha veleno."],
[('les','25')],[],['ramarro','biscia-dacqua'],[[4,9,'si scalda al sole']],'')
s('biscia-dacqua','animali','Biscia d\'acqua','Natrix','bés ranér','Quella che mangia le rane',[
"Nuota a testa alta nei fossi. Il nome dice che cosa cerca. È innocua: se la prendi si finge morta, con la lingua fuori."],
[('les','25-26')],[],['rana-verde','biacco'],[[4,9,'è nei fossi']],'')
s('testuggine','animali','Testuggine palustre','Emys orbicularis','bésa scüdeléra','La biscia con lo scudo',[
"È l'unica testuggine d'acqua dolce nata qui. Nel 1807, lungo l'Adda verso il Po, se ne vedevano molte buttarsi in acqua al passaggio della gente.",
"Oggi ne restano pochissime in tutta la provincia. Quelle che si vedono negli stagni e nei parchi di solito sono americane, liberate da chi non le voleva più."],
[('les','25-26'),('nat','166')],[],['moso'],[],"Se ne trovi una, scrivici senza dire il posto in pubblico.")
s('lucciola','animali','Lucciola','Lampyridae','lüśaróla','Le femmine non volano',[
"A lampeggiare in aria sono i maschi. Le femmine, in molte specie, non hanno ali: aspettano nell'erba, accese anche loro.",
"Hanno bisogno di buio e di prati non trattati. Dove ci sono ancora, spegni la luce e guarda."],
[('les','73')],[],['maggiolino'],[[5,7,'si accende']],"Quando è stata l'ultima sera che ne hai viste tante?")
s('maggiolino','animali','Maggiolino','Melolontha melolontha','pampógna, pumpógna','Quello di una volta',[
"Forse il nome viene dai pampini, le foglie della vite, che mangiava. La vite nei campi c'era, e lui pure.",
"Insetticidi e campi cambiati l'hanno reso raro. Oggi pampógna si dice un po' di tutti i coleotteri grossi."],
[('les','85')],[],['vite-selvatica','lucciola'],[[4,6,'vola la sera']],"Ci giocavi anche tu?")
s('grillo','animali','Grillo','Gryllus campestris','grì','Portafortuna in gabbia',[
"Da tarda primavera canta sulle rive e nei prati. I bambini lo facevano uscire dalla tana con una pagliuzza, o allagandola, e lo tenevano in una gabbietta di giunchi come portafortuna."],
[('les','66')],[],['lucciola','maggiolino'],[[5,7,'canta']],"Chi sa ancora fare la gabbietta?")
s('baco-da-seta','animali','Baco da seta','Bombyx mori','caalér','Il cavaliere',[
"Caalér, cavaliere. Il perché non è sicuro. Forse perché voleva essere servito come un nobile, con cure continue; forse perché i bachi maturi, che camminano a collo alto sulla foglia, parevano una truppa.",
"Mangiava soltanto foglie di gelso. Per lui si piantarono i filari, e attorno a lui nacquero filande e mestieri."],
[('les','32-33')],[],['gelso'],[[5,6,'si allevava']],"In quale stanza di casa tua stavano i bachi?")
# ---------------- pesci
PE="Per sapere dove e quando si può pescare vale solo quello che dice la Regione: le norme sono cambiate a novembre 2026."
RF=('reg','')
LIBRI['reg']=("Regione Lombardia, norme sulla pesca",'https://www.regione.lombardia.it/agricoltura/esercizio-della-pesca--normativa-e-regolamentazione')
s('luccio','pesca','Luccio','Esox lucius','lös','Un lampo a pelo d\'acqua',[
"Alla fine dell'inverno, quando si riproduce, sta immobile appena sotto la superficie. Il nome latino è vicino a lux, la luce, e chi studia le parole non esclude che c'entrino i suoi riflessi.",
"È il grande predatore delle acque lente, e già nel 1988 lo si dava in diminuzione.",PE],
[('les','70'),('nat','158'),RF],[],['tinca','lontra','pesci-vacchelli'],[[2,3,'si riproduce']],"Il più grosso che hai visto, e dove?")
s('tinca','pesca','Tinca','Tinca tinca','ténca','Grassa e di fondo',[
"Ama l'acqua ferma, il fango e le erbe. La carne tenera e grassa la rendeva molto ricercata.",PE],
[('les','138'),RF],[],['luccio','anguilla'],[],"Come la cucinava tua nonna?")
s('anguilla','pesca','Anguilla','Anguilla anguilla','anguéla, inguéla','Le migliori erano quelle dell\'Adda',[
"Lo scriveva il medico Tassani nel 1847. Nasce nel mare dei Sargassi, risale i fiumi da piccola e torna al mare per riprodursi.",
"Oggi è in pericolo in tutta Europa, e le dighe le chiudono la strada.",PE],
[('nat','159'),('les','16-17'),RF],[],['tinca','frittura'],[],'')
s('frittura','pesca','Bòs e besacàgne','Padogobius bonelli, Cobitis','bòs, besacàgna','I pesci piccoli della frittura',[
"Il bòs è il ghiozzo, la besacàgna il cobite, lungo e sottile come una biscia. Si prendevano sul fondo delle rogge con una rete a sacco, la guàda o casafùnt, oppure sollevando i sassi uno a uno e infilzandoli con una forchetta.",
"La besacàgna ha una spina vicino all'occhio, e pungeva. Forse è per questo che nel nome c'è una cagna.",PE],
[('les','26-29'),RF],[],['scazzone','anguilla'],[],"Chi ti ha insegnato a prenderli con la forchetta?")
s('scazzone','pesca','Scazzone','Cottus gobio','bòs crapù','Il testone dei fontanili',[
"Cràpa è la testa, e la sua è enorme. È un pesce di montagna che in pianura resiste solo dove l'acqua è fredda e pulita: nel 1988 lo si trovava soltanto in alcuni fontanili del Cremasco.",
"Se c'è lui, quell'acqua sta bene. Se lo vedi, lascialo dov'è.",PE],
[('les','29'),('nat','161'),RF],[CR],['sanguinerola','frittura'],[],"Nel tuo fontanile c'è ancora?")
s('sanguinerola','pesca','Sanguinerola','Phoxinus phoxinus','sanguanì','Vive nei tini',[
"È un pesce piccolo, da acqua limpida. Nei fontanili sta volentieri proprio dentro i tini, dove l'acqua sale dalla terra.",
"A fine primavera i maschi diventano rossi dalla gola alla coda. Il nome cremasco, sanguanì, è lo stesso del sanguinello: due rossi diversi.",PE],
[('les','117'),RF],[],['scazzone','sanguinello','crescione'],[[5,6,'i maschi sono rossi']],"Hai mai guardato dentro un tino?")
s('spinarello','pesca','Spinarello','Gasterosteus aculeatus','spinarèl','Il pesce che fa il nido',[
"Il maschio costruisce un nido di erbe sul fondo, si tinge di rosso e balla finché una femmina entra a deporre le uova.",
"Nessuno lo pesca, e quasi nessuno ne scrive: nel 2010 il Lessico notava che i libri sui pesci lombardi lo ignoravano, mentre qui nei fontanili era abbastanza diffuso.",PE],
[('les','131'),RF],[],['sanguinerola','scazzone'],[],'')
s('temolo','pesca','Temolo','Thymallus thymallus','tèmol','Profuma di timo',[
"Il nome viene dal greco: appena pescato sa di timo. Vuole acqua limpida e veloce, quindi l'alto corso dell'Adda.",
"Già nel 1988 era in calo.",PE],
[('les','138'),('nat','157'),RF],[RI,SP],['pesci-vacchelli','storione'],[],'')
s('storione','pesca','Storione','Acipenser naccarii','sturiù','Un pesce più vecchio dei dinosauri, quasi perduto',[
"Ha placche d'osso al posto delle squame, e risale i fiumi dal mare. In dialetto ha due nomi: sturiù quello grande, mentre quello piccolo è la purselèta.",PE],
[('les','134'),RF],[],['temolo','anguilla'],[],"Qualcuno ricorda di averne visto uno nell'Adda?")
# ---------------- cucina e storia
s('nocino','cucina','Nocino','','','Una notte per cogliere, quaranta giorni per aspettare',[
"Le noci si prendono verdi, la notte di San Giovanni, quando il guscio si taglia ancora con il coltello. Si mettono nell'alcol con le spezie e si lasciano al sole da quaranta a sessanta giorni."],
[('alb','32')],[],['noce'],[[6,6,'si comincia la notte del 23'],[8,8,'si filtra']],"Quante noci metti, e quali spezie?")
s('polenta-uccelli','cucina','Polenta e uccelli','','pulénta e uśèi','Un piatto che oggi è quasi tutto ricordo',[
"Era nei menu di osterie e trattorie. Gli uccelli venivano spesso dalle passerere, i muri con i buchi che si vedono ancora in tanti paesi.",
"Negli anni Trenta un passero costava cinque centesimi di lira. Negli anni Sessanta, alle pollerie di Crema e Treviglio, trentatré lire, da spennare. Poi la vendita finì."],
[('pas','30')],[CR,VA],['passerere','merlo'],[],"Nella tua osteria quando li hanno tolti dal menu?",('pas',18))
s('quartirolo','cucina','Quartirolo, robiole, mascherponi','','','I formaggi del Cremasco nel 1882',[
"Il quartirolo si faceva solo da settembre a novembre, con il latte delle vacche che pascolavano la quarta erba. La quartiröla, appunto.",
"Un'inchiesta del 1882 racconta anche il resto. Le robiole, piccole, erano il formaggio di chi aveva poco latte. Il gorgonzola si vendeva ai mercati di Rivolta, Treviglio e Casalpusterlengo. I mascherponi, crema bollita con un po' di aceto, costavano più del doppio degli stracchini, ed erano un lusso da mangiare subito."],
[('pra','25-28')],[CR,RI,PA],['malghesi'],[[9,11,'era il tempo del quartirolo']],"Chi fa ancora formaggio nel tuo comune?")
s('malghesi','storia','I malghesi','','','Scendevano a settembre con le vacche',[
"Partivano dalle valli Seriana e Brembana e arrivavano in pianura alla fine di settembre, con le mandrie. Restavano fino ai primi di maggio. Il contadino dava stalla, casa e legna; loro compravano il fieno, che le bestie dovevano mangiare sul posto, e lasciavano il letame.",
"Nel 1882 se ne contava circa uno per comune, nella Gera d'Adda e a nord di Crema, con quindici o quaranta vacche ciascuno. Si chiamavano anche bergamini, e qualche mandria si è vista passare fino agli anni Settanta."],
[('pra','21-23')],[PA,CR,RI,'Caravaggio'],['quartirolo','cutrettola','lupo'],[[9,9,'scendevano in pianura'],[5,5,'risalivano in montagna']],"Chi li ricorda passare, e da quale strada?")
s('passerere','storia','Passerere e rondonaie','','','I muri con i buchi erano dispense',[
"Guarda in alto, sotto i tetti: file ordinate di buchi nel muro. Dietro ogni buco c'era una cella, e dentro un nido di passeri. Quando i piccoli erano grassi, si allungava la mano dall'interno. Se ne lasciavano uno o due, così i genitori tornavano.",
"La più grande della zona è quella della cascina Uccellanda, a Vailate: quasi cinquecento celle, e da lì si scendeva con le ceste piene. A Ricengo la torre del Belvedere aveva nidi per passeri, rondoni e colombi, tutti insieme.",
"Un censimento uscito nel 2025 ne ha trovate anche ad Agnadello, Capergnanica, Casirate, Calvenzano, Pieranica, Quintano, Torlino, Trescore. Molte sono vuote o murate. Riaprirle, oggi, vorrebbe dire dare casa ai rondoni."],
[('pas','29-35')],[VA,'Ricengo',AG,CP,"Casirate d'Adda",'Calvenzano','Pieranica','Quintano','Torlino Vimercati',TR],['rondone','passera-mattugia','polenta-uccelli'],[],"Nel tuo paese ce n'è una? Mandaci la foto, dalla strada.",('pas',68))
s('san-rocco','storia','Il mugnaio di San Rocco','','','Tre apparizioni sotto un corniolo',[
"Giugno 1524, notti del 22, 23 e 24. Ad Ambrogio de Bretis, mugnaio di Dovera, addormentato sotto un corniolo, appare san Rocco: vuole una chiesa. Il parroco non ci crede e chiede un segno. La seconda notte il santo infila un seme di corniolo sotto la pelle della mano del mugnaio. La terza torna, e insiste.",
"A luglio il vescovo diede il permesso. La storia è ancora lì, dipinta in tre riquadri da Callisto Piazza. Che il segno sia un corniolo forse non è un caso: con quel legno si facevano i denti degli ingranaggi dei mulini."],
[('roc','22-24'),('arb','90')],[DO],['corniolo','l777bfe68'],[[6,6,'le tre notti, dal 22 al 24']],"In paese la storia si racconta nello stesso modo?")
# ---------------- parole
s('cascina-cremasca','storia','La cascina cremasca','','','Piccola, lunga, con il portico a mezzogiorno',[
"Quella delle grandi corti chiuse è la cascina cremonese. Qui di solito è piccola, di una famiglia sola: un edificio lungo, con la casa e la stalla in fila sotto lo stesso tetto. La casa, anzi, è nata così: due o più campate della stalla, le traciàde, chiuse da un muro fino in cima.",
"Davanti corre il portico, verso sud, retto da travi di legno. Se vedi un portico ad archi, è quasi sempre dell'Ottocento o dopo. Sopra ci sono il sulér, il piano delle camere, e il granér.",
"Fuori c'era l'éra, l'aia. L'acqua per le bestie si tirava su con la sürba, la pompa a mano, e finiva nell'àlbe, l'abbeveratoio. Oppure le vacche scendevano a bere nella roggia. Il letame stava nella rüdéra, qualche volta sotto un tetto di paglia, perché la pioggia non lo slavasse.",
"Le torri tonde di cemento sono venute negli anni Venti del Novecento. Si chiamano silos Samarani, dal cremasco che li inventò."],
[('cas','16-20')],['Ricengo',CR],['malghesi','passerere','nomi-cascine'],[],"Da te come si chiamavano le parti della cascina?")
s('nomi-cascine','parole','I nomi delle cascine','','','Carpini, cardi, lupi e fame',[
"Molte cascine dicono che cosa c'era prima. Carpanino, a Spino, i carpini. Le Garzide, a Crema, i cardi: nel 1140 era Carzita. Le Litte, lungo il Serio, il fango che il fiume lascia dopo una piena, la litta.",
"Altre portano il nome di una bestia: le Cantarana, a Campagnola e altrove, e le case del Lupo, a Moscazzano e a Crema. L'Uccellanda, a Vaiano e a Vailate, era un posto per prendere gli uccelli.",
"Poi ci sono i nomi amari. Guzzafame, a Pandino. Malpensata e Malmetuda, a Credera Rubbiano. Di solito vogliono dire terra magra, o messa male. A Crema però c'è anche una Benpensata."],
[('cas','136-155')],[SP,CR,'Campagnola Cremasca',MC,'Vaiano Cremasco',VA,PA,CB],['carpino','lupo','breda','passerere'],[],"Come si chiama la cascina più vicina a casa tua, e perché?")
s('siepe','storia','La siepe','','','Recinto, legnaia e casa per gli uccelli',[
"Nel Medioevo i campi erano chiusi da siepi, per tenere fuori gli animali che pascolavano nei boschi. Quelle vive erano di piante spinose. Quelle morte, di pali e rami intrecciati.",
"Davano legna, frasche e pali, e chi li rubava pagava una multa: lo dicevano gli statuti delle città, che stabilivano anche ogni quanto pulirle, di solito ogni due anni.",
"Nessun animale vive solo nella siepe, ma moltissimi la usano: per mangiare, per fare il nido, per passare l'inverno. Nel 1995 la provincia la raccontava già come una cosa da rimettere."],
[('sie','14-17')],[],['biancospino','prugnolo','sanguinello','moscardino','riccio','scricciolo'],[],"Dove c'era una siepe che non c'è più?")
s('breda','parole','Breda','','bréda','Un campo che parla longobardo',[
"Se il tuo campo si chiama Breda, il nome viene da una parola longobarda, braida: pianura, distesa di terra. Poi è diventata il podere vicino al paese.",
"Torlino ha i fontanili delle Brede, Chieve e Ripalta Arpina hanno le loro."],
[('chi','25'),('rip','38')],['Torlino Vimercati','Chieve',RA],['lama','f894'],[],"Come si chiamano i campi di casa tua?")
s('lama','parole','Lama','','lama','Il prato che non asciuga mai',[
"Non c'entra il coltello. In latino lama era l'acquitrino, e in dialetto è rimasto il prato umido, quello che si falcia ma dove il trattore affonda.",
"A Chieve diversi campi si chiamano così, e dicono ancora la verità sulla terra."],
[('chi','126')],['Chieve'],['moso','breda'],[],"Nella tua lama cresce ancora l'erba di palude?")
s('enesia','parole','Enésia','','enésia','Una Venezia in mezzo ai campi',[
"Nel dialetto cremasco l'enésia è l'argine tra due fossi, e per estensione un campo circondato dall'acqua.",
"A Chieve, nel 1685, il catasto scrive proprio Venezia: un campo con la roggia Valmarza su tutti e quattro i lati. Il nome però viene probabilmente da una parola medievale per il sentiero rialzato. Lo scrivano, forse, aveva sentito la Serenissima."],
[('chi','94')],['Chieve'],['breda','rosa'],[],"Hai sentito dire enésia? Di quale posto?")
s('rosa','parole','Róśa, o róda','','róśa','La roggia, che in origine era una galleria',[
"Plinio chiamava arrugiae le gallerie delle miniere. La parola è passata all'acqua, e da rugia è venuta la roggia, róśa o róda.",
"Nel Medioevo rozia era il canale scavato dall'uomo, flumen il corso d'acqua naturale. Il Tormo, infatti, era flumen Turmum."],
[('chi','204'),('bro','')],['Chieve'],['enesia','moso'],[],"Da te si dice róśa o róda?")
s('pertica','parole','Desdòt','','desdòt','Campi chiamati con un numero',[
"Desdòt, düdes: diciotto, dodici. Sono pertiche, e sono diventate il nome del campo.",
"Una pertica cremasca vale 762 metri quadrati e qualcosa: dieci fanno un campo di poco più di tre quarti di ettaro."],
[('chi','87')],['Chieve'],['breda'],[],"Nel tuo paese c'è un campo con un numero per nome?")
s('buschina','parole','Buschìna','','buschìna','Bosco se nessuno lo guarda',[
"In cremasco è la boscaglia che ricresce da sola dopo un taglio. Ma si chiama buschìna anche il pioppeto piantato, se è piccolo e invaso dai rovi.",
"A Ripalta Arpina ce ne sono diverse, lungo l'Adda."],
[('rip','56')],[RA],['robinia','rovo'],[],'')
# ---------------- aggiunte dopo la lettura completa (Lessico 2010, Natura e ambiente 1988, Vocabolario 1852)
s('martin-pescatore','animali','Martin pescatore','Alcedo atthis','ciumbì, s\u2019ciumbén','L\'uccello di Santa Maria',[
"Un lampo azzurro a pelo d'acqua, e non c'è già più. In cremasco è ciumbì, e così lo scriveva già il vocabolario del 1852. Più a est lo chiamavano uśelén de Sànta Marìa, l'uccellino di Santa Maria.",
"In buona parte della Lombardia lo si cacciava a san Martino per appenderlo negli armadi, contro le tarme. Il nido lo scava nelle pareti ripide, anche in quelle delle cave."],
[('les','77'),('les','143'),('cav','29'),('voc','58')],[],['lontra','scazzone','gruccione'],[],"Su quale roggia lo vedi passare?")
s('tasso','animali','Tasso','Meles meles','tàs-cà, tàs-ròi','Un animale che ne sembrava due',[
"Alla fine dell'inverno è magro e alto sulle zampe, e si chiama tàs-cà, tasso-cane. In autunno è grasso e basso, e diventa tàs-ròi, tasso-maiale. Molti erano convinti che fossero due specie diverse.",
"Il suo grasso sciolto passava per un rimedio sicuro, e per questo lo si cacciava senza tregua. Anche il riccio ha lo stesso doppio nome, per la stessa ragione."],
[('les','137-138')],[],['riccio','volpe'],[[2,3,'esce magro dall\'inverno: tàs-cà'],[10,11,'è al massimo del peso: tàs-ròi']],"")
s('cinciallegra','animali','Cinciallegra','Parus major','speransìna, sensìga','Attaccabrighe e piena di speranza',[
"Ha due nomi che dicono il contrario. Sensìga-guèra, stuzzica-guerra, perché litiga con tutti. Speransìna, perché il suo canto a fine inverno annuncia la buona stagione.",
"Speransina è già nel vocabolario cremasco del 1852."],
[('les','87'),('les','123'),('voc','239')],[],['pettirosso','scricciolo'],[[2,3,'comincia a cantare']],"A casa tua come la chiamano?")
s('damigella','animali','Damigella','Calopteryx','spùśa, spùs','La sposa verde e lo sposo blu',[
"Sta sulle rogge pulite, con le ali chiuse quando si posa. La femmina, verde o gialla, è la spùśa; il maschio, blu, lo spùs.",
"I bambini del Cremasco orientale ne assaggiavano la punta dell'addome: dicevano che sapeva di tonno, e la chiamavano al tù. Oggi basta guardarla."],
[('les','132'),('les','138')],[],['lucciola','gerride'],[[5,8,'vola lungo le rogge']],"Su che roggia ne hai viste tante insieme?")
s('gerride','animali','Gerride','Gerris','madaléna, sartùr','Gli insetti che pattinano',[
"Camminano sull'acqua ferma delle rogge, su quattro piccole fossette che sembrano lacrime. Forse per questo si chiamano madaléne, come la Maddalena che piange.",
"Ai bambini si diceva di non toccarle, perché li avrebbero trascinati sotto. Mandare qualcuno a smarì le madaléne, a disperderle, vuol dire dargli un lavoro inutile: si riuniscono subito."],
[('les','75'),('les','118')],[],['damigella','crescione'],[],"Te l'hanno mai detto, da piccolo?")
s('pipistrello','animali','Pipistrello','Chiroptera','gularàt, sgularàt','Il topo che vola',[
"Gularàt, topo che vola. Se la sera ne giravano molti, il giorno dopo sarebbe stato bello.",
"Nel vocabolario del 1852 ha già questo nome, e ne ha anche un altro: sgregnapola."],
[('les','67'),('voc','107'),('voc','227')],[],['rondone','barbagianni'],[[4,10,'vola al tramonto']],"Dove li vedi ancora, la sera?")
s('pellicani','storia','I pellicani dell\'Adda','','','Trentadue, su un isolotto',[
"Nell'agosto del 1877 trentadue pellicani si posarono su un isolotto, dove l'Adda entra nel Po. Tre furono uccisi.",
"Lo annotò Ferragni, l'ornitologo cremonese che in quegli anni contava gli uccelli della provincia con il fucile, come si usava allora."],
[('nat','175')],[],['airone','storione'],[[8,8,'nel 1877, i pellicani']],'')
s('vocabolario-1852','parole','Il vocabolario del 1852','','','Il cremasco messo in ordine alfabetico',[
"Bonifacio Samarani lo stampò a Crema nel 1852, per aiutare i ragazzi a trovare la parola italiana giusta partendo da quella di casa. Per i termini di campagna chiedeva aiuto ai preti e ai medici dei paesi.",
"Dentro c'è il territorio di allora. Mos sono i Mosi, «paludi del Cremasco». Rì è il fossatello che attraversa Crema in molti punti. Morùnada è una piantagione di gelsi, onezada un bosco di ontani. Tèrsol è il terzo taglio del fieno."],
[('voc','5-6'),('voc','89'),('voc','146'),('voc','154'),('voc','194'),('voc','296')],[CR],['moso','gelso','ontano-nero'],[],"Quale parola di casa tua non si usa più?")
s('proverbi-1852','parole','Proverbi cremaschi','','','Come si parlava nel 1852',[
"Sant'Agnes cor la luzerta per la ses: a sant'Agnese, il 21 gennaio, la lucertola corre già lungo la siepe. April gnaca 'n fil: ad aprile non togliere neanche un filo.",
"Tèra negra fa bon frœt, tèra bianca guasta tœt: la terra nera rende, la bianca rovina tutto. Nè 'l fred nè 'l cald la maia miga 'l lùf: il freddo e il caldo non li mangia il lupo, cioè prima o poi arrivano.",
"E uno per chi ha ospiti: Nè a taola ne 'n lèt no sa ve mai vèc. A tavola e a letto non si invecchia mai."],
[('voc','14'),('voc','18'),('voc','127'),('voc','257'),('voc','262')],[CR],['lupo','siepe','vocabolario-1852'],[[1,1,'il 21, sant\'Agnese e la lucertola'],[4,4,'non togliere neanche un filo']],"Ne sai uno che qui manca?")
s('giochi-1852','storia','I giochi di una volta','','zogà','Una quarantina di giochi da cortile',[
"Il vocabolario del 1852 ne elenca una quarantina. Con quello che c'era: a nùz con le noci, a gandoe con i noccioli, a fopèle con le buche nella terra.",
"E poi a orbizì, mosca cieca; ai ladre, guardie e ladri; a scargabaril; a lepa, la lippa, con il bastone e il legnetto. L'autore aggiunge un proverbio: El zogh l'è bèl se 'l dura poch."],
[('voc','289-291')],[CR],['vocabolario-1852','noce'],[],"A quali hai giocato anche tu? E come si chiamavano?")
if __name__=='__main__':
    nomi={c['n'] for c in json.load(open(R+'/comuni.json'))};ids={x['id'] for u in('punti','rogge') for x in json.load(open(f'{R}/{u}.json'))}
    vv={v['id'] for v in json.load(open(R+'/voci.json'))}|{v['id'] for v in V}
    F={}
    p=R+'/fontanili2002.json'
    if os.path.exists(p): F=json.load(open(p))
    im=json.load(open(R+'/natura_immagini.json')) if os.path.exists(R+'/natura_immagini.json') else {}
    out=[]
    for v in V:
        assert set(v['c'])<=nomi,(v['id'],set(v['c'])-nomi)
        v['lg']=[x if x in ids else 'voce-'+x for x in v['l']]
        for x in v['lg']: assert x in ids or x in vv,(v['id'],x)
        assert v['f'],v['id']
        f=[]
        for k,pg in v['f']:
            t,u=LIBRI[k]; f.append({'t':t+((', p. ' if '-' not in pg else ', pp. ')+pg if pg and k not in('chi','rip') else ', voce '+pg if pg else ''),**({'u':u} if u else {})})
        o={'id':v['id'],'cat':v['cat'],'n':v['n'],'a':v['a'],'t':v['t'],'f':f,'c':v['c']}
        for k in('lat','d','q','lg','m'):
            if v[k]:o[k]=v[k]
        if v['fl']:
            o['fo']=[i for i,y in F.items() if v['fl'] in y.get('ve',[])]
        k=v['id'][5:];o['im']=[im[z] for z in(k,k+'-2') if z in im]
        if not o['im']:del o['im']
        out.append(o)
    assert len({o['id'] for o in out})==len(out)
    # i legami valgono nei due sensi
    X={o['id']:o for o in out}
    for o in out:
        for l in o.get('lg',[]):
            if l in X and o['id'] not in X[l].setdefault('lg',[]):X[l]['lg'].append(o['id'])
    json.dump(out,open(R+'/natura.json','w'),ensure_ascii=False,separators=(',',':'))
    from collections import Counter
    print(len(out),Counter(o['cat'] for o in out),'con fontanili',sum(bool(o.get('fo')) for o in out),'byte',os.path.getsize(R+'/natura.json'))
