#!/usr/bin/env python3
"""
A3 per la cucina: tutti i piatti con ingredienti e allergeni, solo in italiano,
senza prezzi, QR code e servizi. Legge i dati da sorgenti/menu.html come genera_a3.py.

    pdf/Menu-Autunno-2026_A3_Cucina.pdf

Uso: python3 genera_a3_cucina.py
"""
import os
import re

from playwright.sync_api import sync_playwright

from genera_a3 import LEGGI_JS, apri
from genera_cloud import CHROME, QUI

HTML = QUI / "sorgenti" / "menu-a3-cucina.generato.html"   # generato: non modificarlo a mano
PDF = QUI / "pdf" / "Menu-Autunno-2026_A3_Cucina.pdf"
LEGENDA = [("1", "Glutine"), ("2", "Crostacei"), ("3", "Uova"), ("4", "Pesce"), ("5", "Arachidi"), ("6", "Soia"),
           ("7", "Latte e lattosio"), ("8", "Frutta a guscio"), ("9", "Sedano"), ("10", "Senape"), ("11", "Sesamo"),
           ("12", "Solfiti"), ("13", "Lupini"), ("14", "Molluschi")]


def pulisci(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def piatto(nome, desc="", allergeni="", diete=(), extra=""):
    d = f'<p class="desc">{pulisci(desc)}</p>' if desc and pulisci(desc).lower() != pulisci(nome).lower() else ""
    a = f"Allergeni {allergeni}" if allergeni else "Allergeni: nessuno indicato"
    di = "".join(f'<span class="dieta">{x}</span>' for x in diete)
    return (f'<div class="p"><h4>{pulisci(nome)}{extra}</h4>{d}'
            f'<p class="all"><b>{a}</b>{di}</p></div>')


def blocco(titolo, sotto, corpo):
    s = f'<p class="sotto">{sotto}</p>' if sotto else ""
    return f'<section class="b"><h2>{titolo}</h2>{s}{corpo}</section>'


def carta_html(titolo, voci):
    out = []
    for v in voci:
        t = v["tipo"]
        if t == "piatto":
            u = f' <span class="unita">{v["unita"]}</span>' if v.get("unita") else ""
            out.append(piatto(v["nome"], v.get("desc", ""), v["all"], v.get("diete", ()), u))
        elif t == "aggiunta":
            out.append(piatto(v["nome"].lstrip("+ "), "", v["all"], (), ' <span class="unita">in aggiunta</span>'))
        elif t == "incluse":
            out.append(piatto("Salse incluse nel crudo", " · ".join(v["salse"]), v["all"]))
        elif t == "tabella":
            out += [piatto(r["nome"], "", r["all"]) for r in v["righe"]]
        elif t == "nota" and "olio" in v["testo"]:
            out.append(f'<p class="nota">{pulisci(v["testo"])}</p>')
    return blocco(titolo, "", "".join(out))


def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        apri(pg, (QUI / "sorgenti" / "menu.html").as_uri())
        dati = pg.evaluate(LEGGI_JS)
        blocchi = []
        for d in dati["deg"]:
            corpo = ""
            for p in d["portate"]:
                corpo += f'<p class="portata">{p["nome"]}</p>' + "".join(
                    piatto(x["nome"], x["desc"], x["all"], x.get("diete", ())) for x in p["piatti"])
            blocchi.append(blocco("Percorso · " + d["nome"], "", corpo).replace('<section class="b">', '<section class="b intero">', 1))
        carta = {s["titolo"]: s["voci"] for s in dati["carta"]}
        contorni = carta["Contorni"]
        fine = next(i for i, v in enumerate(contorni) if v["tipo"] == "sezione")
        for tit, chiave in (("Antipasti", "Antipasti"), ("Il crudo", "Componete il vostro Crudo"),
                            ("Primi piatti", "Primi piatti"), ("Secondi piatti", "Secondi piatti")):
            blocchi.append(carta_html(tit, carta[chiave]))
        blocchi.append(carta_html("Contorni", contorni[:fine]))
        legenda = " ".join(f"<span><b>{n}</b> {t}</span>" for n, t in LEGENDA)

        def documento(scala):
            return f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Menù per la cucina</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap">
<style>
@page {{ size: A3 landscape; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ font-size: {scala}pt; }}
body {{ width: 420mm; height: 297mm; padding: 9mm 11mm 8mm; display: flex; flex-direction: column;
  font-family: "Cormorant Garamond", Garamond, serif; font-weight: 500; font-variant-numeric: lining-nums; color: #152b61; background: #fff; }}
header {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.5px solid #152b61; padding-bottom: 2mm; margin-bottom: 4mm; }}
header h1 {{ font-size: 2.1rem; font-weight: 600; letter-spacing: .3em; }}
header p {{ font-size: 1.15rem; font-style: italic; color: #675e53; }}
.colonne {{ flex: 1; min-height: 0; column-count: 5; column-gap: 7mm; column-fill: auto; column-rule: 1px solid rgba(21,43,97,.2); }}
.b {{ margin-bottom: 3.5mm; }}
.b.intero {{ break-inside: avoid; }}
.b h2 {{ font-size: 1.45rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; border-bottom: 1px solid #d6c6a5; padding-bottom: .6mm; margin-bottom: 1.6mm; break-after: avoid; }}
.portata {{ font-size: .85rem; font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: #675e53; margin: 1.4mm 0 .6mm; break-after: avoid; }}
.p {{ break-inside: avoid; margin-bottom: 1.9mm; }}
.p h4 {{ font-size: 1.2rem; font-weight: 700; line-height: 1.12; }}
.unita {{ font-weight: 500; font-style: italic; font-size: .95rem; color: #675e53; }}
.desc {{ font-size: 1.02rem; line-height: 1.18; }}
.all {{ font-size: 1.02rem; line-height: 1.2; margin-top: .3mm; }}
.all b {{ font-weight: 700; color: #8a1c1c; }}
.dieta {{ font-weight: 700; margin-left: 2mm; color: #2d6a3e; }}
.nota {{ font-size: .95rem; font-style: italic; color: #675e53; break-inside: avoid; }}
footer {{ border-top: 1.5px solid #152b61; padding-top: 2mm; margin-top: 2mm; font-size: 1.05rem; display: flex; flex-wrap: wrap; gap: 1mm 5mm; }}
footer > b {{ letter-spacing: .2em; text-transform: uppercase; margin-right: 2mm; }}
</style></head><body>
<header><h1>CUSIN · CUCINA</h1><p>Piatti, ingredienti e allergeni · menù d'autunno 2026 · numeri secondo il Reg. UE 1169/2011</p></header>
<div class="colonne">{"".join(blocchi)}</div>
<footer><b>Allergeni</b>{legenda}</footer>
</body></html>"""

        for scala in [x / 10 for x in range(130, 79, -2)]:
            HTML.write_text(documento(scala), encoding="utf-8")
            apri(pg, HTML.as_uri())
            fuori = pg.evaluate("(() => { const c = document.querySelector('.colonne'); return c.scrollWidth > c.clientWidth + 2; })()")
            if not fuori:
                break
        else:
            raise SystemExit("STOP: i piatti non stanno nell'A3")
        print(f"corpo base {scala}pt")
        pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        b.close()
        print("creato pdf/" + PDF.name)


if __name__ == "__main__":
    main()
