#!/usr/bin/env python3
"""
Racconti definitivi delle degustazioni («Approdo di mare», «Porto franco», «Livorno senza pesce»):
menù definitivo, fili che legano i piatti e frasi per la sala.
Scrive sorgenti/racconto-<nome>.html; i PDF si generano con il render di Chrome come gli altri file.
"""
from pathlib import Path
QUI = Path(__file__).resolve().parent
css = (QUI / "sorgenti" / "percorso-tre-esperienze.html").read_text()
css = css[css.index("<style>"):css.index("</style>") + 8]

def pagina(titolo, sotto, menu, fili, idea, tappe, chiusura, nota=""):
    m = "".join(f'  <p><span class="n">{n}</span>{t}</p>\n' for n, t in menu)
    f = "".join(f"  <li><b>{a}</b>: {b}</li>\n" for a, b in fili)
    t = "".join(f'  <div class="tappa"><span class="k">{n}</span><div><b>{a}</b><p class="sala">«{b}»</p></div></div>\n' for n, a, b in tappe)
    return f"""<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Cusin · {titolo}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap">
{css}</head><body>
<div class="testa">
  <img src="cusin-monogramma-blu.png" alt="Cusin">
  <p class="eti">Percorso degustazione · versione definitiva</p>
  <h1>{titolo}</h1>
  <p class="sotto">{sotto}</p>
</div>
<div class="blocco"><h3>Il menù</h3><div class="menu">
{m}</div></div>
<div class="blocco"><h3>I fili che legano i piatti</h3><ul>
{f}</ul></div>
<section class="esp">
  <p class="numero">IL RACCONTO PER LA SALA</p>
  <h2>{titolo}</h2>
  <p class="idea">{idea}</p>
{t}  <div class="perche"><p>{chiusura}</p></div>
  <p class="piccolo" style="margin-top:6mm">Le frasi tra virgolette sono una traccia per la sala: vanno dette con parole proprie, in due o tre frasi al massimo per piatto.{nota}</p>
</section>
</body></html>
"""

nb = lambda s: f'<span class="nb">{s}</span>'

approdo = pagina(
    "Approdo di mare",
    "Dal mare aperto alla terra, in sette tempi",
    [("1", f"{nb('Gambero rosso di Mazara')}, sfoglia salata di Timilia artigianale, {nb('olio al basilico')} e {nb('maionese agli agrumi')}"),
     ("2", f"Tonno caramellato al miele, rum, mirtilli, {nb('scorza di limone')} e {nb('gel al mandarino')}"),
     ("3", f"Seppia su {nb('fondo bruno di cipolla')} e {nb('cipolla croccante')}"),
     ("4", f"Cappellino di {nb('sfoglia al cavolo nero')} fatto a mano, ripieno di pescato e {nb('mascarpone senza lattosio')}, saltato nel nostro {nb('burro alla nocciola')}"),
     ("5", f"Risotto carnaroli al {nb('gambero rosso')}, saltato con il nostro {nb('burro al caffè')}"),
     ("6", f"Taglio di ricciola laccato al nostro burro agli {nb('aromi toscani')}, {nb('rosa di patate')} e {nb('crumble di guanciale')}"),
     ("7", f"Pre-dessert: semifreddo di barbabietola con {nb('cremoso di riso')} all'erborinato")],
    [("Il gambero rosso torna due volte", "apre il percorso (1) e ricompare nel risotto (5), prima con la sfoglia di Timilia e gli agrumi, poi con il burro al caffè."),
     ("Gli agrumi portano dal primo al secondo piatto", "la maionese agli agrumi (1) lascia il posto alla scorza di limone e al gel al mandarino del tonno (2)."),
     ("La sfoglia tirata a mano", "di Timilia, croccante, nel primo piatto (1); al cavolo nero, morbida, nel cappellino (4)."),
     ("I nostri burri", "quando il percorso tocca terra, entrano i burri che prepariamo noi: alla nocciola (4), al caffè (5), agli aromi toscani (6). Sono il segno della nostra cucina."),
     ("La cipolla in due modi", "nella seppia (3) la stessa cipolla diventa fondo bruno e croccante."),
     ("Il riso passa dal salato al dolce", "dal risotto carnaroli (5) al cremoso di riso del pre-dessert (7)."),
     ("Il filo rosso", "gambero rosso, tonno, la «rosa» di patate, la barbabietola: un colore accompagna tutto il viaggio."),
     ("Il mare lascia spazio alla terra", "i primi tre piatti sono solo mare; poi entrano cavolo nero, nocciola, caffè, aromi toscani e guanciale, fino a barbabietola ed erborinato.")],
    "Il cliente fa il viaggio di una barca che risale il Tirreno, dalla Sicilia fino ad Antignano, e poi mette piede a terra. Quando si arriva a terra, la cucina si fa riconoscere: i burri sono fatti da noi.",
    [("1", "Gambero rosso, Timilia e agrumi", "Partiamo dalla Sicilia: il gambero rosso del porto di Mazara del Vallo, una sfoglia salata di Timilia, un grano duro antico siciliano, l'olio al basilico e una maionese agli agrumi."),
     ("2", "Tonno, miele e rum", "Siamo in mare aperto, con il tonno caramellato al miele e il rum, il compagno di viaggio dei marinai. Gli agrumi del primo piatto tornano nella scorza di limone e nel gel al mandarino, con i mirtilli."),
     ("3", "Seppia e cipolla", "Siamo arrivati sulla nostra costa: la seppia è il mare di Livorno. La cipolla la trovate in due modi, come fondo bruno e croccante."),
     ("4", "Cappellino al cavolo nero", "Per la prima volta la terra entra nel mare: una sfoglia al cavolo nero tirata a mano, come quella del primo piatto, ripiena di pescato e mascarpone senza lattosio. È saltata nel burro alla nocciola che facciamo noi."),
     ("5", "Risotto al gambero rosso e caffè", "Ritroviamo il gambero della partenza, saltato con il nostro burro al caffè: un profumo tostato che sa di casa."),
     ("6", "Ricciola laccata", "Mare e terra nello stesso piatto, alla pari: la ricciola, laccata con il nostro burro agli aromi toscani, con la rosa di patate e il croccante del guanciale."),
     ("7", "Semifreddo di barbabietola", "Siamo a terra: il rosso della barbabietola, il riso che ritorna in un cremoso all'erborinato. È il primo passo verso il dolce.")],
    "<b>Perché funziona.</b> Ha un inizio, un viaggio e un arrivo, e racconta chi siete: un ristorante sul mare, in Toscana. I tre burri fatti in casa rendono l'arrivo a terra un momento riconoscibile, solo vostro.")

