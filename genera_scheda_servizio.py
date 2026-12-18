#!/usr/bin/env python3
"""Scheda di servizio compilabile: tavoli divisi per sala, persone e portate
di terra e di mare (antipasto, primo, secondo, dolce).

Uscita: pdf/Scheda-servizio-tavoli.pdf (A4 orizzontale, campi compilabili,
subtotali per sala e totale calcolati da soli nei lettori che lo consentono:
Acrobat Reader, Chrome, Edge).

    python3 genera_scheda_servizio.py
"""
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DictionaryObject, NameObject,
                           TextStringObject)
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

BASE = Path(__file__).parent
OUT = BASE / "pdf" / "Scheda-servizio-tavoli.pdf"
TMP = BASE / "pdf" / ".scheda-servizio-tmp.pdf"
LOGO = BASE / "sorgenti" / "cusin-monogramma-blu.png"

BLU = HexColor("#152b61")
CHAMPAGNE = HexColor("#d6c6a5")
CARTA = HexColor("#f4ede2")
GRIGIO = HexColor("#675e53")

# (nome sala, chiave, [(etichetta tavolo, chiave tavolo)])
SALE = [
    ("Sala interna", "int", [("6", "6"), ("5 (15)", "5")]),
    ("Saletta", "sal", [("10", "10"), ("11", "11")]),
    ("Sala esterna", "est", [("1", "1"), ("2", "2"), ("3", "3"),
                             ("4 (14)", "4"), ("7", "7"), ("8", "8"),
                             ("9", "9")]),
]
PORTATE = [("A", "Antipasto"), ("P", "Primo"), ("S", "Secondo"), ("D", "Dolce")]
MENU = [("T", "Menù di terra"), ("M", "Menù di mare")]
NUM_COLS = ["pax"] + [m + p for m, _ in MENU for p, _ in PORTATE]

W, H = landscape(A4)
MX = 12 * mm
X0 = MX
COL_W = [26 * mm, 18 * mm] + [19 * mm] * 8 + [None]
COL_W[-1] = W - 2 * MX - sum(COL_W[:-1])  # note
XS = [X0]
for w in COL_W:
    XS.append(XS[-1] + w)

ROW_H = 9.5 * mm
BAND_H = 7 * mm
SUB_H = 7 * mm
TOT_H = 10 * mm

def vlines(c, ytop, ybot):
    for i, x in enumerate(XS[1:-1], start=1):
        big = i in (2, 6, 10)
        c.setLineWidth(1.1 if big else 0.4)
        c.setStrokeColor(BLU if big else CHAMPAGNE)
        c.line(x, ytop, x, ybot)


calc = {}   # campo -> lista dei campi da sommare
order = []  # ordine di calcolo


def num_field(c, name, x, y, w, h, bold=False, readonly=False):
    c.acroForm.textfield(
        name=name, x=x + 1.2 * mm, y=y + 1.2 * mm, width=w - 2.4 * mm,
        height=h - 2.4 * mm, fontName="Helvetica-Bold" if bold else "Helvetica",
        fontSize=12 if not bold else 11, borderWidth=0,
        fillColor=CARTA if readonly else None, textColor=BLU, forceBorder=False,
        fieldFlags="readOnly" if readonly else "", maxlen=3, value="",
        tooltip=name)


