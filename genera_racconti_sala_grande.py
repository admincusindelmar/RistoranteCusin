#!/usr/bin/env python3
"""Racconti per la sala a corpo grande (8.12.2026): solo la parte «Il racconto per la sala»
dei racconti definitivi, su un foglio A4. Legge sorgenti/racconto-<nome>.html (da genera_racconti_degustazioni.py)
e scrive sorgenti/racconto-<nome>-sala-grande.html. Il PDF si genera con il render di Chrome come gli altri."""
from pathlib import Path
QUI = Path(__file__).resolve().parent
NOMI = ["approdo-di-mare", "porto-franco", "livorno-senza-pesce"]

EXTRA = """<style>
  /* Versione grande per la sala (8.12.2026): solo il racconto, corpi più grandi */
  @page { size: A4; margin: 11mm 18mm 10mm; }
  body { font-size: 19px; line-height: 24px; }
  .esp { break-before: auto; }
  .testa-grande { text-align:center; margin-bottom: 3mm; }
  .testa-grande img { height: 12mm; }
  .numero { font-size: 14px; text-align:center; margin: 2mm 0 0; }
  h2 { font-size: 36px; line-height: 40px; text-align:center; margin: 1mm 0 2mm; }
  .idea { font-size: 20px; line-height: 25px; margin: 1mm 0 4mm; text-align:center; }
  .tappa { grid-template-columns: 9mm 1fr; margin-bottom: 2.6mm; }
  .tappa .k { font-size: 18px; }
  .tappa b { font-size: 22px; }
  .tappa .sala { margin-top: .8mm; }
  .perche { padding: 3.5mm 6mm; margin-top: 3mm; }
  .esp > .piccolo { margin-top: 3mm !important; }
  .piccolo { font-size: 16px; line-height: 21px; }
</style>
"""

# I percorsi in quattro tempi hanno più spazio: corpi ancora più grandi
EXTRA_4 = """<style>
  body { font-size: 23px; line-height: 30px; }
  .testa-grande img { height: 15mm; }
  .numero { font-size: 16px; }
  h2 { font-size: 46px; line-height: 50px; }
  .idea { font-size: 24px; line-height: 31px; margin: 2mm 0 7mm; }
  .tappa { grid-template-columns: 11mm 1fr; margin-bottom: 6mm; }
  .tappa .k { font-size: 22px; }
  .tappa b { font-size: 27px; line-height: 33px; }
  .tappa .sala { margin-top: 1.2mm; }
  .perche { padding: 5mm 7mm; margin-top: 6mm; }
  .piccolo { font-size: 18px; line-height: 24px; }
</style>
"""
QUATTRO = {"porto-franco", "livorno-senza-pesce"}

for nome in NOMI:
    s = (QUI / "sorgenti" / f"racconto-{nome}.html").read_text()
    testa = s[:s.index("</head>")]
    sezione = s[s.index('<section class="esp">'):s.index("</section>") + 10]
    out = (testa + EXTRA + (EXTRA_4 if nome in QUATTRO else "") + '</head><body>\n<div class="testa-grande"><img src="cusin-monogramma-blu.png" alt="Cusin"></div>\n'
           + sezione + "\n</body></html>\n")
    (QUI / "sorgenti" / f"racconto-{nome}-sala-grande.html").write_text(out)
    print("ok", nome)
