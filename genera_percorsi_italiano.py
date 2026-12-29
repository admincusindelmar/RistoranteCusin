#!/usr/bin/env python3
"""Percorsi su foglio singolo, solo in italiano (29.12.2026).
- Livorno senza pesce e Porto franco: presi da sorgenti/menu.html, senza inglese, senza «tutto il tavolo»
  e senza la nota sul calice; prezzo invariato; acqua e caffè compresi.
- Un menù nuovo a 30 € con pacchero cacciuccato e baccalà alla livornese in salsa.
Scrive sorgenti/percorsi-italiano.generato.html e tre PDF in pdf/."""
import os, re
from genera_cloud import scarica, CHROME, QUI
from playwright.sync_api import sync_playwright

src = (QUI / "sorgenti" / "menu.html").read_text()
TESTA = src[:src.index("<body>")]

def sezione(nome):
    i = src.index(f"<h1>{nome}</h1>")
    a = src.rindex("<section", 0, i)
    return src[a:src.index("</section>", i) + len("</section>")]

LEGENDA = ('<p class="legenda">Allergeni: 1 glutine · 2 crostacei · 3 uova · 4 pesce · 5 arachidi · 6 soia · '
           '7 latte e lattosio · 8 frutta a guscio · 9 sedano · 10 senape · 11 sesamo · 12 solfiti · 13 lupini · '
           '14 molluschi (<span class="nb">Reg. UE 1169/2011</span>). Per ogni esigenza alimentare rivolgetevi al nostro personale.</p>')
COMPRESI = '<p class="compresi">Acqua e caffè compresi</p>'

def solo_italiano(s):
    s = re.sub(r'\s*<p class="en">.*?</p>', "", s)
    s = re.sub(r'<p class="tr"[^>]*>.*?</p>', "", s)
    s = re.sub(r'(<p class="eti">[^<]*?)\s*<span>[^<]*</span>', r"\1", s)
    s = re.sub(r'\s*<p class="nota">.*?</p>', "", s)
    s = s.replace("Allergeni/Allergens", "Allergeni").replace("tracce/traces", "tracce")
    s = re.sub(r'<br><em>.*?</em>', "", s)
    # prezzo, poi «Acqua e caffè compresi» e la legenda degli allergeni
    s = re.sub(r'(<div class="prezzo-deg">.*?</div>)', r"\1" + COMPRESI, s, count=1, flags=re.S)
    s = re.sub(r'<div class="piede"><span>([^<]*)</span><span>\d+</span></div>',
               LEGENDA + r'<div class="piede"><span>\1</span><span></span></div>', s)
    return s

NUOVO = """<section class="pag deg">
  <div class="testa">
    <img src="cusin-monogramma-blu.png" alt="Cusin">
    <p class="eti">Menù</p>
    <h1>Alla livornese</h1>
    <p class="sotto">Due piatti della tradizione di Livorno</p>
  </div>
  <div class="corpo">
    <div class="sez">
      <p class="eti">Primo</p>
      <div class="voce"><h2>Pacchero cacciuccato</h2>
        <p class="desc">Pacchero cacciuccato con totani, cozze, polpo e seppia, in <span class="nb">salsa di pomodoro</span></p></div>
    </div>
    <div class="sez">
      <p class="eti">Secondo</p>
      <div class="voce"><h2>Baccalà alla livornese</h2>
        <p class="desc">Baccalà alla livornese in salsa</p></div>
    </div>
    <div class="filetto-corto"></div>
    <div>
      <div class="prezzo-deg"><b>30</b><span><span class="nb">a persona</span></span></div>
    </div>
  </div>
  <p class="legenda">Per allergie e intolleranze rivolgetevi al nostro personale.</p><div class="piede"><span>Cusin · Autunno 2026</span><span></span></div>
</section>"""

EXTRA = """<style>
  .compresi { font-size: 14px; font-weight: 600; letter-spacing: .2em; text-transform: uppercase; margin: 3mm 0 0; }
  .legenda { font-size: 12px; line-height: 15px; color: var(--secondario); text-align: center; margin: auto 0 0; text-wrap: pretty; }
  .deg .sez > .eti { justify-content: center; }
</style>
"""

FILE = [("Livorno senza pesce", "Livorno-senza-pesce_Italiano.pdf", sezione("Livorno senza pesce")),
        ("Porto franco", "Porto-franco_Italiano.pdf", sezione("Porto franco")),
        ("Alla livornese", "Menu-30_Pacchero-e-baccala.pdf", NUOVO)]

html_tutti = []
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
    for nome, out, sez in FILE:
        s = solo_italiano(sez)
        html = TESTA.replace("</head>", EXTRA + "</head>") + "<body>\n" + s + "\n</body></html>\n"
        html_tutti.append(s)
        f = QUI / "sorgenti" / "percorsi-italiano.generato.html"
        f.write_text(html)
        pg = b.new_page()
        pg.route("https://fonts.googleapis.com/**", scarica); pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(QUI / "pdf" / out), prefer_css_page_size=True, print_background=True)
        print("creato pdf/" + out)
    b.close()
(QUI / "sorgenti" / "percorsi-italiano.generato.html").write_text(
    TESTA.replace("</head>", EXTRA + "</head>") + "<body>\n" + "\n".join(html_tutti) + "\n</body></html>\n")
