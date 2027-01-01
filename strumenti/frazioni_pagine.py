# Le pagine delle frazioni: sito/dati/frazioni.json. Uso, per ultimo, dopo natura.py: python3 strumenti/frazioni_pagine.py
# Le posizioni vengono da base.json (strumenti/frazioni.py, OpenStreetMap). I testi sono riscritti dalle fonti indicate.
# Dove non c'è una fonte il testo resta vuoto: la pagina lo dice e chiede di raccontare.
import json,os,re,unicodedata,urllib.parse
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sito','dati')
B='https://bibliotecadigitale.provincia.cremona.it/'
W=lambda t:dict(t=f"Wikipedia, {t} (CC BY-SA)",u='https://it.wikipedia.org/wiki/'+urllib.parse.quote(t.replace(' ','_')))
CAS=lambda p:dict(t='V. Ferrari, in Antiche cascine e nuovi paesaggi agrari, Camera di Commercio di Cremona, 2013, p. '+p)
PAS=lambda p:dict(t='G. Colombo, Passerere, rondonaie e colombare, 2025, p. '+p,u=B+'monografie/download/monografia-13.pdf')
MAR=lambda p:dict(t='V. Ferrari, Il "Mare Gerundo", Provincia di Cremona, 2022, '+p,u=B+'monografie/download/monografia_12.pdf')
NAT=dict(t="Natura e ambiente nella provincia di Cremona dall'VIII al XIX secolo, 1988",u=B+'quadernicda/download/natura_e_ambiente4.pdf')
PRA=dict(t='V. Ferrari e F. Leandri, I prati del Pandinasco, 2008, pp. 35-36')
FBO=dict(t='V. Ferrari e E. Lavezzi, I fontanili e i bodri in provincia di Cremona, 1995, p. 19')
CHI=lambda v:dict(t='V. Ferrari, Toponomastica di Chieve, 1999, '+v,u=B+'toponomastica/download/Toponomastica_di_Chieve.pdf')
MAD=dict(t='V. Ferrari, Toponomastica di Madignano e Ripalta Vecchia, 1994, p. 6')
TOR=dict(t='Parco del Tormo, opuscolo sui Comuni del parco')
ROC=dict(t='San Rocco di Dovera, Ecomuseo della provincia di Cremona, 2006, pp. 4 e 22-24',u='https://ecomuseo.provincia.cremona.it/quaderni/pdf/quaderno3.pdf')
SAG=dict(t='Atlante Demologico Lombardo, calendario di Soncino, rilevato verso il 2002',u='http://www.demologia.it/cremona/calendario/locale/97cal.htm')
F=[]
def z(n,c,d='',a='',t=(),q='',f=(),**k):F.append(dict(n=n,c=c,d=d,a=a,t=list(t),q=q,f=list(f),**k))
TV,DV,BG,CP,RC,PL,CR,CD,PN,CV,CC,CB,CZ='Torlino Vimercati','Dovera','Bagnolo Cremasco','Corte Palasio','Ripalta Cremasca','Palazzo Pignano','Crema','Credera Rubbiano','Pandino','Caravaggio','Casaletto Ceredano','Capralba','Crespiatica'

z('Azzano',TV,'Asà','La terra di nessuno tra Milano e Venezia',[
 "Dopo la pace di Lodi del 1454, Milano e Venezia non si misero d'accordo sulle terre tra Azzano e Vailate. Le dichiararono neutrali, e lì si rifugiava chi scappava dalla giustizia. Solo nel 1756 i due Stati se le divisero: 1.836 pertiche, metà per uno.",
 "Una carta del 1196 ricorda ad Azzano un «uliveto vecchio»: nel Medioevo, in qualche punto riparato, qui si coltivavano olivi.",
 "Azzano fu un comune fino al 1810. Passò con Pieranica, e nove anni dopo con Torlino."],
 "Si racconta ancora qualcosa delle terre neutre?",[W('Azzano (Torlino Vimercati)'),NAT])
z('Barbuzzera',DV,'','Forse, un posto di pecore',[
 "Il nome viene, con ogni probabilità, dal latino medievale berbex, pecora: era un luogo dove le greggi andavano al pascolo.",
 "Ha un oratorio dedicato a Sant'Ilarione, che il Parco del Tormo data al Duecento."],
 "Come si dice Barbuzzera in dialetto?",[CAS('149'),TOR])
