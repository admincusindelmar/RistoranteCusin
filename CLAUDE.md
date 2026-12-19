# Menù d'autunno 2026 di Cusin — cartella di lavoro

Qui si porta a termine la **carta d'autunno 2026 del ristorante Cusin** (Antignano, Livorno, dentro l'Hotel Rex). Il menù va stampato in casa e inserito nelle cartelle di legno del ristorante.

Il lavoro passa di mano il 09.10.2026. Fin qui lo ha seguito **Carmine Pellegrino**, consulente esterno amico del titolare, partendo dal semidefinitivo di **Noemi Granchi**, direttore di sala. Da ora lo continua Noemi con questa cartella. Il titolare è **Gioacchino Cusin**.

Chi lavora qui deve sapere tutto ciò che sapeva Carmine. Le decisioni e il loro perché sono in `DECISIONI.md`, i punti aperti in `STATO.md`: **leggerli entrambi prima di modificare il menù.**

## Cosa c'è
- `sorgenti/menu.html` — **il menù**: un solo file HTML da cui escono i PDF. Si modifica qui, mai i PDF.
- `sorgenti/cusin-monogramma-blu.png` — il monogramma usato nel menù.
- `genera.sh` — rigenera i due PDF in `pdf/` con Chrome headless. Serve la connessione, perché i caratteri arrivano da Google Fonts.
- `genera_cloud.py` — la stessa cosa nell'ambiente cloud di Claude Code, dove Chrome non scarica da solo i caratteri: `python3 genera_cloud.py`.
- `genera_a3.py` — genera il **menù A3** orizzontale, solo fronte e solo in italiano, leggendo piatti, prezzi e allergeni da `sorgenti/menu.html`: `python3 genera_a3.py`. L'A3 non si modifica a mano: si corregge `menu.html` e si rilanciano tutti e due gli script. `sorgenti/menu-a3.generato.html` lo riscrive lo script ogni volta.
- `genera_racconti_sala_grande.py` → `pdf/<Percorso>_racconto-sala-grande.pdf` — solo il racconto per la sala dei tre percorsi, a corpo grande, un foglio A4 ciascuno. Legge i `sorgenti/racconto-*.html` di `genera_racconti_degustazioni.py`: si rilancia dopo di lui.
- `genera_a3_cucina.py` → `pdf/Menu-Autunno-2026_A3_Cucina.pdf` — l'A3 per la cucina: tutti i piatti con ingredienti e allergeni, solo in italiano, senza prezzi, QR e servizi. Legge `sorgenti/menu.html` come l'A3 di sala: si rilancia dopo ogni modifica del menù.
- **Carta dei vini** (dal 06.12.2026), da `riferimenti/vini/2026-12-06_CartaVini2026-originale.pdf` (file Canva):
  - `genera_carta_vini_originale.py` → `pdf/Carta-dei-Vini-2026_Originale-aggiornata.pdf`: la grafica originale senza fondo grigio, con i vini nuovi su pagine nello stesso stile;
  - `genera_carta_vini.py` → `pdf/Carta-dei-Vini-2026_Proposta-Cusin.pdf`: la proposta nella grafica del menù.
  I prezzi mancanti sono in giallo nei dati degli script.
  Le sagome delle regioni (`sorgenti/vini-img/reg-*.png`) si rifanno con `python3 genera_sagome_regioni.py`: intere, senza isole, stessa superficie apparente.
