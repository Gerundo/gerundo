# Palette «lago», usata fino al 31/12/2026
Blu lago `#0c4458`, arancio `#e2590f` per pulsante principale e selezione, un colore per argomento.
Dal 31/12/2026 l'interfaccia è bianca, rossa e nera; mappe e legenda usano ancora i colori per argomento qui sotto.

## Variabili in `sito/stile.css`
```css
:root{color-scheme:light dark;--bg:light-dark(#fff,#0d1c22);--ink:light-dark(#10262e,#e8f1f2);--dim:light-dark(#4d636b,#a3b9bf);--line:light-dark(#d5dfe1,#2a4049);--soft:light-dark(#eef4f3,#16292f);--lago:#0c4458;--link:light-dark(#0b5f80,#74c3e2);
--comune:light-dark(#10262e,#e8f1f2);--acqua:light-dark(#0a67a8,#62b7ee);--natura:light-dark(#2b7440,#76c98d);--storia:light-dark(#a63c17,#f0906a);--percorsi:light-dark(#a85a00,#ffab54);--cucina:light-dark(#94274f,#f08bb0);--pesca:light-dark(#0a706c,#5cc8c0);--omb:0 2px 14px #0a1c2433;--alto:64px}
```

## Colori in `sito/app.js` (mappa disegnata, poi foto aerea)
```js
let C={};const colori=()=>{const s=document.documentElement.dataset.theme,d=s?s=="dark":matchMedia("(prefers-color-scheme:dark)").matches;C={d,terra:d?"#10242b":"#fbfcf6",bosco:d?"#28583a":"#a5cfae",fiume:d?"#3f97d1":"#2f8fce",rog:d?"#2f6f9b":"#7dbbe2",min:d?"#234c60":"#cbe1ea",str:d?"#38505a":"#e3dac3",com:d?"#36524f":"#c3cfcc",...Object.fromEntries(["comune","acqua","natura","storia","percorsi"].map(k=>[k,css(k)])),bg:css("bg")}};
const VIVI={acqua:"#5fc3ff",natura:"#7fe39a",storia:"#ff9c78",percorsi:"#ffb84d",rog:"#5fc3ff",min:"#9fdcff",bosco:"#7fe39a",terra:"#10242b"},K=()=>sat?{...C,...VIVI}:C;
```

## Disegno d'apertura di Scopri
Rogge `#6cc0dc`, senza nome `#2f7d97`, fiumi `#c9f0fb`. Contorno nel confronto 1954/2021 `#ffe14d`.
