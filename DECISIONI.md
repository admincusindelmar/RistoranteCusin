# Decisioni sul menù d'autunno 2026

Ogni voce dice cosa è stato deciso e perché. Rispetto al semidefinitivo di Noemi (`riferimenti/2026-10-08_Menu-Semidefinitivo-Noemi.pdf`) **piatti e prezzi non sono cambiati** (i prezzi sono stati poi aggiornati il 09.10.2026, vedi §5): il lavoro riguarda grafica, leggibilità, tono e alcune correzioni di testo, elencate al punto 4. La stessa spiegazione, scritta per Noemi, è in `riferimenti/2026-10-08_Mail-Carmine-a-Noemi.txt`.

## 1. Linee guida della Marca (provvisorie, v0.1 del 03.10.2026)
Valori completi in `riferimenti/guidelines-tokens.json`.
- **Colori**:
  - blu Cusin `#152B61` per il testo dei piatti;
  - champagne `#D6C6A5` **solo per filetti e decori**, mai per il testo: sull'avorio arriva a 1,5:1 e non si legge;
  - avorio `#F4EDE2` come fondo, che in stampa lo dà la carta;
  - grigio caldo scuro `#675E53` per traduzioni, allergeni e note (5,5:1 sull'avorio).
- **Caratteri**: Cormorant Garamond per titoli, nomi dei piatti e traduzioni; Montserrat per descrizioni, etichette e allergeni.
- **Logo**: il monogramma. Il nome si scrive «CUSIN» in Cormorant maiuscolo spaziato.
- **Perché si applicano già al menù**: è il primo stampato dopo le guidelines, e va nelle cartelle nuove che portano lo stesso monogramma.
- Le guidelines sono **provvisorie**. Se cambiano, il menù si adegua dalla stagione successiva.

## 2. Grafica
- **Via l'oro dai testi** (titoli di sezione, «il consiglio dello Chef»). A getto d'inchiostro l'oro diventa un ocra piatto, e sull'avorio si legge pochissimo.
- **Via le icone di sezione** (conchiglia, pesce, spiga, foglia) **e la scrittura a mano**. Erano un secondo linguaggio grafico accanto al monogramma, che ora è l'unico segno.
- **Monogramma in testa** a ogni pagina e **piede «Cusin · Autunno 2026»**, così la carta dice anche di che stagione è.
- **Copertina** (scelta di Carmine fra tre opzioni, 08.10.2026): il monogramma grande, la citazione di Wilde e «CUSIN» in fondo. Il piede della copertina porta solo «Autunno 2026», perché «Cusin» è già sopra: è voluto. Ha sostituito il disegno della terrazza, che non era coerente col tono del menù.
  - Il monogramma va **allineato all'incisione della cartella**: quando la si apre, il foglio compare dove stava la copertina di legno, e il segno deve restare al suo posto.
  - La posizione attuale è **provvisoria**. Le misure da prendere e la formula sono in `STATO.md`.
- **Citazione di Wilde**: l'attribuzione è stata verificata l'08.10.2026. Viene dalle memorie dell'amico Edgar Saltus (*Oscar Wilde: An Idler's Impression*, 1917), è la fonte riportata dai repertori e si può stampare con la firma di Wilde.
  - Nell'impaginato l'italiano sta in un blocco stretto, interlinea 34 px su corpo 35; subito sotto viene la traduzione, poi il filetto e il nome dell'autore.

## 3. Gerarchia e leggibilità
- **Quattro livelli per piatto**:
  1. nome del piatto, Cormorant 22 px, interlinea stretta;
  2. descrizione, Montserrat 12 px, interlinea ariosa (19 px);
  3. traduzione inglese in **Cormorant corsivo, stretta sotto l'italiano**, quasi senza interlinea: le due lingue si leggono come un blocco (richiesta di Carmine);
  4. allergeni in maiuscoletto piccolo e spaziato, **su una riga loro**, staccati dal blocco italiano-inglese. Solo nel crudo, dove le voci sono brevi, stanno sulla stessa riga della traduzione.
