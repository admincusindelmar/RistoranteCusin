#!/usr/bin/env python3
"""
Talloncini del guardaroba (27.12.2026): numeri da 1 a 30, dieci copie per numero, quadrati da 48 mm.
    sorgenti/talloncini-guardaroba.generato.html -> pdf/Talloncini-guardaroba_1-30.pdf
Ogni foglio A4 ha due numeri, dieci talloncini ciascuno (4 x 5): 15 fogli in tutto.
Le linee grigie sono quelle di taglio; il cerchietto in alto è il segno per il foro della gruccia.

Uso: python3 genera_talloncini.py   (NUMERI e COPIE si cambiano qui sotto)
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from genera_cloud import CHROME, scarica

QUI = Path(__file__).resolve().parent
NUMERI = range(1, 31)
COPIE = 10
LATO = 48          # mm
COLONNE, RIGHE = 4, 5

CSS = f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: "Cormorant Garamond", serif; color: #152B61; font-variant-numeric: lining-nums; }}
.foglio {{ width: 210mm; height: 297mm; display: flex; align-items: center; justify-content: center; break-after: page; }}
.foglio:last-child {{ break-after: auto; }}
.griglia {{ display: grid; grid-template-columns: repeat({COLONNE}, {LATO}mm); grid-auto-rows: {LATO}mm;
  border-top: .3pt solid #9a9a9a; border-left: .3pt solid #9a9a9a; }}
.t {{ position: relative; border-right: .3pt solid #9a9a9a; border-bottom: .3pt solid #9a9a9a;
  display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.t .foro {{ position: absolute; top: 4.5mm; left: 50%; width: 4mm; height: 4mm; margin-left: -2mm;
  border: .5pt solid #D6C6A5; border-radius: 50%; }}
.t .n {{ font-size: 54pt; font-weight: 500; line-height: 1; margin-top: 3mm; }}
.t .filo {{ width: 8mm; height: .6pt; background: #D6C6A5; margin: 2.2mm 0 1.8mm; }}
.t .marca {{ font-size: 6.5pt; font-weight: 600; letter-spacing: .32em; text-transform: uppercase; padding-left: .32em; }}
"""


def talloncino(n):
    return f'<div class="t"><span class="foro"></span><span class="n">{n}</span><span class="filo"></span><span class="marca">Cusin</span></div>'


def main():
    tutti = [n for n in NUMERI for _ in range(COPIE)]
    per_foglio = COLONNE * RIGHE
    fogli = [tutti[i:i + per_foglio] for i in range(0, len(tutti), per_foglio)]
    html = ('<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Talloncini guardaroba</title>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&display=swap">'
            f'<style>{CSS}</style></head><body>'
            + ''.join('<section class="foglio"><div class="griglia">' + ''.join(talloncino(n) for n in f) + '</div></section>' for f in fogli)
            + '</body></html>')
    src = QUI / "sorgenti" / "talloncini-guardaroba.generato.html"
    src.write_text(html, encoding="utf-8")
    out = QUI / "pdf" / f"Talloncini-guardaroba_{NUMERI[0]}-{NUMERI[-1]}.pdf"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        pg.route("https://fonts.googleapis.com/**", scarica)
        pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto(src.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].filter(f => f.status == 'loaded').length"):
            raise SystemExit("STOP: i caratteri di Google Fonts non si sono caricati")
        pg.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        b.close()
    print(f"creato pdf/{out.name}: {len(tutti)} talloncini su {len(fogli)} fogli")


if __name__ == "__main__":
    main()
