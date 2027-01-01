# I dati

Coordinate sempre `[longitudine, latitudine]` in WGS84.

**`punti.json`**: elenco di fontanili (`k:"f"`), boschi (`"b"`), cascine (`"c"`), luoghi antichi (`"l"`).
`id`, `k`, `n` nome, `n2` altro nome, `t` tipo, `c` comune, `p` punto, `u` scheda di origine. I musei sono `"l"` con `t:"Museo"`; dove un luogo già presente ne ospita uno c'è `mu:1` e `mus`, il nome del museo. `ap:1` vuol dire posizione approssimata, `nv:1` apertura non verificata. Le posizioni dei musei vengono da Wikidata (CC0).
Fontanili: `st` stato nel censimento, `dr` data del rilievo, `acq` acqua, `al` come sale, `ve` vegetazione, `ac` accesso, `lo` località, `rg` roggia vicina, `ft`/`fa` collegamenti alle foto originali di testa e asta, che il sito non mostra, `solo` presente solo nella mappa di partenza.
Boschi: `ha` ettari, `g` poligono, `pr` da guardare per primo. Cascine e luoghi: `cat` è nel catalogo regionale, `da` datazione, `sc` conservazione, `us` uso.

**`rogge.json`**: `l` tracciato a più linee, `km`, `cc` comuni attraversati, `fu` funzione, `ge` gestore, `an` senza nome.

**`percorsi.json`**: `percorsi` (`k:"s"` a piedi, `"w"` in bici; `cu` chi lo cura, `w` pagina, `rf` sigla; `lic` fonte e licenza, mostrate nella scheda, se non è OpenStreetMap; `vf`, `vl`, `vc`, `vb` id di quello che si incontra, `vr` nomi delle rogge) e `piste`, le altre ciclabili disegnate in sottofondo.

**`base.json`**: perimetro, fiumi, strade, ferrovie, comuni, parchi, centri abitati.

**`pagine.json`**: i racconti, per id. `t` paragrafi, `f` fonti `{t,u}`, `im` immagini `{s file, t didascalia, a autore e licenza, u fonte, h 1 se d'epoca, d larghezza e altezza}`, file in `sito/i/`, `st` immagini d'epoca solo collegate, `cat` nome diverso nel catalogo regionale.

**`comuni.json`**, **`voci.json`**, **`calendario.json`**: pagine dei comuni, piatti e leggende, date. Li generano `strumenti/comuni.py` e `strumenti/voci.py`. Nel calendario le sagre hanno luogo, dedica e fonte `f`; `dc:1` vuol dire da confermare.

**`proverbi.json`**: i proverbi del vocabolario di Samarani (1852). `n` il dialetto come nel libro, `i` la traduzione alla lettera, `v` che cosa vuol dire, solo dove la traduzione non basta, `pg` la pagina, `nt` una nota dove serve, `g` il gruppo. Lo genera `strumenti/proverbi.py`.

**`frazioni.json`**: una pagina per frazione, `k:"fraz"`, campi come in `comuni.json`; `c` è il comune. Senza `t` la pagina dice che la storia manca e chiede di raccontarla. Lo genera `strumenti/frazioni_pagine.py`, che segna anche in `calendario.json` la frazione di ogni sagra (`fz`).

**`natura.json`**: piante, animali, pesci, parole, piatti e storie. Lo genera `strumenti/natura.py`. Campi come in `voci.json`, più `lat` nome latino, `d` dialetto, `q` domanda a chi legge, `lg` voci collegate (il legame vale nei due sensi), `m` mesi `[dal, al, che cosa]`, `fo` id dei fontanili dove il censimento ha segnato la pianta. Delle specie rare o protette non si scrive mai il luogo esatto.

**`natura_immagini.json`**: un'immagine per voce, `s t a u d` come in `pagine.json`; `ill:1` vuol dire illustrazione. Sono tavole antiche, con autore e fonte in `strumenti/tavole.json`; le prepara `strumenti/illustrazioni.py`.

**`fontanili2002.json`**: misure e piante comuni di 117 fontanili, rilevate tra il 1998 e il 2004 e pubblicate nel 2005, per id. Lo genera `strumenti/fontanili2002.py`. Abbinati per distanza e nome: sette hanno un nome diverso.

Pagine dei mesi: `#mese-1` … `#mese-12`, composte da `m` e dal calendario. Ordine per rigenerare: `fontanili2002.py`, `illustrazioni.py`, `comuni.py`, `voci.py`, `natura.py`, `frazioni_pagine.py`.

**`sito/54/`**: il 1954 a colori, solo per il confronto nelle pagine dei luoghi e dei comuni. Tessere webp da 512 px, `livello/colonna/riga`, livelli 13, 15 e 17. Le prepara `strumenti/tessere_1954.py`. Dal gennaio 2027 coprono anche i comuni fino all'Oglio: la carta non è più un rettangolo, e `strumenti/indice_1954.py` scrive in `C54` (`sito/app.js`) quali tessere ci sono e quali sono piene.