- **Tutte le traduzioni in corsivo**, comprese quelle delle etichette («ANTIPASTI *Starters*»), dei contorni, della legenda, delle note e del prezzo («*per person*»).
- **Il blu è dei piatti.** Note di servizio («servito per l'intero tavolo», «chiedete al nostro personale…») e testi legali sono in grigio, così non competono col menù.
- **Due livelli di etichetta.** Il sopratitolo della pagina («DEGUSTAZIONE», «LA CARTA») non ha filetto. Le etichette di sezione ce l'hanno: ai due lati nelle degustazioni, a seguire nelle pagine della carta.
- **Testata identica su tutte le pagine**: monogramma, sopratitolo e titolo cadono alla stessa altezza.
- **Montserrat per i testi piccoli**: sulla carta martellata un carattere senza grazie regge meglio dei corsivi sottili.
- **Nomi composti mai spezzati** (vedi `CLAUDE.md`). Descrizioni e traduzioni evitano le parole sole sull'ultima riga (`text-wrap: pretty`).
- È stata provata una variante «contrasto», con i nomi più grandi e le descrizioni più strette. **Carmine ha scelto la versione attuale.**

## 4. Tono e testi
- **Tutto al «voi».** La bozza mescolava «scegli», «provalo», «chiedi» con «girate pagina», «rivolgetevi». Il voi si rivolge al tavolo, ed è coerente con la copertina e con le note di servizio. Esempio: «Componete il vostro Crudo», «scegliete, abbinate, brindate».
- **Segnalazioni ridotte**: restano il **consiglio dello Chef**, uno per sezione (cappuccino di mazzancolle, paccheri, spigola alla griglia), e le diciture **Vegetariano/Vegetarian** e **Senza lattosio/Lactose free**. Con sei tipi diversi nessuna spiccava.
  - «Ricetta di famiglia» è passata nella descrizione del fritto.
  - «Tradizione toscana» è uscita come segnalazione. Il piatto si chiama ancora «Tagliata toscana», com'è d'uso, e la descrizione dice «Tagliata di manzo alla toscana», così non promette un manzo di origine toscana.
  - «Novità di stagione» è uscita, perché in una carta stagionale è nuovo quasi tutto.
- **L'etichetta «Pre-dessert» è diventata «Per finire»**, perché la portata chiude il menù e non precede un dolce. Il piatto resta «La nostra piccola pasticceria».
- **Allergeni e diciture bilingui**: «Allergeni/Allergens», «tracce/traces».
- **Pasta Benedetto Cavalieri**: accanto al nome dei tre piatti c'è l'etichetta «18 minuti di cottura · *18 min cooking time*», per evitare disservizi (richiesta di Carmine). La nota in fondo alla pagina dei primi presenta solo la pasta.
- **Correzioni**:
  - «olio extravergine d'oliva» invece di «olio EVO»;
  - in inglese «Dentex steak» (il trancio non è un filetto) e «cavolo nero (Tuscan kale)»;
  - il sottotitolo dei secondi copre anche tagliata e cacciucco.
- **Risolti con Carmine l'08.10.2026**:
  - «Calasole» significa tramonto e resta senza spiegazione;
  - «Uovo Livornese» si scrive con le iniziali maiuscole;
  - i prodotti sono tutti freschi, quindi niente asterisco per i congelati;
  - i dolci li presenta la sala, e c'è una riga che lo dice nella pagina dei contorni;
  - coperto e servizio dolce sono «a persona», il servizio tappo «a bottiglia».

## 4b. Menù A3 (09.10.2026)
- **A3 orizzontale, solo fronte, solo in italiano**, con la grafica del menù A4: un solo carattere (Cormorant), testo in blu, champagne solo per filetti e decori, monogramma blu in testa, piede «Cusin · Autunno 2026».
- Dal vecchio A3 (`menu/A3_DEFINITIVO_Menu_Cusin_2026.pdf`) restano **il QR code** del menù nelle altre lingue, in alto a destra, e **le degustazioni in una fascia in alto**, una accanto all'altra. Sotto c'è la carta in cinque colonne bilanciate.
- Il QR è ricolorato in blu Cusin con il fondo trasparente, e il suo testo è al «voi»: «Il menù nella vostra lingua».
- Nelle degustazioni, se la descrizione comincia già col nome del piatto si scrive solo la descrizione; altrimenti si scrivono nome e descrizione.
- Gli allergeni sono solo numeri, accanto alla descrizione; la legenda e le note di legge stanno nel piede, insieme al servizio.
- Il testo viene da `sorgenti/menu.html`, quindi A4 e A3 dicono sempre le stesse cose.
- **Nuovo antipasto** (09.10.2026, richiesta del ristorante): «Antipasto toscano», prosciutto crudo toscano e pecorini, 18. È in fondo agli antipasti, nel menù A4 e nell'A3.
- **Variante «Montserrat»** (12.10.2026, richiesta del ristorante): stessi testi, ma descrizioni, allergeni, note, etichette e prezzi in Montserrat come nella proposta di Carmine; nomi, titoli e traduzioni restano in Cormorant. Si ottiene con `?montserrat` in `menu.html` e nell'A3, e i due script producono anche `pdf/Menu-Autunno-2026_Montserrat_*.pdf` e `pdf/Menu-Autunno-2026_A3_Montserrat_*.pdf`. È una prova da confrontare: la versione normale resta quella tutta in Cormorant. **13.10.2026: il ristorante ha scelto la versione in Cormorant**; la variante Montserrat è stata tolta da `menu.html`, dagli script e da `pdf/`.

## 5. Conferme ricevute dopo il passaggio
Una riga per conferma: data · chi l'ha data · cosa. Esempio: «10.10.2026 · Chef · maionese al melone invernale: 3 · 10».

- 09.10.2026 · Noemi, prezzi aggiornati la sera dell'08.10.2026 · **prezzi**. Mancanti, ora inseriti: cappuccino di mazzancolle 17,80; sfera di verza 16,40; calamaro e tarassaco 17,90; tagliolini al pepe e limone 17,80; risotto al Calasole 18,40; risotto al dentice 19,30; ravioli e crema di zucca 16,80. Cambiati: spaghetto alle vongole 19,70 → 19,30; spigola alla griglia 24 → 24,30; grigliata di mare 42 → 42,60; scaloppata di tonno 25 → 25,80; cacciucco vegetale 24 → 22,70. Invariati: mare caldo 18,80, paccheri 24,80, spaghetto al pomodoro 15, fritto 21, tagliata 25, salse 5.

- 09.10.2026 · Chef (ricette in `riferimenti/2026-10-09_Ricette-Chef_menu_ottobre_2026.docx` e risposte riferite in chat) · **allergeni**:
  - nido con Uovo Livornese: il nido è di kataifi → 1 · 2 · 3 · 9;
  - perla di mazzancolle e sfera di verza non sono impanate → 2 · 9 e 7 · 9 · 10;
  - cacciucco vegetale: brodo senza sedano → 1;
  - maionesi all'arancia e kiwi e lime: solo uovo → 3; maionesi al melone invernale e all'ostrica: latte senza lattosio → 7 e 7 · 14;
  - grigliata: aggiunto 3 per la salsa all'arancia inclusa; il pesce (4) resta perché a volte c'è il trancio di tonno;
  - mare caldo: niente pesce → 2 · 9 · 14;
  - tagliata toscana: nessun allergene;
  - contorni: verdure al forno miste (zucchina, finocchio, pomodoro, sedano rapa, carota) → 9; patate arrosto in teglia da sole e insalate fatte al momento → nessuno; patatine fritte nello stesso olio del fritto → tracce 2 · 4 · 14;
  - sedano (9): resta su tutti i piatti dove era segnato, perché lo Chef a volte usa il brodo;
  - il Vegetop non contiene soia.
- 09.10.2026 · Chef · gnocchi al Calasole con uovo (3), tagliolini di pasta all'uovo (3), sugo di pomodoro su base di verdure con sedano (9): erano già segnati, nessuna modifica. **Raviolo e ravioli**: uovo, latte senza lattosio e tracce di soia, sesamo e senape → 1 · 3 · 7 · 9 · tracce 6 · 10 · 11.
- 09.10.2026 · Chef · **piccola pasticceria**: biscotto di frolla (glutine, uova, burro senza lattosio), cioccolato fondente al 70% senza lattosio, con lecitina di soia (conferma successiva dello stesso giorno) → 1 · 3 · 6 · 7 · 12. Il 7 resta perché anche il burro senza lattosio è un derivato del latte; il 12 (marmellata di vino) era già segnato.
- 09.10.2026 · Chef · **salse della grigliata**, tutte con latte senza lattosio, olio di girasole e sale, senza uova: basilico → 7; ostrica → 7 · 14; tartufo (con pepe) → 7. La grigliata, con basilico e arancia incluse, diventa 2 · 3 · 4 · 7 · 14.
- 09.10.2026 · Chef · **pepe del Madagascar**: non si paga a parte, la riga resta senza supplemento. **Acqua in vetro**: 70 cl.
- 09.10.2026 · Chef · calamaro: la verdura è **bietola a coste rosse**, non tarassaco. Il piatto si chiama ora «Calamaro e bietola» (Primo Fiore e carta).

## 6. Modifiche del 09.10.2026 (richieste dal ristorante)
- **Copertina**: il sigillo è alto 80 mm e largo 35 mm. Il bordo alto sta a 100 mm dal bordo superiore del foglio, il bordo destro a 80 mm dal bordo destro, quindi l'asse è a 112,5 mm da sinistra. La citazione scende sotto il sigillo ed è 2 punti più piccola (da 35 a 32,3 px). Citazione, traduzione, firma e «CUSIN» sono centrati sull'asse del sigillo (112,5 mm), non sul centro dell'area di testo (116,5 mm), perché il sigillo non sta al centro dell'area di testo.
- **Un solo carattere in tutto il menù**: Cormorant Garamond anche per descrizioni, allergeni, note, prezzi ed etichette. Montserrat non si usa più, e questo supera il punto 3 «Montserrat per i testi piccoli». I corpi sono stati ricalcolati, perché Cormorant è più piccolo a parità di corpo: descrizione 15,5 px, allergeni 13,5 px, prezzi 17,5 px. Le cifre sono allineate (lining).
- **Nome del piatto** un punto più piccolo: da 22 a 20,7 px.
- **Allergeni e diciture non più in maiuscolo**: «Allergeni/Allergens 2 · 9», «Vegetariano/Vegetarian». Le etichette di sezione restano maiuscole e spaziate.
- **Testi**:
  - Stella di Mare: «Sfera di mazzancolle» diventa **«Perla di mazzancolle»**, con «ripiena di sedano rapa, crema di castagne e zenzero» (senza passion fruit e lime);
  - Stella di Mare: seppia «su fondo bruno di cipolla dorata in due consistenze»;
  - Stella di Mare: gnocchi al Calasole «Gnocchi di riso, calamari, totani, seppie e tartufo»;
  - Stella di Mare: piccola pasticceria «Cioccolatini fondenti ripieni di marmellata di vino e crema di melone invernale e biscotto ai fichi»;
  - Vegetariana di Mare e carta: cacciucco vegetale «Brodo di alga kombu, funghi, pomodoro, cipollotto, melone invernale e cavolo nero con cialda di pane croccante»;
  - Primo Fiore: «(il nostro pepe di semi di papaya)» tra parentesi;
  - Primo Fiore e carta: calamaro e tarassaco, «cotto a bassa temperatura» diventa **«Calamaro CBT»** nella descrizione. Il nome del piatto resta (correzione del 09.10.2026). In inglese resta «Slow-cooked squid»;
  - Primo Fiore e carta: tagliolini «artigianali al pepe con limone candito, mazzancolle e funghi porcini»;
  - paccheri farciti, raviolo e ravioli: «ricotta (senza lattosio)», tra parentesi.
- 09.10.2026 · ristorante (risposta in chat) · **antipasto toscano**: prosciutto crudo toscano e pecorini, senza pane, crostini, miele o confetture → 7.
- 10.10.2026 · Chef · calamaro: non è bietola ma **barbabietola a coste rosse** (le foglie della barbabietola). Il piatto si chiama ora «Calamaro e barbabietola», nel Primo Fiore e alla carta; in inglese «red-stemmed beet greens». Allergeni invariati.
- 12.10.2026 · ristorante (correzioni in chat) · **tagliata toscana**: tolta la riga degli allergeni (non ne ha). **Calamaro e barbabietola**: «CBT» non era intuitivo, la descrizione torna «Calamaro cotto a bassa temperatura su barbabietola a coste rosse…», nel Primo Fiore e alla carta. **Mare caldo**: niente più crema alle ostriche; ora «Insalata di mare caldo con citronette di limone e olio extravergine d'oliva, finocchio alla curcuma, sedano e crema di arancia e carote», senza pesce → 2 · 9 · 14 (mazzancolle e calamari dalla ricetta dello Chef, sedano). «Olio EVO» resta scritto per esteso come deciso al punto 4.
- 13.10.2026 · ristorante · **antipasti alla carta**: il calamaro e barbabietola esce dalla carta e al suo posto entra la **seppia e cipolla dorata** della Stella di Mare (stessa descrizione e stessi allergeni, 9 · 14), al prezzo del calamaro, 17,90. Nel Primo Fiore il calamaro resta.
- 14.10.2026 · ristorante · **QR code dell'A3**: sostituito con quello nuovo, che porta a https://www.cusindelmar.it/it/menu/. È ridisegnato modulo per modulo dall'immagine ricevuta (in `riferimenti/`), in blu Cusin con fondo trasparente, ed è verificato leggendolo dal PDF. Il riquadro è passato da 19 a 22 mm, perché il nuovo file ha più margine bianco attorno al codice: il codice stampato resta grande come prima.

## 7. Carta dei dolci e dei distillati (14.10.2026)
- Richiesta del ristorante: rifare la carta dei dolci e quella dei distillati e amari (foto in `riferimenti/2026-10-14_Carta-*-attuale.jpg`) con la grafica del menù, e proporre un supporto unico.
- **Due fogli A4**, uno per i dolci e uno per distillati e amari, stampati su un lato solo come il menù. Stessa grafica: Cormorant, blu Cusin, champagne per i filetti, monogramma blu in testa, prezzi senza simbolo dell'euro.
- **Dolci**: la frase d'apertura è al «voi» («riportarvi»). Le icone senza lattosio e senza glutine sono diventate le diciture del menù («Senza lattosio», «Senza glutine»), lette così dalla foto: due diciture su tiramisù, panna cotta, mousse e cheesecake, solo «Senza lattosio» su goloso cioccolato e lampone e sorbetto. Ogni dolce ha l'abbinamento consigliato con il suo prezzo. Prezzi interi (8, 10) come nel menù.
- **Distillati**: trascritti dalla foto, con le grafie corrette dei nomi: Gewürztraminer, Île de la Réunion, Millonario, Mount Gay, Malecón, Selección, Viognier (nell'abbinamento della panna cotta), Vieille Réserve. Le grappe di Luigi Francoli hanno il sottotitolo senza «grappa di», perché stanno già sotto «Grappe». «Amari» è diventato «Amari e liquori», perché comprende gin, vermouth e limoncello.
- **Supporto**: la prima proposta, una tavoletta con manico a due facce, non ha convinto e l'ho tolta. Ora ci sono quattro proposte in `pdf/Proposte-supporto-dolci-distillati.pdf`:
  - A, consigliata: cartella in cuoio blu Cusin a libro, con monogramma impresso a secco e fogli negli angolini;
  - B: una terza cartella in legno, A5;
  - C: un leggio da tavolo per i dolci e il carrello dei distillati;
  - D: una tavoletta con molla in ottone.
  Il 15.10.2026 sono stati fatti i mockup realistici delle quattro proposte (`mockup/`, `pdf/Mockup-supporti-dolci-distillati.pdf`). Sono immagini ricostruite al computer: legno, ottone e strisce vengono dalle foto delle cartelle vere, il cuoio è simulato.
  **15.10.2026, scelta del ristorante: la D, a doppia faccia.** Una tavoletta in legno scuro con una molla in ottone su ogni faccia: davanti il foglio dei dolci, dietro quello dei distillati. Mockup: `mockup/D_tavoletta-due-facce.jpg`, `D_tavoletta-fronte-dolci.jpg`, `D_tavoletta-retro-distillati.jpg`. I 32 mm liberi in alto nei fogli vanno bene anche per la molla, che copre circa i primi 15 mm del foglio.
  Alla scelta si correggono i margini dei fogli: i 32 mm in alto servivano solo alla barra della tavoletta.
- 15.10.2026 · ristorante · **carta dei dolci**:
  - la citazione è quella vera di Proust (*La prigioniera*): «Il solo vero viaggio non sarebbe andare verso nuovi paesaggi, ma avere altri occhi». Quella della vecchia carta non risulta fra le sue frasi;
  - le diciture «Senza lattosio» e «Senza glutine» dicono che il dolce è così, non che ne esiste una variante; per questo il testo d'apertura ora dice «e molti sono senza glutine e senza lattosio» invece di «con varianti…»;
  - Passito Ansonica a 8 anche fra i vini liquorosi, come nell'abbinamento.
- 15.10.2026 · ristorante · **menù chiuso**. A4 e A3 sono definitivi. La frase della pagina 8 «I dolci del giorno ve li presenterà il nostro personale» resta com'è, anche con la carta dei dolci.
- 15.10.2026 · ristorante · **mockup sui tavoli veri**: la tavoletta a doppia faccia è stata posata sulle foto della sala (`mockup/Sala_*.jpg`, con un dettaglio ingrandito per ciascuna). La foto dell'aragosta non è stata usata: il tavolo è piccolo e il piatto occupa tutto lo spazio, una tavoletta A4 non ci sta senza finire sul piatto o fuori dal tavolo.
- 20.10.2026 · ristorante · **Primo Fiore, solo nella PNG** (`pdf/png-pagine/Menu-Autunno-2026_04_Primo-Fiore.png` e lo zip): il secondo è «Trancio di pesce con verdure all'isolana e crema di sedano rapa», senza allergeni; il prezzo è 50 € con acqua e una bottiglia di vino ogni quattro persone compresi, al posto dell'abbinamento al calice. **`sorgenti/menu.html` e i PDF non sono cambiati** e dicono ancora spigola in crosta a 45 €: se le PNG vengono rigenerate dal PDF, questa modifica va rifatta.
- 20.10.2026 · ristorante · nella PNG del Primo Fiore a 50 € sono tolte tutte le righe degli allergeni, su richiesta. Nuova pagina **Buffet Evento** (`pdf/png-eventi/Buffet-Evento.png`), con l'impaginazione delle degustazioni: nove piatti con la traduzione inglese, 40 € a persona con l'acqua compresa, senza allergeni su richiesta. Esiste solo come PNG.
- 26.10.2026 · ristorante · **menù dell'Ultimo dell'Anno**: rifatto con la grafica del menù d'autunno in `sorgenti/ultimo-anno.html` → `pdf/Menu-Ultimo-dell-Anno-2026_BOZZA.pdf`, dalla bozza dei primi giorni (`menu/genera_menu.py`, dati ULTIMO). È una **bozza**: in giallo la composizione della catalana, il dolce e tutti gli allergeni, che non sono mai stati confermati dalla cucina. Prezzo 100 € a persona, come nella bozza.
- 27.10.2026 · ristorante · **menù della serata «L'uva nel piatto»** (venerdì 30 ottobre): `sorgenti/uva-nel-piatto.html` → `pdf/Menu-Uva-nel-piatto-2026-10-30.pdf`, impaginato come le degustazioni, dai testi del messaggio WhatsApp. Ogni portata ha il suo vino de La Fralluca (Bauci con gli antipasti, Isyrose con i primi, Pitis con il secondo); 60 € a persona; senza allergeni, su richiesta.

- 07.11.2026 · ristorante · **correzioni al Stella di Mare** (pagina 2), dopo la chiusura del menù:
  - gli gnocchi non sono più di farina di riso ma gnocchi normali: «Gnocchi, calamari, totani, seppie e tartufo», allergeni **1** · 3 · 9 · 14 (aggiunto il glutine);
  - il «Nido con Uovo Livornese» non c'è più. Al suo posto c'è **«Scampo e pera»**: scampo scottato con brunoise di pere e colatura di fichi, allergene 2 (crostacei). **Confermato dal ristorante il 07.11.2026**: il nido non c'è più e la colatura di fichi non contiene solfiti, quindi resta solo il 2.
  Rigenerati A4, A3, la PNG della pagina e lo zip; la sola pagina è in `pdf/Menu-Autunno-2026_Stella-di-Mare.pdf`.
- 07.11.2026 · ristorante · **Ultimo dell'Anno** (`sorgenti/ultimo-anno.html`, ancora bozza):
  - Scampo e mandarino: granella di mandorle salate al posto della crema;
  - Risotto allo Champagne: senza finocchi;
  - Catalana: mezzo astice, due mazzancolle e uno scampo, con frutta e verdura;
  - dolce: «Dolce di fine anno», a sorpresa, non specificato.
  In giallo restano solo gli allergeni, mai confermati dalla cucina.
- 07.11.2026 · ristorante · **Ultimo dell'Anno senza allergeni**, su richiesta: tolte tutte le righe. Senza più gialli, il menù è definitivo: `pdf/Menu-Ultimo-dell-Anno-2026.pdf` (il file «_BOZZA» è stato tolto).
- 07.11.2026 · ristorante · **Ultimo dell'Anno solo in italiano**, su richiesta: tolte tutte le traduzioni inglesi (piatti, sezioni, sottotitolo, prezzo e note). Con meno testo la pagina usa l'impaginazione normale delle degustazioni (senza la classe `lunga`), più ariosa e centrata.
- 07.11.2026 · ristorante · **Ultimo dell'Anno senza la riga del vino** («Chiedete al nostro personale l'abbinamento al calice…»), su richiesta. Tolta anche dalla descrizione per il sito. Rigenerati PDF e PNG.
- 07.11.2026 · ristorante · **menù di Natale** (25 dicembre): rifatto dalla locandina con la grafica del menù, in `sorgenti/natale.html` → `pdf/Menu-Natale-2026.pdf` e `pdf/png-eventi/Menu-Natale-2026.png`. Solo in italiano e senza allergeni, come l'Ultimo dell'Anno. Correzioni: tolto lo sformatino di caviale; bottoncini alla spigola (non al cefalo); paccheri con scampi e mela verde (non al King Alaska). «Mazzara» corretto in «Mazara». 75 € a persona, acqua compresa. Testi per il sito in `comunicazione/2026-12-25_natale/testi-sito.md`.
- 07.11.2026 · ristorante · il menù di Natale è un **pranzo**: sottotitolo «Pranzo di Natale · 25 dicembre 2026», aggiornati anche i testi per il sito.
- 07.11.2026 · ristorante · **serata «Le castagne col pesce»** (venerdì 27 novembre): `sorgenti/castagne-col-pesce.html` → `pdf/Menu-Castagne-col-pesce-2026-11-27.pdf` e `pdf/png-eventi/Menu-Castagne-col-pesce-2026-11-27.png`. Ha l'impaginazione delle serate a tema, ma solo in italiano e senza allergeni, come le feste. 60 € a persona con vini e acqua compresi. I tre rosati (Dea e Particolare di Tenuta Buonamico, Levii dell'Azienda Agricola Levii) sono elencati insieme sotto «Nel bicchiere», senza abbinarli alle portate. «Miele di castagne» è scritto «miele di castagno», il nome corretto del miele. Testi per sito, mail e WhatsApp in `comunicazione/2026-11-27_castagne-col-pesce/`. L'invio unico di Natale e San Silvestro è spostato al 28 novembre.
- 07.11.2026 · ristorante · **«Le castagne col pesce», vini**: al posto dei tre rosati con i nomi (Dea, Particolare, Levii) si scrive solo **«Selezione di rosati»**, nel menù e in tutti i testi (sito, mail, WhatsApp, landing). Dalla landing è tolta la sezione «Le cantine».
- 07.11.2026 · ristorante · «Le castagne col pesce»: confermati **ore 20.15** e **pagamento al tavolo senza caparra**. Orario e pagamento aggiunti ai testi per sito, mail e WhatsApp (nella landing c'erano già).
- 07.11.2026 · ristorante · **55 posti** è il numero fisso delle serate a tema: si scrive senza chiedere conferma ogni volta.
- 15.11.2026 · ristorante · **nuova carta dei dolci** (`sorgenti/dolci-distillati.html`, pagina 1):
  - Panna cotta al ponce (senza lattosio) 8;
  - Cheesecake New York (senza lattosio e senza glutine) 10;
  - Mousse al latte con caramello salato (senza lattosio) 10;
  - Goloso cioccolato e lampone (cioccolato fondente al 70% e coulis di lampone con biscotto al cacao; senza lattosio, con glutine) 10;
  - Tiramisù (senza lattosio e senza glutine) 8;
  - Selezione di formaggi 16.

  Tolti il sorbetto e i dolci precedenti. Prezzi e abbinamenti ripresi dai dolci che avevano lo stesso posto: Viognier, Ansonica e Aleatico Passito, Vermouth Rosso e Rosato, tutti a 8. Sono indicati come «Vino dolce in abbinamento, al calice». I formaggi non hanno abbinamento. Tolte le righe gialle degli allergeni: restano le diciture senza lattosio e senza glutine, e la nota invita a rivolgersi al personale. Testo d'apertura: «quasi tutti sono senza lattosio, alcuni anche senza glutine».
- 15.11.2026 · ristorante · abbinamento ai formaggi: **Coteaux de l'Aubance, Domaine Dittière**, al calice a 8. È un vino dolce della Loira, da uve Chenin. Spaziature della pagina dei dolci leggermente strette perché la nota non toccasse l'ultima riga; corpi del testo invariati.
- 15.11.2026 · ristorante · **distillati sospesi**: la carta non è finita. La pagina è commentata in `sorgenti/dolci-distillati.html` (non cancellata) e `pdf/Dolci-Distillati_Stampa.pdf` ha solo la pagina dei dolci.
- 15.11.2026 · ristorante · **foglio «Abbinamento alle degustazioni»**: `sorgenti/abbinamenti-degustazioni.html` → `pdf/Abbinamento-degustazioni_Stampa.pdf`. Ha la grafica e i margini del menù, solo in italiano e senza prezzi. Tre sezioni:
  - La Toscana: Bauci, Dea Rosa, Vermentino di Campo al Noce;
  - Bevi bene: Müller Thurgau di Cantina Terlano, Conte della Vipera di Marchesi Antinori, Sauvignon di Tenuta J. Hofstätter;
  - Le bolle: Extra Brut Trento DOC di Levii, Etna Rosato di Le Chiuse, Satèn Franciacorta di Freccianera.

  Nomi scritti nella grafia dei produttori: «Dea Rosa» (il nome del rosato di Buonamico), «Conte della Vipera», «Cantina Terlano», «Hofstätter», «Trento DOC».
- 30.11.2026 · ristorante · **percorso degustazione, tre esperienze**: «Il filo rosso», «Approdo» (consigliata) e «Fuoco lento», con il racconto per la sala piatto per piatto. `sorgenti/percorso-tre-esperienze.html` → `pdf/Percorso-degustazione_Tre-esperienze.pdf`. Il gin del tonno è di produzione Cusin, con ginepro, rosmarino, agrumi, timo limonato, cardamomo, coriandolo, origano e basilico. Provenienze confermate: tonno dalla Sicilia o dalle isole, capperi toscani. La «tortilla» è in realtà una sfoglia croccante tirata a mano: lega il primo piatto al raviolino.
- 30.11.2026 · ristorante · la sfoglia croccante del primo piatto è di **Timilia** (grano duro antico siciliano), non di farina 00. Aggiunta al menù e ai racconti del percorso.
- 30.11.2026 · ristorante · **seconda degustazione, tre esperienze**: «Porto franco» (consigliata), «Il calore» e «Si apre, si chiude». Ognuna è valutata con i due secondi possibili: A spigola a portafoglio, B pesce alla mediterranea in salsa rossa. `sorgenti/percorso-2-tre-esperienze.html` → `pdf/Percorso-degustazione-2_Tre-esperienze.pdf`. Consiglio: «Porto franco» con il secondo B. Confermati: pecorino toscano, tartufo nero, e il secondo è spigola in tutte e due le versioni.
- 02.12.2026 · ristorante · **degustazioni definitive** (`genera_racconti_degustazioni.py` → `sorgenti/racconto-*.html` → `pdf/Approdo-di-mare_definitivo.pdf` e `pdf/Porto-franco_definitivo.pdf`):
  - **Porto franco**: secondo scelto, la spigola alla mediterranea in salsa rossa con capperi e olive.
  - **Approdo di mare**, menù nuovo:
    1. gambero rosso di Mazara, sfoglia salata di Timilia, olio al basilico, maionese agli agrumi;
    2. tonno caramellato al miele, rum, mirtilli, scorza di limone e gel al mandarino (non più gin e capperi);
    3. seppia su fondo bruno di cipolla e cipolla croccante;
    4. cappellino di sfoglia al cavolo nero, ripieno di pescato e mascarpone senza lattosio, nel burro alla nocciola;
    5. risotto al gambero rosso con burro al caffè;
    6. ricciola laccata al burro agli aromi toscani, rosa di patate, crumble di guanciale;
    7. semifreddo di barbabietola con cremoso di riso all'erborinato.

    I tre burri sono di produzione Cusin e diventano un filo del racconto. Il gin non c'è più, quindi è tolto dal racconto.
- 02.12.2026 · ristorante · **menù da stampare di «Approdo di mare» e «Porto franco»** (`genera_menu_degustazioni.py` → `sorgenti/menu-degustazioni-inverno.html` → `pdf/Menu-Approdo-Porto-franco_Stampa.pdf`). Grafica e margini delle degustazioni del menù, con italiano, inglese e allergeni.
  - **Allergeni dedotti dagli ingredienti**, su richiesta del ristorante, con il sedano (9) in ogni piatto. Da far confermare alla cucina: uova nella pasta fresca e nel semifreddo, senape nella maionese, farina nella cipolla croccante, solfiti in rum e risotto, se il «burro alla nocciola» contiene nocciole (8).
  - **Prezzi in giallo**, da decidere.
- 02.12.2026 · ristorante · **allergeni di Approdo di mare e Porto franco, conferme**:
  - niente senape nella maionese;
  - la cipolla croccante non è infarinata;
  - il burro è aromatizzato alle nocciole, quindi l'8 resta;
  - niente uova nel semifreddo;
  - ci sono i solfiti: aggiunto il 12 al tonno (rum) e al risotto.

  Ancora da confermare: le uova nella sfoglia del cappellino e nel tagliolino.
- 02.12.2026 · ristorante · la salsa rossa della spigola è una salsa di pomodoro: in inglese «tomato sauce».
- 02.12.2026 · ristorante · **Vegetariana di Mare, tre esperienze**: «Livorno senza pesce» (consigliata, dalla torta di ceci al cacciucco), «L'orto del mare» e «Sapore di mare». Partono dal menù in `sorgenti/menu.html`. `sorgenti/percorso-vegetariana-tre-esperienze.html` → `pdf/Vegetariana-di-Mare_Tre-esperienze.pdf`.
- 02.12.2026 · ristorante · scelta per la Vegetariana di Mare: **«Livorno senza pesce»**, menù invariato. Racconto definitivo in `pdf/Livorno-senza-pesce_definitivo.pdf` (da `genera_racconti_degustazioni.py`).
- 02.12.2026 · ristorante · **cambio delle degustazioni**:
  - «Approdo di mare» prende il posto di Stella di Mare;
  - «Porto franco» prende il posto di Primo Fiore;
  - la Vegetariana di Mare resta.

  Dal racconto della vegetariana è tolto il riferimento a Stella di Mare. Il menù A4/A3 (`sorgenti/menu.html`) contiene ancora le degustazioni vecchie: va aggiornato quando Approdo e Porto franco avranno prezzi e allergeni confermati.
- 02.12.2026 · ristorante · **modifiche alla carta** (`sorgenti/menu.html`, A4 e A3):
  - **Antipasti**:
    - la sfera di verza diventa **Cannolo di verza**, anche nella Vegetariana di Mare;
    - tolto il Cappuccino di mazzancolle, che era il consiglio dello Chef: la pagina degli antipasti ora non ha un consiglio dello Chef;
    - nuovi: **Polpo al cioccolato bianco** con foglie di barbabietola rossa scottate, crema di barbabietola, patata e olive taggiasche, a **22**; **Medaglioni di mazzancolle** in pastella leggera di farina di riso, su maionese agli agrumi, a **17**;
    - la seppia resta.
  - **Primi**:
    - Spaghetto alle **vongole Blumar** a **24**;
    - i Tagliolini al pepe e limone diventano **Tagliolini al pepe e tartufo** (mazzancolle e tartufo nero), sempre 17,80; cambiati anche in Primo Fiore;
    - tolto il Risotto al dentice, al suo posto il **Risotto al gambero rosso** con il nostro burro al caffè, a **23**.
  - **Secondi**: nuovo **Baccalà in dolceforte** con cioccolato fondente, uvetta, pinoli e cipolla rossa caramellata, **prezzo in giallo**, da decidere.
  - **Allergeni** dei piatti nuovi dedotti dagli ingredienti, con il sedano in ogni piatto, da far confermare alla cucina: polpo 7 · 9 · 14; medaglioni 2 · 3 · 9; risotto 2 · 7 · 9 · 12; baccalà 4 · 9. I pinoli non rientrano nella frutta a guscio del Reg. UE 1169/2011.
  - **A3**: per far stare i piatti nuovi sono stati ridotti gli spazi tra i piatti e tra le sezioni (`genera_a3.py`), corpi invariati.
- 02.12.2026 · ristorante · **nel menù A4 e A3 le degustazioni sono ora Approdo di mare (pagina 1, al posto di Stella di Mare) e Porto franco (pagina 3, al posto di Primo Fiore)**; la Vegetariana di Mare resta. Pagine prese da `genera_menu_degustazioni.py`.
  - **Prezzi in giallo**: li comunica il ristorante più avanti.
  - Nel tagliolino di Porto franco c'è il 3 (uova), come nei tagliolini della carta.
  - **A3**: la colonna di Approdo è più larga (1.75fr 1.1fr .85fr) e gli spazi del riquadro delle degustazioni sono ridotti, corpi invariati.
  - Le PNG delle pagine (`pdf/png-pagine/`) non sono ancora rifatte.
- 02.12.2026 · ristorante · la degustazione vegetariana si chiama **«Livorno senza pesce»** (prima Vegetariana di Mare), con il sottotitolo «La degustazione vegetariana: dalla torta di ceci al cacciucco» / «Our vegetarian tasting menu: from chickpea torta to cacciucco». Cambiata nel menù A4 e A3 e nel racconto per la sala.
- 02.12.2026 · ristorante · **prezzi e modifiche**:
  - **Degustazioni**:
    - Approdo di mare **65**;
    - Livorno senza pesce invariata (45);
    - **Porto franco 45**: tolto il butterfly di baccalà, aggiunta la **Cheesecake New York** come dolce finale (allergeni 3 · 7 dedotti, da confermare). Racconto per la sala aggiornato: senza il baccalà, il viaggio va dalle spezie a Livorno e finisce a New York, un'altra città di porto.
  - **Primi**: Tagliolini al pepe e tartufo **20**; Risotto al Calasole **20**.
  - **Crudo**:
    - Ostrica del Doge **7,70**; Gambero rosso crudo **6,80**;
    - tolte le maionesi da aggiungere (melone invernale, ostrica) e il passo 3 dei calici (Franciacorta, Champagne);
    - sottotitolo ora «scegliete e abbinate».
  - **Secondi**: Baccalà in dolceforte **24**; **Il gran fritto di mare della Zia 27**; Cacciucco vegetale **23,80**.
  - **Servizio tappo 20** a bottiglia.
  - Nel menù non resta nessun giallo.
- 02.12.2026 · ristorante · conferme: nella sfoglia del cappellino (Approdo di mare) ci sono le **uova**, quindi allergeni 1 · 3 · 4 · 7 · 8 · 9. La Cheesecake New York è senza lattosio: resta il 7, perché senza lattosio non vuol dire senza proteine del latte, come per la ricotta senza lattosio dei ravioli.
- 02.12.2026 · **grafica delle pagine**:
  - **Approdo di mare** sbordava di circa 7 mm sotto il margine basso, con il piede a 831 pt invece di 811: ridotte le spaziature della pagina (`.deg.lunga`), corpi invariati. Ora tutte le 9 pagine hanno il piede a 811 pt.
  - **Crudo**: tolta la classe `densa` e aumentati gli spazi, perché senza maionesi extra e calici la pagina era vuota in fondo.
  - **A3**: rimesse le spaziature originali tra piatti e sezioni, perché ora c'è posto (colonna più alta 133 mm su 143).
- 02.12.2026 · ristorante · al posto di «Il menù degustazione è servito per l'intero tavolo», una formula più cortese: **«Vi consigliamo di condividere il percorso con tutto il tavolo · Best enjoyed by the whole table»**, in tutte e tre le degustazioni. Nell'A3: «Vi consigliamo di condividere i percorsi degustazione con tutto il tavolo».
- 02.12.2026 · ristorante · frase definitiva delle degustazioni: **«Il percorso dà il meglio di sé quando lo vive tutto il tavolo · Best enjoyed by the whole table»**. Nell'A3: «I percorsi degustazione danno il meglio di sé quando li vive tutto il tavolo».
- 02.12.2026 · ristorante · **«Percorso» al posto di «Degustazione»**, dopo un confronto con i nomi usati dai ristoranti stellati:
  - etichetta sopra il nome: «Percorso · Tasting journey»;
  - fascia dell'A3: «I Percorsi»;
  - sottotitolo vegetariano: «Il percorso vegetariano: dalla torta di ceci al cacciucco» / «Our vegetarian tasting journey»;
  - frase finale: «L'esperienza dà il meglio di sé quando la vive tutto il tavolo» (A3: «Ogni esperienza dà il meglio di sé…»);
  - nei fogli per la sala: «Il percorso · versione definitiva».
- 03.12.2026 · versione semplice dei tre percorsi, una pagina ciascuno, con i prezzi: `sorgenti/percorsi-semplici.html` → `pdf/Percorso_Approdo-di-mare.pdf`, `pdf/Percorso_Livorno-senza-pesce.pdf`, `pdf/Percorso_Porto-franco.pdf`. Stesse pagine del menù, ma con margini uguali ai lati (24 mm), perché non vanno nella cartella.
- 04.12.2026 · `pdf/Menu-Approdo-Porto-franco_Stampa.pdf` ora è preso direttamente dalle pagine 2 e 4 del menù A4 (margini della cartella), non più dal file a parte.
- 04.12.2026 · `pdf/Menu-Autunno-2026_Carta-e-Livorno-senza-pesce.pdf`: estratto dal menù A4 senza copertina, Approdo di mare, Porto franco e contorni. Restano Livorno senza pesce, antipasti, crudo, primi, secondi (5 pagine, con i numeri di pagina del menù completo).
- 04.12.2026 · ristorante · **A3 per la cucina** (`genera_a3_cucina.py` → `pdf/Menu-Autunno-2026_A3_Cucina.pdf`): tutti i piatti dei tre percorsi e della carta, con ingredienti, allergeni e diciture, solo in italiano. Senza prezzi, QR code e servizi. In fondo c'è la legenda degli allergeni. I piatti senza allergeni indicati (tagliata, patate arrosto, insalate) riportano «nessuno indicato». Il corpo del testo si adatta da solo al foglio (ora 11,4 pt di base, nomi dei piatti a circa 14 pt).
- 06.12.2026 · ristorante · **carta dei vini**, dal file Canva ricevuto. Due versioni:
  - **Originale aggiornata** (`genera_carta_vini_originale.py`): stesso file con il fondo grigio tolto, 17 pagine, numerazione e indice rifatti. Pagine nuove nello stesso stile, costruite con intestazioni, bandiere e sagome delle regioni prese dalle pagine originali:
    - Bianchi · Trentino Alto Adige (Cantina Terlano) e Lombardia (Ca' Brusade);
    - Le mezze bottiglie (Vivi, Etichetta Bianca, Gewürztraminer Hofstätter; Karmis 37,5 copiato anche qui);
    - Le bollicine · Lombardia (4 Freccianera).

    Il Sancerre è aggiunto in fondo alla pagina della Francia.
  - **Proposta Cusin** (`genera_carta_vini.py`): grafica del menù, bandiere, regioni sotto il paese, nomi corretti, il segno «novità», la sezione mezze bottiglie, il Dr. Fischer spostato in Germania.
  - **Conferme del ristorante**: Vorberg 2024; mezze bottiglie Buonamico; Freccianera 25 è Blanc de Blancs; Freccianera Brut Nature è Chardonnay e Pinot nero.
  - **Vitigni** verificati in `riferimenti/vini/2026-12-06_vini-da-aggiungere_ricerca.md`.
  - **Prezzi dei vini nuovi in giallo**, da comunicare.
- 06.12.2026 · ristorante · **carta dei vini, seconda versione**:
  - **Originale aggiornata**:
    - il Karmis 37,5 cl è tolto dai bianchi della Sardegna (le voci sotto salgono) e resta solo nelle mezze bottiglie;
    - nomi corretti anche nel file Canva: Viognier, Gewürztraminer, Müller, Hofstätter, Crémant, Cuvée, Dom Pérignon, Château, Rosé, Vieilles Vignes, Krug «Grande Cuvée Brut», Boulard-Bauquaire. I testi corretti sono riscritti nello stesso carattere e nella stessa posizione;
    - nel PDF non resta testo nascosto.
  - **Proposta Cusin, grafica nuova** (la prima non piaceva): stile da carta dei vini classica, con titolo in corsivo e colore per tipologia (oro bianchi, rosa rosati, champagne bollicine, bordeaux rossi). Ogni vino ha nome e prezzo uniti dai puntini, i vitigni in corsivo, poi denominazione e cantina, e il carattere del vino in maiuscoletto colorato. Un filetto colorato segna le novità. Sull'indice c'è una nota «Come leggere la carta».
- 06.12.2026 · ristorante · **proposta della carta dei vini, terza grafica** (nessun puntino). Riprende la struttura della carta originale:
  - in alto la bottiglia colorata, il titolo spaziato, il filetto e la bandiera a gagliardetto;
  - per ogni regione la sua sagoma colorata;
  - per ogni vino tre righe (nome, vitigni e denominazione, gusto), con il prezzo a destra e il filetto verticale.

  Colori, carattere, margini (40/17 mm) e piede sono quelli del menù d'autunno: blu Cusin, filetti champagne, monogramma sull'indice. Sagome, bottiglia, bicchieri e bandiere sono presi dal file Canva (`sorgenti/vini-img/`). Per la Germania non c'era una bandiera: c'è un gagliardetto disegnato. L'impaginazione si calcola da sola (19 pagine).
- 06.12.2026 · proposta della carta dei vini: le sagome delle regioni sono ritagliate di nuovo, con margine attorno e taglio automatico sul disegno (nessuna è tagliata), e messe tutte nello stesso riquadro (46×42 pt). Spaziature più strette: da 19 a 16 pagine.
- 07.12.2026 · ristorante · **linea grafica dei social**: si segue il riferimento «Holo» scelto da Gioacchino, per caroselli, post, storie e tutto il resto. Le regole sono in `comunicazione/LINEA-SOCIAL.md`. Post e storia dell'Immacolata (8 dicembre, aperti a pranzo) rifatti così, con la foto `riferimenti/sala/sala-7.jpg` tagliata per togliere il segnatavolo con il vecchio logo.

## 7.12.2026 · Foto dei piatti e carosello
- Le foto dei piatti mandate da Gioacchino il 7.12 sono in `riferimenti/piatti/`; le versioni corrette (bianco del piatto, luce, contrasto e saturazione leggeri, senza bruciare i bianchi) in `comunicazione/foto-piatti/corrette/`, con lo script `correggi_foto.py`.
- Post e storia dell'8 dicembre usano ora il polpo al cioccolato bianco al posto della vecchia foto con l'aragosta, che non è in carta.
- Carosello del pranzo dell'8 dicembre in linea Holo: polpo (carta), mazzancolle (Porto franco), tonno (Approdo di mare). Il primo titolo era «Il mare d'inverno»: è stato tolto perché sembrava un percorso a tema, che non c'è (Gioacchino, 7.12.2026). A pranzo si servono la carta e i percorsi. Si usano solo piatti riconosciuti con certezza; le altre foto aspettano il nome del piatto.

## 7.12.2026 · Carosello del pranzo di Natale
- Carosello in linea Holo (`comunicazione/2026-12-25_natale/carosello-*.png`): copertina con la foto della terrazza, tre slide avorio con il menù, chiusura blu. Niente foto di piatti perché non ce ne sono ancora di quelli di Natale; niente prezzo nelle immagini.
- Didascalia riscritta senza emoji e con 5 hashtag, un solo invito («Prenota ora»), come chiede il Manuale.

## 8.12.2026 · Pranzo del weekend, creatività a rotazione
- Quattro creatività in linea Holo (`comunicazione/pranzo-weekend/`), senza date, da far uscire a rotazione ogni mercoledì: terrazza, polpo, mazzancolle, tipografica su avorio. Ciascuna in 4:5 e 9:16, con testi per Instagram, Facebook e inserzione.
- A pranzo nel weekend si servono la carta e i percorsi (Gioacchino, 7.12.2026).
- 8.12.2026: aggiunte le creatività 5 (cannolo di verza) e 6 (medaglioni di mazzancolle) dalle foto del giorno, corrette con bilanciamento del bianco pieno (luce calda da cucina) e strette sul piatto con una leggera vignettatura. Riconoscimento dei piatti da confermare con la sala.

## 8.12.2026 · Foglio «I nostri consigli · Un percorso vino o bollicine»
- `sorgenti/percorso-vino.html` → `pdf/Percorso-vino-bollicine_Stampa.pdf`, con la grafica e i margini del menù. Stessi vini del foglio «Abbinamento alle degustazioni», con i prezzi del percorso dati da Gioacchino: La Toscana 20, Bevi bene 30, Le bolle 30.
- Nomi nella grafia dei produttori, come nel foglio degli abbinamenti: «Dea Rosa» (scritto «Dea rosè» nella richiesta), «Conte della Vipera» (scritto «Conte alla vipera»), Müller Thurgau di Cantina Terlano, Etna Rosato di Le Chiuse.

## 8.12.2026 · Carta dei vini: modifiche di Gioacchino e sagome delle regioni
- Tolti: Vivia (bianchi Toscana), i due Maso Furli (bianchi Trentino Alto Adige), Bellussì (bollicine rosate, con la regione Veneto), Paul Goerg (Champagne).
- Prezzi: Cantina Terlano (nome ufficiale italiano; in tedesco Kellerei Terlan) Terlaner 30, Chardonnay 27, Gewürztraminer 30, Müller Thurgau 24, Pinot Grigio 27, Kreuth 38, Vorberg 49, Winkl 34; Ca' Brusade 22; Chenin da 38 a 28; Sancerre 40; tutte le mezze bottiglie 16; Freccianera Satèn 46, Extra Brut 40, Brut Nature 54, 25 Blanc de Blancs 32.
- The Petit: 53, e c'è anche il Rosé a 53. Gusto al palato del Rosé: agrumato, fresco e con note floreali (Gioacchino, 8.12.2026).
- Sagome delle regioni: quelle del file Canva erano tagliate già all'origine (Toscana, Sardegna, Veneto, Puglia...). Ora le regioni italiane si ridisegnano intere dai confini di @svg-maps/italy 2.0.0 (CC BY 4.0, `riferimenti/vini/mappe/`) con `genera_sagome_regioni.py`; Francia, California e Nuova Zelanda restano quelle di prima.
- Niente isole nelle sagome (Gioacchino): resta solo la terra principale (niente Elba, niente Corsica); per la Nuova Zelanda le due isole maggiori.
- Tutte le sagome hanno la stessa superficie apparente (non lo stesso riquadro), così Liguria e Puglia non sembrano più piccole. Nel file «originale» le sagome Canva sono cancellate e sostituite con queste.
- Proposta: bottiglie e sagome sono PNG già colorati, non maschere CSS (nel PDF di Chrome le maschere lasciavano una linea sottile sotto l'immagine); la linea dell'intestazione passa dietro la bottiglia.
- Proposta, bandiere (8.12.2026): tutte sullo stesso modello di Canva (asta, pieghe, punta). Francia, Nuova Zelanda e California erano già così; Italia e Germania sono ricavate dalla francese con `python3 genera_sagome_regioni.py --bandiere` (prima la tedesca era disegnata a parte e l'italiana aveva un'asta diversa).
- Proposta, intestazione: la linea è un filetto di 0,75 pt a 48 pt dal bordo alto, uguale su tutte le pagine; parte da dietro la bottiglia e finisce sull'asta della bandiera, che è centrata sulla linea. I titoli lunghi (Le bollicine rosate) hanno spaziatura ridotta per non toccare la bandiera.
- Proposta, «Mosella»: aggiunta la sagoma della Germania (world-atlas 2.0.2, Natural Earth 1:50m, `python3 genera_sagome_regioni.py --germania`), come la Francia per Borgogna e Loira.
- Proposta, linee dei prezzi (8.12.2026): filetto di 0,75 pt; tutte le bandiere (in testa e accanto alle regioni) sono centrate sull'asse delle linee, e ogni tratto di linea si ferma 5 pt prima e dopo una bandiera, senza passarci sopra.
- Proposta: tolta la scritta «novità» dai vini aggiunti (Gioacchino).
- Proposta: «Le Bollicine selezionate Cusin» ha il prezzo sulla stessa riga del nome (le voci senza descrizione non lo abbassano più) e parte più in basso, staccata dalla punta della bandiera.

## 8.12.2026 · Carta dei vini, proposta: ordine per stile e vini da spingere
- Solo nella proposta (la versione originale resta nell'ordine di Canva). I vini non sono più in ordine di prezzo: dentro ogni regione vanno per stile, dal più leggero al più strutturato (fresco e sapido → minerale → morbido e rotondo → strutturato e persistente), così i prezzi risultano mescolati e il cliente sceglie per gusto.
- In ogni gruppo di stile vengono prima i vini da spingere; la bottiglia più cara della regione chiude il suo gruppo (fa da riferimento senza aprire la lista).
- Vini da spingere (Gioacchino): Chiuse Etna Rosato, i due Crémant d'Alsace di Charles Baur, i vini di Campo al Noce, le bollicine Levii, Sal Do, Kim Crawford.
- Anche le regioni: prima l'Italia, poi l'estero; dentro ciascuno, prima le regioni con vini da spingere (Sicilia sale al secondo posto nelle bollicine rosate, Nuova Zelanda e California passano davanti a Mosella e Francia nei bianchi).
- Le regole sono in `riordina()` e `da_spingere()` in `genera_carta_vini.py`: per cambiare i vini da spingere si modifica `da_spingere()`.
- 8.12.2026: tolti Tormaresca (con la regione Puglia) ed Elibaria (Sardegna) da entrambe le carte. La proposta scende a 15 pagine.

## 14.12.2026 · Proposte di menù di prova (Ghiotta, 50 Special, Mi garba)
- Dai tre file Word di Gioacchino: `sorgenti/proposte-prova-2026-12.html` → `pdf/Proposte-menu-prova_Stampa.pdf` (tre pagine) e un PDF per ciascuno (`pdf/Proposta-*_prova.pdf`). Grafica e margini dei percorsi del menù, solo italiano, senza allergeni: sono prove.
- Refusi corretti: «Carpacci odi» → Carpaccio di, «Mazzara» → Mazara, «Amouse bouche 3» → Tre amuse-bouche, «Ostrica Doge» → Ostrica del Doge; voci generiche («Benvenuto», «Pre dessert», «Dolce») scritte come «Il benvenuto della cucina», «Il pre-dessert della cucina», «Il dolce della cucina».

## 16.12.2026 · Gift card per Angela Adorni (regalo di Sara Guacci)
- `sorgenti/gift-card-adorni.html` → `pdf/Gift-card_Angela-Adorni.pdf` (formato DL 210 × 99 mm, fronte e retro: entra con la lettera piegata in tre in una busta DL) e `sorgenti/lettera-gift-adorni.html` → `pdf/Lettera-gift-card_Angela-Adorni.pdf` (A4). Si rifanno con il render di Chrome come gli altri file; per una gift card nuova si copiano i due HTML e si cambiano nomi, valore e date.
- Gift card in linea Holo, come il carosello gift card: foto della terrazza senza piatti che sfuma nel blu. Niente rosa (Gioacchino): niente cielo al tramonto e niente sfumatura tra foto e blu (sopra i toni caldi diventava rosa). Gioacchino ha scartato anche il ritaglio di sala-2: le foto della sala sono tutte della stessa inquadratura e al tramonto, l'unica di giorno ha un piatto. Il 16.12 Gioacchino ha mandato le foto dei piatti di Approdo di mare (cappellino al cavolo nero, risotto al gambero rosso, tonno; in `riferimenti/piatti/`): sul fronte c'è il cappellino al cavolo nero (verde, nessun tono rosa), a taglio netto con filetto champagne, monogramma sul blu. La gift card da 130 € per due è Approdo di mare (65 a persona): lo dicono la card («Approdo di mare per due persone») e la lettera. Il monogramma sta sul blu, non sulla foto, dove non si vedeva. Fronte: «La gift card di Cusin», «Una sera da fissare.», cena per due persone, valore 130 €. Retro: dedica e condizioni.
- Validità (Gioacchino, 16.12.2026): fino al 28 febbraio 2027, escluso il 14 febbraio (San Valentino). Il resto dal carosello gift card: coperto e acqua compresi, vini e altre bevande a parte. Niente invito a telefonare: si prenota indicando la gift card a nome della destinataria. Da verificare con la pagina gift card del sito, che da qui non si apre.
- Lettera firmata «Gioacchino Cusin e tutta la squadra di Cusin», al «voi».
- 16.12.2026: foto della sfoglia con gambero rosso (probabile primo piatto di Approdo di mare, «Gambero rosso e Timilia»: da confermare) in `riferimenti/piatti/2026-12-16_gambero-rosso-sfoglia-*.jpg`, corrette in `comunicazione/foto-piatti/corrette/`. Gift card Adorni approvata da Gioacchino.
- 16.12.2026, più tardi: sul fronte della gift card Adorni il cappellino è sostituito dalla foto nuova della terrazza di giorno (`riferimenti/foto-2026-12-16/sala/terrazza-giorno-sole.jpg` → `sorgenti/gift-img/terrazza-giorno.jpg`): mare blu, cielo azzurro, nessun piatto, come chiesto all'inizio. Ritagliata sopra il tavolo in primo piano, che ha il vecchio segnatavolo con l'ammonite; sugli altri tavoli i segnatavolo sono di spalle e non mostrano il logo. Le foto e i video del 16.12 sono catalogati in `riferimenti/foto-2026-12-16/INDICE.md`.

## 23.12.2026 · Gift card da 120 € regalata da Laura Paolini
- `sorgenti/gift-card-paolini.html` → `pdf/Gift-card_Laura-Paolini.pdf` (DL fronte e retro, come quella di Angela Adorni) e `sorgenti/lettera-gift-paolini.html` → `pdf/Lettera-gift-card_Laura-Paolini.pdf`.
- La ricevono Massimiliano Paolini e Bruna Orlandini (nomi dati da Gioacchino il 23.12.2026): sulla card e nella lettera. Niente percorso degustazione: valore 120 €, senza «due persone» né «coperto e acqua compresi».
- Validità come la card Adorni: fino al 28 febbraio 2027, escluso il 14 febbraio (da confermare per questa).

## 23.12.2026 · Carta dei dolci
- Tolti la panna cotta al ponce e la mousse al latte con caramello salato. Al loro posto: **Meringotto** (base di pastafrolla, crema pasticcera e meringa; latte e burro senza lattosio, uova, zucchero) e **Cuore di mela** (tarte tatin di mela con frutta a guscio e cioccolato bianco; mele, burro senza lattosio, panna vegetale, zucchero, miele, colla di pesce, frutta a guscio, farina di riso, cioccolato bianco senza lattosio, tuorli). Tutti e due «Senza lattosio» (Gioacchino).
- Prezzi e vini come i dolci che sostituiscono (Gioacchino): Meringotto 8 con Viognier Passito, Cuore di mela 10 con Aleatico Passito. Descrizioni accorciate come gli altri dolci: «Pastafrolla, crema pasticcera e meringa», «Tarte tatin di mela e cioccolato bianco».
- Spaziature della pagina strette (fra i dolci 3,2 mm, citazione e filetto più vicini) perché le due descrizioni nuove facevano sbordare il piede.

## 24.12.2026 · Gift card Approdo di mare per due, da Gregorio, Federica e Gabriele
- `sorgenti/gift-card-gregorio-federica-gabriele.html` → `pdf/Gift-card_Approdo_Gregorio-Federica-Gabriele.pdf`: come la card Adorni (DL fronte e retro, terrazza di giorno, «Approdo di mare per due persone», valore 130 €, coperto e acqua compresi, vini a parte, valida fino al 28 febbraio 2027 escluso il 14 febbraio). Nome di chi la riceve su una riga vuota, da scrivere a mano. Lettera A4 con lo spazio per il nome: `sorgenti/lettera-gift-gregorio-federica-gabriele.html` → `pdf/Lettera-gift-card_Approdo_Gregorio-Federica-Gabriele.pdf`.

## 26.12.2026 · Standard di base dello staff
- Gioacchino ha dato il documento di Carmine sul lavoro sulla Marca come regole da tenere sempre in considerazione. Le regole operative sono in `riferimenti/marchio/LINEE-GUIDA-STAFF.md`, richiamate in testa a CLAUDE.md; il documento originale non è in cartella perché contiene dati riservati.

## 26.12.2026 · La gift card diventa la lettera
- Gioacchino: la gift card è la lettera, un file solo, senza prezzo. `sorgenti/gift-lettera-modificabile.html` + `genera_gift_lettera.py` → `pdf/Gift-card_Lettera-compilabile.pdf`: A4, fascia blu con monogramma champagne, «La gift card di Cusin», «Una sera da fissare.»; campi compilabili `data`, `chi_riceve`, `chi_regala`, `valida_fino_al` (carattere Times, l'unico con grazie disponibile nei campi PDF).
- Formule neutre, che vanno bene con uno o più nomi: «Per …,» e «… una sera da Cusin, ad Antignano, con l'affetto di …». Testo secondo gli standard dello staff: prima cucina, calice scelto dalla sala, sala tranquilla a pochi tavoli; il mare non è il tema.
- 26.12.2026, più tardi: titolo «Una sera da regalare.» e testo più evocativo («qualcuno ha pensato a voi e ha scelto di regalarvi un'esperienza…»). Tolti i campi data e validità: validità fissa, in un riquadro, «Valida 60 giorni dalla consegna · escluse le festività». Restano i campi `chi_riceve` e `chi_regala`.

## 26.12.2026 · Gift card-lettera: niente vino, grafica più elegante
- Nel testo non si parla più del vino in abbinamento: chi regala può non includerlo.
- Impaginazione centrata, doppio filetto champagne, rombo decorativo; i nomi compilati si centrano sulla riga (chiave PDF `/Q 1` sui campi).
- Una sola pagina A4.

## 27.12.2026 · Il racconto per la sala della carta
- `genera_racconto_carta.py` → `pdf/Carta_racconto-sala.pdf`: tutti i piatti della carta (antipasti, crudo, primi, secondi) con una breve spiegazione da dire in sala, nella stessa linea dei racconti delle degustazioni a corpo grande. Contorni esclusi. Quattro fogli A4: antipasti e crudo, primi, secondi e, dal 27.12.2026 su richiesta, i dolci con il vino al calice in abbinamento.
- Le spiegazioni sono ricavate dalle descrizioni di `sorgenti/menu.html` e dalle note già in questo file (Calasole = tramonto, Timilia, vongole Blumar, fritto della Zia). Se il menù cambia, si aggiornano i testi nello script.
- 27.12.2026 (Gioacchino) · Racconto della carta riscritto: le frasi si dicono **quando il piatto arriva in tavola**, non per venderlo prima; sono evocative come quelle delle degustazioni, non elenchi di ingredienti. **Niente vini** nel racconto dei dolci: i calici sono un consiglio a parte e si pagano. Il crudo è raccontato come plateau servito, non per pezzi e porzioni.

## 27.12.2026 · Memorandum per la sala (A3)
- `sorgenti/memo-sala-a3.html` → `pdf/Memorandum-sala_A3.pdf`: A3 orizzontale da appendere, con le caselle da spuntare. Prima del servizio (divisi in sala, tavoli, banchi), dopo il servizio, al bisogno. Le voci sono tutte quelle date dalla sala, solo riordinate per zona.

## 29.12.2026 · Percorsi solo in italiano e menù a 30
- `genera_percorsi_italiano.py` → `pdf/Livorno-senza-pesce_Italiano.pdf`, `pdf/Porto-franco_Italiano.pdf`, `pdf/Menu-30_Pacchero-e-baccala.pdf`: un foglio A4 ciascuno, solo in italiano, con la grafica e i margini del menù. Piatti e allergeni letti da `sorgenti/menu.html`.
- Tolte la nota «L'esperienza dà il meglio di sé quando la vive tutto il tavolo» e quella sull'abbinamento al calice. Prezzo invariato (45). In tutti e tre: **acqua e caffè compresi** (Noemi). In fondo la legenda degli allergeni.
- Menù a **30**, «Alla livornese» (nome confermato da Noemi): pacchero cacciuccato con totani, cozze, polpo e seppia in salsa di pomodoro; baccalà alla livornese in salsa. Su richiesta di Noemi niente righe degli allergeni in questo menù: c'è solo «Per allergie e intolleranze rivolgetevi al nostro personale». Informazione della cucina via Noemi, 29.12.2026: il pacchero contiene glutine, pesce, molluschi e sedano ed è senza lattosio.

## 1.1.2027 · Piano delle sere dal lunedì al giovedì, gennaio–marzo (proposta)
- Chiesto da Gioacchino: calendario, contatti e messaggi pronti, senza sconti. `pdf/Piano-sere-in-settimana_gennaio-marzo-2027.pdf`, testi in `comunicazione/2027-01_sere-in-settimana/testi.md`.
- Una sera, un motivo: lunedì aziende, martedì associazioni, mercoledì «Mercoledì del calice» (Porto franco 45 più i calici «La Toscana» 20), giovedì «Giovedì alla livornese» (menù a 30). Solo menù e prezzi già esistenti.
- Continua il piano di 8 settimane del 19.12.2026, senza il calice o dolce in omaggio (regola «niente promozioni» del 26.12.2026).
- **Da confermare da Gioacchino** prima di mandare qualsiasi messaggio: le due sere fisse, il menù a 30 aperto a tutti il giovedì (dopo il costo della cucina), servizio di San Valentino, 8 marzo, Pasqua.

## 1.1.2027 · Serate con il cantiniere 2027 (Gioacchino)
- Sempre alle **20.30**, al massimo **55** ospiti, prezzo **mai inferiore a 60 €** a persona. Menù e cantine già decisi (i menù non sono ancora in cartella).
- 29 gennaio Tenuta del Buonamico; 26 febbraio Cantina Terlano; 26 marzo La Fralluca; 30 aprile Relais; 28 maggio J. Hofstätter; 25 giugno Freccianera; 30 luglio Antinori; 27 agosto Campo al Noce (spostata dal 15, domenica di Ferragosto: Gioacchino, 1.1.2027); 24 settembre Levii; 29 ottobre Relais; 26 novembre Ruffino.
- Sostituiscono, per quelle date, le proposte di `genera_eventi_2027.py`.
- **Da confermare**: Relais compare due volte e manca il nome completo; prezzo di ogni serata e vini compresi o no; il 26 marzo è Venerdì Santo.

## 1.1.2027 · Un solo file di controllo su Drive
- Su richiesta di Gioacchino le schede fatte nell'altra conversazione (`Incassi-e-margini-2027.xlsx` e `Margini-piatti.xlsx`, branch `claude/exciting-brahmagupta-1exjko`) sono aggiornate e messe su Drive, cartella «EXCELL 2027». Incassi e margini è unito al Rendiconto in «CONTROLLO GESTIONE 2027.xlsx», per scrivere gli incassi una volta sola; «MARGINI PIATTI 2027.xlsx» resta a parte, senza i conti del ristorante, da dare alla cucina.
- Le spese si scrivono solo nel foglio FATTURE. Finché il mese non ha il «sì» in COSTI vale la cifra più alta fra spese inserite e previsione.
- I due file non si caricano nel repository.