z('Postino',DV,'Pustì','Parrocchia da sempre, comune mai',[
 "Nel 1168 papa Alessandro III confermò al vescovo di Pavia la pieve di Postino, che aveva cura anche dei dintorni, Crespiatica compresa. Eppure Postino non è mai stato un comune, cosa rara in Lombardia.",
 "Rimase con la diocesi di Pavia fino al 1819, poi passò a Lodi. La chiesa, dei santi Nabore e Felice, è del Cinquecento."],
 "Da dove viene il nome Postino?",[W('Postino (Dovera)')])
z('Roncadello',DV,'Runcadèl','Tombe più antiche di Roma',[
 "Nel 1910, al Bosco Streppo, si trovò una necropoli. Alcune tombe erano ancora più vecchie dei Romani. Di qui passava la via Regina, tra Cremona e Milano.",
 "Nel 1186 il suo castello era tra quelli che l'imperatore Federico I lasciò ai Milanesi.",
 "Dal 1647 appartenne ai conti Barni di Lodi, che qui avevano la villa di campagna. Fu un comune fino al 1868."],
 "Dov'era di preciso il Bosco Streppo?",[W('Roncadello (Dovera)'),MAR('p. 63')])
z('San Rocco',DV,'San Róch','Prima si chiamava San Cassiano',[
 "Nel Medioevo era la villa di San Cassiano. Cambiò nome dopo il 1524, quando fu costruito il santuario di San Rocco: la tradizione racconta che il santo apparve al mugnaio del paese, per tre notti di giugno.",
 "Dentro ci sono affreschi di Callisto Piazza, pittore di Lodi."],
 "In paese la storia del mugnaio si racconta ancora?",[W('San Rocco (Dovera)'),ROC,TOR],lg=['voce-san-rocco'])
z('Gattolino',BG,'','In fondo alla strada da Chieve',[
 "Una strada di campagna arrivava qui da Chieve, scendendo la costa ai piedi dell'oratorio di San Martino. Il primo tratto si chiama «strada della Levata». Forse è la stessa via che una carta del 1361 ricorda con un nome molto simile."],
 "Da dove viene il nome Gattolino?",[CHI('voce 251')])
z('Gaeta',BG,'','',[],"Perché questo pezzo di Bagnolo si chiama come una città di mare?")
z('Benzona',CZ,'','Il nome di una roggia di confine',[
 "Porta il nome della roggia Benzona, e la roggia quello dei Benzoni, la famiglia cremasca che probabilmente la fece scavare. È già nominata nel 1356.",
 "Per un lungo tratto la roggia segnò il confine tra lo Stato di Milano e la Repubblica di Venezia."],
 "Restano cippi o segni del vecchio confine?",[CHI('voce 13'),TOR])
z('Tormo',CZ,'','Il paese che si chiama come il fiume',[
 "Il nome è quello del fiume Tormo. Nel 1186 il suo castello era tra quelli lasciati da Federico I ai Milanesi.",
 "Al centro c'è villa Cavezzali Gabba, dell'Ottocento, con il suo parco. Il tempietto della villa è diventato la chiesa parrocchiale.",
 "Tormo fu un comune fino al 1879. L'anno dopo arrivò il tram a vapore tra Lodi, Crema e Soncino: si fermò qui fino al 1931."],
 "Dov'era la fermata del tram?",[W('Tormo (Crespiatica)'),MAR('p. 63')])
z('Bocchirale',CP,'','',[],"Che cosa vuol dire Bocchirale?")
z('Cadilana',CP,'','Dove il vescovo andava in campagna',[
 "Lungo la strada tra Lodi e Crema c'è il palazzo dei Vescovi, del Seicento. Fu casa di villeggiatura dei vescovi di Lodi, poi dei Barni, che avevano la villa a Roncadello. Oggi è diviso in appartamenti.",
 "La parrocchia è giovane: nacque nel 1923, staccandosi da Corte Palasio."],
 "Che cosa si ricorda del palazzo, prima che diventasse un condominio?",[W('Cadilana'),W('Palazzo dei Vescovi (Cadilana)')])
z('Casellario',CP,'','Spiagge di ghiaia sull\'Adda',[
 "L'opuscolo del Parco del Tormo segnala qui le spiagge di ghiaia lungo l'Adda."],
 "Ci si andava a fare il bagno?",[TOR])