Gli script in `strumenti/archivio/` sono quelli con cui i dati sono stati costruiti: leggono fonti scaricate che non stanno nel repository, quindi servono da traccia e non si rilanciano così come sono.

Limiti noti: gli abbinamenti tra la mappa di partenza e il censimento sono per distanza e nome, qualche errore è possibile. "Rogge maggiori" vuol dire con un nome, non con più acqua. Il lato nord del perimetro è una linea provvisoria.

**I 16 comuni cremaschi oltre il Serio** sono entrati nel gennaio 2027. Le foto di un paese o di una frazione, quando non sono di un luogo della mappa, stanno in `strumenti/foto_paesi.json`. `strumenti/archivio/cremasco_costruisci.py` prepara le aggiunte, `strumenti/cremasco.py` le unisce ai dati. Fontanili, rogge, boschi, parchi e cascine vengono dai servizi della Regione Lombardia; strade, chiese, frazioni e altre acque da OpenStreetMap, letto attraverso Overture Maps (edizione 2026-12-16). Coprono anche la parte dei comuni già presenti che sta a est del Serio e che prima era senza acque. Percorsi: ci sono la ciclabile del Canale Vacchelli fino alle Tombe Morte, quella del Naviglio Civico a Genivolta e le ciclabili minori, da OpenStreetMap. Il 2027-01-01 sono entrati altri 11 percorsi e 5 sono stati allungati fino al nuovo confine: 13 da OpenStreetMap, 3 dal catasto dei sentieri della Regione Lombardia. Nessuno è stato verificato sul posto, e alcune ciclabili hanno interruzioni nel tracciato; la rete ciclabile regionale del 2026 non è usata, perché non se ne è trovata la licenza. Mancano: sentieri a piedi in molti comuni, santelle, mulini fuori dal catalogo, immagini di Camisano, Romanengo, Salvirola e Trigolo. Le rogge senza nome sotto i 250 metri non ci sono. `per` in `base.json` resta il contorno tra Adda e Serio. Un comune senza `t` ha la pagina da scrivere.

## Il disegno della mappa

I colori sono in `CARTA`, gli spessori in `LARGHI`, i livelli da cui una cosa compare in `DAL`, tutti in `sito/app.js`. I dati non dicono quanto è importante un'acqua: `rango` lo ricava dal nome e da quanto territorio attraversa. I nomi li sistema `disponi`, dal più importante al meno importante: se non c'è posto, il nome non si scrive. I segni dei tipi di Storia sono in `SEGNI`, nell'ordine dei sottofiltri; `raggio` decide da quale distanza compaiono.

**`campi/`**: campi, case e filari veri, divisi in riquadri (livello 13 delle mappe a tessere), letti solo col Disegno e solo da vicino. `indice.json` elenca i riquadri. In ogni riquadro: `p` prati, `s` seminativi, `a` altre colture, `c` case, `f` filari continui, `d` filari discontinui. I punti sono differenze successive, in unità di 0,000005 gradi, a partire da 9° est e 45° nord. Fonti della Regione Lombardia, CC BY 4.0, rielaborate: Database topografico (campi e case, rilievi dal 2006 al 2019: gli anni di ogni riquadro sono in `y`), DUSAF 8.0 (prati, seminativi e filari, 2024). Li genera `strumenti/campi.py`. I dati non distinguono un filare da una siepe. I campi che nel 2024 sono costruiti, a bosco o sott'acqua per la maggior parte non si disegnano; se ne resta coltivato un pezzo di almeno 1000 m², si disegna solo quello. Mancano quindi quasi tutti gli orti di casa: il DUSAF li conta dentro l'abitato. Restano separati da quelli di OpenStreetMap, che hanno un'altra licenza.

**`terreno.json`**: il fondo del Disegno, uguale da lontano e da vicino. `campi` è tutto il territorio, `altro` quello che non è né campo né abitato (boschi, rive, acque, cave, incolti, parchi e campi da golf oltre i 10 ettari), `abitato` paesi, cascine e capannoni: si disegnano in quest'ordine, uno sopra l'altro. Punti come in `campi/`. Le macchie sotto i 2 ettari sono unite a quello che hanno intorno. Fonte: Regione Lombardia, DUSAF 8.0 (2024), CC BY 4.0, rielaborato. Lo genera `strumenti/terreno.py`.

**`intorno.json`**: il territorio oltre il confine, per non lasciare la mappa nel vuoto: `campi` (tutto il fondo), `bosco`, `abitato`, `acqua`, senza nomi, a celle di 90 metri e senza le macchie piccole. Stessa fonte e stessa licenza. Lo genera `strumenti/intorno.py`.
