"""Correzione delle foto dei piatti (7.12.2026): bilanciamento del bianco sul piatto,
livelli, contrasto morbido, saturazione, nitidezza. Gli originali restano in riferimenti/piatti/.
Uso: python3 comunicazione/foto-piatti/correggi_foto.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

RADICE = Path(__file__).resolve().parents[2]
SRC = RADICE / "riferimenti" / "piatti"
OUT = Path(__file__).resolve().parent / "corrette"

# foto: (saturazione, luminosità extra) — per le foto scure si alza di più
REGOLE = {
    "2026-12-07_polpo-2.jpg": (1.12, 1.00),
    "2026-12-07_polpo-1.jpg": (1.12, 1.00),
    "2026-12-07_polpo-verticale-1.jpg": (1.12, 1.04),
    "2026-12-07_polpo-verticale-2.jpg": (1.12, 1.04),
    "2026-12-07_mazzancolle-melone.jpg": (1.15, 1.00),
    "2026-12-07_mazzancolle-melone-alto.jpg": (1.15, 1.00),
    "2026-12-07_tonno-caramellato.jpg": (1.12, 1.00),
    "2026-12-07_gambero-sfoglia.jpg": (1.15, 1.00),
    "2026-12-07_spaghetto-mazzancolle-verticale.jpg": (1.0, 1.0),
    "2026-12-07_spaghetto-bianco-tuorlo.jpg": (1.12, 1.05),
    "2026-12-07_dolce-cupola.jpg": (1.05, 1.08),
    "2026-12-07_crudo-piatto-blu-1.jpg": (1.08, 1.00),
    "2026-12-07_crudo-piatto-blu-2.jpg": (1.08, 1.00),
    "2026-12-07_verza-tramonto.jpg": (1.00, 1.00),
    "2026-12-16_cappellino-cavolo-nero-1.jpg": (1.08, 1.0),
    "2026-12-16_cappellino-cavolo-nero-2.jpg": (1.08, 1.0),
    "2026-12-16_cappellino-cavolo-nero-3.jpg": (1.08, 1.0),
    "2026-12-16_cappellino-cavolo-nero-4.jpg": (1.08, 1.0),
    "2026-12-16_risotto-gambero-caffe-1.jpg": (1.08, 1.0),
    "2026-12-16_risotto-gambero-caffe-2.jpg": (1.08, 1.0),
    "2026-12-16_tonno-caramellato-verticale.jpg": (1.08, 1.0),
    "2026-12-16_tonno-caramellato-2.jpg": (1.08, 1.0),
    "2026-12-16_gambero-rosso-sfoglia-1.jpg": (1.08, 1.04),
    "2026-12-16_gambero-rosso-sfoglia-2.jpg": (1.08, 1.04),
    "2026-12-16_gambero-rosso-sfoglia-3.jpg": (1.08, 1.04),
    "2026-12-08_cannolo-verza.jpg": (1.15, 0.88, "forte"),
    "2026-12-08_medaglioni-mazzancolle.jpg": (1.12, 0.86, "forte"),
}
BIANCO = np.array([246.0, 243.0, 237.0])  # bianco del piatto: appena caldo, come la luce di sala


def correggi(img, sat, luce, wb_forza="normale"):
    a = np.asarray(img.convert("RGB")).astype(np.float64)
    lum = a.mean(axis=2)
    mx, mn = a.max(axis=2), a.min(axis=2)
    satpx = (mx - mn) / np.maximum(mx, 1)
    # pixel del piatto: chiari e quasi neutri
    soglia = np.percentile(lum, 70)
    maschera = (lum >= soglia) & (satpx < 0.12) & (lum < 252)
    if wb_forza == "forte":  # con la luce calda il piatto non è neutro: si prende la zona chiara più ampia
        maschera = (lum >= np.percentile(lum, 55)) & (lum < 250)
    if maschera.sum() > 500:
        ref = a[maschera].mean(axis=0)
        # bilanciamento del bianco a metà forza e con limiti, per non stravolgere i colori
        if wb_forza == "forte":  # luce calda da cucina: bilanciamento pieno
            wb = np.clip(ref.mean() / ref, 0.75, 1.35) * np.array([1.01, 1.0, 0.985])
        else:
            wb = np.clip(ref.mean() / ref, 0.9, 1.12) ** 0.7 * np.array([1.01, 1.0, 0.985])
        # esposizione: il piatto verso 236, senza mai bruciare
        esp = np.clip(236 / (ref * wb).mean(), 0.97 if wb_forza != "forte" else 0.8, 1.3) * luce
        a = a * wb * esp
    # punto del nero, leggero
    nero = min(np.percentile(a.mean(axis=2), 0.3), 18)
    a = (a - nero) / (255 - nero) * 255
    a = a / 255.0
    # alte luci compresse dolcemente invece di tagliarle
    sopra = a > 0.85
    a[sopra] = 0.85 + 0.15 * np.tanh((a[sopra] - 0.85) / 0.15)
    a = np.clip(a, 0, 1)
    # contrasto morbido (curva a S leggera)
    a = a + 0.08 * (a - 0.5) * (1 - np.abs(2 * a - 1))
    # saturazione, tenendo fermi i bianchi
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a = np.clip(a, 0, 1)
    out = Image.fromarray((a * 255 + .5).astype(np.uint8))
    out = out.filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    return out


def main():
    OUT.mkdir(exist_ok=True)
    for nome, regola in REGOLE.items():
        im = Image.open(SRC / nome)
        if nome.startswith("2026-12-07_verza"):
            out = im.convert("RGB")  # già lavorata: si lascia com'è
        else:
            out = correggi(im, *regola)
        out.save(OUT / nome, quality=93)
        print("ok", nome)


if __name__ == "__main__":
    main()
