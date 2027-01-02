"""Carosello della Befana (6.1.2027), linea Holo: 5 slide 1080x1350.
Foto corrette in comunicazione/foto-piatti/corrette/2027-01-06/. Testi in testo.md.
Uso: python3 comunicazione/2027-01-06_pranzo-befana/genera_carosello.py"""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[1]
spec = importlib.util.spec_from_file_location("weekend", RADICE / "comunicazione" / "pranzo-weekend" / "genera.py")
wk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wk)
F = wk.PIATTI / "2027-01-06"
DET = "Prenota ora il vostro tavolo."


def piatto(titolo, riga, foto, pos):
    return wk.foto_slide(1350, titolo, riga, "", F / foto, pos, "cover", fh=860, ty=830, my=1230, h1=96)


MENU = [("Rettangolo di zucchina", 'con <span class="nb">mazzancolle al curry</span>'),
        ("Trancetto di pesce", 'su vellutata di <span class="nb">cavolo viola</span>'),
        ("Linguine alla ricciola", 'zest di arancia e <span class="nb">olio al finocchietto</span>'),
        ("Scaloppata di tonno alle mandorle", 'julienne di <span class="nb">sedano rapa</span> scottato, gel al mandarino e cubi di barbabietola'),
        ("Cannolo al carbone", "mascarpone e canditi")]


def menu_slide():
    voci = "".join(f'<div class="v"><p class="n">{n}</p><p class="d">{d}</p></div>' for n, d in MENU)
    corpo = f"""<style>
.avorio .tit{{font-weight:500;font-size:92px;line-height:1}} .avorio .data{{font-style:italic;font-size:50px;color:#675E53;margin-top:18px}}
.avorio .filetto{{margin:40px auto}} .v{{padding:20px 0;border-top:1.5px solid #D6C6A5}} .v:first-child{{border-top:0;padding-top:0}}
.n{{font-size:54px;line-height:60px;font-weight:500}} .d{{font-size:44px;line-height:52px;font-style:italic;color:#675E53;margin-top:4px}}
.avorio .invito{{margin-top:40px}}</style>
<div class="testo" style="top:110px"><p class="tit">La Befana a pranzo.</p><p class="data">Mercoledì 6 gennaio</p>
<div class="filetto"></div>{voci}<span class="invito">Prenota ora</span></div>"""
    return wk.html(1350, corpo, classe="avorio", my=1400)


SLIDE = [
    ("1-copertina", wk.foto_slide(1350, "La Befana, a pranzo.",
        'Mercoledì 6 gennaio la nostra carta e un <span class="nb">menù dedicato</span> alla giornata.',
        DET, F / "tonno-verticale.jpg", "50% 79%", "cover", fh=860, ty=770, my=1230)),
    ("2-mazzancolle", piatto("Zucchina e mazzancolle.", 'Rettangolo di zucchina con <span class="nb">mazzancolle al curry</span>.',
                             "mazzancolle-verticale.jpg", "50% 74%")),
    ("3-linguine", piatto("Linguine alla ricciola.", 'Con zest di arancia e <span class="nb">olio al finocchietto</span>.',
                          "tagliatelle-verticale.jpg", "50% 60%")),
    ("4-tonno", piatto("Tonno alle mandorle.", 'Julienne di <span class="nb">sedano rapa</span> scottato, gel al mandarino e cubi di barbabietola.',
                       "tonno-alto.jpg", "34% 50%")),
    ("5-menu", menu_slide()),
]

with sync_playwright() as p:
    chrome = Path("/opt/pw-browsers/chromium")
    b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None)
    for nome, pagina in SLIDE:
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.route("https://fonts.googleapis.com/**", wk.scarica)
        pg.route("https://fonts.gstatic.com/**", wk.scarica)
        tmp = QUI / "_tmp.html"
        tmp.write_text(pagina, encoding="utf-8")
        pg.goto(tmp.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(QUI / f"carosello-{nome}.png"))
        pg.close()
        print("ok", nome)
    b.close()
(QUI / "_tmp.html").unlink()
