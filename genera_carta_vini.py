#!/usr/bin/env python3
"""
Carta dei vini di Cusin, ricostruita dal file Canva (riferimenti/vini/2026-12-06_CartaVini2026-originale.pdf)
con la grafica del menù, senza colore di fondo. Stessa catalogazione: sezioni, paesi con bandiera, regioni.

    pdf/Carta-dei-Vini-2026_Proposta-Cusin.pdf

I vini si modificano nei dati qui sotto. Prezzo None = da comunicare (giallo).
Uso: python3 genera_carta_vini.py
"""
import os
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright

from genera_a3 import apri
from genera_cloud import CHROME, QUI

FRESCO, MORBIDO, MINERALE, STRUTT = "Fresco e sapido", "Morbido e rotondo", "Minerale", "Strutturato e persistente"
BRUT, EXTRA, ZERO = "secco, residuo zuccherino 0–12 g/l", "molto secco, residuo 0–6 g/l", "zero zuccheri aggiunti, stile più asciutto"
NUOVO = False          # 8.12.2026: niente più scritta «novità» sui vini aggiunti

# (nome, dettaglio, gusto, nota, prezzo, nuovo)
def v(nome, dett, gusto, prezzo, nota="", nuovo=False):
    return dict(nome=nome, dett=dett, gusto=gusto, nota=nota, prezzo=prezzo, nuovo=nuovo)

IT, FR, NZ, US, DE = ("🇮🇹", "Italia"), ("🇫🇷", "Francia"), ("🇳🇿", "Nuova Zelanda"), ("🇺🇸", "Stati Uniti"), ("🇩🇪", "Germania")

