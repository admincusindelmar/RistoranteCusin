"""Post e storia per il pranzo di mercoledì 6 gennaio 2027, linea Holo.
Usa il modello delle creatività del pranzo del weekend. Uso: python3 comunicazione/2027-01-06_pranzo-befana/genera.py"""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[1]
spec = importlib.util.spec_from_file_location("weekend", RADICE / "comunicazione" / "pranzo-weekend" / "genera.py")
wk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wk)

FOTO = wk.PIATTI / "2026-12-16_tonno-caramellato-2.jpg"   # tonno caramellato, scelto da Noemi il 2.1.2027; un piatto della carta: prima la cucina, il mare sullo sfondo
TITOLO = "Il 6 gennaio, a pranzo."
RIGA = 'Mercoledì siamo aperti anche a mezzogiorno: la nostra carta e un <span class="nb">menù dedicato</span> alla giornata.'
DET = "Prenota ora il vostro tavolo."

LAVORI = [
    ("post-1080x1350.png", 1350, wk.foto_slide(1350, TITOLO, RIGA, DET, FOTO, "50% 50%", "cover",
                                               fh=780, ty=720, my=1230, fuoco=True)),
    ("storia-1080x1920.png", 1920, wk.foto_slide(1920, TITOLO, RIGA, DET, FOTO, "50% 50%", "cover",
                                                 fh=1100, ty=1000, my=1460, fuoco=True)),
]

with sync_playwright() as p:
    chrome = Path("/opt/pw-browsers/chromium")
    b = p.chromium.launch(executable_path=str(chrome) if chrome.exists() else None)
    for nome, h, pagina in LAVORI:
        pg = b.new_page(viewport={"width": 1080, "height": h})
        pg.route("https://fonts.googleapis.com/**", wk.scarica)
        pg.route("https://fonts.gstatic.com/**", wk.scarica)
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
