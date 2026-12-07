"""Carosello del pranzo dell'8 dicembre (7.12.2026) e nuova foto per post e storia dell'8 dicembre.
Linea Holo (comunicazione/LINEA-SOCIAL.md). Foto corrette da comunicazione/foto-piatti/corrette/.
Uso: python3 comunicazione/2026-12_carosello-piatti/genera.py"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[1]
sys.path.insert(0, str(RADICE))
from genera_cloud import scarica  # noqa: E402

FOTO = RADICE / "comunicazione" / "foto-piatti" / "corrette"
MONO = (RADICE / "riferimenti" / "logo" / "monogramma-champagne.png").as_uri()

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:%(h)dpx;background:#152B61;color:#F4EDE2;font-family:"Cormorant Garamond",serif;
 font-variant-numeric:lining-nums;position:relative;overflow:hidden}
.foto{position:absolute;left:0;top:0;width:1080px;height:%(fh)dpx;background:url(%(foto)s) %(pos)s/%(zoom)s no-repeat}
.foto::after{content:"";position:absolute;left:0;right:0;bottom:0;height:42%%;background:linear-gradient(rgba(21,43,97,0),#152B61)}
.testo{position:absolute;left:65px;right:65px;top:%(ty)dpx;text-align:center}
h1{font-weight:500;font-size:%(h1)dpx;line-height:1.06}
.riga{font-size:50px;line-height:62px;margin-top:24px}
.det{font-size:48px;line-height:60px;color:#D6C6A5;margin-top:22px}
.mono{position:absolute;left:50%%;transform:translateX(-50%%);top:%(my)dpx;height:84px}
.monogrande{position:absolute;left:50%%;transform:translateX(-50%%);top:300px;height:300px}
"""


def pagina(h, titolo, riga, det, foto=None, pos="50% 50%", zoom="cover", fh=840, ty=None, my=None, h1=104):
    ty = ty if ty is not None else fh - 40
    my = my if my is not None else h - 150
    css = CSS % dict(h=h, fh=fh, foto=(FOTO / foto).as_uri() if foto else "", pos=pos, zoom=zoom,
                     ty=ty, my=my, h1=h1)
    corpo = f'<div class="foto"></div>' if foto else f'<img class="monogrande" src="{MONO}" alt="">'
    det_html = f'<p class="det">{det}</p>' if det else ""
    mono = f'<img class="mono" src="{MONO}" alt="">' if foto else ""
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&display=swap">
<style>{css}</style></head><body>{corpo}
<div class="testo"><h1>{titolo}</h1><p class="riga">{riga}</p>{det_html}</div>{mono}</body></html>"""


P = "2026-12-07_"
CAROSELLO = [
    ("01-copertina", dict(titolo="Aperti anche a pranzo.",
                          riga="Martedì 8 dicembre, per l'Immacolata.",
                          det="La carta e i nostri percorsi", foto=P + "polpo-2.jpg",
                          pos="52% 20%", zoom="auto 100%")),
    ("02-polpo", dict(titolo="Polpo al cioccolato bianco.",
                      riga="Con barbabietola e <span style='white-space:nowrap'>olive taggiasche</span>.",
                      det="Dalla carta", foto=P + "polpo-verticale-2.jpg",
                      pos="50% 77%", zoom="100% auto", h1=96)),
    ("03-mazzancolle", dict(titolo="Curry e mandarino.",
                            riga="Mazzancolle su anello di melone grigliato.",
                            det="Dal percorso Porto franco", foto=P + "mazzancolle-melone.jpg",
                            pos="40% 40%", zoom="auto 108%")),
    ("04-tonno", dict(titolo="Miele e rum.",
                      riga="Tonno caramellato, mirtilli, scorza di limone e <span style='white-space:nowrap'>gel al mandarino</span>.",
                      det="Dal percorso Approdo di mare", foto=P + "tonno-caramellato.jpg",
                      pos="50% 45%", zoom="auto 125%")),
    ("05-chiusura", dict(titolo="Vi aspettiamo.", riga="Martedì 8 dicembre, a pranzo.",
                         det="Prenota ora. Link in bio.", ty=700)),
]


def main():
    out = QUI
    lavori = [(out / f"carosello-{n}.png", 1350, kw) for n, kw in CAROSELLO]
    imm = RADICE / "comunicazione" / "2026-12-08_pranzo-immacolata"
    base = dict(titolo="Aperti anche a pranzo.", riga="Martedì 8 dicembre, per l'Immacolata.",
                foto=P + "polpo-2.jpg")
    lavori.append((imm / "post-1080x1350.png", 1350, dict(base, det=None, pos="52% 20%", zoom="auto 100%")))
    lavori.append((imm / "storia-1080x1920.png", 1920,
                   dict(base, det="Prenota ora, link qui sotto.", fh=1180, ty=1080, my=1640,
                        pos="52% 10%", zoom="auto 100%")))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium" if Path("/opt/pw-browsers/chromium").is_file() else None)
        for dest, h, kw in lavori:
            pg = b.new_page(viewport={"width": 1080, "height": h})
            pg.route("https://fonts.googleapis.com/**", scarica)
            pg.route("https://fonts.gstatic.com/**", scarica)
            tmp = QUI / "_tmp.html"
            tmp.write_text(pagina(h, **kw), encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(dest))
            pg.close()
            print("ok", dest.name)
        b.close()
    (QUI / "_tmp.html").unlink()


if __name__ == "__main__":
    main()
