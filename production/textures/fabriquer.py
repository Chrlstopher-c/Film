#!/usr/bin/env python3
"""Fabrique la bibliotheque de textures du jeu (contrats, sections 2 et 3).

Usage : python fabriquer.py [noms...] [--sortie DOSSIER] [--mosaique DOSSIER] [--planche]
Sans nom : toutes les matieres. Les scans CC0 sont mis en cache hors du depot
(variable TEXTURES_CACHE) ; sans reseau, le grain est calcule.
"""
import argparse
import io
import json
import os
import sys
import time

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)

import numpy as np
from PIL import Image

import sources
from outils import N, flou, lin_vers_srgb, normales

RACINE = os.path.dirname(os.path.dirname(ICI))
SORTIE = os.path.join(RACINE, "jeu", "public", "textures")
QUALITE = 90
# plafond par fichier (octets) : au-dela on baisse a 88 puis on adoucit le grain le plus fin
PLAFOND = {"c": 165_000, "n": 175_000, "r": 128_000}


def registre():
    from metaux import METAUX
    tout = dict(METAUX)
    for module, table in (("peints", "PEINTS"), ("mineraux", "MINERAUX"), ("textiles", "TEXTILES")):
        try:
            tout.update(getattr(__import__(module), table))
        except ModuleNotFoundError as e:
            if e.name != module:
                raise
    return tout


ORDRE = ["laiton", "laiton_mat", "cuivre", "bronze", "fer_noir", "fonte", "acier", "acier_poli", "tole",
         "tole_rouillee", "zinc", "fer_blanc", "peinture_noire", "peinture_verte", "peinture_rouge",
         "peinture_creme", "peinture_bleue", "brique", "brique_vernissee", "pierre", "pave", "beton",
         "email_blanc", "email_bleu", "porcelaine", "charbon", "cendre", "bitume", "toile", "mailles",
         "laine_laitier", "refractaire", "plaque_sol", "carreau_ciment"]


def octet(a):
    return (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)


def cartes(m):
    """Les trois images 8 bits d'une matiere, et le relief total en metres."""
    h = m["h"].astype(np.float32)
    n = normales(h, m["taille"])
    bas, haut = np.percentile(h, [0.2, 99.8])
    relief = float(max(haut - bas, 0.002))
    hb = (h - (bas + haut) / 2) / relief + 0.5
    c = octet(lin_vers_srgb(m["c"]))
    nn = octet(np.dstack([n[..., 0] * 0.5 + 0.5, n[..., 1] * 0.5 + 0.5, flou(hb, 0.8)]))
    r = octet(np.dstack([flou(m["r"], 0.6), flou(m["p"], 1.3), flou(m["k"], 1.0)]))
    return {"c": c, "n": nn, "r": r}, relief


def encoder(img, suffixe):
    def essai(a, q):
        b = io.BytesIO()
        Image.fromarray(a).save(b, "WEBP", quality=q, method=5)
        return b.getvalue()

    d = essai(img, QUALITE)
    if len(d) <= PLAFOND[suffixe]:
        return d
    f = img.astype(np.float32)
    for s in (0.0, 0.5, 0.65, 0.8, 0.95):
        a = img if s == 0 else (flou(f, s) + 0.5).astype(np.uint8)
        d = essai(a, 88)
        if len(d) <= PLAFOND[suffixe]:
            break
    return d


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("noms", nargs="*")
    ap.add_argument("--sortie", default=SORTIE)
    ap.add_argument("--mosaique", help="dossier ou ecrire les mosaiques 3 x 3 de controle")
    ap.add_argument("--planche", action="store_true", help="refaire production/textures/planche.jpg")
    args = ap.parse_args()
    os.makedirs(args.sortie, exist_ok=True)
    reg = registre()
    noms = args.noms or ([] if args.planche and not args.mosaique else [n for n in ORDRE if n in reg])
    chemin_json = os.path.join(args.sortie, "textures.json")
    table = {}
    if os.path.exists(chemin_json):
        with open(chemin_json, encoding="utf-8") as f:
            table = json.load(f)

    for nom in noms:
        t = time.time()
        sources.utilisees.clear()
        m = reg[nom]()
        imgs, relief = cartes(m)
        poids = []
        for s, img in imgs.items():
            d = encoder(img, s)
            poids.append(len(d) // 1000)
            with open(os.path.join(args.sortie, f"{nom}_{s}.webp"), "wb") as f:
                f.write(d)
        origine = "calcul"
        if sources.utilisees:
            origine += " + " + ", ".join(sorted(sources.utilisees))
        table[nom] = {"taille_m": m["taille"], "source": origine, "licence": "CC0-1.0",
                      "relief_m": round(relief, 5)}
        if args.mosaique:
            os.makedirs(args.mosaique, exist_ok=True)
            tuile = Image.fromarray(imgs["c"]).resize((400, 400), Image.LANCZOS)
            mos = Image.new("RGB", (1200, 1200))
            for i in range(3):
                for j in range(3):
                    mos.paste(tuile, (i * 400, j * 400))
            mos.save(os.path.join(args.mosaique, f"{nom}.jpg"), quality=90)
        print(f"{nom:18s} {time.time() - t:5.1f} s  c/n/r {poids} ko  relief {relief * 1000:.1f} mm", flush=True)

    table = {n: table[n] for n in ORDRE if n in table}
    with open(chemin_json, "w", encoding="utf-8") as f:
        json.dump(table, f, ensure_ascii=False, indent=1)
        f.write("\n")
    total = sum(os.path.getsize(os.path.join(args.sortie, f)) for f in os.listdir(args.sortie)
                if f.endswith(".webp"))
    print(f"{len(table)} matieres, total WebP {total / 1e6:.2f} Mo")
    if args.planche:
        import planche
        planche.faire(args.sortie, os.path.join(ICI, "planche.jpg"), [n for n in ORDRE if n in table])


if __name__ == "__main__":
    main()