def main():
    c = canvas.Canvas(str(TMP), pagesize=(W, H))
    c.setTitle("Cusin · Scheda di servizio")
    c.setAuthor("Cusin")

    # --- intestazione
    top = H - 10 * mm
    if LOGO.exists():
        c.drawImage(str(LOGO), X0, top - 13 * mm, 13 * mm, 13 * mm,
                    mask="auto", preserveAspectRatio=True)
    c.setFillColor(BLU)
    c.setFont("Times-Roman", 22)
    c.drawString(X0 + 17 * mm, top - 8.5 * mm, "Scheda di servizio")
    c.setFont("Helvetica", 8)
    c.setFillColor(GRIGIO)
    c.drawString(X0 + 17 * mm, top - 13 * mm, "CUSIN  ·  TAVOLI E PORTATE")

    # data e servizio, compilabili
    fx = W - MX - 150 * mm
    c.setFont("Helvetica", 9)
    c.setFillColor(BLU)
    for lab, name, w in (("Data", "data", 45 * mm),
                         ("Servizio", "servizio", 40 * mm)):
        c.drawString(fx, top - 9 * mm, lab)
        lx = fx + c.stringWidth(lab, "Helvetica", 9) + 2 * mm
        c.setStrokeColor(CHAMPAGNE)
        c.line(lx, top - 10 * mm, lx + w, top - 10 * mm)
        c.acroForm.textfield(name=name, x=lx, y=top - 10 * mm + 0.5 * mm,
                             width=w, height=6 * mm, fontName="Helvetica",
                             fontSize=10, borderWidth=0, fillColor=white,
                             textColor=BLU, value="")
        fx = lx + w + 8 * mm

    # --- intestazione tabella
    y = top - 19 * mm
    hh = 13 * mm
    c.setFillColor(BLU)
    c.rect(X0, y - hh, W - 2 * MX, hh, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 9)

    def ctext(x0, x1, yy, s, font="Helvetica-Bold", size=9):
        c.setFont(font, size)
        c.drawCentredString((x0 + x1) / 2, yy, s)

    ctext(XS[0], XS[1], y - hh / 2 - 1.2 * mm, "TAVOLO")
    ctext(XS[1], XS[2], y - hh / 2 - 1.2 * mm, "PERSONE")
    ctext(XS[10], XS[11], y - hh / 2 - 1.2 * mm, "NOTE / ESIGENZE")
    for i, (_, lab) in enumerate(MENU):
        a, b = XS[2 + 4 * i], XS[6 + 4 * i]
        ctext(a, b, y - 5 * mm, lab.upper())
        c.setStrokeColor(CHAMPAGNE)
        c.setLineWidth(0.5)
        c.line(a + 3 * mm, y - 6.5 * mm, b - 3 * mm, y - 6.5 * mm)
        for j, (_, plab) in enumerate(PORTATE):
            ctext(XS[2 + 4 * i + j], XS[3 + 4 * i + j], y - 10.5 * mm,
                  plab, "Helvetica", 8)
    y -= hh

    grid_top = y
    tot_parts = {k: [] for k in NUM_COLS}

    for sala, sk, tavoli in SALE:
        # fascia della sala
        c.setFillColor(CHAMPAGNE)
        c.rect(X0, y - BAND_H, W - 2 * MX, BAND_H, stroke=0, fill=1)
        c.setFillColor(BLU)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(X0 + 3 * mm, y - BAND_H + 2.3 * mm, sala.upper())
        y -= BAND_H
        parts = {k: [] for k in NUM_COLS}
        for i, (lab, tk) in enumerate(tavoli):
            if i % 2:
                c.setFillColor(CARTA)
                c.rect(X0, y - ROW_H, W - 2 * MX, ROW_H, stroke=0, fill=1)
            c.setFillColor(BLU)
            c.setFont("Times-Bold", 15)
            if "(" in lab:
                n, rest = lab.split(" ", 1)
                c.drawString(X0 + 4 * mm, y - ROW_H + 3 * mm, n)
                c.setFont("Times-Roman", 10)
                c.setFillColor(GRIGIO)
                c.drawString(X0 + 4 * mm + c.stringWidth(n, "Times-Bold", 15)
                             + 1.5 * mm, y - ROW_H + 3 * mm, rest)
            else:
                c.drawString(X0 + 4 * mm, y - ROW_H + 3 * mm, lab)
            for ci, key in enumerate(NUM_COLS):
                name = f"t{tk}_{key}"
                num_field(c, name, XS[1 + ci], y - ROW_H, COL_W[1 + ci], ROW_H)
                parts[key].append(name)
            c.acroForm.textfield(
                name=f"t{tk}_note", x=XS[10] + 1.2 * mm, y=y - ROW_H + 1.2 * mm,
                width=COL_W[10] - 2.4 * mm, height=ROW_H - 2.4 * mm,
                fontName="Helvetica", fontSize=8, borderWidth=0,
                fillColor=None, textColor=BLU, value="",
                fieldFlags="multiline")
            c.setStrokeColor(CHAMPAGNE)
            c.setLineWidth(0.4)
            c.line(X0, y - ROW_H, W - MX, y - ROW_H)
            vlines(c, y, y - ROW_H)
            y -= ROW_H
        # subtotale della sala
        c.setFillColor(GRIGIO)
        c.setFont("Helvetica-Oblique", 8.5)
        c.drawRightString(XS[1] - 2 * mm, y - SUB_H + 2.3 * mm,
                          "Totale")
        for ci, key in enumerate(NUM_COLS):
            name = f"s{sk}_{key}"
            num_field(c, name, XS[1 + ci], y - SUB_H, COL_W[1 + ci], SUB_H,
                      bold=True, readonly=True)
            calc[name] = parts[key]
            order.append(name)
            tot_parts[key].append(name)
        c.setStrokeColor(BLU)
        c.setLineWidth(0.6)
        c.line(X0, y - SUB_H, W - MX, y - SUB_H)
        vlines(c, y, y - SUB_H)
        y -= SUB_H

    # totale generale
    c.setFillColor(BLU)
    c.rect(X0, y - TOT_H, W - 2 * MX, TOT_H, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(X0 + 3 * mm, y - TOT_H + 3.4 * mm, "TOTALE")
    for ci, key in enumerate(NUM_COLS):
        name = f"tot_{key}"
        num_field(c, name, XS[1 + ci], y - TOT_H, COL_W[1 + ci], TOT_H,
                  bold=True, readonly=True)
        calc[name] = tot_parts[key]
        order.append(name)
    bottom = y - TOT_H

    c.setStrokeColor(BLU)
    c.setLineWidth(0.8)
    c.rect(X0, bottom, W - 2 * MX, top - 19 * mm - bottom, stroke=1, fill=0)

    c.setFont("Times-Italic", 8)
    c.setFillColor(GRIGIO)
    c.drawCentredString(W / 2, 6 * mm, "Cusin · Scheda di servizio")
    c.save()
    add_calculations()


def js(code):
    return DictionaryObject({NameObject("/S"): NameObject("/JavaScript"),
                             NameObject("/JS"): TextStringObject(code)})


def add_calculations():
    r = PdfReader(str(TMP))
    w = PdfWriter()
    w.append(r)
    refs = {}
    for annot in w.pages[0]["/Annots"]:
        a = annot.get_object()
        name = a.get("/T")
        if name is None:
            continue
        refs[str(name)] = annot
        is_num = not (str(name).endswith("_note")
                      or str(name) in ("data", "servizio"))
        if not is_num:
            continue
        aa = DictionaryObject({
            NameObject("/K"): js("AFNumber_Keystroke(0, 0, 0, 0, '', true);"),
            NameObject("/F"): js(
                "if (event.value === '' || Number(event.value) === 0) "
                "event.value = ''; else AFNumber_Format(0, 0, 0, 0, '', true);"),
        })
        if str(name) in calc:
            fields = ", ".join(f'"{f}"' for f in calc[str(name)])
            aa[NameObject("/C")] = js(
                f'AFSimple_Calculate("SUM", new Array({fields}));')
        a[NameObject("/AA")] = aa
        a[NameObject("/Q")] = __import__("pypdf").generic.NumberObject(1)
    acro = w._root_object["/AcroForm"]
    acro[NameObject("/CO")] = ArrayObject([refs[n] for n in order])
    acro[NameObject("/NeedAppearances")] = \
        __import__("pypdf").generic.BooleanObject(True)
    w.add_metadata({"/Title": "Cusin · Scheda di servizio"})
    with open(OUT, "wb") as f:
        w.write(f)
    TMP.unlink()
    print(OUT)


if __name__ == "__main__":
    main()
