#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Przygotowuje zdjęcia w jednym rozmiarze (4:3), żeby karty i galerie były równe.

  img/card/<slug>.jpg      960 x 720  — zdjęcie główne produktu (karty i góra strony produktu)
  img/tile/<plik>.jpg      640 x 480  — kafelki galerii (powtórzone ujęcia są pomijane)

Uruchom po dodaniu nowych zdjęć:  python3 zdjecia.py   (wymaga biblioteki Pillow)
Wynik trzeba dodać do repozytorium — serwer budujący stronę nie przerabia zdjęć.
"""
import json, os, re, shutil
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "img")

with open(os.path.join(ROOT, "data", "zdjecia.json"), encoding="utf-8") as f:
    GLOWNE = json.load(f)["glowne"]


def jasne_tlo(im):
    """True, gdy wszystkie rogi są prawie białe (zdjęcie studyjne)."""
    w, h = im.size
    k = max(2, min(w, h) // 40)
    rogi = [(0, 0), (w - k, 0), (0, h - k), (w - k, h - k)]
    for x, y in rogi:
        px = im.crop((x, y, x + k, y + k)).resize((1, 1)).getpixel((0, 0))
        if min(px) < 232:
            return False
    return True


def wczytaj(nazwa):
    im = ImageOps.exif_transpose(Image.open(os.path.join(IMG, nazwa)))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        tlo = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(tlo, im)
    return im.convert("RGB")


def ramka(im, rozmiar, tryb, fx=.5, fy=.5):
    if tryb == "cale":
        W, H = rozmiar
        m = int(W * .03)
        maly = ImageOps.contain(im, (W - 2 * m, H - 2 * m), Image.LANCZOS)
        out = Image.new("RGB", rozmiar, (255, 255, 255))
        out.paste(maly, ((W - maly.width) // 2, (H - maly.height) // 2))
        return out
    return ImageOps.fit(im, rozmiar, Image.LANCZOS, centering=(fx, fy))


def zapisz(im, sciezka):
    os.makedirs(os.path.dirname(sciezka), exist_ok=True)
    im.save(sciezka, "JPEG", quality=82, optimize=True, progressive=True)


def odcisk(im):
    """Krótki „odcisk palca” obrazu (różnicowy hash) — wykrywa to samo ujęcie w dwóch rozmiarach."""
    g = im.convert("L").resize((17, 16), Image.LANCZOS)
    px = list(g.getdata())
    return sum(1 << (r * 16 + c) for r in range(16) for c in range(16) if px[r * 17 + c] > px[r * 17 + c + 1])


def podobne(a, b):
    return bin(a ^ b).count("1") <= 26


def main():
    shutil.rmtree(os.path.join(IMG, "tile"), ignore_errors=True)
    glowne = {}
    for slug, z in GLOWNE.items():
        if not os.path.exists(os.path.join(IMG, z["plik"])):
            print("! brak", z["plik"])
            continue
        im = wczytaj(z["plik"])
        zapisz(ramka(im, (960, 720), z.get("tryb", "kadr"), z.get("x", .5), z.get("y", .5)),
               os.path.join(IMG, "card", slug + ".jpg"))
        glowne.setdefault(slug, []).append(odcisk(im))
    pliki = [f for f in os.listdir(IMG)
             if re.search(r"-\d+\.(jpe?g|png|webp)$", f, re.I) and os.path.getsize(os.path.join(IMG, f)) > 40_000]
    pliki.sort(key=lambda f: -os.path.getsize(os.path.join(IMG, f)))   # większe mają pierwszeństwo
    widziane = dict(glowne)
    n = 0
    for f in pliki:
        grupa = re.sub(r"-\d+\.\w+$", "", f)
        im = wczytaj(f)
        h = odcisk(im)
        if any(podobne(h, x) for x in widziane.get(grupa, [])):
            continue
        widziane.setdefault(grupa, []).append(h)
        tryb = "cale" if jasne_tlo(im) else "kadr"
        zapisz(ramka(im, (640, 480), tryb), os.path.join(IMG, "tile", os.path.splitext(f)[0] + ".jpg"))
        n += 1
    print(f"Gotowe: {len(glowne)} zdjęć głównych, {n} kafelków galerii.")


if __name__ == "__main__":
    main()