- `genera_scheda_servizio.py` → `pdf/Scheda-servizio-tavoli.pdf` — la scheda di servizio compilabile (18.12.2026): tavoli per sala (interna 6, 5 (15); saletta 10, 11; esterna 1, 2, 3, 4 (14), 7, 8, 9); per il menù di terra e per quello di mare, persone separate e 4 portate; note; subtotali per sala e totale si calcolano da soli. Anche il numero del tavolo è un campo compilabile, già scritto con la disposizione di sempre. Dallo stesso script escono in `pdf/schede-servizio/` le varianti: terra e mare con la colonna «Totale persone» in fondo alla riga, e menù unico, ciascuna in quattro sequenze (4 portate, antipasto in più, primo in più, antipasto e primo in più).
- `genera_natale_terra.py` → `pdf/Menu-Natale-2026_Terra.pdf` e `pdf/png-eventi/Menu-Natale-2026_Terra.png` — il menù di Natale, proposta di terra (da `sorgenti/natale-terra.html`, stessa grafica di `sorgenti/natale.html`). Serve il modulo Python `playwright` (`pip install playwright`).
- `genera_piano_rilancio.py` → `pdf/Piano-rilancio-8-settimane.pdf` — piano di 8 settimane (21.12.2026–14.02.2027) per far tornare i clienti e trovarne di nuovi, con le cose da fare ogni settimana e le tabelle dei numeri da riempire (da `sorgenti/piano-rilancio-8-settimane.html`).
- **Social**: la linea grafica da seguire è in `comunicazione/LINEA-SOCIAL.md` (riferimento «Holo» del 7.12.2026 e Manuale di Marca v1 in `riferimenti/marchio/`).
- `sorgenti/qr-menu-lingue.png` — il QR code dell'A3, che porta a https://www.cusindelmar.it/it/menu/ (in blu Cusin, fondo trasparente). L'originale ricevuto è in `riferimenti/2026-10-14_QR-menu-originale.jpg`.
- `pdf/Menu-Autunno-2026_Stampa.pdf` — senza fondo, da stampare sulla carta avorio.
- `pdf/Menu-Autunno-2026_A3_Stampa.pdf` — il menù A3, senza fondo.
- `sorgenti/dolci-distillati.html` → `pdf/Dolci-Distillati_Stampa.pdf` — **la carta dei dolci e dei distillati** (dal 14.10.2026): due fogli A4 con la stessa grafica del menù, uno per faccia della tavoletta con molla in ottone (scelta il 15.10.2026). Si genera con `genera_cloud.py` insieme al menù. Margini provvisori: 32 mm in alto per la barra della tavoletta, 18 mm ai lati, 11 mm in basso.
- `genera_mockup.py` → `mockup/*.jpg` e `pdf/Mockup-supporti-dolci-distillati.pdf` — mockup realistici dei supporti proposti, con il legno vero delle foto delle cartelle e le pagine vere della carta dei dolci: `python3 genera_mockup.py`.
- `genera_mockup_sala.py` → `mockup/Sala_*.jpg` — la tavoletta scelta posata sui tavoli veri, nelle foto della sala (`riferimenti/sala/`), con la prospettiva ricavata da ogni foto: `python3 genera_mockup_sala.py`.
- `sorgenti/proposte-supporto.html` → `pdf/Proposte-supporto-dolci-distillati.pdf` — quattro proposte di supporto per la carta dei dolci e dei distillati (15.10.2026), da scegliere.
- Le versioni «Schermo» (avorio simulato) non si generano più dal 12.10.2026: se servono per guardarlo a video, si apre `menu.html?schermo` nel browser.
- `riferimenti/`:
  - `2026-10-08_Menu-Semidefinitivo-Noemi.pdf` — la versione di partenza;
  - `2026-10-08_Mail-Carmine-a-Noemi.txt` — la mail che spiega tutte le modifiche;
  - `cartelle/` — foto delle cartelle di legno;
  - `logo/` — il monogramma in blu, champagne e avorio;
  - `guidelines-tokens.json` — colori, caratteri e spaziature delle linee guida provvisorie di Cusin.
- `DECISIONI.md` — cosa è stato deciso e perché.
- `STATO.md` — cosa manca, cosa è già risolto, prossimi passi.

