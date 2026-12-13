#!/usr/bin/env python3
"""Icone e schermata d'avvio dell'app Android da risorse/icona_base.png (la stessa della PWA FerroRegistro).
Da rilanciare solo se cambia l'icona: python3 risorse/crea_icone.py"""
import os, glob
from PIL import Image, ImageDraw
QUI = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(QUI, "..", "android", "app", "src", "main", "res")
NAVY = (13, 22, 38, 255)
base = Image.open(os.path.join(QUI, "icona_base.png")).convert("RGBA")
# (13/12 sera, Cesare) icona FR: monogramma bianco su blu. icona_adattiva.png = fondo blu pieno con le lettere centrate
# (diagonale delle lettere 56% del lato): nell'icona adattiva si vede il quadrato centrale di 72 su 108, il cerchio sicuro è 66.
ada = Image.open(os.path.join(QUI, "icona_adattiva.png")).convert("RGBA")
DENS = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
def maschera(n, tondo):
    m = Image.new("L", (n, n), 0); d = ImageDraw.Draw(m)
    (d.ellipse if tondo else lambda b, fill: d.rounded_rectangle(b, radius=n * 0.18, fill=fill))([0, 0, n - 1, n - 1], fill=255); return m
for nome, k in DENS.items():
    cart = os.path.join(RES, f"mipmap-{nome}"); os.makedirs(cart, exist_ok=True)
    n = round(48 * k)  # icona classica (Android vecchi)
    for tondo, f in ((False, "ic_launcher.png"), (True, "ic_launcher_round.png")):
        im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); im.paste((ada if tondo else base).resize((n, n), Image.LANCZOS), (0, 0), maschera(n, tondo))  # nel tondo: lettere più piccole; im.save(os.path.join(cart, f))
    n = round(108 * k)  # icona adattiva: primo piano a tutto campo (fondo blu + lettere nel cerchio sicuro)
    ada.resize((n, n), Image.LANCZOS).save(os.path.join(cart, "ic_launcher_foreground.png"))
# schermata d'avvio (Android < 12): fondo blu notte con l'icona al centro
for p in glob.glob(os.path.join(RES, "drawable*", "splash.png")):
    w, h = Image.open(p).size; im = Image.new("RGBA", (w, h), NAVY); q = round(min(w, h) * 0.34)
    ic = Image.new("RGBA", (q, q), (0, 0, 0, 0)); ic.paste(base.resize((q, q), Image.LANCZOS), (0, 0), maschera(q, False))
    im.alpha_composite(ic, ((w - q) // 2, (h - q) // 2)); im.convert("RGB").save(p)
print("icone pronte")