z('Prada',CP,'','Una corte di più di mille anni',[
 "La corte di Prada compare già in una carta dell'877: è uno dei nomi più antichi di queste terre.",
 "Nel 1186 il suo castello era tra quelli lasciati da Federico I ai Milanesi. Nel 1375 si ricordava, tra Prada e Bagnolo, un bosco che prendeva il nome dai castagni."],
 "Dov'era il castello?",[MAR('pp. 62-63'),NAT])
z('Terraverde',CP,'','Il verde dello stemma',[
 "Il municipio di Corte Palasio è qui. Il verde dello stemma comunale ricorda proprio il nome di Terraverde."],
 "Da quando si chiama Terraverde?",[W('Corte Palasio')],p=[9.56156,45.3147])
z('Campisico',CB,'','Di sopra e di sotto',[
 "Sono due gruppi di case, Campisico di Sopra e Campisico di Sotto.",
 "Fu un comune per pochi anni ancora dopo Napoleone: tornò da solo nel 1816 e nel 1819 passò per sempre con Capralba."],
 "Tra quelli di sopra e quelli di sotto c'era rivalità?",[W('Campisico')],da='Campisico di Sopra')
z('Farinate',CB,'Farinat','Le fascine del 1525',[
 "Il 15 febbraio 1525 Stefano Marzolino ebbe il permesso di fare fascine in un suo bosco a Farinate. Per tagliare serviva un'autorizzazione anche a casa propria.",
 "Nel 1361 una strada si chiamava via Albaroti, dal pioppo, che qui era l'albera.",
 "Nel 1861 era un comune di 394 abitanti. Dal 1868 è con Capralba."],
 "Da dove viene il nome Farinate?",[NAT,W('Farinate')])
z('Cascine Bruciate','Fornovo San Giovanni','','',[],"Quando bruciarono, e perché il nome è rimasto?")
z('Cascine San Pietro',"Cassano d'Adda",'Casegn San Pedar','Il pezzo di Milano al di qua dell\'Adda',[
 "È l'unico paese della provincia di Milano sulla riva sinistra dell'Adda.",
 "Si chiamava Bergias. Nel maggio del 774 un nobile bergamasco, Taido, lasciò per testamento le sue terre alla chiesa di San Pietro in Bergias. Poi si disse Cascine Franche, e infine Cascine San Pietro.",
 "Qui si sono trovate anche tombe romane, alla fine dell'Ottocento e nel 1976."],
 "Chi ricorda ancora il nome Bergias?",[W('Cascine San Pietro')])
z('Cascine Capri',PL,'','Le purtegàde',[
 "Si riconosce dalle «purtegàde», i suoi portici.",
 "Nel 1505 un posto qui si chiamava La Castagna: nel Cremasco i castagni c'erano davvero.",
 "Era un comune, con il nome di Cassine Capre. Nel 1817 passò con Cascine Gandini."],
 "Chi viveva e lavorava sotto i portici?",[TOR,NAT,W('Cascine Gandini')])
z('Cascine Gandini',PL,'Casine Gandine','Portici e un municipio perduto',[
 "Anche qui si vedono le «purtegàde», i portici, come alle vicine Cascine Capri.",
 "Nel 1861 era un comune di 523 abitanti. Nel 1869 passò con Palazzo Pignano."],
 "Chi erano i Gandini?",[W('Cascine Gandini'),TOR])
z('Scannabue',PL,'Scanabó','Una volta comandava lei',[
 "Per qualche anno, sotto Napoleone, fu Palazzo Pignano a dipendere da Scannabue, insieme a Cascine Capri e Cascine Gandini. Dal 1929 è il contrario.",
 "Nel 1861 aveva 707 abitanti."],
 "Che cosa si racconta, in paese, sul nome Scannabue?",[W('Scannabue')])
z('Bolzone',RC,'Bulsù','Il paese delle campane',[
 "Dagli anni Settanta del Novecento a Bolzone c'è una fonderia di campane, una delle poche ancora attive in Italia.",
 "Il nome verrebbe da una parola longobarda che vuol dire testa, e quindi un punto un po' rialzato.",
 "Era un comune. Nel 1809 passò con Capergnanica, nel 1816 con Zappello, e dal 1928 è Ripalta Cremasca."],
 "Di quale campanile conosci una campana fusa qui?",[W('Bolzone (Ripalta Cremasca)')])
z('Ripalta Nuova',RC,'Riólta Gràsa','Nata dal fiume che cambiò strada',[
 "Una volta c'era una sola Ripalta. Poi il Serio cambiò letto e tagliò in due il suo territorio: su una riva rimase Ripalta Vecchia, di fronte nacque Ripalta Nuova.",
 "In dialetto è la Riólta «grassa».",
 "Era già un paese nel 1361. Oggi è qui il municipio di Ripalta Cremasca, il comune nato nel 1928."],
 "Perché Riólta «grassa»?",[MAD,W('Ripalta Nuova')],p=[9.69266,45.33247])
