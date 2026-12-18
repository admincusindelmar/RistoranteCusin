#!/usr/bin/env python3
"""Schede di servizio compilabili: tavoli divisi per sala, persone e portate.

Uscite (A4 orizzontale, campi compilabili, subtotali per sala e totale
calcolati da soli nei lettori che lo consentono: Acrobat Reader, Chrome, Edge):
- pdf/Scheda-servizio-tavoli.pdf: terra e mare, 4 portate, senza totale
  persone;
- pdf/schede-servizio/Scheda-servizio_Terra-Mare_*.pdf: terra e mare, con la
  colonna «Totale persone» in fondo alla riga, nelle quattro sequenze
  (4 portate, antipasto in più, primo in più, antipasto e primo in più);
- pdf/schede-servizio/Scheda-servizio_Menu-unico_*.pdf: le stesse quattro
  sequenze con un menù unico.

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
MENU_TM = [("T", "Menù di terra"), ("M", "Menù di mare")]
MENU_UNICO = [("U", "Menù unico")]
A, P, S, D = ("A", "Antipasto"), ("P", "Primo"), ("S", "Secondo"), ("D", "Dolce")
A1, A2 = ("A1", "1° antipasto"), ("A2", "2° antipasto")
P1, P2 = ("P1", "1° primo"), ("P2", "2° primo")
SEQUENZE = [
    ("4-portate", "", [A, P, S, D]),
    ("antipasto-in-piu", "Antipasto in più", [A1, A2, P, S, D]),
    ("primo-in-piu", "Primo in più", [A, P1, P2, S, D]),
    ("antipasto-e-primo-in-piu", "Antipasto e primo in più",
     [A1, A2, P1, P2, S, D]),
]
DIR = BASE / "pdf" / "schede-servizio"

# (file, sottotitolo, menù, portate, colonna «totale persone»)
SCHEDE = [(OUT, "Terra e mare", MENU_TM, [A, P, S, D], False)]
for suff, sub, seq in SEQUENZE:
    SCHEDE.append((DIR / f"Scheda-servizio_Terra-Mare_{suff}.pdf",
                   " · ".join(x for x in ("Terra e mare", sub) if x),
                   MENU_TM, seq, True))
for suff, sub, seq in SEQUENZE:
    SCHEDE.append((DIR / f"Scheda-servizio_Menu-unico_{suff}.pdf",
                   " · ".join(x for x in ("Menù unico", sub) if x),
                   MENU_UNICO, seq, False))

W, H = landscape(A4)
MX = 12 * mm
X0 = MX
ROW_H = 9.5 * mm
BAND_H = 7 * mm
SUB_H = 7 * mm
TOT_H = 10 * mm


def num_field(c, name, x, y, w, h, bold=False, readonly=False):
    c.acroForm.textfield(
        name=name, x=x + 1.2 * mm, y=y + 1.2 * mm, width=w - 2.4 * mm,
        height=h - 2.4 * mm, fontName="Helvetica-Bold" if bold else "Helvetica",
        fontSize=12 if not bold else 11, borderWidth=0,
        fillColor=CARTA if readonly else None, textColor=BLU, forceBorder=False,
        fieldFlags="readOnly" if readonly else "", maxlen=3, value="",
        tooltip=name)


def genera(out, sottotitolo, menu, portate, col_tot):
    """Una scheda. Colonne: tavolo, per ogni menù persone + portate,
    [totale persone], note."""
    calc, order = {}, []
    gruppi = [[("pax", "Persone")] + portate for _ in menu]
    num_cols, labels, bounds = [], [], [1]
    for (mk, _), g in zip(menu, gruppi):
        for k, lab in g:
            num_cols.append(mk + k)
            labels.append(lab)
        bounds.append(len(num_cols) + 1)
    if col_tot:
        num_cols.append("tot")
        labels.append("Totale")
        bounds.append(len(num_cols) + 1)
    n = len(num_cols)
    avail = W - 2 * MX
    w_tav = 22 * mm
    w_num = min(18 * mm, (avail - w_tav - 42 * mm) / n)
    col_w = [w_tav] + [w_num] * n
    col_w.append(avail - sum(col_w))
    xs = [X0]
    for w in col_w:
        xs.append(xs[-1] + w)
    i_note = n + 1

    def vlines(c, ytop, ybot):
        for i, x in enumerate(xs[1:-1], start=1):
            big = i in bounds
            c.setLineWidth(1.1 if big else 0.4)
            c.setStrokeColor(BLU if big else CHAMPAGNE)
            c.line(x, ytop, x, ybot)

    TMP.parent.mkdir(parents=True, exist_ok=True)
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
    c.drawString(X0 + 17 * mm, top - 13 * mm,
                 "CUSIN  ·  " + sottotitolo.upper())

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
    c.rect(X0, y - hh, avail, hh, stroke=0, fill=1)
    c.setFillColor(white)

    def ctext(x0, x1, yy, s, font="Helvetica-Bold", size=9):
        c.setFont(font, size)
        c.drawCentredString((x0 + x1) / 2, yy, s)

    def portata(x0, x1, s, bold=False):
        f = "Helvetica-Bold" if bold else "Helvetica"
        if c.stringWidth(s, f, 8) <= (x1 - x0) - 1.5 * mm:
            ctext(x0, x1, y - 10.5 * mm, s, f, 8)
        else:  # su due righe: «2°» sopra, «antipasto» sotto
            a, b = s.split(" ", 1)
            size = 8
            while c.stringWidth(b, f, size) > (x1 - x0) - 1.2 * mm:
                size -= 0.25
            ctext(x0, x1, y - 8.9 * mm, a, f, size)
            ctext(x0, x1, y - 11.8 * mm, b, f, size)

    ctext(xs[0], xs[1], y - hh / 2 - 1.2 * mm, "TAVOLO")
    ctext(xs[i_note], xs[i_note + 1], y - hh / 2 - 1.2 * mm, "NOTE / ESIGENZE")
    for gi, (_, lab) in enumerate(menu):
        a, b = xs[bounds[gi]], xs[bounds[gi + 1]]
        ctext(a, b, y - 5 * mm, lab.upper())
        c.setStrokeColor(CHAMPAGNE)
        c.setLineWidth(0.5)
        c.line(a + 3 * mm, y - 6.5 * mm, b - 3 * mm, y - 6.5 * mm)
    for ci, lab in enumerate(labels):
        if col_tot and ci == n - 1:
            ctext(xs[n], xs[n + 1], y - 5 * mm, "TOTALE")
            ctext(xs[n], xs[n + 1], y - 10.5 * mm, "persone", "Helvetica", 8)
        else:
            portata(xs[1 + ci], xs[2 + ci], lab)
    y -= hh

    tot_parts = {k: [] for k in num_cols}
    pax_keys = [mk + "pax" for mk, _ in menu]

    for sala, sk, tavoli in SALE:
        c.setFillColor(CHAMPAGNE)
        c.rect(X0, y - BAND_H, avail, BAND_H, stroke=0, fill=1)
        c.setFillColor(BLU)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(X0 + 3 * mm, y - BAND_H + 2.3 * mm, sala.upper())
        y -= BAND_H
        parts = {k: [] for k in num_cols}
        for i, (lab, tk) in enumerate(tavoli):
            if i % 2:
                c.setFillColor(CARTA)
                c.rect(X0, y - ROW_H, avail, ROW_H, stroke=0, fill=1)
            if col_tot:
                c.setFillColor(CHAMPAGNE)
                c.setFillAlpha(0.35)
                c.rect(xs[n], y - ROW_H, w_num, ROW_H, stroke=0, fill=1)
                c.setFillAlpha(1)
            # numero del tavolo compilabile, già scritto con quello di sempre
            c.acroForm.textfield(
                name=f"t{tk}_tavolo", x=X0 + 1.2 * mm, y=y - ROW_H + 1.2 * mm,
                width=w_tav - 2.4 * mm, height=ROW_H - 2.4 * mm,
                fontName="Times-Bold", fontSize=14, borderWidth=0,
                fillColor=None, textColor=BLU, value=lab, maxlen=12)
            for ci, key in enumerate(num_cols):
                name = f"t{tk}_{key}"
                ro = key == "tot"
                num_field(c, name, xs[1 + ci], y - ROW_H, col_w[1 + ci],
                          ROW_H, bold=ro, readonly=False)
                if ro:
                    calc[name] = [f"t{tk}_{k}" for k in pax_keys]
                    order.append(name)
                parts[key].append(name)
            c.acroForm.textfield(
                name=f"t{tk}_note", x=xs[i_note] + 1.2 * mm,
                y=y - ROW_H + 1.2 * mm,
                width=col_w[i_note] - 2.4 * mm, height=ROW_H - 2.4 * mm,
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
        c.drawRightString(xs[1] - 2 * mm, y - SUB_H + 2.3 * mm, "Totale")
        for ci, key in enumerate(num_cols):
            name = f"s{sk}_{key}"
            num_field(c, name, xs[1 + ci], y - SUB_H, col_w[1 + ci], SUB_H,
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
    c.rect(X0, y - TOT_H, avail, TOT_H, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(X0 + 3 * mm, y - TOT_H + 3.4 * mm, "TOTALE")
    for ci, key in enumerate(num_cols):
        name = f"tot_{key}"
        num_field(c, name, xs[1 + ci], y - TOT_H, col_w[1 + ci], TOT_H,
                  bold=True, readonly=True)
        calc[name] = tot_parts[key]
        order.append(name)
    bottom = y - TOT_H

    c.setStrokeColor(BLU)
    c.setLineWidth(0.8)
    c.rect(X0, bottom, avail, top - 19 * mm - bottom, stroke=1, fill=0)

    c.setFont("Times-Italic", 8)
    c.setFillColor(GRIGIO)
    c.drawCentredString(W / 2, 6 * mm, "Cusin · Scheda di servizio")
    c.save()
    add_calculations(out, calc, order)


def main():
    for scheda in SCHEDE:
        genera(*scheda)


def js(code):
    return DictionaryObject({NameObject("/S"): NameObject("/JavaScript"),
                             NameObject("/JS"): TextStringObject(code)})


def add_calculations(out, calc, order):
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
        is_num = not (str(name).endswith(("_note", "_tavolo"))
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
        if str(name).endswith("_tot") and str(name).startswith("t"):
            a[NameObject("/Ff")] = __import__("pypdf").generic.NumberObject(1)
        a[NameObject("/AA")] = aa
        a[NameObject("/Q")] = __import__("pypdf").generic.NumberObject(1)
    acro = w._root_object["/AcroForm"]
    # risorse dei caratteri dei campi (ReportLab ne scrive due copie e
    # se ne salva una sola): le si riscrive tutte
    fonts = DictionaryObject()
    for tag, base in (("/Helv", "/Helvetica"), ("/HeBo", "/Helvetica-Bold"),
                      ("/TiBo", "/Times-Bold")):
        fonts[NameObject(tag)] = w._add_object(DictionaryObject({
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject(base),
            NameObject("/Encoding"): NameObject("/WinAnsiEncoding")}))
    acro[NameObject("/DR")] = DictionaryObject({NameObject("/Font"): fonts})
    acro[NameObject("/CO")] = ArrayObject([refs[n] for n in order])
    acro[NameObject("/NeedAppearances")] = \
        __import__("pypdf").generic.BooleanObject(True)
    w.add_metadata({"/Title": "Cusin · Scheda di servizio"})
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as f:
        w.write(f)
    TMP.unlink()
    print(out.relative_to(BASE))


if __name__ == "__main__":
    main()
