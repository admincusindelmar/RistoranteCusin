"""Pranzo del weekend · 4 creatività da far girare ogni mercoledì (8.12.2026).
Linea Holo (comunicazione/LINEA-SOCIAL.md). Per ognuna: post 1080x1350 e storia/reel 1080x1920
(serve anche per le inserzioni sponsorizzate). Testi in testi.md.
Uso: python3 comunicazione/pranzo-weekend/genera.py"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[1]
sys.path.insert(0, str(RADICE))
from genera_cloud import scarica  # noqa: E402

PIATTI = RADICE / "comunicazione" / "foto-piatti" / "corrette"
SALA = RADICE / "riferimenti" / "sala"
MONO_CH = (RADICE / "riferimenti" / "logo" / "monogramma-champagne.png").as_uri()
MONO_BLU = (RADICE / "riferimenti" / "logo" / "monogramma-blu.png").as_uri()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:%(h)dpx;font-family:"Cormorant Garamond",serif;font-variant-numeric:lining-nums;
 position:relative;overflow:hidden;text-align:center;background:#152B61;color:#F4EDE2}
.nb{white-space:nowrap}
.foto{position:absolute;left:0;top:0;width:1080px;height:%(fh)dpx;background:url(%(foto)s) %(pos)s/%(zoom)s no-repeat}
.foto.fuoco::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 58%% 52%% at 50%% 48%%,rgba(13,12,14,0) 55%%,rgba(13,12,14,.42) 100%%)}
.foto::after{content:"";position:absolute;left:0;right:0;bottom:0;height:42%%;background:linear-gradient(rgba(21,43,97,0),#152B61)}
.testo{position:absolute;left:65px;right:65px;top:%(ty)dpx}
h1{font-weight:500;font-size:%(h1)dpx;line-height:1.04}
.riga{font-size:52px;line-height:62px;margin-top:24px}
.det{font-size:48px;line-height:60px;color:#D6C6A5;margin-top:22px}
.mono{position:absolute;left:50%%;transform:translateX(-50%%);top:%(my)dpx;height:84px}
/* creatività tipografica su avorio */
body.avorio{background:#F4EDE2;color:#152B61}
.avorio .grande{font-weight:500;font-size:150px;line-height:1}
.avorio .sotto{font-size:60px;line-height:1.15;margin-top:30px;font-style:italic;color:#675E53}
.avorio .filetto{width:140px;height:2px;background:#D6C6A5;margin:56px auto}
.avorio .voci{font-size:56px;line-height:1.5}
.avorio .invito{display:inline-block;margin-top:60px;font-size:50px;padding:16px 52px;border:2px solid #152B61;letter-spacing:.04em}
"""


def html(h, corpo, classe="", **v):
    d = dict(h=h, fh=840, foto="", pos="50% 50%", zoom="cover", ty=800, h1=104, my=h - 150)
    d.update(v)
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&display=swap">
<style>{CSS % d}</style></head><body class="{classe}">{corpo}</body></html>"""


def foto_slide(h, titolo, riga, det, foto, pos, zoom, fh, ty, my, h1=104, fuoco=False):
    classe = "foto fuoco" if fuoco else "foto"
    corpo = (f'<div class="{classe}"></div><div class="testo"><h1>{titolo}</h1><p class="riga">{riga}</p>'
             f'<p class="det">{det}</p></div><img class="mono" src="{MONO_CH}" alt="">')
    return html(h, corpo, foto=foto.as_uri(), pos=pos, zoom=zoom, fh=fh, ty=ty, my=my, h1=h1)


RIGA = 'Sabato e domenica Cusin è aperto <span class="nb">anche a pranzo</span>.'
DET = "Prenota ora il vostro tavolo."

# nome: (titolo, foto, posizione e zoom per il post, posizione e zoom per la storia)
FOTO = {
    "1-terrazza": ("Il mare, a pranzo.", SALA / "sala-3.jpg",
                   ("50% 62%", "cover"), ("45% 60%", "cover")),
    "2-polpo": ("Il weekend<br>comincia a tavola.", PIATTI / "2026-12-07_polpo-2.jpg",
                ("52% 20%", "auto 100%"), ("52% 10%", "auto 100%")),
    "3-mazzancolle": ("Un pranzo<br>che vale il viaggio.", PIATTI / "2026-12-07_mazzancolle-melone.jpg",
                      ("40% 40%", "auto 108%"), ("40% 30%", "auto 100%")),
    # 8.12.2026: foto strette sul piatto, con una leggera vignettatura che porta l'occhio al centro
    "5-cannolo-verza": ("Il cannolo di verza.", PIATTI / "2026-12-08_cannolo-verza.jpg",
                        ("30% 58%", "125% auto"), ("30% 66%", "125% auto"),
                        'Con robiola e pera. Sabato e domenica, <span class="nb">anche a pranzo</span>.'),
    "6-medaglioni": ("Croccanti e leggere.", PIATTI / "2026-12-08_medaglioni-mazzancolle.jpg",
                     ("50% 44%", "125% auto"), ("50% 46%", "125% auto"),
                     'Medaglioni di mazzancolle in pastella di riso. Sabato e domenica, <span class="nb">anche a pranzo</span>.'),
}


def tipografica(h):
    top = 150 if h == 1350 else 400
    corpo = f"""<div class="testo" style="top:{top}px">
<p class="grande">Sabato.<br>Domenica.</p>
<p class="sotto">Aperti <span class="nb">anche a pranzo</span>, ad Antignano.</p>
<div class="filetto"></div>
<p class="voci">Il crudo<br>La carta<br>I percorsi<br>Il mare davanti</p>
<span class="invito">Prenota ora</span></div>
<img class="mono" src="{MONO_BLU}" alt="" style="height:78px">"""
    return html(h, corpo, classe="avorio", my=1235 if h == 1350 else 1470)


def main():
    lavori = []
    for nome, (titolo, foto, post, storia, *altro) in FOTO.items():
        riga = altro[0] if altro else RIGA
        fuoco = bool(altro)
        lungo = "<br>" in titolo
        lavori.append((f"post-{nome}.png", 1350, foto_slide(1350, titolo, riga, DET, foto, *post, fuoco=fuoco,
                                                            fh=780 if lungo else 840, ty=700 if lungo else 800,
                                                            my=1230, h1=96 if lungo else 104)))
        # storia: testo dentro le zone libere (sotto i 269 px in alto, sopra i 384 in basso)
        lavori.append((f"storia-{nome}.png", 1920, foto_slide(1920, titolo, riga, DET, foto, *storia, fuoco=fuoco,
                                                              fh=1100 if lungo else 1150, ty=920 if lungo else 1030,
                                                              my=1460, h1=96 if lungo else 104)))
    lavori.append(("post-4-tipografica.png", 1350, tipografica(1350)))
    lavori.append(("storia-4-tipografica.png", 1920, tipografica(1920)))

    with sync_playwright() as p:
        chrome = Path("/opt/pw-browsers/chromium")
        b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None)
        for nome, h, pagina in lavori:
            pg = b.new_page(viewport={"width": 1080, "height": h})
            pg.route("https://fonts.googleapis.com/**", scarica)
            pg.route("https://fonts.gstatic.com/**", scarica)
            tmp = QUI / "_tmp.html"
            tmp.write_text(pagina, encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(QUI / nome))
            pg.close()
            print("ok", nome)
        b.close()
    (QUI / "_tmp.html").unlink()


if __name__ == "__main__":
    main()