z('San Michele',RC,'San Michél','Un comune diviso in due',[
 "Aveva già un suo console nel 1536. Dal 1816 fu un comune insieme a San Bartolomeo dei Morti.",
 "Nel 1875 il comune fu sciolto e diviso: San Bartolomeo andò a Crema, San Michele a Ripalta Nuova."],
 "Dove passava il confine con San Bartolomeo?",[W('San Michele (Ripalta Cremasca)')])
z('Zappello',RC,'Sapèl','',[
 "È già nominato in una convenzione del 9 aprile 1361, quella con cui i paesi del Cremasco si divisero la cura di strade e ponti.",
 "Dal 1816 al 1928 fu un comune insieme a Bolzone. Poi entrò in Ripalta Cremasca."],
 "Da dove viene il nome Zappello?",[W('Zappello')])
z('Castelnuovo',CR,'','Un comune al di là del Serio',[
 "Si chiamava Castelnuovo Cremasco ed era un comune. Nel 1869 passò con San Bernardino, e con San Bernardino nel 1928 è entrato in Crema."],
 "Dov'era il castello nuovo?",[W('San Bernardino (Crema)')])
z('Mosi',CR,'','Qui c\'era la palude',[
 "I mosi erano le paludi del Cremasco: il nome viene da una parola germanica che vuol dire acquitrino.",
 "Nel 1807 si scriveva che il fondo era pericoloso per i cacciatori, e che per questo era pieno di anatre, beccaccini, folaghe e gallinelle. Nel corso dell'Ottocento la palude fu prosciugata e messa a coltura."],
 "Ci sono ancora campi che d'inverno tornano sott'acqua?",[CAS('138'),NAT])
z('Ombriano',CR,'Umbrià','Dove la Comuna si divide in tre',[
 "Alle «Morti delle tre bocche» la roggia Comuna si divide in tre rami: due vanno verso Chieve e Capergnanica, il più grande scende fino a Montodine e finisce nel Serio.",
 "Il paese è nominato dal 1079. Nel 1514, nelle sue campagne, Renzo da Ceri sconfisse le truppe del duca di Milano, e Crema rimase veneziana.",
 "In centro c'è ancora una passerera, la costruzione dove si facevano nidificare i passeri. Ombriano fu un comune fino al 1928."],
 "Chi erano i morti delle tre bocche?",[FBO,W('Ombriano'),PAS('46')],lg=['voce-passerere'])
z('Sabbioni',CR,'I Sabiù','La terra di sabbia dei cappuccini',[
 "Nel giugno del 1098 un conte di Bergamo donò un campo, vicino a Ombriano, «nel luogo detto Sablone». Il nome è rimasto.",
 "I cappuccini cominciarono il convento il 17 aprile 1575 e lo finirono in sei mesi. Furono mandati via due volte, e due volte tornarono, nel 1844 e nel 1870.",
 "Ancora all'inizio dell'Ottocento c'erano solo cascine sparse: le Taverne, la Valcarenga, il Pilastrello, le Camporelle."],
 "Quali di queste cascine ci sono ancora?",[W('Sabbioni (Crema)')])
z('San Bartolomeo dei Morti',CR,'','',[
 "Dal 1816 fu comune insieme a San Michele. Nel 1875 il comune fu sciolto: San Bartolomeo andò a Crema, San Michele a Ripalta Nuova."],
 "Chi sono i morti di San Bartolomeo?",[W('San Michele (Ripalta Cremasca)')])
z('San Bernardino',CR,'San Bernardì','Una fiera di otto giorni',[
 "Dal 1450 si teneva qui, alla fine dell'estate, la fiera di San Michele: otto giorni senza dazi, e senza pedaggio sul ponte del Serio. Nel 1593 il doge diede 200 ducati per costruire le botteghe di legno.",
 "Il nome viene dal convento dei frati di San Bernardino da Siena. Fu abbattuto dopo l'assedio del 1514, perché i nemici non lo usassero come base.",
 "Nel marzo del 1848 villa Martini ospitò il maresciallo Radetzky in ritirata. Una settimana dopo, nella stessa casa, dormì il re Carlo Alberto. San Bernardino è in Crema dal 1928."],
 "Dove si metteva la fiera?",[W('San Bernardino (Crema)')])