CARTA = [
 ("I Bianchi", "White wines", [
  (IT, "Toscana", [
    v("Antinori", "Vermentino · Bolgheri DOC · Tenuta Antinori", FRESCO, "35"),
    v("Armonia", "Vermentino 85%, uve bianche 15% · IGT · Campo al Noce", FRESCO, "22"),
    v("Vermentino", "Vermentino · Bolgheri DOC · Campo al Noce", FRESCO, "25"),
    v("Bauci", "Viognier · Toscana IGT · La Fralluca", MORBIDO, "30"),
    v("Filemone", "Vermentino · Costa Toscana IGT · La Fralluca", FRESCO, "30"),
    v("Acqua di Venus", "Sangiovese, Vermentino, Chardonnay · Toscana IGT · Tenute Ruffino", FRESCO, "25"),
    v("Vermentino Orange", "Vermentino biologico senza solfiti aggiunti · Toscana IGT · Fattoria dei Barbi", MINERALE, "23", "Biologico"),
    v("Vivi", "Vermentino · Toscana IGT · Tenuta del Buonamico, Montecarlo (Lucca)", MINERALE, "25"),
    v("Etichetta Bianca", "Trebbiano, Pinot bianco, Malvasia, Sémillon, Sauvignon · Montecarlo DOC · Tenuta del Buonamico", FRESCO, "26"),
    v("M.I.O.", "Viognier · Toscana IGT · Tenuta del Buonamico", MORBIDO, "26")]),
  (IT, "Trentino Alto Adige", [
    v("Terlaner 2025", "Pinot bianco, Chardonnay, Sauvignon · Alto Adige Terlano DOC · Cantina Terlano", FRESCO, "30", nuovo=NUOVO),
    v("Chardonnay 2025", "Chardonnay · Alto Adige DOC · Cantina Terlano", MORBIDO, "27", nuovo=NUOVO),
    v("Gewürztraminer 2025", "Gewürztraminer · Alto Adige DOC · Cantina Terlano", MORBIDO, "30", nuovo=NUOVO),
    v("Müller Thurgau 2025", "Müller Thurgau · Alto Adige DOC · Cantina Terlano", FRESCO, "24", nuovo=NUOVO),
    v("Pinot Grigio 2025", "Pinot grigio · Alto Adige DOC · Cantina Terlano", FRESCO, "27", nuovo=NUOVO),
    v("Kreuth 2025", "Chardonnay · Alto Adige Terlano DOC · Cantina Terlano", MORBIDO, "38", nuovo=NUOVO),
    v("Vorberg 2024", "Pinot bianco Riserva · Alto Adige Terlano DOC · Cantina Terlano", STRUTT, "49", nuovo=NUOVO),
    v("Winkl 2025", "Sauvignon · Alto Adige Terlano DOC · Cantina Terlano", FRESCO, "34", nuovo=NUOVO),
    v("Castel Rechtental Riserva 2022", "Gewürztraminer · Alto Adige DOC · J. Hofstätter", MORBIDO, "52"),
    v("Oberkerschbaum Riserva 2022", "Sauvignon · Alto Adige DOC · J. Hofstätter", STRUTT, "52"),
    v("Barthenau Riserva 2022", "Pinot bianco · Alto Adige DOC · J. Hofstätter", STRUTT, "52"),
    v("Chardonnay", "Chardonnay · J. Hofstätter", MORBIDO, "27"),
    v("Sauvignon", "Sauvignon · J. Hofstätter", FRESCO, "28"),
    v("Pinot Grigio", "Pinot grigio · J. Hofstätter", FRESCO, "26"),
    v("Gewürztraminer", "Gewürztraminer · J. Hofstätter", MORBIDO, "28"),
    v("De Vite", "Sauvignon, Pinot bianco, Müller Thurgau · J. Hofstätter", FRESCO, "25"),
    v("Müller Thurgau", "Müller Thurgau · J. Hofstätter", FRESCO, "23"),
    ]),
  (IT, "Lombardia", [
    v("Ca' Brusade", "Chardonnay · Curtefranca DOC · Freccianera, Fratelli Berlucchi", MORBIDO, "22", nuovo=NUOVO)]),
  (IT, "Veneto", [
    v("Scaia", "Chardonnay, Garganega · Trevenezie IGT · Famiglia Castagnedi", FRESCO, "26")]),
  (IT, "Umbria", [
    v("Conte della Vipera", "Sauvignon blanc, Sémillon · Umbria IGT · Castello della Sala, Antinori", STRUTT, "35"),
    v("Cervaro della Sala", "Chardonnay, Grechetto · Umbria IGT · Castello della Sala, Antinori", STRUTT, "65"),
    v("Bramito della Sala", "Chardonnay · Umbria IGT · Castello della Sala, Antinori", MORBIDO, "25")]),
  (IT, "Liguria", [
    v("Vermentino", "Vermentino · Colli di Luni DOC · Tenuta La Ghiaia", FRESCO, "22"),
    v("Atys", "Vermentino con lieviti indigeni · Colli di Luni DOC · Tenuta La Ghiaia", MINERALE, "27")]),
  (IT, "Puglia", [
    v("Tormaresca", "Chardonnay · Puglia IGT · Tormaresca, Antinori", FRESCO, "18")]),
  (IT, "Sicilia", [
    v("Scalunera", "Carricante · Etna Bianco DOC · Torre Mora", MINERALE, "30")]),
  (IT, "Sardegna", [
    v("Karmis", "Vermentino, Vernaccia · Sardegna IGT · Contini", FRESCO, "26"),
    v("Elibaria", "Vermentino · Sardegna DOCG · Contini", STRUTT, "26"),
    v("Indolente", "Vermentino · DOC · Tenuta Asinara", MORBIDO, "30"),
    v("Bentu Luna Unda", "Vermentino · Sardegna DOC · Bentu Luna", MINERALE, "35"),
    v("Bentu Luna V Isola Nuraghi", "Vernaccia · IGT · Bentu Luna", STRUTT, "35")]),
  (DE, "Mosella", [
    v("Dr. Fischer", "Riesling Trocken · Saar, Mosella · Weingut Dr. Fischer", MINERALE, "30")]),
  (FR, "Borgogna e Loira", [
    v("Chablis 2024", "Chardonnay · Chablis, Borgogna · Domaine des Genèves", MINERALE, "54"),
    v("Château de Santenay 2017", "Chardonnay Vieilles Vignes · Borgogna AOC", STRUTT, "50"),
    v("Pouilly-Fumé 2025", "Sauvignon blanc, Cuvée Calcaire · Loira · Nicolas Gaudry", FRESCO, "44"),
    v("Sancerre", "Sauvignon blanc · Sancerre, Loira · Serge Laporte", MINERALE, "40", nuovo=NUOVO),
    v("Chenin 2025", "Chenin blanc · Loira · Domaine des Hautes Ouches", MORBIDO, "28")]),
  (NZ, "Marlborough", [
    v("Kim Crawford 2023", "Sauvignon blanc · Marlborough · Ruffino", FRESCO, "32")]),
  (US, "California", [
    v("Sal Do 2021", "Chenin blanc · Oakville · The Prisoner Wine Company", MORBIDO, "30")]),
 ]),
 ("Le mezze bottiglie", "Half bottles · 37,5 cl", [
  (IT, "Toscana", [
    v("Vivi", "Vermentino · Toscana IGT · Tenuta del Buonamico", MINERALE, "16", nuovo=NUOVO),
    v("Etichetta Bianca", "Trebbiano, Pinot bianco, Malvasia, Sémillon, Sauvignon · Montecarlo DOC · Tenuta del Buonamico", FRESCO, "16", nuovo=NUOVO)]),
  (IT, "Trentino Alto Adige", [
    v("Gewürztraminer", "Gewürztraminer · Alto Adige DOC · J. Hofstätter", MORBIDO, "16", nuovo=NUOVO)]),
  (IT, "Sardegna", [
    v("Karmis", "Vermentino, Vernaccia · Sardegna IGT · Contini", FRESCO, "16")]),
 ]),
 ("I Rosati", "Rosé wines", [
  (IT, "Toscana", [
    v("Dea", "Sangiovese, Canaiolo, Syrah · Toscana IGT · Tenuta del Buonamico", FRESCO, "27"),
    v("Scalabrone", "Cabernet Sauvignon, Merlot, Syrah · Bolgheri DOC", STRUTT, "32"),
    v("Acqua di Venus", "Sangiovese, Vermentino, Pinot grigio, Merlot, Chardonnay, Syrah · Toscana IGT · Ruffino", FRESCO, "25"),
    v("Isy Rosé", "Syrah · Toscana IGT · La Fralluca", STRUTT, "33")]),
  (IT, "Liguria", [
    v("Atys Rosé", "Sangiovese · Liguria di Levante IGT · Tenuta La Ghiaia", FRESCO, "25")]),
  (IT, "Sardegna", [
    v("Diffidente", "Cannonau · Sardegna DOC · Tenuta Asinara", STRUTT, "30"),
    v("Tharros", "Cannonau, Nieddera · I Giganti Rosa IGT · Contini", FRESCO, "27")]),
  (IT, "Sicilia", [
    v("Scalunera", "Nerello Mascalese · Etna Rosato DOC · Torre Mora", STRUTT, "28")]),
 ]),
 ("Le Bollicine", "Sparkling wines", [
  (None, "", [v("Le Bollicine selezionate Cusin", "", "", "28")]),
  (IT, "Trentino Alto Adige", [
    v("Levii Pas Dosé", "Chardonnay millesimato · Metodo classico · Trento DOC", MINERALE, "50", ZERO + ". Rifermentazione in bottiglia"),
    v("Levii Riserva", "Chardonnay, Pinot nero millesimato · Metodo classico · Trento DOC", STRUTT, "40", "Affinamento prolungato. Rifermentazione in bottiglia"),
    v("Levii Extra Brut", "Chardonnay millesimato · Metodo classico · Trento DOC", MINERALE, "35", EXTRA + ". Rifermentazione in bottiglia"),
    v("Levii Brut", "Chardonnay millesimato · Metodo classico · Trento DOC", FRESCO, "28", BRUT + ". Rifermentazione in bottiglia"),
    v("Michei Extra Brut", "Chardonnay · Trento DOC · J. Hofstätter, Tenuta Maso Michei", MINERALE, "38", EXTRA)]),
  (IT, "Lombardia", [
    v("Freccianera Satèn 2021", "Chardonnay · Franciacorta DOCG Brut · Fratelli Berlucchi", MORBIDO, "46", BRUT, nuovo=NUOVO),
    v("Freccianera Extra Brut 2021", "Chardonnay, Pinot bianco, Pinot nero · Franciacorta DOCG · Fratelli Berlucchi", MINERALE, "40", EXTRA, nuovo=NUOVO),
    v("Freccianera Brut Nature 2021", "Chardonnay, Pinot nero · Franciacorta DOCG · Fratelli Berlucchi", MINERALE, "54", ZERO, nuovo=NUOVO),
    v("Freccianera 25 Blanc de Blancs", "Franciacorta DOCG Brut · Fratelli Berlucchi", FRESCO, "32", BRUT, nuovo=NUOVO),
    v("Marchese Antinori Cuvée Royale", "Pinot nero, Chardonnay, Pinot bianco · Franciacorta DOCG Brut · Antinori", MORBIDO, "50", BRUT),
    v("Marchese Antinori Blanc de Blancs", "Chardonnay · Franciacorta DOCG Brut · Tenuta Montenisa, Antinori", FRESCO, "48", BRUT)]),
  (IT, "Toscana", [
    v("Particolare", "Pinot bianco, Sémillon, Trebbiano toscano · Spumante Brut · Tenuta del Buonamico", MORBIDO, "30", BRUT)]),
  (FR, "Alsazia", [
    v("Charles Baur Crémant d'Alsace Brut", "Pinot gris, Pinot blanc, Chardonnay, Riesling, Auxerrois · Domaine Charles Baur", FRESCO, "32", BRUT)]),
 ]),
 ("Le Bollicine rosate", "Sparkling rosé wines", [
  (IT, "Trentino Alto Adige", [
    v("Levii Extra Brut Rosé", "Chardonnay, Pinot nero · Metodo classico · Trento DOC", MINERALE, "48", EXTRA + ". Rifermentazione in bottiglia")]),
  (IT, "Lombardia", [
    v("Marchese Antinori Rosé", "Franciacorta DOCG Brut · Tenuta Montenisa, Antinori", MORBIDO, "50", BRUT)]),
  (IT, "Toscana", [
    v("Particolare", "Sangiovese, Syrah · Spumante Brut · Tenuta del Buonamico", MORBIDO, "30", BRUT)]),
  (IT, "Sicilia", [
    v("Chiuse", "Etna Rosato DOC dosaggio zero · Torre Mora", MINERALE, "45", ZERO)]),
  (FR, "Alsazia", [
    v("Charles Baur Crémant d'Alsace Brut Rosé", "Pinot noir · Domaine Charles Baur", FRESCO, "38", BRUT)]),
 ]),
 ("Champagne", "Champagne", [
  (FR, "Champagne", [
    v("Dom Pérignon", "Chardonnay, Pinot noir · Brut", STRUTT, "340", BRUT),
    v("Krug Grande Cuvée", "Chardonnay, Pinot noir, Pinot meunier · Brut", STRUTT, "345", BRUT),
    v("Barnaut Grand Cru", "Chardonnay, Pinot noir · Bouzy · Brut", STRUTT, "94", BRUT),
    v("Malard", "Pinot noir, Chardonnay · Maison Malard", STRUTT, "88"),
    v("Larmandier Premier Cru", "Blanc de Blancs Brut · Larmandier Père & Fils", MINERALE, "80", BRUT),
    v("Christophe Dedet", "Blanc de Blancs, Chardonnay 100% · Vaudemange · Brut", FRESCO, "68", BRUT),
    v("Jamart Carte Blanche", "Pinot meunier 100% · Brut", FRESCO, "62", BRUT),
    v("The Petit Grand Cru", "Pinot noir 80%, Chardonnay 20% · Ambonnay · Brut", "Vivace e morbido", "53", BRUT),
    v("The Petit Grand Cru Rosé", "Rosé · Ambonnay · Brut", "Agrumato, fresco e con note floreali", "53", BRUT, nuovo=NUOVO),
    v("Boulard-Bauquaire Tradition", "Chardonnay 40%, Pinot noir 40%, Pinot meunier 20% · Brut", MORBIDO, "52", BRUT)]),
 ]),
 ("I Rossi", "Red wines", [
  (IT, "Toscana", [
    v("Brunello di Montalcino 2020", "Sangiovese · Montalcino DOCG · Fattoria dei Barbi", STRUTT, "118"),
    v("Brunello di Montalcino 2019", "Sangiovese · Montalcino DOCG · Fattoria dei Barbi", "Rotondo e persistente", "58"),
    v("Riverbero Riserva", "Cabernet Sauvignon, Cabernet franc · Bolgheri DOC · Campo al Noce", STRUTT, "49", "Affinamento prolungato"),
    v("Bruciato", "Cabernet Sauvignon, Merlot, Syrah · Bolgheri DOC · Tenuta Guado al Tasso", STRUTT, "45"),
    v("Pitis", "Syrah · Toscana IGT · La Fralluca", STRUTT, "42"),
    v("Miterre", "Cabernet Sauvignon, Cabernet franc, Syrah, Merlot · Bolgheri DOC · Campo al Noce", STRUTT, "33"),
    v("Assiolo", "Cabernet Sauvignon, Merlot, Cabernet franc · Bolgheri DOC · Campo al Noce", MORBIDO, "30"),
    v("Fillide", "Sangiovese, Syrah, Alicante Bouschet · Costa Toscana IGT · La Fralluca", STRUTT, "30"),
    v("Armonia Rosso", "Cabernet Sauvignon, Merlot, Syrah · Toscana IGT · Campo al Noce", FRESCO, "25"),
    v("Sangiovese", "Sangiovese biologico senza solfiti aggiunti · Toscana IGT · Fattoria dei Barbi", FRESCO, "24", "Biologico, senza solfiti aggiunti"),
    v("Ciliegiolo", "Ciliegiolo biologico senza solfiti aggiunti · Toscana IGT · Fattoria dei Barbi", FRESCO, "22", "Biologico, senza solfiti aggiunti"),
    v("Albatrone", "Sangiovese · Toscana IGT · Petricci e Del Pianta", FRESCO, "20")]),
  (IT, "Trentino Alto Adige", [
    v("Barthenau Vigna Sant'Urbano", "Pinot nero · Tenuta Barthenau, Mazzon · J. Hofstätter", STRUTT, "120"),
    v("Meczan 2023", "Pinot nero · Tenuta Barthenau, Mazzon · J. Hofstätter", FRESCO, "30")]),
  (FR, "Borgogna", [
    v("Mercurey Vieilles Vignes", "Pinot noir · Bourgogne · Philippe le Hardi", FRESCO, "45", "viti oltre 30 anni, uve più concentrate")]),
 ]),
]

