#!/usr/bin/env python3
"""
Menù di San Valentino 2027 (bozza del 22.12.2026):
    sorgenti/san-valentino.html -> pdf/Menu-San-Valentino-2027_BOZZA.pdf
Un foglio A4 con la grafica dei menù delle feste. Togliere «_BOZZA» quando non resta giallo. Usa lo stesso scaricamento dei caratteri di genera_cloud.py.

Uso: python3 genera_san_valentino.py
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from genera_cloud import CHROME, scarica

QUI = Path(__file__).resolve().parent


def main():
    (QUI / "pdf").mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        pg.route("https://fonts.googleapis.com/**", scarica)
        pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto((QUI / "sorgenti" / "san-valentino.html").as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].filter(f => f.status == 'loaded').length"):
            raise SystemExit("STOP: i caratteri di Google Fonts non si sono caricati")
        pg.pdf(path=str(QUI / "pdf" / "Menu-San-Valentino-2027_BOZZA.pdf"), prefer_css_page_size=True, print_background=True)
        b.close()
    print("creato pdf/Menu-San-Valentino-2027_BOZZA.pdf")


if __name__ == "__main__":
    main()
