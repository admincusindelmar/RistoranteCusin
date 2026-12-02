#!/usr/bin/env python3
"""
Menù «Approdo di mare» e «Porto franco» con la stessa grafica e gli stessi margini delle
degustazioni di sorgenti/menu.html (Stella di Mare, Primo Fiore): italiano, inglese, allergeni.
Scrive sorgenti/menu-degustazioni-inverno.html; il PDF si genera con il render di Chrome.
"""
import re
from pathlib import Path
QUI = Path(__file__).resolve().parent
src = (QUI / "sorgenti" / "menu.html").read_text()
head = src[:src.index("<body>") + len("<body>")]
head = re.sub(r"<title>.*?</title>", "<title>Cusin · Approdo di mare e Porto franco</title>", head, flags=re.S)
nb = lambda s: f'<span class="nb">{s}</span>'
TBD_PREZZO = '<span class="tbd">—</span>'

def voce(nome, desc, tr, all_):
    return (f'      <div class="voce"><h2>{nome}</h2>\n        <p class="desc">{desc}</p>\n'
            f'        <p class="tr">{tr}</p><p class="all">Allergeni/Allergens {all_}</p></div>\n')

def sez(it, en, voci):
    return f'    <div class="sez">\n      <p class="eti">{it} <span>{en}</span></p>\n' + "".join(voci) + "    </div>\n"

def pagina(cls, titolo, sotto, en, sezioni, prezzo, piede):
    return f'''
<section class="pag {cls}">
  <div class="testa">
    <img src="cusin-monogramma-blu.png" alt="Cusin">
    <p class="eti">Degustazione <span>Tasting menu</span></p>
    <h1>{titolo}</h1>
    <p class="sotto">{sotto}</p>
    <p class="en">{en}</p>
  </div>
  <div class="corpo">
{"".join(sezioni)}    <div class="filetto-corto"></div>
    <div>
      <div class="prezzo-deg"><b>{prezzo}</b><span>{nb("a persona")}<br><em>{nb("per person")}</em></span></div>
      <p class="nota">Il percorso dà il meglio di sé quando lo vive {nb("tutto il tavolo")} · <span class="tr-in">Best enjoyed by the {nb("whole table")}</span></p>
      <p class="nota">Chiedete al nostro personale l'abbinamento al calice dalla {nb("Carta dei Vini")}</p><p class="tr" style="margin-top:0">Ask our staff for a {nb("wine-by-the-glass")} pairing from our {nb("Wine List")}</p>
    </div>
  </div>
  <div class="piede"><span>{piede}</span><span></span></div>
</section>
'''

approdo = pagina("deg lunga", "Approdo di mare", "Dal mare aperto alla terra, in sette tempi",
  "From the open sea to the land, in seven moments", [
  sez("Antipasti", "Starters", [
    voce(f"{nb('Gambero rosso')} e Timilia",
         f"{nb('Gambero rosso di Mazara')}, sfoglia salata di Timilia artigianale, {nb('olio al basilico')} e {nb('maionese agli agrumi')}",
         f"{nb('Mazara red prawn')}, handmade savoury {nb('Timilia wheat')} crisp, {nb('basil oil')} and {nb('citrus mayonnaise')}", "1 · 2 · 3 · 9"),
    voce("Tonno, miele e rum",
         f"Tonno caramellato al miele, rum, mirtilli, {nb('scorza di limone')} e {nb('gel al mandarino')}",
         f"Honey-caramelised tuna, rum, blueberries, {nb('lemon zest')} and {nb('mandarin gel')}", "4 · 9 · 12"),
    voce("Seppia e cipolla",
         f"Seppia su {nb('fondo bruno di cipolla')} e {nb('cipolla croccante')}",
         f"Cuttlefish on an {nb('onion brown jus')} with {nb('crispy onion')}", "9 · 14")]),
  sez("Primi", "First courses", [
    voce(f"Cappellino al {nb('cavolo nero')}",
         f"Cappellino di {nb('sfoglia al cavolo nero')} fatto a mano, ripieno di pescato e {nb('mascarpone senza lattosio')}, saltato nel nostro {nb('burro alla nocciola')}",
         f"Handmade {nb('cavolo nero')} pasta cappellino filled with {nb('catch of the day')} and {nb('lactose-free mascarpone')}, tossed in our own {nb('hazelnut butter')}", "1 · 3 · 4 · 7 · 8 · 9"),
    voce(f"Risotto al {nb('gambero rosso')}",
         f"Risotto carnaroli al {nb('gambero rosso')}, saltato con il nostro {nb('burro al caffè')}",
         f"Carnaroli risotto with {nb('red prawn')}, finished with our own {nb('coffee butter')}", "2 · 7 · 9 · 12")]),
  sez("Secondo", "Main course", [
    voce("Ricciola laccata",
         f"Taglio di ricciola laccato al nostro burro agli {nb('aromi toscani')}, {nb('rosa di patate')} e {nb('crumble di guanciale')}",
         f"Amberjack glazed with our own {nb('Tuscan herb butter')}, {nb('potato rose')} and {nb('guanciale crumble')}", "4 · 7 · 9")]),
  sez("Pre-dessert", "Pre-dessert", [
    voce("Semifreddo di barbabietola",
         f"Semifreddo di barbabietola con {nb('cremoso di riso')} all'erborinato",
         f"{nb('Beetroot semifreddo')} with {nb('blue cheese')} {nb('rice cream')}", "7 · 9")])],
  "65", "Cusin · Approdo di mare")

porto = pagina("deg", "Porto franco", "I sapori arrivati dal mare, in quattro tempi",
  "The flavours that came from the sea, in four moments", [
  sez("Antipasto", "Starter", [
    voce("Mazzancolle e curry",
         f"Mazzancolle al curry e mandarino su {nb('anello di melone')} grigliato",
         f"{nb('King prawns')} with curry and mandarin on a {nb('grilled melon')} ring", "2 · 9")]),
  sez("Primo", "First course", [
    voce("Tagliolino al pepe",
         f"Tagliolino artigianale al pepe, mazzancolle e {nb('tartufo nero')}",
         f"Handmade {nb('pepper tagliolino')} with {nb('king prawns')} and {nb('black truffle')}", "1 · 2 · 3 · 9")]),
  sez("Secondo", "Main course", [
    voce("Spigola alla mediterranea",
         f"Spigola alla mediterranea in {nb('salsa rossa')} con capperi e olive",
         f"{nb('Mediterranean-style')} sea bass in {nb('tomato sauce')} with capers and olives", "4 · 9")]),
  sez("Dolce", "Dessert", [
    voce("Cheesecake New York",
         f"Cheesecake New York, {nb('senza lattosio')} e {nb('senza glutine')}",
         f"New York cheesecake, {nb('lactose-free')} and {nb('gluten-free')}", "3 · 7")])],
  "45", "Cusin · Porto franco")

(QUI / "sorgenti" / "menu-degustazioni-inverno.html").write_text(head + approdo + porto + "\n</body>\n</html>\n")
print("scritto sorgenti/menu-degustazioni-inverno.html")
