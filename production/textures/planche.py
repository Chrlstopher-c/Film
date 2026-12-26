"""Planche de controle : chaque matiere relue depuis les WebP et eclairee en biais.

Par matiere : la tuile entiere, un detail a l'echelle 1:1 et une sphere.
Ombrage GGX simplifie, une lampe chaude rasante, un ciel froid en appoint.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from outils import lin_vers_srgb, srgb_vers_lin

METAL = {"laiton", "laiton_mat", "cuivre", "bronze", "fer_noir", "fonte", "acier", "acier_poli", "tole",
         "tole_rouillee", "zinc", "fer_blanc", "plaque_sol", "mailles"}
T = 300
L = np.array([-0.62, 0.55, 0.56], np.float32)
L /= np.linalg.norm(L)


def ciel(d, rug):
    """Lumiere ambiante dans la direction d, d'autant plus floue que rug est grand."""
    y = d[..., 1]
    k = 1.0 / (0.08 + rug * 1.6)
    haut = 0.5 + 0.5 * np.tanh(y * k)
    col = np.array([0.07, 0.055, 0.045]) + haut[..., None] * np.array([0.22, 0.27, 0.34])
    # deux fenetres chaudes pour lire les reflets des metaux
    for dirf, teinte in (((0.75, 0.15, 0.62), (1.3, 0.75, 0.35)), ((-0.2, 0.7, 0.7), (0.5, 0.55, 0.65))):
        v = np.array(dirf) / np.linalg.norm(dirf)
        ang = np.clip(1 - d @ v, 0, 2)
        larg = 0.03 + rug * rug * 0.9
        col = col + (np.exp(-ang / larg) * np.minimum(1.0, 0.12 / larg + 0.15))[..., None] * np.array(teinte)
    return col


def eclairer(c, n, rug, metal, occl):
    v = np.array([0, 0, 1], np.float32)
    h = L + v
    h /= np.linalg.norm(h)
    nl = np.clip(n @ L, 0, 1)
    nv = np.clip(n[..., 2], 1e-3, 1)
    nh = np.clip(n @ h, 0, 1)
    a2 = np.clip(rug, 0.06, 1) ** 4
    D = a2 / (np.pi * (nh * nh * (a2 - 1) + 1) ** 2)
    k = (rug + 1) ** 2 / 8
    G = nl / (nl * (1 - k) + k + 1e-6) * nv / (nv * (1 - k) + k)
    f0 = c if metal else np.full_like(c, 0.04)
    F = f0 + (1 - f0) * (1 - max(L @ h, 0)) ** 5
    spec = (D * G / (4 * nl * nv + 1e-4))[..., None] * F
    diff = 0 if metal else c / np.pi
    lampe = np.array([3.4, 2.9, 2.4])
    res = (diff + np.minimum(spec, 4)) * lampe * nl[..., None]
    r = 2 * nv[..., None] * n - v
    amb_s = ciel(r, rug) * (f0 + (np.maximum(1 - rug[..., None], f0) - f0) * (1 - nv[..., None]) ** 5)
    amb_d = 0 if metal else c * ciel(n, np.ones_like(rug)) * 1.1
    res = res + (amb_s + amb_d) * (1 - 0.6 * occl[..., None])
    res = res / (1 + res * 0.18)
    return (np.clip(lin_vers_srgb(res), 0, 1) * 255).astype(np.uint8)


def charger(dossier, nom):
    def lire(s):
        return Image.open(os.path.join(dossier, f"{nom}_{s}.webp")).convert("RGB")
    return lire("c"), lire("n"), lire("r")


def plan(ims, metal, boite=None):
    a = [im.crop(boite) if boite else im for im in ims]
    a = [np.asarray(im.resize((T, T), Image.LANCZOS), np.float32) / 255 for im in a]
    c = srgb_vers_lin(a[0])
    nxy = a[1][..., :2] * 2 - 1
    n = np.dstack([nxy, np.sqrt(np.clip(1 - (nxy ** 2).sum(-1), 0.05, 1))])
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return eclairer(c, n.astype(np.float32), a[2][..., 0], metal, a[2][..., 2])


def sphere(ims, metal, taille_m, diametre=0.5):
    y, x = np.mgrid[0:T, 0:T].astype(np.float32)
    px = (x - T / 2) / (T * 0.47)
    py = (T / 2 - y) / (T * 0.47)
    d2 = px * px + py * py
    dedans = d2 < 1
    pz = np.sqrt(np.clip(1 - d2, 0, 1))
    lon = np.arctan2(px, pz)
    lat = np.arcsin(np.clip(py, -1, 1))
    rayon = diametre / 2
    u = lon * rayon / taille_m
    v = lat * rayon / taille_m
    a = [np.asarray(im, np.float32) / 255 for im in ims]
    s = a[0].shape[0]
    iu = np.mod((u * s).astype(int) + 100, s)
    iv = np.mod((-v * s).astype(int) + 100, s)
    c = srgb_vers_lin(a[0][iv, iu])
    nt = a[1][iv, iu][..., :2] * 2 - 1
    ntz = np.sqrt(np.clip(1 - (nt ** 2).sum(-1), 0.05, 1))
    N0 = np.dstack([px, py, pz])
    tu = np.dstack([np.cos(lon), np.zeros_like(lon), -np.sin(lon)])
    tv = np.cross(N0, tu)
    n = tu * nt[..., 0:1] + tv * nt[..., 1:2] + N0 * ntz[..., None]
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    img = eclairer(c, n.astype(np.float32), a[2][iv, iu][..., 0], metal, a[2][iv, iu][..., 2])
    img[~dedans] = (22, 21, 23)
    return img


def faire(dossier, sortie, noms, colonnes=2):
    import json
    with open(os.path.join(dossier, "textures.json"), encoding="utf-8") as f:
        table = json.load(f)
    try:
        police = ImageFont.truetype("DejaVuSans.ttf", 18)
    except OSError:
        police = ImageFont.load_default()
    larg, haut = T * 3 + 12, T + 28
    lignes = (len(noms) + colonnes - 1) // colonnes
    feuille = Image.new("RGB", (colonnes * larg, lignes * haut), (8, 8, 9))
    d = ImageDraw.Draw(feuille)
    for i, nom in enumerate(noms):
        ims = charger(dossier, nom)
        metal = nom in METAL
        ox, oy = (i % colonnes) * larg, (i // colonnes) * haut
        taille = table[nom]["taille_m"]
        d.text((ox + 4, oy + 4), f"{nom}  |  tuile {taille} m  |  tuile entiere, detail 1:1, sphere 0,5 m",
               fill=(230, 220, 200), font=police)
        feuille.paste(Image.fromarray(plan(ims, metal)), (ox, oy + 28))
        feuille.paste(Image.fromarray(plan(ims, metal, (360, 360, 360 + T, 360 + T))), (ox + T, oy + 28))
        feuille.paste(Image.fromarray(sphere(ims, metal, taille)), (ox + 2 * T, oy + 28))
    feuille.save(sortie, quality=88)