# --- Ordine dentro ogni regione (8.12.2026, Gioacchino) -----------------------------------------------
# Non per prezzo: per stile, dal più leggero al più strutturato, così i prezzi risultano mescolati e il cliente
# sceglie per gusto. In ogni gruppo di stile vengono prima i vini da spingere; la bottiglia più cara della regione
# chiude il suo gruppo (resta come riferimento, ma non apre la lista). Il resto mantiene l'ordine di partenza.
STILI = ["fresco", "agrumato", "minerale", "vivace", "morbido", "rotondo", "strutturato"]


def stile(x):
    g = x["gusto"].lower()
    for i, k in enumerate(STILI):
        if g.startswith(k):
            return i
    return len(STILI)


def da_spingere(x):
    return ("Campo al Noce" in x["dett"] or x["nome"].startswith("Levii") or x["nome"] == "Chiuse"
            or "Charles Baur" in x["nome"] or x["nome"].startswith("Sal Do") or x["nome"].startswith("Kim Crawford"))


def riordina(vini):
    prezzi = [float(x["prezzo"].replace(",", ".")) for x in vini if x["prezzo"]]
    top = max(prezzi) if len(vini) > 2 and prezzi else None
    def chiave(ix):
        i, x = ix
        cara = x["prezzo"] and float(x["prezzo"].replace(",", ".")) == top and not da_spingere(x)
        return (stile(x), 0 if da_spingere(x) else 2 if cara else 1, i)
    return [x for _, x in sorted(enumerate(vini), key=chiave)]