## Come si lavora
1. Si modifica `sorgenti/menu.html`.
2. Si lancia `./genera.sh`.
3. **Prima di consegnare si controllano le pagine.** Si rasterizza il PDF (per esempio con `pdftoppm -r 80 -png`) e si guardano le immagini. Le pagine devono essere **9** (copertina più 8) e **nessuna deve sbordare**: il piede «Cusin · Autunno 2026» deve vedersi in fondo a ogni pagina. Se un testo nuovo fa sbordare una pagina, si stringono le spaziature di quella pagina, mai i corpi del testo.
4. Ogni decisione nuova va scritta in `DECISIONI.md`. Ogni punto aperto risolto va tolto da `STATO.md`, e anche il suo giallo dal menù.

## Regole che non si toccano senza parlarne
- **I prezzi li decide Gioacchino** e si scrivono esattamente come li comunica, decimali compresi (18,80 accanto a 18 va bene). Non si arrotondano e non si uniformano. Le guidelines chiedono un formato solo, ma Carmine ha scelto di non toccare i prezzi: questa regola vale più di quella.
- **Allergeni**: si cambiano solo su conferma di cucina o sala, mai per deduzione. Ogni conferma si annota in fondo a `DECISIONI.md` con data e nome di chi l'ha data. Ogni piatto ha la riga «Allergeni/Allergens …», con i numeri della legenda di pagina 8.
- **Giallo** (classe `tbd`) = punto da verificare. Nel PDF finale di stampa non deve restarne nessuno.
- **Registro al «voi»** ovunque.
- **Nomi composti mai spezzati a fine riga**: *passion fruit*, *sedano rapa*, *melone invernale*, *olio extravergine d'oliva*, *18 minuti di cottura*, *Reg. UE 1169/2011*, *king prawn*, *sweet-potato crust*. Nel file sono chiusi in `<span class="nb">`. Ogni testo nuovo va trattato allo stesso modo.
- **Margini**: 40 mm a sinistra per le viti della cartella, 17 mm a destra, 11 mm in alto e in basso. Sono calcolati sulle cartelle vere: non si cambiano.
- **Stampa solo fronte**, su carta avorio martellata da 180–200 g, con la stampante a getto d'inchiostro interna. Le basi della stampa (spegnere il fondo simulato, grammatura, margini) sono note e già provate: non serve ripeterle.
- Il nome del ristorante è **Cusin**. Il vecchio nome non si usa nei testi del menù.
- **Fanno fede `sorgenti/menu.html` e questi file.** `riferimenti/guidelines-tokens.json` serve solo per i colori del tema «Carta». Le sue misure di testo sono quelle di partenza, poi ritoccate nel menù. Temi «Sera», sito e bottoni non riguardano il menù.

## Come fare le modifiche ricorrenti
- **Prezzo mancante**: `<div class="prezzo"><span class="tbd">—</span></div>` diventa `<div class="prezzo">16</div>`.
- **Allergeni confermati**: `<p class="all"><span class="tbd">Allergeni/Allergens …</span></p>` diventa `<p class="all">Allergeni/Allergens 3 · 10</p>`. Le tracce si scrivono `· tracce/traces 6 · 10`. Le diciture si aggiungono così: `<span class="dieta">Vegetariano/Vegetarian</span>`.
- **Allergeni dei contorni**: nella tabella `.tab` della pagina 8, dentro il `<i>` della voce, dopo l'inglese: `<span class="all-in">Allergeni/Allergens 1</span>`. Poi si toglie la riga gialla sotto i contorni.
- **Supplemento del pepe del Madagascar**: se si paga, il modello è quello delle salse in aggiunta della grigliata (pagina 7): una riga `+ …` con il prezzo nella colonna di destra. Se è incluso, si toglie solo il giallo.
- **Formato dell'acqua**: `<span class="unita tbd">formato?</span>` diventa `<span class="unita">75 cl</span>`.
- **Testo nuovo**: i nomi composti si chiudono in `<span class="nb">`.