z('San Carlo',CR,'','Un quartiere nato nel Novecento',[
 "Nelle foto aeree del 1954 qui c'era poco più della strada, che faceva da circonvallazione. Le case sono arrivate nei vent'anni dopo.",
 "Il nome lo ha dato la parrocchia, nata il 22 marzo 1975. La chiesa è del 1985."],
 "Com'erano questi campi prima delle case?",[W('San Carlo (Crema)')])
z('Santa Maria della Croce',CR,'Santa Maréa','Un paese cresciuto intorno al santuario',[
 "Le case sono cresciute intorno al santuario, sulla strada per Bergamo. Dal 1684 al 1810 lo tennero i carmelitani scalzi.",
 "Le famiglie nobili di Crema venivano qui in villa: una, del Seicento, ha un salone dipinto da Gian Giacomo Barbelli nel 1632.",
 "Era un comune, con 920 abitanti nel 1861. È in Crema dal 1928."],
 "Com'era la strada per Crema, prima che le case si toccassero?",[W('Santa Maria della Croce')])
z('Santo Stefano in Vairano',CR,'','Un palazzo già nel 924',[
 "Una carta del 25 aprile 924 nomina un «palazzo grande di Vairano». Forse stava dove in dialetto si dice Castèl, o Castelèt.",
 "Nel Quattrocento alcuni francescani vi fondarono un piccolo convento. Nel 1805 nacque il comune di Santo Stefano e Vairano, con 511 abitanti."],
 "Al Castelèt si vedono ancora i fossati?",[W('Santo Stefano in Vairano')])
z('Vergonzana',CR,"'Ergunzana",'Forse un vivaio per le viti',[
 "Sul nome non c'è accordo. Per alcuni viene dai virgulti, i pali vivi che reggevano le viti; per altri da un antico proprietario, Verecundus.",
 "La chiesa di San Rocco fu rifatta intorno al 1734. Dentro ci sono opere del Barbelli."],
 "Qualcuno ricorda le viti maritate agli alberi?",[W('Vergonzana')])
z("Cà de' Vagni",CC,'','Una cascina trattata da paese',[
 "Quando, dopo il 1796, i Francesi riordinarono il Cremasco, la cascina finì nel comune di Casaletto. Per il catasto, però, rimase un comune a sé.",
 "Nel 2001 ci abitavano 19 persone."],
 "Chi erano i Vagni?",[W("Cà de' Vagni")])
z('Persia',CC,'','Arrivata con uno scambio',[
 "Fino al 1937 era di Cavenago d'Adda. Poi i due comuni si scambiarono le terre: Casaletto prese la Persia, Cavenago le Bastide.",
 "Vicino alla Persia la roggia Mèlesa finisce nell'Adda. Nel 2001 ci abitavano 10 persone."],
 "Perché si chiama Persia?",[W('Persia (Casaletto Ceredano)'),CHI('introduzione')])
z('Gerre',CC,'','',[],"Com'era la vita alle Gerre quando l'Adda usciva?")
z('Cà del Lupo','Moscazzano','','',[],"C'entra un lupo, o una famiglia con quel nome?")
z('Fontana','Lodi','Funtàna','La fonte della Madonna',[
 "Il nome viene da una fonte vicino a un'immagine della Madonna. Dopo un miracolo, racconta la tradizione, cominciarono i pellegrinaggi e si costruì il santuario.",
 "Nel 1505 la chiesa andò ai Servi di Maria, che vi aprirono un convento. Dal 1789 è parrocchia."],
 "La fonte si vede ancora?",[W('Fontana (Lodi)')])
z('Riolo','Lodi','Riöl','Le monache e poi la strada per Bergamo',[
 "Forse nacque intorno a un monastero di monache cistercensi, che nel 1289 si trasferì in città.",
 "Nel 1584 si chiamava Villa Ariollo. Seguì la sorte di Vigadore, e dal 1877 è nel comune di Lodi."],
 "Dov'era il monastero?",[W('Riolo (Lodi)')])
z('Tre Cascine','Lodi','','',[],"Quali erano le tre cascine?")
z('Vigadore','Lodi','Vigadù','Un comune diventato una cascina',[
 "Comandava anche su Riolo e Portadore, e nel 1861 aveva 460 abitanti. Nel 1870 fu unito ai Chiosi d'Adda, e nel 1877 tutto passò a Lodi.",
 "Poi la campagna si è svuotata, e oggi Vigadore è una cascina."],
 "Chi ci ha abitato quando era ancora un paese?",[W('Vigadore')])
