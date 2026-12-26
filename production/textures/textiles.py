"""Toile d'amiante goudronnee, cotte de mailles, laine de laitier."""
import numpy as np

from outils import (N, F32, Toile, alea, bruit, cellules, couleur_rouille, creux, flou, grille, lisse,
                    melange, par_cellule, plein, seuil, suie, taille_de, tordre)


def toile():
    """Armure toile a gros fils, noyee de goudron par plaques, avec plis."""
    g = 4000
    taille = taille_de("toile", 0.6)
    nf = 2 * int(round(taille / 0.0094))       # un fil tous les 4,7 mm
    pas = N / nf
    x, y = grille()
    xw = x + 2.6 * bruit(g, 2.6, 4, 60) + 0.5 * bruit(g + 1, 1.5, 40, 200)
    yw = y + 2.6 * bruit(g + 2, 2.6, 4, 60) + 0.5 * bruit(g + 3, 1.5, 40, 200)
    i = np.floor(xw / pas).astype(int) % nf
    j = np.floor(yw / pas).astype(int) % nf
    u = np.mod(xw / pas, 1.0)
    v = np.mod(yw / pas, 1.0)
    rng = alea(g + 4)
    gros_x = (0.78 + 0.34 * rng.random(nf)).astype(F32)[i]
    gros_y = (0.78 + 0.34 * rng.random(nf)).astype(F32)[j]
    ton_x = (rng.random(nf) - 0.5).astype(F32)[i]
    ton_y = (rng.random(nf) - 0.5).astype(F32)[j]
    # fils de chaine (verticaux) et de trame, passant dessus puis dessous
    profil_x = np.sqrt(np.clip(1 - ((u - 0.5) * 2 / gros_x) ** 2, 0, 1))
    profil_y = np.sqrt(np.clip(1 - ((v - 0.5) * 2 / gros_y) ** 2, 0, 1))
    onde = np.cos(np.pi * (xw / pas - 0.5)) * np.cos(np.pi * (yw / pas - 0.5))
    z_chaine = profil_x * (0.62 + 0.38 * onde)
    z_trame = profil_y * (0.62 - 0.38 * onde)
    dessus = z_chaine > z_trame
    z = np.maximum(z_chaine, z_trame)
    fibres = np.where(dessus, bruit(g + 5, 0.7, 60, 340, etire=(1, 6)), bruit(g + 6, 0.7, 60, 340, etire=(6, 1)))
    ton = np.where(dessus, ton_x, ton_y)

    c = plein((0.150, 0.128, 0.095)) * (1 + 0.28 * ton + 0.12 * fibres + 0.07 * bruit(g + 7, 2.6, 3, 60))[..., None]
    c = c * (0.35 + 0.65 * np.clip(z * 1.35, 0, 1))[..., None]
    r = 0.90 + 0.02 * fibres
    h = z * 0.0016 + fibres * 0.00008

    # goudron : remplit d'abord les creux, puis nappe tout
    nappe = bruit(g + 8, 2.8, 5, 90) + 0.14 * bruit(g + 9, 1.6, 30, 300)
    quantite = lisse(-1.4, 2.0, nappe)
    niveau = quantite * 1.05
    noye = lisse(-0.12, 0.14, niveau - z)
    enduit = np.clip(noye + 0.55 * quantite, 0, 1)
    goudron = plein((0.014, 0.012, 0.011)) * (1 + 0.20 * bruit(g + 10, 2.0, 8, 200))[..., None]
    c = melange(c, goudron, enduit * 0.82)
    r = melange(r, 0.62, enduit)
    r = melange(r, 0.24 + 0.05 * bruit(g + 11, 2.0, 10, 160), noye)
    h = melange(h, niveau * 0.0016, noye * 0.9)

    # plis et cassures de la bache
    plis = bruit(g + 12, 3.2, 3, 30, etire=(1, 2.2))
    arete = np.exp(-(bruit(g + 13, 3.0, 4, 30, etire=(2.5, 1)) / 0.16) ** 2) * lisse(-0.2, 1.2, bruit(g + 14, 2.5, 3, 20))
    h = h + plis * 0.0022 + arete * 0.0020
    use = arete * np.clip(0.6 + 0.4 * fibres, 0, 1)
    c = melange(c, (0.19, 0.165, 0.125), use * 0.55 * np.clip(z * 1.4, 0, 1))
    r = melange(r, 0.8, use * 0.6)

    poussiere = seuil(bruit(g + 15, 2.3, 4, 120), 0.25, 0.9)
    c = melange(c, (0.060, 0.052, 0.043), poussiere * (1 - noye) * 0.45)
    s = seuil(bruit(g + 16, 2.5, 3, 100), 0.30, 1.0)
    c, r = suie(c, r, s, 0.40)
    h = h.astype(F32)
    k = np.clip((1 - z) * (1 - noye) * 1.2, 0, 1)
    return dict(c=c, h=h, r=np.clip(r, 0.15, 0.97), p=np.clip(enduit * 0.7 + s * 0.3, 0, 1), k=k, taille=taille)


