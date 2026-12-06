#!/usr/bin/env python3
"""
Carta dei vini «uguale all'originale»: il file Canva ricevuto (riferimenti/vini/2026-12-06_CartaVini2026-originale.pdf)
con il fondo grigio tolto e i vini nuovi aggiunti nella stessa grafica. Le pagine nuove usano le intestazioni,
le bandiere e le sagome delle regioni prese dalle pagine originali; i testi nuovi sono in Cormorant Garamond.

    pdf/Carta-dei-Vini-2026_Originale-aggiornata.pdf

Uso: python3 genera_carta_vini_originale.py
"""
import os
import fitz
from playwright.sync_api import sync_playwright
from genera_a3 import apri
from genera_cloud import CHROME, QUI

ORIG = QUI / "riferimenti" / "vini" / "2026-12-06_CartaVini2026-originale.pdf"
OUT = QUI / "pdf" / "Carta-dei-Vini-2026_Originale-aggiornata.pdf"
OVER_HTML = QUI / "sorgenti" / "carta-vini-originale-overlay.generato.html"
GRIGIO_RIGA = (0.686, 0.686, 0.698)
PASSO = 51.7

BRUT, EXTRA, ZERO = "Secco, residuo zuccherino 0–12 g/l.", "Molto secco, residuo 0–6 g/l.", "Zero zuccheri aggiunti, stile più asciutto."

TERLANO = [
    ("Terlaner 2025", "P. Bianco, Chardonnay, Sauvignon - DOC Alto Adige, Cantina Terlano", "Fresco e Sapido"),
    ("Chardonnay 2025", "Chardonnay - DOC Alto Adige, Cantina Terlano", "Morbido e Rotondo"),
    ("Gewürztraminer 2025", "Gewürztraminer - DOC Alto Adige, Cantina Terlano", "Morbido e Rotondo"),
    ("Müller Thurgau 2025", "Müller Thurgau - DOC Alto Adige, Cantina Terlano", "Fresco e Sapido"),
    ("Pinot Grigio 2025", "Pinot Grigio - DOC Alto Adige, Cantina Terlano", "Fresco e Sapido"),
    ("Kreuth 2025", "Chardonnay - DOC Alto Adige Terlano, Cantina Terlano", "Morbido e Rotondo"),
    ("Vorberg 2024", "Pinot Bianco Riserva - DOC Alto Adige Terlano, Cantina Terlano", "Strutturato e Persistente"),
    ("Winkl 2025", "Sauvignon - DOC Alto Adige Terlano, Cantina Terlano", "Fresco e Sapido"),
]
CA_BRUSADE = [("Ca' Brusade", "Chardonnay - DOC Curtefranca, Freccianera Fratelli Berlucchi", "Morbido e Rotondo")]
SANCERRE = [("Sancerre", "Sauvignon Blanc - Sancerre, Loira - Serge Laporte", "Minerale")]
MEZZE = [
    ("Toscana", [("Vivi", "Vermentino - IGT Toscana Tenuta del Buonamico - 37,5 cl", "Minerale", None),
                 ("Etichetta Bianca", "Trebbiano, P. Bianco, Malvasia, Semillon, Sauvignon - DOC - 37,5 cl", "Fresco e Sapido", None)]),
    ("Trentino Alto Adige", [("Hofstätter", "Gewürztraminer - Tenuta Hofstätter - 37,5 cl", "Morbido e Rotondo", None)]),
    ("Sardegna", [("Karmis", "Vermentino Vernaccia – IGT Sardegna Az Contini 37,5 CL", "Fresco e Sapido", "16")]),
]
FRECCIANERA = [
    ("Freccianera Satèn 2021", "Chardonnay – DOCG Franciacorta Brut, Fratelli Berlucchi", "Morbido e Rotondo - " + BRUT),
    ("Freccianera Extra Brut 2021", "Chard., Pinot B., Pinot N. – DOCG Franciacorta, Fratelli Berlucchi", "Minerale - " + EXTRA),
    ("Freccianera Brut Nature 2021", "Chardonnay, Pinot N. – DOCG Franciacorta, Fratelli Berlucchi", "Minerale - " + ZERO),
    ("Freccianera 25 Blanc de Blancs", "Blanc de Blancs Brut – DOCG Franciacorta, Fratelli Berlucchi", "Fresco e Sapido - " + BRUT),
]
CORREZIONI = [("Viogner", "Viognier"), ("Gewurztraminer", "Gewürztraminer"), ("Muller", "Müller"),
              ("Hofstatter", "Hofstätter"), ("Cremant", "Crémant"), ("Cuvee", "Cuvée"), ("Dom Perignon", "Dom Pérignon"),
              ("Chateau", "Château"), ("Rosè", "Rosé"), ("Vielle Vignes", "Vieilles Vignes"),
              ("Brut Carte Noir", "Grande Cuvée Brut"), ("Boularde Bauquaire", "Boulard-Bauquaire")]


