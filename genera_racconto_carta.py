#!/usr/bin/env python3
"""Il racconto per la sala dei piatti della carta e dei dolci (27.12.2026), senza contorni.
Stessa linea dei racconti delle degustazioni a corpo grande (genera_racconti_sala_grande.py).
I nomi dei piatti sono quelli di sorgenti/menu.html: se il menù cambia, si aggiornano qui.
Scrive sorgenti/racconto-carta-sala.html e pdf/Carta_racconto-sala.pdf."""
import os
from pathlib import Path
from genera_cloud import scarica, CHROME, QUI
from playwright.sync_api import sync_playwright

# (sezione, frase d'apertura, [(nome, racconto)])
SEZIONI = [
 ("Antipasti", "Per iniziare, il mare in piccoli assaggi.", [
  ("Mare caldo", "Un'insalata di mare servita tiepida, condita con citronette al limone e olio extravergine. Intorno il finocchio alla curcuma, il sedano e una crema di arancia e carote che le dà dolcezza."),
  ("Polpo al cioccolato bianco", "Un vecchio amico della nostra carta che torna con un gioco nuovo: il cioccolato bianco accompagna la dolcezza della barbabietola, in crema e in foglie scottate, con la patata e le olive taggiasche a dare sapidità."),
  ("Medaglioni di mazzancolle", "Le mazzancolle in una pastella leggera di farina di riso, croccanti fuori e morbide dentro, appoggiate su una maionese agli agrumi che le rinfresca."),
  ("Cannolo di verza", "La foglia di verza diventa un cannolo, ripieno di robiola e pera. La senape e l'olio al wakame danno un tocco deciso e una nota di mare. È vegetariano."),
  ("Seppia e cipolla dorata", "La seppia su un fondo bruno di cipolla dorata, che ritorna nel piatto in due consistenze: morbida e croccante."),
  ("Antipasto toscano", "Per chi vuole la terra: prosciutto crudo toscano e una selezione di pecorini."),
 ]),
 ("Il crudo", "Il plateau si compone a modo vostro, ed è perfetto da condividere al centro del tavolo.", [
  ("Ostrica del Doge", "Si serve al pezzo: sapida e pulita, il sapore del mare al primo sorso."),
  ("Scampo e gambero rosso crudi", "Al pezzo, per chi ama la dolcezza dei crostacei al naturale."),
  ("Tartare di tonno e carpaccio di pescato", "In porzione, da dividere o da tenere per sé."),
  ("Le nostre salse", "Incluse nel crudo: la maionese all'arancia e la maionese kiwi e lime, per accompagnare ogni pezzo come si preferisce."),
 ]),
 ("Primi piatti", "La pasta artigianale Benedetto Cavalieri, i risotti e un primo vegetariano.", [
  ("Paccheri cacio e pepe e gambero rosso", "Il consiglio dello Chef. Un classico romano incontra il mare: il cacio e pepe con il gambero rosso e la sua bisque. Da provare con una spolverata di pepe del Madagascar."),
  ("Tagliolini al pepe e tartufo", "Tagliolini artigianali al pepe con le mazzancolle e il profumo del tartufo nero."),
  ("Spaghetto alle vongole", "Lo spaghetto Benedetto Cavalieri con le vongole Blumar, fiocchi di pomodoro e un olio al lime che rinfresca il piatto."),
  ("Spaghetto al pomodoro", "La semplicità fatta bene: lo spaghetto Benedetto Cavalieri con la pomarola fresca."),
  ("Risotto al Calasole", "Calasole vuol dire tramonto. Un risotto con il battuto toscano, calamari, totani, seppie e tartufo. È senza lattosio."),
  ("Risotto al gambero rosso", "Il carnaroli al gambero rosso, mantecato con il nostro burro al caffè: una nota tostata che esalta la dolcezza del gambero."),
  ("Ravioli e crema di zucca", "Ravioli ripieni di ricotta senza lattosio, su una crema di zucca, con il burro chiarificato alla salicornia che porta un ricordo di mare. Sono vegetariani."),
 ]),
 ("Secondi piatti", "Il pescato alla griglia, in crosta e fritto leggero, e due piatti di terra e d'orto.", [
  ("Spigola alla griglia", "Il consiglio dello Chef. La spigola alla griglia, semplice e saporita, con le verdure spicchiate."),
  ("Grigliata di mare", "Mazzancolle, gambero rosso, scampi, tonno e lo spiedino di calamari, con due salse incluse: basilico e arancia. Su richiesta anche la salsa all'ostrica o al tartufo."),
  ("Scaloppata di tonno alla nocciola", "Il tonno in crosta di nocciola, con una crema di acetosella dal gusto fresco e leggermente acidulo, olio al prezzemolo e verdure scottate."),
  ("Baccalà in dolceforte", "Il dolceforte è un'antica salsa toscana in agrodolce: qui accompagna il baccalà con il cioccolato fondente, l'uvetta, i pinoli e la cipolla rossa caramellata."),
  ("Il gran fritto di mare della Zia", "La nostra ricetta di famiglia: pesce e verdure fritti nella farina di riso, leggeri e croccanti."),
  ("Cacciucco vegetale", "Il piatto simbolo di Livorno, senza pesce: un brodo di alga kombu con funghi, pomodoro, cipollotto, melone invernale e cavolo nero, servito con la cialda di pane croccante. È vegetariano."),
  ("Tagliata toscana", "Per chi sceglie la terra: la tagliata di manzo alla toscana con le patate arrosto."),
 ]),
 ("Dolci", "Quasi tutti senza lattosio, alcuni anche senza glutine. Per ognuno c'è un vino dolce al calice in abbinamento.", [
  ("Meringotto", "Una base di pastafrolla, crema pasticcera e la meringa in cima. È senza lattosio. Al calice lo accompagna il Viognier Passito."),
  ("Cheesecake New York", "La classica cheesecake di New York, nella nostra versione senza lattosio e senza glutine. In abbinamento l'Ansonica Passito."),
  ("Cuore di mela", "Una tarte tatin di mela caramellata con il cioccolato bianco. È senza lattosio. Con l'Aleatico Passito."),
  ("Goloso cioccolato e lampone", "Per chi ama il cioccolato: fondente al 70% con una coulis di lampone e un biscotto al cacao. È senza lattosio. Con il Vermouth Rosso."),
  ("Tiramisù", "Un grande classico italiano, nella nostra versione senza lattosio e senza glutine. Con il Vermouth Rosato."),
  ("Selezione di formaggi", "Per chi preferisce chiudere con il salato. In abbinamento il Coteaux de l'Aubance del Domaine Dittière, un vino dolce della Loira da uve Chenin."),
 ]),
]

