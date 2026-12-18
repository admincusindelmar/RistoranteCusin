#!/usr/bin/env python3
"""Menù di Natale 2026, proposta di terra (18.12.2026).

    sorgenti/natale-terra.html → pdf/Menu-Natale-2026_Terra.pdf
                                 pdf/png-eventi/Menu-Natale-2026_Terra.png

Stessa grafica del menù di Natale di mare (sorgenti/natale.html).
Uso: python3 genera_natale_terra.py
"""
import os

from playwright.sync_api import sync_playwright

from genera_cloud import CHROME, QUI, scarica

SORGENTE = QUI / "sorgenti" / "natale-terra.html"
PDF = QUI / "pdf" / "Menu-Natale-2026_Terra.pdf"
PNG = QUI / "pdf" / "png-eventi" / "Menu-Natale-2026_Terra.png"


def main():
    PNG.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        pg.route("https://fonts.googleapis.com/**", scarica)
        pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto(SORGENTE.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].filter(f => f.status == 'loaded').length"):
            raise SystemExit("STOP: i caratteri di Google Fonts non si sono caricati")
        pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        pg.locator(".pag").first.screenshot(path=str(PNG))
        b.close()
    print("creato", PDF.relative_to(QUI), "e", PNG.relative_to(QUI))


if __name__ == "__main__":
    main()
