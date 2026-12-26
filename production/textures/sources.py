"""Scans CC0 (ambientCG et Poly Haven) utilises comme grain et comme salissure.

Telecharges une fois dans un cache hors du depot. Sans reseau, chaque appel
rend None et les matieres se rabattent sur du bruit calcule.
"""
import io
import os
import urllib.request
import zipfile

import numpy as np
from PIL import Image

from outils import N, F32, srgb_vers_lin

CACHE = os.environ.get("TEXTURES_CACHE", os.path.expanduser("~/.cache/film_textures"))
AGENT = {"User-Agent": "atelier-textures/1.0"}
utilisees = set()


def _telecharger(url):
    req = urllib.request.Request(url, headers=AGENT)
    with urllib.request.urlopen(req, timeout=60) as f:
        return f.read()


def _ambient(nom, carte):
    dossier = os.path.join(CACHE, "ambientcg", nom)
    cible = os.path.join(dossier, f"{nom}_1K-JPG_{carte}.jpg")
    if not os.path.exists(cible):
        os.makedirs(dossier, exist_ok=True)
        z = zipfile.ZipFile(io.BytesIO(_telecharger(f"https://ambientcg.com/get?file={nom}_1K-JPG.zip")))
        for m in z.namelist():
            # seules les images attendues sont extraites, sans chemin
            if m.endswith(".jpg") and os.path.basename(m) == m:
                with open(os.path.join(dossier, m), "wb") as s:
                    s.write(z.read(m))
    return cible


def _polyhaven(nom, carte):
    dossier = os.path.join(CACHE, "polyhaven", nom)
    cible = os.path.join(dossier, f"{carte}.jpg")
    if not os.path.exists(cible):
        os.makedirs(dossier, exist_ok=True)
        d = _telecharger(f"https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/{nom}/{nom}_{carte}_1k.jpg")
        with open(cible, "wb") as s:
            s.write(d)
    return cible


def lire(fournisseur, nom, carte):
    """Image 1024x1024 en flottant [0,1] (couleurs rendues en lineaire), ou None."""
    try:
        chemin = (_ambient if fournisseur == "ambientcg" else _polyhaven)(nom, carte)
        im = Image.open(chemin)
        couleur = carte in ("Color", "diff")
        im = im.convert("RGB" if couleur else "L")
        if im.size != (N, N):
            im = im.resize((N, N), Image.LANCZOS)
        a = np.asarray(im, F32) / 255.0
    except Exception as e:  # reseau coupe ou fichier absent
        print(f"  source indisponible {nom}/{carte} : {e}")
        return None
    utilisees.add(f"{fournisseur}:{nom}")
    return srgb_vers_lin(a) if couleur else a


def gris(fournisseur, nom, carte, repli):
    """Scan en niveaux de gris centre reduit (moyenne 0, ecart 1) ; `repli` sinon."""
    a = lire(fournisseur, nom, carte)
    if a is None:
        return repli
    if a.ndim == 3:
        a = a @ np.array([0.2126, 0.7152, 0.0722], F32)
    return (a - a.mean()) / (a.std() + 1e-6)


def voile(nom, carte="Opacity", haut=99.0):
    """Carte de salissure ramenee a [0,1] ; zeros si absente."""
    a = lire("ambientcg", nom, carte)
    if a is None:
        return np.zeros((N, N), F32)
    bas = np.percentile(a, 30)
    h = np.percentile(a, haut)
    return np.clip((a - bas) / (h - bas + 1e-6), 0, 1).astype(F32)
