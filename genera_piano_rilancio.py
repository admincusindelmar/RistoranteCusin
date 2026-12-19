#!/usr/bin/env python3
"""Piano di 8 settimane per riportare clienti (19.12.2026).

    sorgenti/piano-rilancio-8-settimane.html → pdf/Piano-rilancio-8-settimane.pdf

Uso: python3 genera_piano_rilancio.py   (serve il modulo Python playwright)
"""
import os

from playwright.sync_api import sync_playwright

from genera_cloud import CHROME, QUI, scarica

SORGENTE = QUI / "sorgenti" / "piano-rilancio-8-settimane.html"
PDF = QUI / "pdf" / "Piano-rilancio-8-settimane.pdf"


def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        pg.route("https://fonts.googleapis.com/**", scarica)
        pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto(SORGENTE.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].filter(f => f.status == 'loaded').length"):
            raise SystemExit("STOP: i caratteri di Google Fonts non si sono caricati")
        pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        b.close()
    print("creato", PDF.relative_to(QUI))


if __name__ == "__main__":
    main()