def mailles():
    """Cotte de mailles 4 en 1 : anneaux de 14 mm, fil de 2,4 mm, rangs alternes."""
    g = 4100
    taille = taille_de("mailles", 0.25)
    cols = int(round(taille / 0.012))
    rangs = 2 * int(round(taille / 0.0124))
    px, py = N / cols, N / rangs
    mm = N / (taille * 1000.0)
    R = 5.9 * mm            # rayon moyen de l'anneau
    fil = 1.3 * mm          # demi-epaisseur du fil
    rng = alea(g)
    z = np.full((N, N), -10.0, F32)     # hauteur en mm
    num = np.full((N, N), -1, np.int32)
    travers = np.zeros((N, N), F32)     # position dans la section du fil
    m = int(R + fil + 4)
    for j in range(rangs):
        sens = 1.0 if j % 2 == 0 else -1.0
        for i in range(cols):
            cx = (i + (0.5 if j % 2 else 0.0)) * px + rng.standard_normal() * 0.8
            cy = j * py + rng.standard_normal() * 0.8
            ix, iy = int(round(cx)), int(round(cy))
            xs = np.arange(ix - m, ix + m + 1)
            ys = np.arange(iy - m, iy + m + 1)
            dx = (xs - cx)[None, :]
            dy = (ys - cy)[:, None]
            rr = np.sqrt(dx * dx + (dy / 0.93) ** 2)
            e = np.abs(rr - R) / fil
            dedans = e < 1
            if not dedans.any():
                continue
            # l'anneau est incline : un bord passe sur le rang voisin, l'autre dessous
            zz = np.sqrt(np.clip(1 - e * e, 0, 1)) * fil / mm \
                + (dx / R) * 1.7 * sens + (dy / R) * 0.55
            zz = np.where(dedans, zz, -10.0).astype(F32)
            sel = np.ix_(ys % N, xs % N)
            vieux = z[sel]
            haut = zz > vieux
            z[sel] = np.where(haut, zz, vieux)
            num[sel] = np.where(haut, j * cols + i, num[sel])
            travers[sel] = np.where(haut, e, travers[sel])

    metal = flou((num >= 0).astype(F32), 0.6)
    nb = cols * rangs
    n = np.maximum(num, 0)
    v1 = par_cellule(g + 1, n, nb)
    v2 = par_cellule(g + 2, n, nb)
    grain = bruit(g + 3, 1.0, 60, 340)
    nappe = bruit(g + 4, 2.5, 3, 60)

    haut01 = lisse(-1.5, 2.4, z)
    c = plein((0.34, 0.325, 0.30)) * (1 + (v1 - 0.5) * 0.45 + 0.06 * grain)[..., None]
    c = melange(c, (0.075, 0.062, 0.050), (1 - haut01) * 0.75)
    r = 0.52 - 0.22 * haut01 + 0.05 * grain + (v2 - 0.5) * 0.14
    # les sommets frottent : polis ; les entrelacs gardent rouille et suie
    poli = lisse(0.55, 1.0, haut01) * (1 - travers) * lisse(-1.2, 1.0, bruit(g + 5, 2.4, 3, 40))
    c = melange(c, (0.52, 0.50, 0.46), poli * 0.8)
    r = melange(r, 0.24, poli)
    rouille = np.clip(seuil(nappe + 0.9 * (v2 - 0.5) * 2 + 0.35 * grain, 0.20, 0.5) * (1.25 - haut01), 0, 1)
    c = melange(c, couleur_rouille(g + 6), rouille * 0.85)
    r = melange(r, 0.82, rouille)
    s = seuil(bruit(g + 7, 2.4, 3, 90), 0.32, 1.0)
    c, r = suie(c, r, s * (1 - 0.6 * poli), 0.55)

    # fond : la doublure goudronnee qu'on devine entre les anneaux
    fond = plein((0.0045, 0.004, 0.0038))
    c = melange(fond, c, metal)
    r = melange(0.95, r, metal)
    h = np.where(num >= 0, z, -3.4).astype(F32) * 0.001
    h = flou(h, 0.7) + flou(bruit(g + 8, 3.2, 3, 16), 1) * 0.0012
    k = np.clip(np.maximum(1 - metal, (1 - haut01) * 0.7), 0, 1)
    p = np.clip(rouille + s * 0.5 + (1 - haut01) * 0.3 - poli, 0, 1)
    return dict(c=c, h=h.astype(F32), r=np.clip(r, 0.15, 0.97), p=p, k=k, taille=taille)