for _, _, gruppi in CARTA:
    for k, (paese, reg, vini) in enumerate(gruppi):
        gruppi[k] = (paese, reg, riordina(vini))
    # anche le regioni: prima l'Italia, poi l'estero; dentro ciascuno, prima le regioni con vini da spingere
    ordine = sorted(enumerate(gruppi), key=lambda ig: (-1 if ig[1][0] is None else 0 if ig[1][0][1] == "Italia" else 1,
                                                      0 if any(da_spingere(x) for x in ig[1][2]) else 1, ig[0]))
    gruppi[:] = [g for _, g in ordine]


CALICI = [("Calice di bianco", "8"), ("Calice di rosato", "8"), ("Calice di rosso", "8"), ("Calice di bollicina bianca", "10"),
          ("Calice di bollicina rosata", "10"), ("Calice di Franciacorta", "14"), ("Calice di Champagne", "23")]

IMG = QUI / "sorgenti" / "vini-img"
COLORI = {"I Bianchi": "#e2cd86", "Le mezze bottiglie": "#e2cd86", "I Rosati": "#dcb0aa", "Le Bollicine": "#e6d6ac",
          "Le Bollicine rosate": "#dcb0aa", "Champagne": "#8fa8c4", "I Rossi": "#8d3d4b"}