z('Gradella',PN,'','Il borgo giallo',[
 "Anticamente era Gardella, da una parola germanica che vuol dire posto di guardia. Una pergamena del 997 dice che aveva già un castello.",
 "Nel 1705 i Francesi la saccheggiarono e la distrussero. La ricostruirono i conti Maggi: per questo le case sono tutte simili, gialle con i bordi di mattone.",
 "Si arriva lungo un viale di cipressi calvi, con qualche farnia rimasta dall'alberata di prima. Fu un comune fino al 1868."],
 "Com'era la vita nelle case dei Maggi?",[PRA,W('Gradella')])
z('Nosadello',PN,'','Il paese dei noci',[
 "Il nome viene dai noci.",
 "Era legato a Lodi, non a Milano. Nel 1861 era un comune di 249 abitanti, e dal 1868 è con Pandino."],
 "Ci sono ancora noci vecchi in paese?",[CAS('154'),W('Nosadello')])
z('Masano',CV,'Masà','Il bosco più grande',[
 "Una carta scritta tra il 963 e il 973 ricorda, vicino a Masano, la «Silva Maiore», il bosco grande.",
 "Nel 1193 vi si costruì la chiesa di San Vitale, dove ce n'era già una nel castello vecchio. Sulla strada per Bariano c'è ancora un cippo del 1758: segnava il confine tra Venezia e Milano.",
 "La gente la chiama «la Piccola Parigi»."],
 "Perché la Piccola Parigi?",[NAT,W('Masano')])
z('Vidalengo',CV,'Idalèngh','Sulla via Francesca',[
 "Il nome unisce quello di un Vitale e una desinenza germanica. Sta sull'antica via Francesca.",
 "È ricordato come parrocchia dal 1200. All'inizio del Seicento contava 145 parrocchiani."],
 "Dove passava la via Francesca?",[W('Vidalengo')])
z('Passarera','Capergnanica','Pasaréra','Il paese dei passeri',[
 "Il nome sembra venire proprio dai passeri. E c'è ancora un portico a passerera: nel muro si vedono le nicchie dove nidificavano.",
 "Nel 1861 era un comune di 471 abitanti. Dal 1869 è con Capergnanica."],
 "Chi ricorda come si prendevano i passeri?",[CAS('148'),PAS('18'),W('Passarera')],lg=['voce-passerere'])
z('Rancata',"Rivolta d'Adda",'','',[],"Da dove viene il nome Rancata?")
z('Credera',CD,'Credéra','Due comuni, un nome solo',[
 "Nel 1861 era un comune di 894 abitanti. Nel 1868 prese con sé Rovereto, e nel 1928 si unì a Rubbiano: così è nato Credera Rubbiano."],
 "Da dove viene il nome Credera?",[W('Credera')],p=[9.65606,45.30327])
z('Rovereto',CD,'Luvrìt','Il paese delle querce',[
 "Il nome viene dalla rovere, cioè dalla quercia: qui vuol dire la farnia, l'albero dei grandi boschi della pianura.",
 "Nel 1861 era un comune di 495 abitanti. Dal 1868 è con Credera."],
 "Dov'è la quercia più vecchia di Rovereto?",[CAS('145'),W('Rovereto (Credera Rubbiano)')],lg=['voce-farnia'])
z('Rubbiano',CD,'Rübià','',[
 "Nel 1807 finì nel comune di Casaletto Ceredano, nel 1816 tornò da solo. Dal 1928 è unito a Credera."],
 "Da dove viene il nome Rubbiano?",[W('Rubbiano (Credera Rubbiano)')])
z('Cascine San Carlo',CD,'','',[],"Chi ci ha vissuto, e che cosa si coltivava?")
z('Trezzolasco','Sergnano','Tresulasch','Un comune di 144 persone',[
 "Nel 1861 era un comune di 144 abitanti, al confine con la Bergamasca. Dal 1868 è con Sergnano."],
 "Quante famiglie ci vivono ancora?",[W('Trezzolasco')])
z('Vidolasco','Casale Cremasco-Vidolasco','Vidulasch','Un villaggio di tremila anni fa',[
 "A Montecchio c'era un villaggio dell'età del bronzo, verso il X secolo avanti Cristo. Gli scavi hanno trovato ossa di animali selvatici.",
 "Nel 960 una carta ricorda un bosco grande, la Barbadisca, e querceti verso Camisano.",
 "Dal 1934 è unito a Casale Cremasco."],
 "Qualcuno ricorda gli scavi di Montecchio?",[NAT,W('Casale Cremasco-Vidolasco'),W('Vidolasco')])