NB = ["olio extravergine", "melone invernale", "cavolo nero", "pepe del Madagascar", "Benedetto Cavalieri",
      "gambero rosso", "farina di riso", "olive taggiasche", "tartufo nero", "kiwi e lime", "Viognier Passito", "Ansonica Passito",
      "Aleatico Passito", "Vermouth Rosso", "Vermouth Rosato", "Domaine Dittière", "fondente al 70%"]

def nb(t):
    for x in NB:
        t = t.replace(x, f'<span class="nb">{x}</span>')
    return t

CSS = """
  @page { size: A4; margin: 10mm 18mm 10mm; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: "Cormorant Garamond", Garamond, serif; font-weight: 500; font-variant-numeric: lining-nums;
         color: #152b61; background: #fff; font-size: 19px; line-height: 23px; }
  .nb { white-space: nowrap; }
  p { margin: 0; text-wrap: pretty; }
  .testa { text-align: center; margin-bottom: 2mm; }
  .testa img { height: 12mm; }
  .numero { font-size: 14px; font-weight: 700; letter-spacing: .24em; color: #675e53; text-align: center; margin: 2mm 0 0; }
  h1 { font-weight: 500; font-size: 36px; line-height: 40px; text-align: center; margin: 1mm 0 2mm; }
  .idea { font-style: italic; font-size: 20px; line-height: 25px; text-align: center; margin: 0 0 3mm; }
  section { break-before: page; }
  section.prima { break-before: auto; }
  h2 { font-size: 14px; font-weight: 700; letter-spacing: .24em; text-transform: uppercase; margin: 3.5mm 0 1mm;
       display: flex; align-items: center; gap: 3mm; }
  h2::after { content: ""; flex: 1; height: 1px; background: #d6c6a5; }
  .apre { font-style: italic; color: #675e53; margin: 0 0 3mm; }
  .piatto { margin-bottom: 2.6mm; break-inside: avoid; }
  .piatto b { font-weight: 600; font-size: 22px; line-height: 27px; display: block; }
  .piatto .sala { font-style: italic; margin-top: .8mm; }
  .piccolo { font-size: 16px; line-height: 21px; color: #675e53; margin-top: 5mm; }
"""

def html():
    out = ['<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Il racconto della carta</title>',
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap">',
           f'<style>{CSS}</style></head><body>']
    for i, (sez, apre, piatti) in enumerate(SEZIONI):
        stessa = sez == "Il crudo"          # il crudo sta sulla pagina degli antipasti
        out.append(f'<section class="{"prima" if i == 0 or stessa else ""}">')
        if not stessa:
            out.append('<div class="testa"><img src="cusin-monogramma-blu.png" alt="Cusin"></div>')
            out.append('<p class="numero">IL RACCONTO PER LA SALA</p><h1>' + ("I dolci" if sez == "Dolci" else "La carta") + '</h1>')
        out.append(f'<h2>{sez}</h2><p class="apre">{nb(apre)}</p>')
        for nome, testo in piatti:
            out.append(f'<div class="piatto"><b>{nome}</b><p class="sala">«{nb(testo)}»</p></div>')
        if i == len(SEZIONI) - 1:
            out.append('<p class="piccolo">Le frasi tra virgolette sono una traccia per la sala: vanno dette con parole proprie, '
                       'in due o tre frasi al massimo per piatto. I contorni non sono compresi.</p>')
        out.append('</section>')
    out.append('</body></html>')
    return "\n".join(out)

src = QUI / "sorgenti" / "racconto-carta-sala.html"
src.write_text(html())
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
    pg = b.new_page()
    pg.route("https://fonts.googleapis.com/**", scarica); pg.route("https://fonts.gstatic.com/**", scarica)
    pg.goto(src.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(QUI / "pdf" / "Carta_racconto-sala.pdf"), prefer_css_page_size=True, print_background=True)
    b.close()
print("creato pdf/Carta_racconto-sala.pdf")