def laine_laitier():
    """Matelas de fibres minerales feutrees, jaune-gris, charge de suie."""
    g = 4200
    taille = taille_de("laine_laitier", 0.6)
    rng = alea(g)
    fond = bruit(g + 1, 2.4, 6, 120)
    h01 = lisse(-2.5, 2.5, fond) * 0.35
    c = plein((0.070, 0.056, 0.034)) * (1 + 0.25 * fond + 0.1 * bruit(g + 2, 0.8, 80, 340))[..., None]
    meche = bruit(g + 3, 2.4, 5, 40)
    couches = ((3600, 0.34, 0.105), (3400, 0.55, 0.165), (2600, 0.74, 0.23), (1400, 0.92, 0.31))
    for k, (nombre, niveau, clair) in enumerate(couches):
        t = Toile()
        ton = Toile()
        for _ in range(nombre):
            x0, y0 = rng.random(2) * N
            # les fibres d'une meche suivent une direction commune
            a = meche[int(y0), int(x0)] * 1.6 + rng.standard_normal() * 0.7
            courbe = rng.standard_normal() * 0.11
            pts = [(x0, y0)]
            pas = (10 + rng.random() * 46) / 6
            for _ in range(6):
                a += courbe + rng.standard_normal() * 0.10
                x0 += np.cos(a) * pas
                y0 += np.sin(a) * pas
                pts.append((x0, y0))
            larg = 0.8 + rng.random() ** 2 * 1.6
            t.ligne(pts, larg, 255)
            ton.ligne(pts, larg, 60 + rng.random() * 195)
        m = t.rendu()
        val = ton.rendu() / np.maximum(m, 1e-3)
        val = np.clip(val, 0, 1)
        teinte = melange(plein((1.0, 0.84, 0.52)), (0.86, 0.85, 0.74), lisse(0.3, 0.9, val))
        fibre = teinte * (clair * (0.35 + 1.0 * val))[..., None]
        m = np.clip(m * 1.15, 0, 1)
        c = melange(c, fibre, m)
        h01 = h01 * (1 - m) + (niveau + 0.08 * val) * m
    relief = bruit(g + 4, 2.8, 4, 40)
    creuse = lisse(0.0, -1.8, relief)
    c = c * (1 - 0.55 * creuse)[..., None]
    liant = lisse(1.2, 2.2, bruit(g + 5, 1.6, 40, 260))
    c = melange(c, (0.045, 0.030, 0.015), liant * 0.75)
    grenaille = lisse(2.7, 3.3, bruit(g + 6, 0.5, 100, 300))
    c = melange(c, (0.015, 0.015, 0.016), grenaille)
    r = 0.90 - 0.10 * h01 - 0.3 * grenaille
    s = seuil(bruit(g + 7, 2.4, 3, 100) + 0.35 * relief, 0.36, 0.9)
    c, r = suie(c, r, s * np.clip(0.4 + h01, 0, 1), 0.72)
    h = (h01 * 0.0030 + relief * 0.0035).astype(F32)
    h = flou(h, 0.8)
    k = np.clip((1 - h01) * 0.8 + creuse * 0.5, 0, 1)
    return dict(c=c, h=h, r=np.clip(r, 0.3, 0.97), p=np.clip(s + liant * 0.5, 0, 1), k=k, taille=taille)


TEXTILES = dict(toile=toile, mailles=mailles, laine_laitier=laine_laitier)
