#!/usr/bin/env python3
"""Gift card di Cusin in forma di lettera, PDF compilabile (26.12.2026).
sorgenti/gift-lettera-modificabile.html → pdf/Gift-card_Lettera-compilabile.pdf
I segnaposto CAMPO… dell'HTML diventano campi di testo compilabili (Acrobat, Anteprima, browser).
Uso: python3 genera_gift_lettera.py"""
import os
import fitz
from playwright.sync_api import sync_playwright
from genera_a3 import apri
from genera_cloud import CHROME, QUI

SRC = QUI / "sorgenti" / "gift-lettera-modificabile.html"
OUT = QUI / "pdf" / "Gift-card_Lettera-compilabile.pdf"
CAMPI = {  # segnaposto: (nome del campo, larghezza in mm, testo d'aiuto)
    "CAMPODATA": ("data", 45, "Data"),
    "CAMPODEST": ("chi_riceve", 110, "Nome di chi riceve la gift card"),
    "CAMPODONO": ("chi_regala", 105, "Nome di chi regala"),
    "CAMPOVALID": ("valida_fino_al", 50, "Data di scadenza"),
}
MM = 72 / 25.4


def main():
    tmp = QUI / "pdf" / "_gift_lettera.pdf"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page(); apri(pg, SRC.as_uri())
        pg.pdf(path=str(tmp), prefer_css_page_size=True, print_background=True); b.close()
    doc = fitz.open(tmp)
    p = doc[0]
    for segn, (nome, larg, aiuto) in CAMPI.items():
        r = p.search_for(segn)[0]
        p.add_redact_annot(r)
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        base = r.y1 + 1
        w = fitz.Widget()
        w.field_type = fitz.PDF_WIDGET_TYPE_TEXT
        w.field_name = nome
        w.field_label = aiuto
        w.rect = fitz.Rect(r.x0, base - 17, r.x0 + larg * MM, base)
        w.text_font = "TiRo"      # Times: il carattere con grazie più vicino al Cormorant fra quelli dei campi PDF
        w.text_fontsize = 13
        w.text_color = (21 / 255, 43 / 255, 97 / 255)
        w.fill_color = None
        w.border_color = None
        w.field_value = ""
        p.add_widget(w)
    doc.save(OUT, garbage=3, deflate=True)
    tmp.unlink()
    print("creato pdf/" + OUT.name)


if __name__ == "__main__":
    main()