SAGOME = {"Toscana": "toscana", "Trentino Alto Adige": "trentino", "Lombardia": "lombardia", "Veneto": "veneto",
          "Umbria": "umbria", "Liguria": "liguria", "Puglia": "puglia", "Sicilia": "sicilia", "Sardegna": "sardegna",
          "Marlborough": "nuovazelanda", "California": "california", "Mosella": "germania"}
BANDIERE = {"Italia": "it", "Francia": "fr", "Nuova Zelanda": "nz", "Stati Uniti": "us", "Germania": "de"}
Y0, YMAX = 100, 798          # area dei vini (pt)

CSS = """
@page { size: 595.3pt 841.9pt; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Cormorant Garamond", Garamond, serif; color: #152b61; background: #fff; font-variant-numeric: lining-nums; }
.pg { position: relative; width: 595.3pt; height: 841.9pt; overflow: hidden; break-after: page; }
.pg > * { position: absolute; }
.tbd { background: #fff0a0; box-shadow: 0 0 0 1.5px #fff0a0; }
.bott { left: 131pt; top: 37pt; width: 66pt; height: 23pt; object-fit: contain; object-position: left center; }
.tit { left: 215pt; top: 22pt; font-size: 21pt; font-weight: 600; letter-spacing: .32em; white-space: nowrap; }
/* linea dell'intestazione: un riempimento di spessore fisso (non un bordo da 1px, che nel PDF cambia spessore) */
.filo { left: 196pt; top: 48pt; width: 334pt; height: .9pt; background: #b8975a; }
.sot { left: 215pt; top: 52pt; font-size: 15pt; font-style: italic; color: #675e53; letter-spacing: .06em; }
/* bandiere 320×400 px a 52×65 pt: l'asta (righe 45–51) sta a 7,9 pt dal bordo alto */
.band { width: 52pt; height: 65pt; }
.reg { left: 122pt; display: flex; align-items: center; gap: 12pt; height: 42pt; }
.reg .m { width: 58pt; height: 48pt; margin: -3pt 0; flex: none; display: flex; align-items: center; justify-content: center; }
.reg h2 { font-size: 21pt; font-weight: 600; }
.reg .paese { font-size: 9pt; font-weight: 700; letter-spacing: .26em; text-transform: uppercase; color: #675e53; margin-left: 2pt; }
.v { left: 122pt; width: 392pt; }
.v h3 { font-size: 13.5pt; line-height: 16pt; font-weight: 700; }
.v h3 .nuovo { font-size: 7.5pt; font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: #b8975a; margin-left: 5pt; vertical-align: 1.5pt; }
.v .d { font-size: 13pt; line-height: 15.5pt; font-weight: 400; }
.v .g { font-size: 12pt; line-height: 15pt; font-style: italic; color: #675e53; }
.pz { left: 522pt; width: 30pt; text-align: center; font-size: 13.5pt; font-weight: 700; }
/* linea dei prezzi: riempimento di 0,75 pt (spessore fisso) centrato su X_LINEA; le bandiere sono centrate sulla stessa x */
.riga { left: 518.6pt; width: .75pt; background: #d6c6a5; }
.piede { left: 113.4pt; width: 433.4pt; top: 806pt; border-top: 1px solid rgba(21,43,97,.25); padding-top: 6pt;
  display: flex; justify-content: space-between; font-size: 8pt; letter-spacing: .24em; text-transform: uppercase; color: #675e53; }
#misura { position: absolute; left: 0; top: 0; width: 392pt; }
"""

