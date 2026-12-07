"""Carosello Instagram del pranzo di Natale 2026, linea Holo (comunicazione/LINEA-SOCIAL.md).
Piatti da sorgenti/natale.html. Niente prezzi nelle immagini: sono in didascalia (carosello-testo.md).
Uso: python3 comunicazione/2026-12-25_natale/carosello.py"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[1]
sys.path.insert(0, str(RADICE))
from genera_cloud import scarica  # noqa: E402

FOTO = (RADICE / "riferimenti" / "sala" / "sala-1.jpg").as_uri()
MONO_CH = (RADICE / "riferimenti" / "logo" / "monogramma-champagne.png").as_uri()
MONO_BLU = (RADICE / "riferimenti" / "logo" / "monogramma-blu.png").as_uri()

BASE = """<!doctype html><html lang="it"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&display=swap">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:"Cormorant Garamond",serif;font-variant-numeric:lining-nums;position:relative;overflow:hidden;text-align:center}
.nb{white-space:nowrap}
.blu{background:#152B61;color:#F4EDE2}
.avorio{background:#F4EDE2;color:#152B61;display:flex;flex-direction:column;justify-content:center;padding-bottom:120px}
.foto{position:absolute;left:0;top:0;width:1080px;height:860px;background:url(FOTO) 30% 60%/cover no-repeat}
.foto::after{content:"";position:absolute;left:0;right:0;bottom:0;height:42%;background:linear-gradient(rgba(21,43,97,0),#152B61)}
.testo{position:absolute;left:65px;right:65px}
h1{font-weight:500;font-size:104px;line-height:1.06}
.riga{font-size:50px;line-height:62px;margin-top:24px}
.det{font-size:48px;line-height:60px;color:#D6C6A5;margin-top:22px}
.mono{position:absolute;left:50%;transform:translateX(-50%);bottom:66px;height:84px}
.monogrande{position:absolute;left:50%;transform:translateX(-50%);top:270px;height:300px}
/* slide di solo testo, avorio */
.eti{font-size:48px;letter-spacing:.32em;text-transform:uppercase;color:#675E53}
.eti::after{content:"";display:block;width:120px;height:2px;background:#D6C6A5;margin:34px auto 0}
.voce{padding:44px 0}
.voce+.voce{border-top:2px solid #D6C6A5}
.voce h2{font-weight:500;font-size:68px;line-height:1.1}
.voce p{font-size:48px;line-height:1.22;color:#675E53;margin-top:12px;font-style:italic}
.lista{margin:40px 80px 0}
</style></head><body class="CLASSE">CORPO</body></html>"""


def pag(classe, corpo):
    return (BASE.replace("FOTO", FOTO).replace("CLASSE", classe).replace("CORPO", corpo))


def lista(etichetta, voci):
    v = "".join(f'<div class="voce"><h2>{t}</h2><p>{d}</p></div>' for t, d in voci)
    return pag("avorio", f'<p class="eti">{etichetta}</p><div class="lista">{v}</div>'
                         f'<img class="mono" src="{MONO_BLU}" alt="" style="height:78px">')


SLIDE = {
    "01-copertina": pag("blu", f'<div class="foto"></div><div class="testo" style="top:820px">'
                               '<h1>Natale sul mare.</h1>'
                               '<p class="riga">Il pranzo del 25 dicembre a Cusin.</p>'
                               '<p class="det">Venerdì 25 dicembre, a pranzo</p></div>'
                               f'<img class="mono" src="{MONO_CH}" alt="">'),
    "02-antipasti": lista("Antipasti", [
        ("Tonno e pistacchio", "Cubi di tonno al pistacchio"),
        ("Gambero e cachi", 'Gambero di Mazara su <span class="nb">crema di cachi</span> e <span class="nb">finocchio giallo</span>'),
        ("Carciofo e seppia", 'Carciofo con seppia e <span class="nb">cialda di cavolo nero</span>'),
    ]),
    "03-primi": lista("Primi", [
        ("Bottoncini di spigola", 'Bottoncini alla spigola e <span class="nb">brodetto di scoglio</span>'),
        ('Paccheri, scampi e <span class="nb">mela verde</span>', 'Paccheri con scampi e <span class="nb">mela verde</span>'),
    ]),
    "04-secondo-dolce": lista("Secondo e dolce", [
        ("Corba rossa", 'Trancio di corba rossa con patate al <span class="nb">porro affumicato</span> e <span class="nb">salsa di ostriche</span>'),
        ("Dolce di Natale", "Il nostro dolce delle feste"),
    ]),
    "05-chiusura": pag("blu", f'<img class="monogrande" src="{MONO_CH}" alt="">'
                              '<div class="testo" style="top:700px"><h1>Vi aspettiamo a tavola.</h1>'
                              '<p class="riga">Venerdì 25 dicembre, a pranzo.</p>'
                              '<p class="det">Prenota ora. Link in bio.</p></div>'),
}


def main():
    with sync_playwright() as p:
        chrome = Path("/opt/pw-browsers/chromium")
        b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None)
        for nome, html in SLIDE.items():
            pg = b.new_page(viewport={"width": 1080, "height": 1350})
            pg.route("https://fonts.googleapis.com/**", scarica)
            pg.route("https://fonts.gstatic.com/**", scarica)
            tmp = QUI / "_tmp.html"
            tmp.write_text(html, encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(QUI / f"carosello-{nome}.png"))
            pg.close()
            print("ok", nome)
        b.close()
    (QUI / "_tmp.html").unlink()


if __name__ == "__main__":
    main()
