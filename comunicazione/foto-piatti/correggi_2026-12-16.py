"""Foto ricevute il 16.12.2026 (riferimenti/foto-2026-12-16/): luce e colori come correggi_foto.py, più i ritagli
che tolgono il vecchio segnatavolo con l'ammonite, il cartello rosso con la spirale e la bottiglia di un'altra marca.
Le foto della sala erano già molto lavorate: solo ritaglio e una correzione leggera.
Uso: python3 comunicazione/foto-piatti/correggi_2026-12-16.py"""
import sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from correggi_foto import correggi  # noqa: E402

RADICE = Path(__file__).resolve().parents[2]
SRC = RADICE / "riferimenti" / "foto-2026-12-16"
OUT = Path(__file__).resolve().parent / "corrette" / "2026-12-16"

# file: (saturazione, luce, bilanciamento, ritaglio in frazioni (x0, y0, x1, y1) o None, perché)
REGOLE = {
    "piatti/gambero-rosso-sfoglia-a.jpg": (1.08, 1.02, "normale", None, ""),
    "piatti/gambero-rosso-sfoglia-b.jpg": (1.08, 1.02, "normale", (0, .16, 1, 1), "fuori i bicchieri e il coltello"),
    "piatti/cappellino-cavolo-nero-5.jpg": (1.06, 1.02, "normale", None, ""),
    "piatti/gambero-barbabietola-sera.jpg": (1.06, 1.10, "normale", (0, .28, 1, .92), "fuori lo sfondo scuro"),
    "piatti/tonno-crosta-scura.jpg": (1.05, 1.04, "normale", (0, .32, 1, 1), "fuori la bottiglia di Prosecco di un'altra marca e il corallo"),
    "piatti/merluzzo-topinambur-1.jpg": (1.06, 1.02, "normale", (0, .44, 1, 1), "fuori il cartello rosso con la spirale"),
    "piatti/merluzzo-topinambur-2.jpg": (1.06, 1.02, "normale", (0, .215, 1, 1), "fuori il cartello rosso con la spirale"),
    "piatti/scampo-crema-zucca.jpg": (1.05, 1.02, "normale", (0, .06, 1, .92), ""),
    "piatti/tonno-scottato-zucca.jpg": (1.05, 1.02, "normale", None, ""),
    "piatti/tonno-scottato-zucca-mare.jpg": (1.05, 1.0, "normale", None, ""),
    "sala/terrazza-giorno-sole.jpg": (1.0, 1.0, None, (0, 0, 1, .68), "fuori il tavolo con il vecchio segnatavolo"),
    "sala/tavola-apparecchiata-sera.jpg": (1.0, 1.0, None, None, ""),
    "sala/terrazza-tramonto-nave.jpg": (1.0, 1.0, None, (0, 0, .80, 1), "fuori il vecchio segnatavolo"),
    "sala/terrazza-tramonto-spiaggia.jpg": (1.0, 1.0, None, (0, 0, .80, 1), "fuori i vecchi segnatavolo"),
    "sala/terrazza-tramonto-controluce.jpg": (1.0, 1.0, None, (0, 0, 1, .76), "fuori il vecchio segnatavolo"),
    "sala/mare-luna-notte.jpg": (1.0, 1.0, None, None, ""),
}


def main():
    for nome, (sat, luce, wb, rit, _) in REGOLE.items():
        im = Image.open(SRC / nome).convert("RGB")
        if rit:
            w, h = im.size
            im = im.crop((round(rit[0] * w), round(rit[1] * h), round(rit[2] * w), round(rit[3] * h)))
        if wb:
            im = correggi(im, sat, luce, wb)
        dest = OUT / nome
        dest.parent.mkdir(parents=True, exist_ok=True)
        im.save(dest, quality=93)
        print("ok", nome, im.size)


if __name__ == "__main__":
    main()
