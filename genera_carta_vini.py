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
NUOVO = True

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
    v("Vivia", "Vermentino, Ansonica, Viognier · Maremma DOC · Fattoria Le Mortelle", FRESCO, "24"),
    v("Vivi", "Vermentino · Toscana IGT · Tenuta del Buonamico, Montecarlo (Lucca)", MINERALE, "25"),
    v("Etichetta Bianca", "Trebbiano, Pinot bianco, Malvasia, Sémillon, Sauvignon · Montecarlo DOC · Tenuta del Buonamico", FRESCO, "26"),
    v("M.I.O.", "Viognier · Toscana IGT · Tenuta del Buonamico", MORBIDO, "26")]),
  (IT, "Trentino Alto Adige", [
    v("Terlaner 2025", "Pinot bianco, Chardonnay, Sauvignon · Alto Adige Terlano DOC · Cantina Terlano", FRESCO, None, nuovo=NUOVO),
    v("Chardonnay 2025", "Chardonnay · Alto Adige DOC · Cantina Terlano", MORBIDO, None, nuovo=NUOVO),
    v("Gewürztraminer 2025", "Gewürztraminer · Alto Adige DOC · Cantina Terlano", MORBIDO, None, nuovo=NUOVO),
    v("Müller Thurgau 2025", "Müller Thurgau · Alto Adige DOC · Cantina Terlano", FRESCO, None, nuovo=NUOVO),
    v("Pinot Grigio 2025", "Pinot grigio · Alto Adige DOC · Cantina Terlano", FRESCO, None, nuovo=NUOVO),
    v("Kreuth 2025", "Chardonnay · Alto Adige Terlano DOC · Cantina Terlano", MORBIDO, None, nuovo=NUOVO),
    v("Vorberg 2024", "Pinot bianco Riserva · Alto Adige Terlano DOC · Cantina Terlano", STRUTT, None, nuovo=NUOVO),
    v("Winkl 2025", "Sauvignon · Alto Adige Terlano DOC · Cantina Terlano", FRESCO, None, nuovo=NUOVO),
    v("Castel Rechtental Riserva 2022", "Gewürztraminer · Alto Adige DOC · J. Hofstätter", MORBIDO, "52"),
    v("Oberkerschbaum Riserva 2022", "Sauvignon · Alto Adige DOC · J. Hofstätter", STRUTT, "52"),
    v("Barthenau Riserva 2022", "Pinot bianco · Alto Adige DOC · J. Hofstätter", STRUTT, "52"),
    v("Chardonnay", "Chardonnay · J. Hofstätter", MORBIDO, "27"),
    v("Sauvignon", "Sauvignon · J. Hofstätter", FRESCO, "28"),
    v("Pinot Grigio", "Pinot grigio · J. Hofstätter", FRESCO, "26"),
    v("Gewürztraminer", "Gewürztraminer · J. Hofstätter", MORBIDO, "28"),
    v("De Vite", "Sauvignon, Pinot bianco, Müller Thurgau · J. Hofstätter", FRESCO, "25"),
    v("Müller Thurgau", "Müller Thurgau · J. Hofstätter", FRESCO, "23"),
    v("Maso Furli Sauvignon", "Sauvignon biologico · DOC · Maso Furli", FRESCO, "29", "Biologico"),
    v("Maso Furli Chardonnay", "Chardonnay biologico · DOC · Maso Furli", MORBIDO, "29", "Biologico")]),
  (IT, "Lombardia", [
    v("Ca' Brusade", "Chardonnay · Curtefranca DOC · Freccianera, Fratelli Berlucchi", MORBIDO, None, nuovo=NUOVO)]),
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
    v("Sancerre", "Sauvignon blanc · Sancerre, Loira · Serge Laporte", MINERALE, None, nuovo=NUOVO),
    v("Chenin 2025", "Chenin blanc · Loira · Domaine des Hautes Ouches", MORBIDO, "38")]),
  (NZ, "Marlborough", [
    v("Kim Crawford 2023", "Sauvignon blanc · Marlborough · Ruffino", FRESCO, "32")]),
  (US, "California", [
    v("Sal Do 2021", "Chenin blanc · Oakville · The Prisoner Wine Company", MORBIDO, "30")]),
 ]),
 ("Le mezze bottiglie", "Half bottles · 37,5 cl", [
  (IT, "Toscana", [
    v("Vivi", "Vermentino · Toscana IGT · Tenuta del Buonamico", MINERALE, None, nuovo=NUOVO),
    v("Etichetta Bianca", "Trebbiano, Pinot bianco, Malvasia, Sémillon, Sauvignon · Montecarlo DOC · Tenuta del Buonamico", FRESCO, None, nuovo=NUOVO)]),
  (IT, "Trentino Alto Adige", [
    v("Gewürztraminer", "Gewürztraminer · Alto Adige DOC · J. Hofstätter", MORBIDO, None, nuovo=NUOVO)]),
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
    v("Freccianera Satèn 2021", "Chardonnay · Franciacorta DOCG Brut · Fratelli Berlucchi", MORBIDO, None, BRUT, nuovo=NUOVO),
    v("Freccianera Extra Brut 2021", "Chardonnay, Pinot bianco, Pinot nero · Franciacorta DOCG · Fratelli Berlucchi", MINERALE, None, EXTRA, nuovo=NUOVO),
    v("Freccianera Brut Nature 2021", "Chardonnay, Pinot nero · Franciacorta DOCG · Fratelli Berlucchi", MINERALE, None, ZERO, nuovo=NUOVO),
    v("Freccianera 25 Blanc de Blancs", "Franciacorta DOCG Brut · Fratelli Berlucchi", FRESCO, None, BRUT, nuovo=NUOVO),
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
  (IT, "Veneto", [
    v("Bellussì", "Glera, Pinot nero · Valdobbiadene DOC millesimato · Bellussì", MINERALE, "30", "secco, residuo zuccherino 9–10 g/l")]),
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
    v("Paul Goerg", "Pinot noir · Cuvée Extra Brut", MINERALE, "65", EXTRA),
    v("Jamart Carte Blanche", "Pinot meunier 100% · Brut", FRESCO, "62", BRUT),
    v("The Petit Grand Cru", "Pinot noir 80%, Chardonnay 20% · Ambonnay · Brut", "Vivace e morbido", "60", BRUT),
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

CALICI = [("Calice di bianco", "8"), ("Calice di rosato", "8"), ("Calice di rosso", "8"), ("Calice di bollicina bianca", "10"),
          ("Calice di bollicina rosata", "10"), ("Calice di Franciacorta", "14"), ("Calice di Champagne", "23")]

CSS = """
@page { size: A4; margin: 13mm 17mm 16mm 40mm; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Cormorant Garamond", Garamond, serif; font-weight: 500; font-variant-numeric: lining-nums; color: #152b61; background: #fff; }
.tbd { background: #fff0a0; box-shadow: 0 0 0 1.5px #fff0a0; }
.flag { font-family: "Noto Color Emoji"; font-size: 13px; margin-right: 2.2mm; }
section.sez { break-before: page; --acc: #b8975a; }
section.bianchi { --acc: #b8975a; } section.rosati { --acc: #c27b7b; } section.bolle { --acc: #a99060; }
section.bollerosa { --acc: #c27b7b; } section.champagne { --acc: #8a7a4a; } section.rossi { --acc: #7a2335; } section.mezze { --acc: #5d7a8c; }
.testa { margin-bottom: 8mm; padding-bottom: 4mm; border-bottom: 1px solid var(--acc); display: flex; align-items: baseline; justify-content: space-between; }
.testa .k { font-size: 10px; font-weight: 700; letter-spacing: .32em; text-transform: uppercase; color: var(--acc); }
.testa h1 { font-weight: 500; font-style: italic; font-size: 44px; line-height: 44px; margin-top: 1.5mm; }
.testa .en { font-size: 11px; letter-spacing: .24em; text-transform: uppercase; color: #675e53; text-align: right; }
h2.reg { display: flex; align-items: center; margin: 6mm 0 3mm; break-after: avoid; }
h2.reg .r { font-style: italic; font-weight: 600; font-size: 21px; }
h2.reg .p { font-size: 10px; font-weight: 700; letter-spacing: .26em; text-transform: uppercase; color: #675e53; margin-left: 3mm; }
.vino { margin-bottom: 3mm; break-inside: avoid; padding-left: 3mm; border-left: 2px solid transparent; }
.vino.nuovo { border-left-color: var(--acc); }
.riga { display: flex; align-items: baseline; gap: 2mm; }
.riga h3 { font-weight: 700; font-size: 16.5px; line-height: 19px; }
.riga .lead { flex: 1; border-bottom: 1px dotted rgba(21,43,97,.35); transform: translateY(-3px); }
.riga .pz { font-weight: 700; font-size: 16.5px; }
.vit { font-style: italic; font-size: 14px; line-height: 17px; }
.den { font-size: 12.5px; line-height: 16px; color: #675e53; }
.den .gu { font-size: 9.5px; font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: var(--acc); margin-left: 2mm; white-space: nowrap; }
.den .gu::before { content: "◆ "; font-size: 8px; }
.intro { font-size: 14px; line-height: 19px; max-width: 128mm; margin: 0 0 6mm; }
.intro i { display: block; color: #675e53; font-size: 12.5px; }
.legenda { margin-top: 8mm; font-size: 13px; line-height: 20px; }
.legenda b { font-size: 9.5px; letter-spacing: .2em; text-transform: uppercase; color: #a99060; }
"""

HEAD = """<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Carta dei vini</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap">
<style>{css}</style></head><body>"""


def prezzo(p):
    return p if p else '<span class="tbd">—</span>'


def vino_html(x):
    parti = x["dett"].split(" · ")
    vit = parti[0] if parti else ""
    den = " · ".join(parti[1:])
    gusto = f'<span class="gu">{x["gusto"]}</span>' if x["gusto"] else ""
    nota = f' · {x["nota"]}' if x["nota"] else ""
    righe = ""
    if vit:
        righe += f'<p class="vit">{vit}</p>'
    if den or gusto or nota:
        righe += f'<p class="den">{den}{nota}{gusto}</p>'
    cl = "vino nuovo" if x["nuovo"] else "vino"
    return f'<div class="{cl}"><div class="riga"><h3>{x["nome"]}</h3><span class="lead"></span><span class="pz">{prezzo(x["prezzo"])}</span></div>{righe}</div>'


CLASSI = {"I Bianchi": "bianchi", "Le mezze bottiglie": "mezze", "I Rosati": "rosati", "Le Bollicine": "bolle",
          "Le Bollicine rosate": "bollerosa", "Champagne": "champagne", "I Rossi": "rossi"}


def testa(tit, en):
    return f'<div class="testa"><div><p class="k">Carta dei vini</p><h1>{tit}</h1></div><p class="en">{en}</p></div>'


def contenuto():
    out = ['<section class="sez">' + testa("Al calice", "By the glass") +
           '<p class="intro">Per ogni tipologia, una selezione di etichette in rotazione. Prezzo per calice.<i>For each type, a rotating selection of labels. Price per glass.</i></p>'
           + "".join(vino_html(v(n, "", "", p)) for n, p in CALICI) + "</section>"]
    for tit, en, gruppi in CARTA:
        h = f'<section class="sez {CLASSI[tit]}">' + testa(tit, en)
        for paese, reg, vini in gruppi:
            if paese:
                h += (f'<h2 class="reg"><span class="flag">{paese[0]}</span><span class="r">{reg}</span>'
                      f'<span class="p">{paese[1]}</span></h2>')
            h += "".join(vino_html(x) for x in vini)
        out.append(h + "</section>")
    return HEAD.format(css=CSS) + "".join(out) + "</body></html>"


def indice(pagine):
    righe = "".join(f'<div class="vino"><div class="riga"><h3 style="font-weight:600">{t}</h3><span class="lead"></span><span class="pz">{p}</span></div></div>' for t, p in pagine)
    leg = ("<p class='legenda'><b>Come leggere la carta</b><br>"
           "Sotto il nome trovate i vitigni, poi la denominazione e la cantina. La parola colorata dice il carattere del vino: "
           "fresco e sapido, morbido e rotondo, minerale, strutturato e persistente.<br>"
           "Il filetto colorato accanto a un vino segna le etichette entrate in carta questa stagione.</p>")
    return HEAD.format(css=CSS.replace("margin: 13mm 17mm 16mm 40mm", "margin: 0")) + f"""<section style="padding: 40mm 17mm 11mm 40mm">
<img src="{(QUI/"sorgenti"/"cusin-monogramma-blu.png").as_uri()}" alt="" style="height:12mm;display:block;margin-bottom:8mm">
<p style="font-size:10px;font-weight:700;letter-spacing:.32em;color:#a99060">CUSIN · ANTIGNANO</p>
<h1 style="font-weight:500;font-style:italic;font-size:56px;line-height:58px;margin:2mm 0 1mm">Carta dei vini</h1>
<p style="font-size:11px;letter-spacing:.24em;color:#675e53;margin-bottom:12mm">WINE LIST · 2026</p>
<div style="max-width: 120mm">{righe}</div>{leg}</section></body></html>"""


def main():
    tmp = QUI / "sorgenti" / "carta-vini.generato.html"
    tmp_i = QUI / "sorgenti" / "carta-vini-indice.generato.html"
    corpo_pdf, indice_pdf, out = QUI / "pdf" / "_vini_corpo.pdf", QUI / "pdf" / "_vini_indice.pdf", QUI / "pdf" / "Carta-dei-Vini-2026_Proposta-Cusin.pdf"
    tmp.write_text(contenuto(), encoding="utf-8")
    foot = ('<div style="width:100%; font-family: Georgia, serif; font-size: 7.5px; letter-spacing: 2.5px; color: #675e53; '
            'padding: 0 17mm 0 40mm; display: flex; justify-content: space-between;"><span>CUSIN · CARTA DEI VINI</span><span class="pageNumber"></span></div>')
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        apri(pg, tmp.as_uri())
        pg.pdf(path=str(corpo_pdf), prefer_css_page_size=True, print_background=True, display_header_footer=True,
               header_template="<span></span>", footer_template=foot)
        d = fitz.open(corpo_pdf)
        titoli = ["Al calice"] + [t for t, _, _ in CARTA]
        pagine = []
        for t in titoli:
            n = next(i + 1 for i, p in enumerate(d) if t in p.get_text().split("\n")[:6])
            pagine.append((t, str(n)))
        tmp_i.write_text(indice(pagine), encoding="utf-8")
        apri(pg, tmp_i.as_uri())
        pg.pdf(path=str(indice_pdf), prefer_css_page_size=True, print_background=True)
        b.close()
    o = fitz.open(indice_pdf)
    o.insert_pdf(fitz.open(corpo_pdf))
    o.save(out)
    corpo_pdf.unlink(); indice_pdf.unlink()
    print("creato pdf/" + out.name, len(o), "pagine", pagine)


if __name__ == "__main__":
    main()
