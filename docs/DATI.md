# I dati

Coordinate sempre `[longitudine, latitudine]` in WGS84.

**`punti.json`**: elenco di fontanili (`k:"f"`), boschi (`"b"`), cascine (`"c"`), luoghi antichi (`"l"`).
`id`, `k`, `n` nome, `n2` altro nome, `t` tipo, `c` comune, `p` punto, `u` scheda di origine.
Fontanili: `st` stato nel censimento, `dr` data del rilievo, `acq` acqua, `al` come sale, `ve` vegetazione, `ac` accesso, `lo` località, `rg` roggia vicina, `ft`/`fa` collegamenti alle foto originali di testa e asta, che il sito non mostra, `solo` presente solo nella mappa di partenza.
Boschi: `ha` ettari, `g` poligono, `pr` da guardare per primo. Cascine e luoghi: `cat` è nel catalogo regionale, `da` datazione, `sc` conservazione, `us` uso.

**`rogge.json`**: `l` tracciato a più linee, `km`, `cc` comuni attraversati, `fu` funzione, `ge` gestore, `an` senza nome.

**`percorsi.json`**: `percorsi` (`k:"s"` a piedi, `"w"` in bici; `cu` chi lo cura, `w` pagina, `rf` sigla; `vf`, `vl`, `vc`, `vb` id di quello che si incontra, `vr` nomi delle rogge) e `piste`, le altre ciclabili disegnate in sottofondo.

**`base.json`**: perimetro, fiumi, strade, ferrovie, comuni, parchi, centri abitati.

**`pagine.json`**: i racconti, per id. `t` paragrafi, `f` fonti `{t,u}`, `im` immagini `{s file, t didascalia, a autore e licenza, u fonte, h 1 se d'epoca, d larghezza e altezza}`, file in `sito/i/`, `st` immagini d'epoca solo collegate, `cat` nome diverso nel catalogo regionale.

**`comuni.json`**, **`voci.json`**, **`calendario.json`**: pagine dei comuni, piatti e leggende, date. Li generano `strumenti/comuni.py` e `strumenti/voci.py`. Nel calendario le sagre hanno luogo, dedica e fonte `f`; `dc:1` vuol dire da confermare.

**`proverbi.json`**: i proverbi del vocabolario di Samarani (1852). `n` il dialetto come nel libro, `i` la traduzione alla lettera, `v` che cosa vuol dire, solo dove la traduzione non basta, `pg` la pagina, `nt` una nota dove serve, `g` il gruppo. Lo genera `strumenti/proverbi.py`.

**`frazioni.json`**: una pagina per frazione, `k:"fraz"`, campi come in `comuni.json`; `c` è il comune. Senza `t` la pagina dice che la storia manca e chiede di raccontarla. Lo genera `strumenti/frazioni_pagine.py`, che segna anche in `calendario.json` la frazione di ogni sagra (`fz`).

**`natura.json`**: piante, animali, pesci, parole, piatti e storie. Lo genera `strumenti/natura.py`. Campi come in `voci.json`, più `lat` nome latino, `d` dialetto, `q` domanda a chi legge, `lg` voci collegate (il legame vale nei due sensi), `m` mesi `[dal, al, che cosa]`, `fo` id dei fontanili dove il censimento ha segnato la pianta. Delle specie rare o protette non si scrive mai il luogo esatto.

**`natura_immagini.json`**: un'immagine per voce, `s t a u d` come in `pagine.json`; `ill:1` vuol dire illustrazione. Sono tavole antiche, con autore e fonte in `strumenti/tavole.json`; le prepara `strumenti/illustrazioni.py`.

**`fontanili2002.json`**: misure e piante comuni di 117 fontanili, rilevate tra il 1998 e il 2004 e pubblicate nel 2005, per id. Lo genera `strumenti/fontanili2002.py`. Abbinati per distanza e nome: sette hanno un nome diverso.

Pagine dei mesi: `#mese-1` … `#mese-12`, composte da `m` e dal calendario. Ordine per rigenerare: `fontanili2002.py`, `illustrazioni.py`, `comuni.py`, `voci.py`, `natura.py`, `frazioni_pagine.py`.

**`sito/54/`**: il 1954 a colori, solo per il confronto nelle pagine dei luoghi e dei comuni. Tessere webp da 512 px, `livello/colonna/riga`, livelli 13, 15 e 17. Le prepara `strumenti/tessere_1954.py`.

Gli script in `strumenti/archivio/` sono quelli con cui i dati sono stati costruiti: leggono fonti scaricate che non stanno nel repository, quindi servono da traccia e non si rilanciano così come sono.

Limiti noti: gli abbinamenti tra la mappa di partenza e il censimento sono per distanza e nome, qualche errore è possibile. "Rogge maggiori" vuol dire con un nome, non con più acqua. Il lato nord del perimetro è una linea provvisoria.

## Il disegno della mappa

I colori sono in `CARTA`, gli spessori in `LARGHI`, i livelli da cui una cosa compare in `DAL`, tutti in `sito/app.js`. I dati non dicono quanto è importante un'acqua: `rango` lo ricava dal nome e da quanto territorio attraversa. I nomi li sistema `disponi`, dal più importante al meno importante: se non c'è posto, il nome non si scrive. Campi, filari e case non ci sono ancora nei dati e quindi non si disegnano. I segni dei tipi di Storia sono in `SEGNI`, nell'ordine dei sottofiltri; `raggio` decide da quale distanza compaiono.