porto = pagina(
    "Porto franco",
    "I sapori arrivati dal mare, in quattro tempi",
    [("1", f"Butterfly di baccalà e {nb('fonduta di pecorino toscano')}"),
     ("2", f"Mazzancolle al curry e mandarino su {nb('anello di melone')} grigliato"),
     ("3", f"Tagliolino artigianale al pepe, mazzancolle e {nb('tartufo nero')}"),
     ("4", f"Spigola alla mediterranea in {nb('salsa rossa')} con capperi e olive")],
    [("Il baccalà e Livorno", "il baccalà apre il percorso (1), la salsa rossa lo chiude (4): è il sapore della tradizione livornese."),
     ("Merci arrivate dal mare", "il baccalà dai mari del Nord, il curry e il pepe dalle vie delle spezie. Livorno è stata per secoli un porto franco, aperto alle merci di tutto il mondo."),
     ("Le mazzancolle tornano due volte", "speziate e dolci con curry e mandarino (2), poi con pepe e tartufo nero nel tagliolino (3)."),
     ("Un «cacio e pepe» diviso in due", "il pecorino toscano apre il percorso (1), il pepe arriva nel tagliolino (3)."),
     ("La terra toscana", "il pecorino toscano (1) e il tartufo nero (3) accolgono le merci arrivate da lontano.")],
    "Livorno è nata come porto aperto al mondo: qui arrivavano il baccalà dal Nord, le spezie dall'Oriente, gli agrumi. Il percorso racconta i sapori che il mare ha portato in città, e come Livorno li ha fatti suoi.",
    [("1", "Butterfly di baccalà e fonduta di pecorino toscano", "Il primo carico arriva dai mari del Nord: il baccalà, che a Livorno è di casa da secoli. Lo apriamo a farfalla e lo accompagniamo con una fonduta di pecorino toscano."),
     ("2", "Mazzancolle, curry e mandarino", "Dalle vie delle spezie arriva il curry: lo addolciamo con il mandarino e con il melone passato sulla griglia."),
     ("3", "Tagliolino al pepe, mazzancolle e tartufo nero", "Il pepe, la spezia più preziosa dei mercanti, incontra il tartufo nero della nostra terra. E tornano le mazzancolle del piatto di prima."),
     ("4", "Spigola alla mediterranea", "Siamo a casa: la spigola in salsa rossa con capperi e olive, il sapore caldo del Mediterraneo che a Livorno conosciamo bene, come il baccalà da cui siamo partiti.")],
    "<b>Perché funziona.</b> Racconta Livorno senza dirlo apertamente e dà un senso a ingredienti lontani tra loro, come baccalà, curry e tartufo. Il secondo in salsa rossa chiude il cerchio aperto dal baccalà.")