z('Bottaiano','Ricengo','Butaià','La villa e la sua cascina',[
 "Intorno a villa Obizza, del Seicento, è cresciuta un'intera cascina: prima la villa, poi le stalle e i portici.",
 "Nel 1184 un campo prendeva il nome da un cerro, una quercia che qui è rara.",
 "Era un comune, con 448 abitanti nel 1861. Dal 1869 è con Ricengo."],
 "Com'era lavorare alla Obizza?",[CAS('19'),NAT,W('Bottaiano')],p=[9.74072,45.4164])

slug=lambda s:re.sub('[^a-z]+','-',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).strip('-')
# frazioni dei 16 comuni cremaschi
z('Corte Madama','Castelleone','','Il feudo della duchessa',["La «madama» è Bianca Maria Visconti, moglie di Francesco Sforza: questa terra era sua personalmente. Per i mulini della Corte usò l'acqua della roggia Gaiazza, che viene giù da Salvirola.", "È stata comune a sé. La parrocchia è di San Martino."],"Dov'erano i mulini della duchessa?",[W('Castelleone'),dict(t='V. Ferrari, Toponomastica di Salvirola, 1998',u=B+'toponomastica/download/Salvirola_n_5.pdf')])
z('Regona','Castelleone',q='Che cosa si racconta di Regona?')
z('Cà Nove','Castelleone',q='Che cosa si racconta di Cà Nove?')
z('San Latino','Castelleone','','Una frazione, due comuni',["Una parte è di Castelleone, l'altra di Gombito. La chiesa è dell'Ottocento.", "Da queste parti passava una strada romana, tra Cremona e Milano."],"Da quale parte del confine abitavi, e cambiava qualcosa?",[W('Castelleone')])
z('Trecca','Gombito',q='Che cosa si racconta di Trecca?')
z('Vallotta','Castelleone',q='Che cosa si racconta di Vallotta?')
z('Fustagno','Castelleone',q='Che cosa si racconta di Fustagno?')
z('Vallotta di Sotto','Castelleone',q='Che cosa si racconta di Vallotta di Sotto?')
z('La Pellegra','Castelleone',q='Che cosa si racconta di La Pellegra?')
z('La Novella','Castelleone',q='Che cosa si racconta di La Novella?')
z('Le Valli','Castelleone','','Cascine intorno a Bressanoro',["Circa 220 persone, quasi tutte in cascina. La chiesa è Santa Maria in Bressanoro, quella rifatta nel Quattrocento per il frate Amedeo Menezes de Silva. In agosto c'è la sagra."],"Com'è la sagra delle Valli?",[W('Castelleone'),dict(t='Lombardia Beni Culturali, scheda LMD80-00046, Santa Maria Bressanoro',u='https://lombardiabeniculturali.it/architetture/schede-complete/LMD80-00046')])
z('Pradazzo','Castelleone',q='Che cosa si racconta di Pradazzo?')
z('Valseresino','Castelleone',q='Che cosa si racconta di Valseresino?')
z('Ripalta Vecchia','Madignano','Riólta','La riva vecchia',["Quando il Serio cambiò letto, le Ripalte si trovarono su due sponde: Nuova e Guerina da una parte, Vecchia e Arpina dall'altra. Nei documenti antichi questa si chiama semplicemente Rivolta, e il dialetto dice ancora Riólta.","La chiesa di Sant'Imerio fu rifondata nel 1041; quella di oggi fu rifatta tra il 1700 e il 1703. Ripalta Vecchia è stata comune fino al 1868, poi è passata a Madignano."],"Per andare all'altra Ripalta, da dove si attraversava il Serio?",[dict(t='V. Ferrari, Toponomastica di Madignano e Ripalta Vecchia, 1994',u='https://bibliotecadigitale.provincia.cremona.it/toponomastica/download/madignano_e_ripalta_vecchia_n_2.pdf'),dict(t='Wikipedia, Madignano (CC BY-SA)',u='https://it.wikipedia.org/wiki/Madignano')])
z("Ca' del Facco",'Salvirola',q="Che cosa si racconta di Ca' del Facco?")
z('Villacampagna','Soncino','','Sulla strada per Cremona',["Circa trecento persone. Paola Elisabetta Cerioli, nata a Soncino e fondatrice dell'Istituto della Sacra Famiglia, aprì qui una delle sue prime case.", "La chiesa è di San Bernardo, ma la festa è ai primi di maggio, per San Gottardo."],"Perché si festeggia San Gottardo, se la chiesa è di San Bernardo?",[W('Soncino'),SAG])
z('Isengo','Soncino','','Le tombe sotto il metanodotto',["Negli anni Novanta, scavando per posare i tubi del gas, vennero fuori pozzi e tombe fatte di tegole. Forse erano di un insediamento longobardo.", "Ci vivono un centinaio di persone. La chiesa è di San Bartolomeo."],"Qualcuno ha visto gli scavi degli anni Novanta?",[W('Soncino')])
z('Melotta','Casaletto di Sopra','La Melòta','Un naviglio in fondo a una gola',["Il naviglio scavato nel 1442 per Francesco Sforza qui taglia il pianalto e scorre in basso, tra rive ripide e boschi di farnie, olmi e carpini. Dal 1980 questo tratto è protetto.", "Sul pianalto un ponte a due file di archi, in parte crollato, scavalcava la valletta del naviglio per portare acqua ai campi di sopra. La tirava su una ruota, di una decina di metri. La ruota non c'è più.", "Anche la lontra se n'è andata, da più di mezzo secolo."],"Chi ha visto girare la ruota, o ne ha sentito parlare?",[W('Naviglio della Melotta'),W('Melotta'),W('Soncino'),dict(t='A. Dellera, Alla scoperta del Pianalto della Melotta, Cremaonline, 2016',u='https://www.cremaonline.it/rubriche/04-10-2016_Alla+scoperta+del+Pianalto+della+Melotta/')])
z('Gallignano','Soncino','','Qui si abitava prima che a Soncino',["Sta più in alto del resto del comune, all'asciutto quando in basso c'erano le paludi. Nei dintorni sono state trovate due ville romane e alcune fornaci, e c'è chi pensa che Soncino sia nato dopo.", "La chiesa è di Sant'Imerio. La sagra è in ottobre."],"Che cosa si raccontava in casa delle ville romane di Gallignano?",[W('Soncino'),SAG])
FOTO=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'foto_paesi.json')))
b=json.load(open(R+'/base.json'));P={n:p for n,p,_ in b['frazioni']}
# mancano su OpenStreetMap come frazioni, o sono appena oltre il contorno della mappa
for n,p,l in(('Bottaiano',[9.74072,45.4164],1),('Gaeta',[9.60516,45.36348],2)):
    if n not in P:b['frazioni'].append([n,p,l]);P[n]=p