HEAD = """<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Carta dei vini</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&display=swap">
<style>{css}</style></head><body>"""


def dim_sagoma(nome, lato=33, maxw=58, maxh=48):
    """Misure (pt) di una sagoma: stessa superficie apparente per tutte (lato del quadrato equivalente),
    senza superare il riquadro maxw × maxh. Così una regione lunga e stretta non sembra più piccola delle altre."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(IMG / f"reg-{nome}.png").convert("RGBA"))[:, :, 3] / 255.0
    h_px, w_px = a.shape
    sc = lato / (a.sum() ** 0.5)
    w, h = w_px * sc, h_px * sc
    r = min(1, maxw / w, maxh / h)
    return w * r, h * r


_TINTE = {}


def tinta(nome, col):
    """PNG già colorato (colore pieno + trasparenza della sagoma). Sostituisce le maschere CSS, che nel PDF di Chrome
    lasciavano una linea sottile sul bordo dell'immagine (8.12.2026)."""
    import base64, io
    import numpy as np
    from PIL import Image
    if (nome, col) not in _TINTE:
        a = np.asarray(Image.open(IMG / nome).convert("RGBA"))[:, :, 3]
        rgba = np.zeros(a.shape + (4,), dtype=np.uint8)
        rgba[:, :, :3] = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
        rgba[:, :, 3] = a
        buf = io.BytesIO(); Image.fromarray(rgba).save(buf, "PNG")
        _TINTE[(nome, col)] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    return _TINTE[(nome, col)]


def dati(nome):
    import base64
    return "data:image/png;base64," + base64.b64encode((IMG / nome).read_bytes()).decode()


def prezzo(p):
    return p if p else '<span class="tbd">—</span>'


def dett(x):
    parti = x["dett"].split(" · ")
    return parti[0] + (" – " + ", ".join(parti[1:]) if len(parti) > 1 else "")


