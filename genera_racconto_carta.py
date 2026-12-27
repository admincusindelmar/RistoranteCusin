#!/usr/bin/env python3
"""Il racconto per la sala dei piatti della carta e dei dolci (27.12.2026), senza contorni.
Stessa linea dei racconti delle degustazioni a corpo grande (genera_racconti_sala_grande.py).
I nomi dei piatti sono quelli di sorgenti/menu.html: se il menù cambia, si aggiornano qui.
Scrive sorgenti/racconto-carta-sala.html e pdf/Carta_racconto-sala.pdf."""
import os
from pathlib import Path
from genera_cloud import scarica, CHROME, QUI
from playwright.sync_api import sync_playwright

# (sezione, frase d'apertura, [(nome, racconto)]): frasi da dire quando il piatto arriva in tavola
SEZIONI = [
 ("Antipasti", "Si comincia dal mare, in piccoli assaggi.", [
  ("Mare caldo", "Il mare arriva ancora tiepido: un'insalata condita con la citronette al limone e l'olio extravergine. Il finocchio alla curcuma porta il colore del sole, la crema di arancia e carote la sua dolcezza."),
  ("Polpo al cioccolato bianco", "Un vecchio amico della nostra cucina, che torna con un gioco nuovo. Il cioccolato bianco incontra la dolcezza della barbabietola, in crema e in foglie appena scottate; la patata la ammorbidisce, le olive taggiasche portano il sale."),
  ("Medaglioni di mazzancolle", "Le mazzancolle avvolte in una pastella leggera di farina di riso: croccanti fuori, morbide dentro. Sotto, la maionese agli agrumi le rinfresca a ogni morso."),
  ("Cannolo di verza", "La foglia di verza si chiude come un cannolo e racchiude la robiola e la pera. La senape sveglia il palato, l'olio al wakame, un'alga, porta un respiro di mare."),
  ("Seppia e cipolla dorata", "La seppia, il mare della nostra costa. La accompagna la cipolla dorata, che trovate in due modi: sciolta in un fondo bruno e croccante."),
  ("Antipasto toscano", "Un assaggio della nostra terra: il prosciutto crudo toscano e i pecorini, da gustare piano."),
 ]),
 ("Il crudo", "Il mare come arriva, senza cottura, al centro del tavolo.", [
  ("Il vostro plateau di crudo", "Ecco il crudo che avete scelto: il mare al naturale, senza nient'altro. L'ostrica del Doge sa di scoglio e di sale, lo scampo e il gambero rosso hanno la dolcezza dei crostacei, il tonno e il pescato la morbidezza del crudo."),
  ("Le nostre salse", "Accanto trovate le nostre due maionesi: all'arancia, e al kiwi e lime. Vanno usate con leggerezza, solo per accompagnare il sapore del mare."),
 ]),
 ("Primi piatti", "La pasta artigianale Benedetto Cavalieri e i nostri risotti.", [
  ("Paccheri cacio e pepe e gambero rosso", "Un classico di terra che incontra il mare: i paccheri Benedetto Cavalieri cacio e pepe, con il gambero rosso e la sua bisque, che ne raccoglie tutto il sapore. Una spolverata di pepe del Madagascar lo completa."),
  ("Tagliolini al pepe e tartufo", "Il pepe, la spezia più preziosa dei mercanti, è impastato nei tagliolini fatti a mano. Le mazzancolle portano il mare, il tartufo nero il profumo del bosco."),
  ("Spaghetto alle vongole", "Lo spaghetto Benedetto Cavalieri, essiccato lentamente, per trenta ore, con le vongole Blumar. I fiocchi di pomodoro danno colore, l'olio al lime una nota fresca che pulisce il palato."),
  ("Spaghetto al pomodoro", "La semplicità, quando è fatta bene: lo spaghetto Benedetto Cavalieri con la pomarola fresca, come a casa."),
  ("Risotto al Calasole", "Calasole vuol dire tramonto, il momento in cui il mare cambia colore. Nel risotto ci sono il battuto toscano, i calamari, i totani e le seppie, e il tartufo a chiudere."),
  ("Risotto al gambero rosso", "Il carnaroli al gambero rosso, mantecato con il burro al caffè che facciamo noi: un profumo tostato che esalta la dolcezza del gambero."),
  ("Ravioli e crema di zucca", "I ravioli ripieni di ricotta riposano su una crema di zucca, il colore dell'autunno. Sopra, il burro chiarificato alla salicornia, l'«asparago di mare» che cresce sulle coste salmastre."),
 ]),
 ("Secondi piatti", "Il pescato alla griglia, in crosta e fritto leggero, e due piatti di terra e d'orto.", [
  ("Spigola alla griglia", "La spigola passata sulla griglia, con il sapore pulito del mare e un filo di fumo. Intorno, le verdure spicchiate."),
  ("Grigliata di mare", "Il mare alla brace: le mazzancolle, il gambero rosso, gli scampi, il tonno e lo spiedino di calamari. Le due salse, al basilico e all'arancia, sono lì per accompagnarli."),
  ("Scaloppata di tonno alla nocciola", "Il tonno si veste di una crosta di nocciola, croccante e tostata. La crema di acetosella, un'erba dal gusto fresco e leggermente acidulo, e l'olio al prezzemolo lo alleggeriscono."),
  ("Baccalà in dolceforte", "Il dolceforte è un'antica salsa toscana in agrodolce. Qui avvolge il baccalà con il cioccolato fondente, l'uvetta e i pinoli, e la cipolla rossa caramellata."),
  ("Il gran fritto di mare della Zia", "La ricetta di famiglia, quella della Zia: pesce e verdure nella farina di riso, fritti leggeri e croccanti, da mangiare subito."),
  ("Cacciucco vegetale", "Il piatto di Livorno, qui senza pesce. Il brodo è di alga kombu, con i funghi e il pomodoro che gli danno la profondità del mare, il melone invernale e il cavolo nero. Sopra, come vuole la tradizione, il pane croccante."),
  ("Tagliata toscana", "La terra toscana nel piatto: la tagliata di manzo alla toscana, con le patate arrosto."),
 ]),
 ("Dolci", "Il finale della serata.", [
  ("Meringotto", "Tre strati che si sciolgono insieme: la pastafrolla, la crema pasticcera e la meringa che la copre. È senza lattosio."),
  ("Cheesecake New York", "Un dolce che arriva da un porto dall'altra parte dell'oceano: la cheesecake di New York, nella nostra versione senza lattosio e senza glutine."),
  ("Cuore di mela", "Il cuore di questo dolce è la mela, caramellata come in una tarte tatin, accompagnata dal cioccolato bianco. È senza lattosio."),
  ("Goloso cioccolato e lampone", "Il cioccolato fondente al 70%, intenso, incontra l'acidità del lampone, con il croccante di un biscotto al cacao. È senza lattosio."),
  ("Tiramisù", "Un grande classico italiano, nella nostra versione senza lattosio e senza glutine."),
  ("Selezione di formaggi", "Per chiudere sul salato: una selezione di formaggi, da gustare con calma."),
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
                       'in due o tre frasi al massimo per piatto. Si dicono quando il piatto arriva in tavola. I contorni non sono compresi.</p>')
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