def correggi(t):
    for a, b in CORREZIONI:
        t = t.replace(a, b)
    return t


def stile(sp):
    f = sp["font"]
    peso = 700 if "Bold" in f else 300 if "Light" in f else 500 if "Medium" in f else 400
    ital = f.endswith("I") or "Italic" in f
    leggero = ";opacity:.82" if peso == 300 else ""      # il Light di Chrome esce un po' più scuro di quello di Canva
    return f'font-weight:{peso};font-style:{"italic" if ital else "normal"};font-size:{sp["size"]:.2f}pt;color:#{sp["color"]:06x}{leggero}'


INDICE = [("CALICI", "1"), ("BIANCHI", "2 - 7"), ("MEZZE BOTTIGLIE", "8"), ("ROSATI", "9"), ("BOLLICINE", "10 - 12"),
          ("BOLLICINE ROSATE", "13"), ("CHAMPAGNE", "14"), ("ROSSI", "15 - 16")]

# sagome delle regioni (pagina originale 0-based, rettangolo da copiare)
REG = {"trentino_g": (3, (112, 100, 470, 164)), "toscana_g": (2, (112, 100, 470, 164)),
       "sardegna_g": (5, (112, 220, 470, 297)), "lombardia_c": (9, (112, 278, 470, 342))}


def ritaglio(W, pno, clip):
    """Copia della pagina pno con il testo fuori dal ritaglio cancellato, così il PDF non si porta dietro testo nascosto."""
    t = fitz.open()
    t.insert_pdf(W, from_page=pno, to_page=pno)
    p = t[0]
    r = p.rect
    c = fitz.Rect(clip)
    for q in (fitz.Rect(r.x0, r.y0, r.x1, c.y0), fitz.Rect(r.x0, c.y1, r.x1, r.y1),
              fitz.Rect(r.x0, c.y0, c.x0, c.y1), fitz.Rect(c.x1, c.y0, r.x1, c.y1)):
        if q.width > 0 and q.height > 0:
            p.add_redact_annot(q)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    return t


def entry_html(y, nome, dett, gusto, prezzo):
    p = prezzo if prezzo else '<span class="tbd">—</span>'
    return (f'<div class="n" style="top:{y}pt">{nome}</div><div class="d" style="top:{y+16.7}pt">{dett}</div>'
            f'<div class="g" style="top:{y+33.4}pt">Gusto al palato: {gusto}</div><div class="p" style="top:{y+16.9}pt">{p}</div>')


