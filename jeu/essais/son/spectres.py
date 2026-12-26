#!/usr/bin/env python3
"""Planches de spectrogrammes (fréquence logarithmique) des rendus de rendu.mjs.
Usage : python spectres.py dossier_wav dossier_sortie [par_planche]"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
from scipy.signal import stft

L, H = 620, 230
ANCRES = np.array([[0, 0, 4], [66, 10, 104], [147, 38, 103], [221, 81, 58], [252, 165, 10], [252, 255, 164]], float)


def couleurs(x):
    p = np.clip(x, 0, 1) * (len(ANCRES) - 1)
    i = np.minimum(p.astype(int), len(ANCRES) - 2)
    f = (p - i)[..., None]
    return (ANCRES[i] * (1 - f) + ANCRES[i + 1] * f).astype(np.uint8)


def vignette(chemin):
    sr, d = wavfile.read(chemin)
    s = d.astype(float).mean(axis=1) / 32768
    fort = np.nonzero(np.abs(s) > 0.001)[0]
    fin = min(len(s), (fort[-1] if len(fort) else sr) + sr // 8)
    s = s[:fin]
    n = 2048 if len(s) > sr * 2 else 1024
    f, t, z = stft(s, sr, nperseg=n, noverlap=n - max(64, min(n // 2, len(s) // L)))
    m = 20 * np.log10(np.abs(z) + 1e-7)
    haut = m.max()
    lignes = np.geomspace(25, 16000, H - 50)
    m = np.array([np.interp(lignes, f, m[:, k]) for k in range(m.shape[1])]).T
    img = Image.new("RGB", (L, H), (20, 20, 20))
    spec = Image.fromarray(couleurs((m[::-1] - (haut - 75)) / 75)).resize((L, H - 50), Image.BILINEAR)
    img.paste(spec, (0, 14))
    d2 = ImageDraw.Draw(img)
    # forme d'onde sous le spectrogramme
    pas = max(1, len(s) // L)
    crete = max(1e-6, np.abs(s).max())
    for x in range(min(L, len(s) // pas)):
        a = s[x * pas:(x + 1) * pas]
        d2.line([(x, H - 18 - a.max() / crete * 17), (x, H - 18 - a.min() / crete * 17)], fill=(170, 190, 200))
    for hz in (100, 1000, 10000):
        y = 14 + (H - 50) * (1 - np.log(hz / 25) / np.log(16000 / 25))
        d2.line([(0, y), (6, y)], fill=(255, 255, 255))
        d2.text((8, y - 6), str(hz), fill=(255, 255, 255))
    d2.text((4, 2), f"{chemin.stem}   {len(s) / sr:.2f} s   crete {20 * np.log10(crete):.1f} dB", fill=(255, 255, 255))
    return img


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    par = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    dst.mkdir(parents=True, exist_ok=True)
    fichiers = sorted(src.glob("*.wav"), key=lambda p: (p.stem.split("_")[0] in ("voix", "ton", "nappe", "ambiance", "charge"), p.stem.split("_")[0], p.stem))
    for k in range(0, len(fichiers), par):
        lot = fichiers[k:k + par]
        planche = Image.new("RGB", (L * 3 + 8, (H + 4) * ((len(lot) + 2) // 3)), (90, 90, 90))
        for i, c in enumerate(lot):
            planche.paste(vignette(c), ((i % 3) * (L + 4), (i // 3) * (H + 4)))
        planche.save(dst / f"planche_{k // par:02d}.png")
        print(dst / f"planche_{k // par:02d}.png", [c.stem for c in lot])


if __name__ == "__main__":
    main()
