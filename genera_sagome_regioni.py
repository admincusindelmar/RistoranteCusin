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


def germania():
    """Sagoma della Germania (per «Mosella») da world-atlas 2.0.2 (Natural Earth 1:50m, riferimenti/vini/mappe/)."""
    import math
    from PIL import Image, ImageDraw
    topo = json.loads((QUI / "riferimenti" / "vini" / "mappe" / "world-atlas-2.0.2-countries-50m.json").read_text())
    sx, sy = topo["transform"]["scale"]; tx, ty = topo["transform"]["translate"]
    archi = []
    for a in topo["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy
            pts.append((x * sx + tx, y * sy + ty))
        archi.append(pts)
    def arco(i):
        return archi[i] if i >= 0 else archi[~i][::-1]
    geo = next(g for g in topo["objects"]["countries"]["geometries"] if g.get("properties", {}).get("name") == "Germany")
    poligoni = geo["arcs"] if geo["type"] == "MultiPolygon" else [geo["arcs"]]
    anelli = []
    for pol in poligoni:
        anello = []
        for i in pol[0]:
            anello += arco(i)
        anelli.append(anello)
    k = math.cos(math.radians(51))
    tutti = [(x * k, -y) for r in anelli for x, y in r]
    x0, x1 = min(p[0] for p in tutti), max(p[0] for p in tutti)
    y0, y1 = min(p[1] for p in tutti), max(p[1] for p in tutti)
    sc = 1200 / max(x1 - x0, y1 - y0)
    W, H = round((x1 - x0) * sc) + 8, round((y1 - y0) * sc) + 8
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    for r in anelli:
        d.polygon([((x * k - x0) * sc + 4, (-y - y0) * sc + 4) for x, y in r], fill=255)
    im = im.resize((W // 2, H // 2), Image.LANCZOS)      # bordo morbido come le altre
    rgba = Image.new("RGBA", im.size, (0, 0, 0, 0)); rgba.putalpha(im)
    nero = Image.new("RGBA", im.size, (0, 0, 0, 255)); nero.putalpha(im)
    nero.save(IMG / "reg-germania.png")
    togli_isolette(IMG / "reg-germania.png")
    print("ok germania")


def bandiere():
    """Bandiere tutte sullo stesso modello (8.12.2026): la francese di Canva fa da stampo (asta, pieghe, ombre),
    e da lì si ricavano l'italiana e la tedesca. Neozelandese e californiana sono già su questo modello."""
    import numpy as np
    from PIL import Image
    fr = np.asarray(Image.open(IMG / "bandiera-fr.png").convert("RGBA")).astype(float)
    H, W = fr.shape[:2]
    L = fr[:, :, :3] @ [0.299, 0.587, 0.114]
    al = fr[:, :, 3]
    x0, x1, y0, y1 = 60, 259, 54, 373          # tessuto della bandiera nello stampo
    tess = np.zeros((H, W), bool)
    tess[y0:, x0 - 2:x1 + 3] = al[y0:, x0 - 2:x1 + 3] > 0
    xs = np.arange(W)
    fascia = np.clip((xs - x0) * 3 // (x1 - x0 + 1), 0, 2)
    medie = [L[y0 + 20:y0 + 200, x0 + k * 67 + 8:x0 + k * 67 + 58].mean() for k in range(3)]
    ombra = L / np.array(medie)[fascia][None, :]
    def fai(nome, colori, verticale=True):
        out = fr.copy()
        if verticale:
            idx = np.broadcast_to(fascia[None, :], (H, W))
        else:
            ys = np.arange(H)
            idx = np.broadcast_to(np.clip((ys - y0) * 3 // (y1 - y0 + 1), 0, 2)[:, None], (H, W))
        base = np.array(colori, float)[idx]
        nuovo = np.clip(base * ombra[:, :, None] + (ombra[:, :, None] - 1) * 35, 0, 255)
        out[:, :, :3] = np.where(tess[:, :, None], nuovo, fr[:, :, :3])
        Image.fromarray(out.astype(np.uint8)).save(IMG / f"bandiera-{nome}.png")
        print("ok bandiera", nome)
    fai("it", [(0, 146, 70), (244, 245, 240), (206, 43, 55)])
    fai("de", [(26, 26, 26), (221, 0, 0), (255, 206, 0)], verticale=False)


if __name__ == "__main__":
    import sys
    if "--bandiere" in sys.argv:
        bandiere()
    elif "--germania" in sys.argv:
        germania()
    else:
        main()