def main():
    W = fitz.open(ORIG)
    for x in range(1, W.xref_length()):
        try:
            if W.xref_is_stream(x):
                s = W.xref_stream(x)
                if s and b".9137 .9216 .9412" in s:
                    W.update_stream(x, s.replace(b".9137 .9216 .9412", b"1 1 1"))
        except Exception:
            pass

    # sequenza: ("orig", i) o ("nuova", nome)
    seq = [("orig", 0), ("orig", 1), ("orig", 2), ("orig", 3), ("nuova", "terlano"), ("orig", 4), ("orig", 5), ("orig", 6),
           ("nuova", "mezze"), ("orig", 7), ("orig", 8), ("orig", 9), ("nuova", "freccianera"), ("orig", 10), ("orig", 11),
           ("orig", 12), ("orig", 13)]
    righe = []          # (pagina, x, y0, y1) linee dei prezzi da disegnare
    overlay = []        # html di ogni pagina
    stampe = {}         # pagina -> [(src_pno, clip, dy)]
    correzioni = {}     # pagina -> rettangoli dei testi da sostituire
    for k, (tipo, ref) in enumerate(seq):
        h = ""
        if k > 0:
            h += f'<div class="num" style="top:797pt">{k}</div>'
        if tipo == "orig":
            for bl in W[ref].get_text("dict")["blocks"]:
                for l in bl.get("lines", []):
                    for sp in l["spans"]:
                        nuovo = correggi(sp["text"])
                        if nuovo != sp["text"]:
                            x0, y0, x1, y1 = sp["bbox"]
                            spazia = ' data-w="%.2f"' % (x1 - x0) if y0 < 80 else ""
                            h += (f'<div class="cor"{spazia} style="left:{x0:.2f}pt;top:{y0:.2f}pt;line-height:{y1-y0:.2f}pt;{stile(sp)}">'
                                  f'{nuovo.rstrip()}</div>')
                            correzioni.setdefault(k, []).append(sp["bbox"])
        if tipo == "orig" and ref == 0:
            for i, (t, n) in enumerate(INDICE):
                y = 470 + i * 36
                h += f'<div class="ix" style="top:{y}pt;left:150pt;width:198pt">{t}</div><div class="ix" style="top:{y}pt;left:437pt;width:100pt">{n}</div>'
        if tipo == "orig" and ref == 6:        # Sancerre in fondo alla Francia
            h += entry_html(432, *SANCERRE[0], None)
            righe.append((k, 519.5, 414, 484))
        if tipo == "nuova":
            st = []
            if ref == "terlano":
                st += [(3, (100, 15, 495, 100), 0), (3, (495, 30, 565, 120), 0), (*REG["trentino_g"], 0)]
                y = 177
                for e in TERLANO:
                    h += entry_html(y, *e, None); y += PASSO
                righe.append((k, 519.5, 171, y - 6))
                pno, clip = REG["lombardia_c"]; dy = (y + 12) - clip[1]
                st.append((pno, clip, dy))
                y2 = clip[3] + dy + 14
                h += entry_html(y2, *CA_BRUSADE[0], None)
                righe.append((k, 519.5, y2 - 6, y2 + 46))
            elif ref == "freccianera":
                st += [(8, (100, 15, 495, 100), 0), (8, (495, 30, 565, 120), 0)]
                pno, clip = REG["lombardia_c"]; dy = 102 - clip[1]
                st.append((pno, clip, dy))
                y = clip[3] + dy + 14
                y0 = y
                for e in FRECCIANERA:
                    h += entry_html(y, *e, None); y += PASSO
                righe.append((k, 519.5, y0 - 6, y - 6))
            elif ref == "mezze":
                st += [(2, (120, 30, 212, 64), 0), (2, (495, 30, 565, 120), 0)]
                h += ('<div class="tit" style="top:24pt">LE MEZZE BOTTIGLIE</div>'
                      '<div class="sot" style="top:52pt">Half Bottles · 37,5 cl</div>')
                y = 102
                for reg, vini in MEZZE:
                    key = {"Toscana": "toscana_g", "Trentino Alto Adige": "trentino_g", "Sardegna": "sardegna_g"}[reg]
                    pno, clip = REG[key]; dy = y - clip[1]
                    st.append((pno, clip, dy))
                    y = clip[3] + dy + 12
                    y0 = y
                    for nome, dett, gusto, prezzo in vini:
                        h += entry_html(y, nome, dett, gusto, prezzo); y += PASSO
                    righe.append((k, 519.5, y0 - 6, y - 6))
                    y += 18
            stampe[k] = st
        overlay.append(h)

    css = """@page { size: 595.5pt 842.25pt; margin: 0; } * { margin: 0; padding: 0; }
body { font-family: "Cormorant Garamond", serif; color: #191919; }
.pg { position: relative; width: 595.5pt; height: 842.25pt; break-after: page; }
.pg > div { position: absolute; white-space: nowrap; font-size: 14pt; line-height: 16.7pt; }
.n { left: 122pt; font-weight: 700; } .d { left: 122pt; font-weight: 300; opacity: .82; } .g { left: 122pt; font-weight: 300; font-style: italic; opacity: .82; }
.p { left: 524pt; width: 22pt; text-align: center; font-weight: 700; }
.tbd { background: #fff0a0; padding: 0 3pt; }
.num { left: 0; width: 595.5pt; text-align: center; font-weight: 300; font-size: 15pt !important; color: #231f20; }
.ix { text-align: center; font-weight: 700; color: #58585a; }
.tit { left: 215pt; font-weight: 700; font-size: 20.9pt !important; letter-spacing: .32em; }
.cor { white-space: nowrap; }
.sot { left: 215pt; font-weight: 300; font-size: 16pt !important; letter-spacing: .12em; }"""
    html = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" '
            'href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,700;1,300&display=swap">'
            f"<style>{css}</style></head><body>" + "".join(f'<div class="pg">{h}</div>' for h in overlay) +
            "<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('[data-w]')){"
            "const n=e.textContent.length;const w=e.getBoundingClientRect().width*0.75;"
            "e.style.letterSpacing=((parseFloat(e.dataset.w)-w)/Math.max(n-1,1))+'pt';}});</script></body></html>")
    OVER_HTML.write_text(html, encoding="utf-8")
    ov_pdf = QUI / "pdf" / "_overlay_vini.pdf"
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page(); apri(pg, OVER_HTML.as_uri())
        pg.pdf(path=str(ov_pdf), prefer_css_page_size=True, print_background=True); b.close()
    O = fitz.open(ov_pdf)

    out = fitz.open()
    for k, (tipo, ref) in enumerate(seq):
        if tipo == "orig":
            out.insert_pdf(W, from_page=ref, to_page=ref)
            p = out[-1]
            if ref == 0:
                p.add_redact_annot(fitz.Rect(150, 462, 560, 748))
            else:       # solo il numero di pagina originale, non le righe vicine
                for bl in p.get_text("dict")["blocks"]:
                    for l in bl.get("lines", []):
                        for sp in l["spans"]:
                            if sp["text"].strip().isdigit() and sp["bbox"][1] > 780 and 250 < sp["bbox"][0] < 345:
                                p.add_redact_annot(fitz.Rect(sp["bbox"]))
            for r in correzioni.get(k, []):
                p.add_redact_annot(fitz.Rect(r))
            p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
            if ref == 5:        # Karmis 37,5 cl tolto dai bianchi della Sardegna: le voci sotto salgono di una riga
                p.add_redact_annot(fitz.Rect(115, 350, 560, 612))
                p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)
                clip = fitz.Rect(115, 404, 560, 612)
                p.show_pdf_page(fitz.Rect(clip.x0, clip.y0 - 52, clip.x1, clip.y1 - 52), ritaglio(W, 5, clip), 0, clip=clip)
                p.draw_line((521, 308.5), (521, 531), color=GRIGIO_RIGA, width=1.5)
        else:
            p = out.new_page(width=W[0].rect.width, height=W[0].rect.height)
            for pno, clip, dy in stampe[k]:
                c = fitz.Rect(clip)
                p.show_pdf_page(fitz.Rect(c.x0, c.y0 + dy, c.x1, c.y1 + dy), ritaglio(W, pno, c), 0, clip=c)
            if ref == "mezze":
                p.draw_line((212, 48.6), (530, 48.6), color=(0, 0, 0), width=0.9)
        for (kk, x, y0, y1) in righe:
            if kk == k:
                p.draw_line((x, y0), (x, y1), color=GRIGIO_RIGA, width=1.5)
        p.show_pdf_page(p.rect, O, k)
    out.save(OUT, garbage=3, deflate=True)
    ov_pdf.unlink()
    print("creato pdf/" + OUT.name, len(out), "pagine")


if __name__ == "__main__":
    main()