vegetariana = pagina(
    "Livorno senza pesce",
    "Vegetariana di Mare · dalla torta di ceci al cacciucco",
    [("1", f"Cialda di ceci, {nb('lattuga di mare')}, {nb('oliva taggiasca')} e {nb('scorza di limone')}"),
     ("2", f"Sfera di {nb('cavolo verza')} con robiola e pera, senape e {nb('olio al wakame')}"),
     ("3", f"Raviolo ripieno di {nb('ricotta (senza lattosio)')}, su {nb('crema di zucca')}, {nb('burro chiarificato')} alla salicornia"),
     ("4", f"Cacciucco vegetale: brodo di {nb('alga kombu')}, funghi, pomodoro, cipollotto, {nb('melone invernale')} e {nb('cavolo nero')}, con {nb('cialda di pane')} croccante")],
    [("Si apre e si chiude con Livorno", "la cialda di ceci richiama la torta di ceci, il cibo di strada della città (1); il cacciucco è il suo piatto più famoso (4). Due simboli livornesi, rifatti senza pesce."),
     ("Una pianta di mare in ogni piatto", "la lattuga di mare (1) e il wakame (2) sono alghe; la salicornia (3) cresce sulle coste salmastre ed è detta «asparago di mare»; la kombu (4) è l'alga da cui la cucina giapponese ricava il suo brodo di base."),
     ("Due cialde fanno da cornice", "la cialda di ceci apre il percorso (1), la cialda di pane croccante lo chiude (4), come il pane abbrustolito su cui si serve il cacciucco."),
     ("L'umami del mare", "la kombu, i funghi e il pomodoro danno al brodo la profondità di una zuppa di scoglio."),
     ("Sale e iodio, non pesce", "l'oliva taggiasca, la scorza di limone, il wakame e la salicornia portano la sapidità della costa."),
     ("La sorella di Stella di Mare", "il melone invernale del cacciucco è anche nella piccola pasticceria di Stella di Mare: lo stesso mare, con e senza pesce.")],
    "Il percorso parte da un cibo di strada livornese e arriva al piatto simbolo della città. In mezzo, il mare arriva dalle piante che ci crescono dentro. Il cliente ritrova Livorno senza trovare il pesce.",
    [("1", "Cialda di ceci e lattuga di mare", "A Livorno si comincia con la torta di ceci. Noi la facciamo croccante, con la lattuga di mare, un'alga, l'oliva taggiasca e la scorza di limone."),
     ("2", "Sfera di verza e wakame", "La verza racchiude robiola e pera. Il mare arriva dall'olio al wakame, un'alga dal sapore delicato e sapido."),
     ("3", "Raviolo e salicornia", "Un raviolo di ricotta su crema di zucca, con il burro chiarificato alla salicornia, l'«asparago di mare» che cresce sulle coste salmastre."),
     ("4", "Cacciucco vegetale", "Ed ecco il piatto di Livorno: il cacciucco, qui senza pesce. Il brodo è di alga kombu, con funghi e pomodoro che gli danno la profondità del mare. Sopra, come vuole la tradizione, il pane croccante.")],
    "<b>Perché funziona.</b> Il cliente vegetariano di solito rinuncia al cacciucco: qui lo ritrova. Parla di Livorno a chi viene da fuori e sorprende chi è di qui. Ai tavoli dove si ordina anche Stella di Mare, le due degustazioni si possono raccontare come sorelle.",
    " Se possibile, il brodo del cacciucco si versa al tavolo, da una brocca, così il profumo di mare arriva davanti al cliente.")

(QUI / "sorgenti" / "racconto-approdo-di-mare.html").write_text(approdo)
(QUI / "sorgenti" / "racconto-livorno-senza-pesce.html").write_text(vegetariana)
(QUI / "sorgenti" / "racconto-porto-franco.html").write_text(porto)
print("scritti i tre racconti in sorgenti/racconto-*.html")