def vino_html(x):
    nuovo = '<span class="nuovo">novità</span>' if x["nuovo"] else ""
    g = "Gusto al palato: " + x["gusto"] if x["gusto"] else ""
    if x["nota"]:
        g = (g + " - " if g else "") + x["nota"][0].upper() + x["nota"][1:]
    d = f'<p class="d">{dett(x)}</p>' if x["dett"] else ""
    gg = f'<p class="g">{g}</p>' if g else ""
    return f'<h3>{x["nome"]}{nuovo}</h3>{d}{gg}'


X_LINEA = 518.6 + .375            # asse delle linee dei prezzi (pt)
X_BAND = X_LINEA - 26              # bandiera larga 52 pt, centrata sull'asse


def bandiera(paese, left, top):
    return f'<img class="band" src="{(IMG / ("bandiera-" + BANDIERE[paese] + ".png")).as_uri()}" style="left:{left}pt;top:{top}pt">'


def misura(pg, html_blocchi):
    pg.set_content(HEAD.format(css=CSS) + '<div id="misura">' + "".join(f'<div class="v" style="position:static">{h}</div>' for h in html_blocchi) + "</div></body></html>")
    pg.evaluate("document.fonts.ready")
    return pg.evaluate("[...document.querySelectorAll('#misura > .v')].map(e => e.getBoundingClientRect().height * 0.75)")


def impagina(pg):
    pagine = []   # ogni pagina: dict(sezione, voci: [(tipo, dati, y)])
    for tit, en, gruppi in CARTA:
        tutti = [x for _, _, vini in gruppi for x in vini]
        alt = misura(pg, [vino_html(x) for x in tutti])
        hh = dict(zip(map(id, tutti), alt))
        cur = {"sez": (tit, en), "voci": []}; y = Y0
        for paese, reg, vini in gruppi:
            for i, x in enumerate(vini):
                h = hh[id(x)] + 6
                serve = h + (50 if i == 0 else 0)
                if y + serve > YMAX:
                    pagine.append(cur); cur = {"sez": (tit, en), "voci": []}; y = Y0
                    if i > 0:
                        cur["voci"].append(("reg", (paese, reg), y)); y += 50
                if paese is None and y < 118:     # voce senza regione in cima alla pagina: stacco dalla punta della bandiera
                    y = 118
                if i == 0 and reg:
                    cur["voci"].append(("reg", (paese, reg), y)); y += 50
                cur["voci"].append(("vino", x, y, h)); y += h
            y += 6
        pagine.append(cur)
    return pagine


def pagina_html(p, num):
    tit, en = p["sez"]
    col = COLORI[tit]
    paesi = [d[0][1] for t, d, *_ in p["voci"] if t == "reg" and d[0]]
    paese_testa = paesi[0] if paesi else "Italia"
    stretto = ' style="letter-spacing:.12em"' if len(tit) > 16 else ""     # titoli lunghi: non arrivano alla bandiera
    # 8.12.2026: la linea va sotto la bottiglia (prima nel codice) e parte da dietro la bottiglia
    bande = [(40.6, 105.6)]      # bandiere della pagina (alto, basso): le linee dei prezzi si fermano prima
    h = (f'<div class="filo" style="left:170pt;width:{X_BAND + 6.7 - 170:.1f}pt"></div><img class="bott" src="{tinta("bottiglia.png", col)}"><div class="tit"{stretto}>{tit.upper()}</div>'
         f'<div class="sot">{en}</div>' + bandiera(paese_testa, X_BAND, 40.6))      # asta centrata sulla linea (48,45 pt)
    blocco = None
    righe = []
    for t, d, y, *rest in p["voci"]:
        if t == "reg":
            paese, reg = d
            if paese is None:
                continue
            m = SAGOME.get(reg, "francia" if paese[1] == "Francia" else None)
            if m:
                w, hh_ = dim_sagoma(m)
                mm = f'<div class="m"><img src="{tinta("reg-" + m + ".png", col)}" style="width:{w:.1f}pt;height:{hh_:.1f}pt"></div>'
            else:
                mm = '<div class="m"></div>'
            nome = reg if paese[1] == "Italia" else reg
            pa = "" if paese[1] == "Italia" else f'<span class="paese">{paese[1]}</span>'
            h += f'<div class="reg" style="top:{y}pt">{mm}<h2>{nome}</h2>{pa}</div>'
            if paese[1] != paese_testa:
                h += bandiera(paese[1], X_BAND, y - 12)
                bande.append((y - 12, y + 53))
            if blocco:
                righe.append(blocco)
            blocco = None
        else:
            hh = rest[0]
            h += f'<div class="v" style="top:{y}pt">{vino_html(d)}</div><div class="pz" style="top:{y + (16 if d["dett"] else 0)}pt">{prezzo(d["prezzo"])}</div>'
            blocco = (blocco[0] if blocco else y - 3, y + hh - 6)
    if blocco:
        righe.append(blocco)
    for a, b in righe:
        for ta, tb in bande:            # niente linea sopra una bandiera: si accorcia il tratto
            if a < tb + 5 and b > ta - 5:
                if ta - 5 > a:
                    b = min(b, ta - 5)
                else:
                    a = max(a, tb + 5)
        if b - a > 8:
            h += f'<div class="riga" style="top:{a}pt;height:{b - a}pt"></div>'
    h += f'<div class="piede"><span>Cusin · Carta dei vini</span><span>{num}</span></div>'
    return f'<div class="pg">{h}</div>'