b['frazioni'].sort();O=[]
com={c['n'] for c in json.load(open(R+'/comuni.json'))};voci={v['id'] for a in('voci','natura') for v in json.load(open(R+f'/{a}.json'))}
cal=json.load(open(R+'/calendario.json'))
for x in F:
    p=x.pop('p',None) or P[x.pop('da',x['n'])]
    assert x['c'] in com or x['c']=="Cassano d'Adda",x['c']
    assert all(l in voci for l in x.get('lg',[])),x
    assert bool(x['t'])==bool(x['f']),x['n']
    y=dict(id='frazione-'+slug(x['n']),k='fraz',p=p,**{k:v for k,v in x.items() if v})
    if x['n'] in FOTO:y['im']=[FOTO[x['n']]]
    O.append(y)
N={x['n'] for x in O}
assert not[n for n in P if n not in N and not n.startswith('Campisico')],'senza pagina'
# le sagre della frazione: nel calendario la zona è «Frazione, Comune»
for c in cal:
    c.pop('fz',None);z_=c.get('z','').split(',')[0].replace('Santuario di ','')
    y=next((x for x in O if x['n']==z_ and 'comune-'+slug(x['c']) in(c.get('co'),c.get('id'))),None)
    if y:c['fz']=y['id']
for n,d in(('base',b),('calendario',cal),('frazioni',sorted(O,key=lambda x:x['n']))):json.dump(d,open(R+f'/{n}.json','w'),ensure_ascii=False,**(dict(indent=0) if n=='calendario' else dict(separators=(',',':'))))
print(len(O),'frazioni,',sum(1 for x in O if x.get('t')),'con una storia,',sum(1 for c in cal if c.get('fz')),'sagre collegate; senza storia:',[x['n'] for x in O if not x.get('t')])
