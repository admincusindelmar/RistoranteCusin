#!/usr/bin/env python3
"""Sagome delle regioni italiane per le carte dei vini (8.12.2026).
Quelle prese dal file Canva erano tagliate (Toscana, Sardegna, Veneto, Puglia, Trentino...): si ridisegnano intere
dai confini di @svg-maps/italy 2.0.0 (CC BY 4.0, riferimenti/vini/mappe/). Francia, California e Nuova Zelanda restano quelle di prima.
Scrive sorgenti/vini-img/reg-<nome>.png (nero su trasparente, ritagliate al bordo della sagoma).
Uso: python3 genera_sagome_regioni.py"""
import json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
from genera_cloud import CHROME, QUI

SRC = QUI / "riferimenti" / "vini" / "mappe" / "svg-maps-italy-2.0.0.js"
IMG = QUI / "sorgenti" / "vini-img"
NOMI = {"toscana": "tuscany", "trentino": "trentino-south-tyrol", "veneto": "veneto", "liguria": "liguria",
        "sardegna": "sardinia", "sicilia": "sicily", "lombardia": "lombardy", "umbria": "umbria", "puglia": "apulia"}


def togli_isolette(percorso, soglia=0.2):
    """Niente isole (Gioacchino, 8.12.2026): resta solo la terra principale, cioè le parti grandi almeno un quinto
    della maggiore (per la Nuova Zelanda le due isole principali). Poi ritaglia al bordo della sagoma."""
    import numpy as np
    from PIL import Image
    im = Image.open(percorso).convert("RGBA")
    a = np.asarray(im)[:, :, 3]
    pieno = a > 0
    H, W = pieno.shape
    lab = np.zeros((H, W), dtype=np.int32)
    aree, k = {}, 0
    for y0, x0 in np.argwhere(pieno):
        if lab[y0, x0]:
            continue
        k += 1
        lab[y0, x0] = k
        pila, n = [(y0, x0)], 0
        while pila:
            y, x = pila.pop()
            n += 1
            for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= yy < H and 0 <= xx < W and pieno[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = k
                    pila.append((yy, xx))
        aree[k] = n
    tieni = [c for c, n in aree.items() if n >= soglia * max(aree.values())]
    m = np.isin(lab, tieni)
    rgba = np.asarray(im).copy()
    rgba[:, :, 3] = np.where(m, rgba[:, :, 3], 0)
    ys, xs = np.nonzero(rgba[:, :, 3] > 0)
    Image.fromarray(rgba).crop((xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)).save(percorso)


def main():
    s = SRC.read_text()
    dati = json.loads(s[s.index("{"):s.rindex("}") + 1])
    percorsi = {l["id"]: l["path"] for l in dati["locations"]}
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page(device_scale_factor=1)
        for nome, id_ in NOMI.items():
            pg.set_content(f'<html><body style="margin:0;background:transparent"><svg id="s" xmlns="http://www.w3.org/2000/svg">'
                           f'<path id="p" d="{percorsi[id_]}" fill="#000"/></svg></body></html>')
            bb = pg.evaluate("(()=>{const b=document.getElementById('p').getBBox();return [b.x,b.y,b.width,b.height]})()")
            x, y, w, h = bb
            lato = 600
            sc = lato / max(w, h)
            W, H = round(w * sc) + 4, round(h * sc) + 4
            pg.set_viewport_size({"width": W, "height": H})
            pg.evaluate(f"""(()=>{{const s=document.getElementById('s');s.setAttribute('width',{W});s.setAttribute('height',{H});
                s.setAttribute('viewBox','{x - 2/sc} {y - 2/sc} {w + 4/sc} {h + 4/sc}');}})()""")
            pg.screenshot(path=str(IMG / f"reg-{nome}.png"), omit_background=True, clip={"x": 0, "y": 0, "width": W, "height": H})
            togli_isolette(IMG / f"reg-{nome}.png")
            print("ok", nome, W, H)
        b.close()
    for nome in ("francia", "california", "nuovazelanda"):     # sagome di prima: si tolgono le isole (Corsica...)
        togli_isolette(IMG / f"reg-{nome}.png")
        print("ok", nome)


if __name__ == "__main__":
    main()