def calici_html():
    h = (f'<img src="{(IMG / "calici.png").as_uri()}" style="left:122pt;top:75pt;width:138pt">'
         '<div class="tit" style="left:122pt;top:24pt">SERVIZIO</div><div class="sot" style="left:122pt;top:52pt">Service</div>'
         '<div class="filo" style="left:122pt;width:408pt"></div>'
         '<h2 style="left:122pt;top:225pt;font-size:17pt;font-weight:600">Al calice <span style="font-weight:400;font-style:italic;color:#675e53">· By the glass</span></h2>'
         '<p style="left:122pt;top:252pt;width:400pt;font-size:13pt;line-height:17pt">Per ogni tipologia una selezione di etichette in rotazione. Prezzo per calice.'
         '<br><i style="color:#675e53">For each type a selection of rotating labels. Price per glass.</i></p>')
    y = 330
    for n, p in CALICI:
        h += f'<div class="v" style="top:{y}pt"><h3 style="font-weight:600">{n}</h3></div><div class="pz" style="top:{y}pt">{p}</div>'
        y += 30
    h += f'<div class="riga" style="top:322pt;height:{y - 322}pt"></div>'
    h += '<div class="piede"><span>Cusin · Carta dei vini</span><span>1</span></div>'
    return f'<div class="pg">{h}</div>'


def indice_html(voci):
    h = (f'<img src="{(IMG / "lista-vitigni.png").as_uri()}" style="left:329pt;top:0;width:266pt">'
         f'<img src="{(QUI / "sorgenti" / "cusin-monogramma-blu.png").as_uri()}" style="left:122pt;top:60pt;height:34pt">'
         '<div style="left:122pt;top:104pt;font-size:9pt;font-weight:700;letter-spacing:.32em">CUSIN · ANTIGNANO</div>'
         '<div style="left:122pt;top:370pt;font-size:62pt;line-height:70pt;font-weight:400">INDICE</div>'
         '<div class="riga" style="left:386pt;top:378pt;height:400pt;background:#152b61"></div>')
    y = 470
    for t, n in voci:
        h += (f'<div style="left:122pt;top:{y}pt;width:250pt;text-align:center;font-size:13.5pt;font-weight:700;letter-spacing:.08em">{t.upper()}</div>'
              f'<div style="left:400pt;top:{y}pt;width:146pt;text-align:center;font-size:13.5pt;font-weight:700">{n}</div>')
        y += 36
    return f'<div class="pg">{h}</div>'


def main():
    out = QUI / "pdf" / "Carta-dei-Vini-2026_Proposta-Cusin.pdf"
    html = QUI / "sorgenti" / "carta-vini.generato.html"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        apri(pg, (QUI / "sorgenti" / "menu.html").as_uri())     # carica i caratteri una volta
        pagine = impagina(pg)
        corpo, voci, n = [calici_html()], [("Calici", "1")], 2
        for tit, _, _ in CARTA:
            mie = [p for p in pagine if p["sez"][0] == tit]
            voci.append(({"Le mezze bottiglie": "Mezze bottiglie"}.get(tit, tit.replace("I ", "").replace("Le ", "")), str(n) if len(mie) == 1 else f"{n} - {n + len(mie) - 1}"))
            for p in mie:
                corpo.append(pagina_html(p, n)); n += 1
        doc = HEAD.format(css=CSS.replace("BOTT", dati("bottiglia.png"))) + indice_html(voci) + "".join(corpo) + "</body></html>"
        html.write_text(doc, encoding="utf-8")
        apri(pg, html.as_uri())
        pg.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        b.close()
    print("creato pdf/" + out.name, n, "pagine", voci)


if __name__ == "__main__":
    main()
