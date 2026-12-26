"""Maconneries, sols et minerais : geometrie calculee aux cotes du monde, grain tire de scans CC0."""
import numpy as np

from outils import (N, F32, alea, appareil, bord_arrondi, bruit, cellules, coulures, couleur_rouille,
                    creux, echantillon, flou, grille, lisse, melange, par_cellule, plein, rayures,
                    seuil, suie, taille_de, tordre)
from metaux import piqures, rayures_scan
from sources import gris


def grain_scan(fournisseur, nom, carte, graine, beta=1.4):
    return np.clip(gris(fournisseur, nom, carte, bruit(graine, beta, 8, 380)), -3, 3).astype(F32)


def par_bloc(src, num, x, y, graine, nb):
    """Chaque bloc lit le scan a un endroit different : rien ne se repete."""
    ox = par_cellule(graine, num, nb) * N
    oy = par_cellule(graine + 1, num, nb) * N
    return echantillon(src, x + ox, y + oy)


def fiche(c, h, r, p, k, taille):
    return dict(c=c.astype(F32), h=h.astype(F32), r=np.clip(r, 0.06, 0.97), p=np.clip(p, 0, 1),
                k=np.clip(k, 0, 1), taille=taille)


# ---------------------------------------------------------------- brique

def brique():
    """Appareil anglais : une assise de panneresses, une de boutisses."""
    g = 3000
    taille = taille_de("brique", 2.0)
    mm = N / (taille * 1000.0)
    nrang = 2 * int(round(taille / 0.154))
    nl = int(round(taille / 0.222))
    hauts = np.diff(np.round(np.linspace(0, N, nrang + 1))).astype(int)
    pann = list(np.diff(np.round(np.linspace(0, N, nl + 1))).astype(int))
    bout = list(np.diff(np.round(np.linspace(0, N, 2 * nl + 1))).astype(int))
    assises = [(h_, 0, pann) if i % 2 == 0 else (h_, N / (4 * nl), bout) for i, h_ in enumerate(hauts)]
    x, y = grille()
    xw = x + 1.1 * bruit(g, 2.4, 6, 90)
    yw = y + 1.1 * bruit(g + 1, 2.4, 6, 90)
    num, du, dv, larg, haut = appareil(assises, xw, yw)
    nb = nrang // 2 * 3 * nl
    # joint montant 7 mm, joint d'assise 12 mm
    du2 = du - 4.5 * mm
    dv2 = dv - 6.0 * mm
    d = bord_arrondi(du2, dv2, larg - 9 * mm, haut - 12 * mm, 4 * mm)
    ebreche = bruit(g + 2, 1.7, 24, 300)
    d = d + 0.9 * ebreche - 0.3
    face = lisse(-0.8, 0.8, d)

    gros = grain_scan("ambientcg", "Rock030", "Displacement", g + 3)
    fin = grain_scan("ambientcg", "Concrete034", "Color", g + 4)
    g1 = par_bloc(gros, num, x, y, g + 5, nb)
    g2 = par_bloc(fin, num, x * 1.7, y * 1.7, g + 7, nb)

    v1 = par_cellule(g + 9, num, nb)
    v2 = par_cellule(g + 10, num, nb)
    v3 = par_cellule(g + 11, num, nb)
    v4 = par_cellule(g + 12, num, nb)
    base = melange(plein((0.205, 0.066, 0.036)), (0.29, 0.105, 0.046), lisse(0.45, 0.9, v1))
    base = melange(base, (0.125, 0.043, 0.034), lisse(0.6, 1.0, 1 - v1))
    base = melange(base, (0.052, 0.030, 0.030), (v2 > 0.90).astype(F32))       # briques surcuites
    base = melange(base, (0.31, 0.17, 0.085), (v2 < 0.035).astype(F32))         # reprises a la brique jaune
    flamme = par_bloc(bruit(g + 13, 2.6, 4, 60), num, x, y, g + 14, nb)
    base = base * (1 + 0.20 * flamme * 0.6 + 0.055 * g1 + 0.075 * g2 + (v3 - 0.5) * 0.22)[..., None]
    base = melange(base, (0.045, 0.022, 0.018), lisse(1.4, 2.4, -g2 + 0.3 * g1) * 0.7)
    base = melange(base, (0.42, 0.27, 0.17), lisse(1.7, 2.6, g2) * 0.45)

    bombe = np.sqrt(np.clip(d / (7 * mm), 0, 1))
    pose = (v4 - 0.5) * 0.0035 + ((du / larg - 0.5) * (v3 - 0.5) + (dv / haut - 0.5) * (v1 - 0.5)) * 0.004
    h_b = 0.0022 * bombe + pose + g1 * 0.00060 + g2 * 0.00022
    # eclats : la peau de cuisson saute, l'argile claire apparait
    casse = bruit(g + 15, 1.9, 14, 220) + 1.3 * (par_cellule(g + 16, num, nb) - 0.5) - 0.12 * d
    casse = seuil(casse, 0.05, 0.08) * face
    base = melange(base, melange(plein((0.34, 0.135, 0.058)), (0.24, 0.085, 0.04), lisse(-1, 1, g1)), casse * 0.9)
    h_b = h_b - casse * (0.0030 + 0.0006 * g1)

    grav = flou(bruit(g + 17, 0.8, 50, 320), 0.7)
    mortier = plein((0.040, 0.033, 0.028)) * (1 + 0.30 * grav + 0.25 * bruit(g + 18, 2.2, 6, 90))[..., None]
    mortier = melange(mortier, (0.14, 0.12, 0.095), lisse(1.0, 2.2, bruit(g + 19, 2.4, 4, 60) + 0.3 * grav) * 0.7)
    h_m = -0.0055 + grav * 0.0005 + bruit(g + 20, 2.4, 8, 80) * 0.0009

    c = melange(mortier, base, face)
    r = melange(0.93, 0.74 + 0.05 * g2 - 0.20 * (v2 > 0.90), face)
    h = melange(h_m, h_b, face)

    # suie : croute noire par nappes, coulures de pluie grasse, dessous des joints saillants
    croute = bruit(g + 21, 2.1, 7, 140) + 0.35 * g2 + 0.5 * (par_cellule(g + 22, num, nb) - 0.5)
    s = seuil(croute, 0.42, 0.9)
    c, r = suie(c, r, s, 0.68)
    noir = lisse(0.5, 2.2, bruit(g + 23, 2.0, 5, 160, etire=(1, 8)))
    c, r = suie(c, r, noir, 0.55)
    sous = np.clip(coulures(1 - face, 9) * 2.0 - 0.15, 0, 1) * face
    c, r = suie(c, r, sous * np.clip(0.6 + 0.4 * bruit(g + 24, 1.8, 10, 200), 0, 1), 0.55)
    c, r = suie(c, r, 0.28 * face + 0.0)
    # salpetre et givre sale au ras de quelques joints
    sel = seuil(bruit(g + 25, 2.2, 5, 200) + 0.7 * bruit(g + 26, 1.0, 50, 350), 0.030, 0.5) * (1 - noir)
    c = melange(c, (0.33, 0.31, 0.28), sel * 0.55)
    r = melange(r, 0.95, sel)

    k = np.maximum((1 - face) * 0.9, creux(h.astype(F32), ((3, 0.0015), (14, 0.006))))
    p = 0.55 * s + 0.4 * noir + casse + sel + 0.3 * (1 - face)
    return fiche(c, h, r, p, k, taille)


# ---------------------------------------------------------------- pierre de taille

def pierre():
    g = 3100
    taille = taille_de("pierre", 2.4)
    mm = N / (taille * 1000.0)
    rng = alea(g)
    assises = []
    total = taille * 100.0
    assise_n = max(2, int(round(total / 34.0)))
    hauts_cm = np.resize([36, 30, 40, 27, 35, 32, 40], assise_n).astype(float)
    ys = np.round(np.concatenate([[0], np.cumsum(hauts_cm)]) * N / hauts_cm.sum()).astype(int)
    nb = 0
    for i in range(assise_n):
        larg = []
        while sum(larg) < total:
            larg.append(int(rng.integers(44, 82)))
        exces = sum(larg) - total
        larg = [v - exces / len(larg) for v in larg]
        xs = np.round(np.cumsum([0] + larg) * N / total).astype(int)
        assises.append((ys[i + 1] - ys[i], rng.random() * N, list(np.diff(xs))))
        nb += len(larg)
    x, y = grille()
    num, du, dv, larg, haut = appareil(assises, x + 0.9 * bruit(g + 1, 2.4, 6, 90),
                                       y + 0.9 * bruit(g + 2, 2.4, 6, 90))
    d = bord_arrondi(du, dv, larg, haut, 5 * mm) - 3.5 * mm + 1.1 * bruit(g + 3, 1.7, 20, 300)
    face = lisse(-0.8, 0.8, d)

    roc = grain_scan("ambientcg", "Rock030", "Displacement", g + 4)
    coul = grain_scan("ambientcg", "Rock030", "Color", g + 5)
    g1 = par_bloc(roc, num, x, y, g + 6, nb)
    g2 = par_bloc(coul, num, x, y, g + 6, nb)
    v1 = par_cellule(g + 8, num, nb)
    v2 = par_cellule(g + 9, num, nb)
    v3 = par_cellule(g + 10, num, nb)

    base = melange(plein((0.235, 0.205, 0.160)), (0.175, 0.170, 0.160), v1)
    base = melange(base, (0.245, 0.205, 0.15), lisse(0.75, 1.0, v2) * 0.6)
    base *= (1 + 0.14 * g2 + 0.05 * bruit(g + 11, 0.8, 60, 350) + (v3 - 0.5) * 0.30)[..., None]

    # ciselure lisse sur le pourtour, parement eclate puis boucharde au centre
    ciselure = 1 - lisse(22 * mm, 30 * mm, d)
    bombe = lisse(24 * mm, 80 * mm, d)
    boucharde = flou(piqures(g + 12, 0.75, 0.42), 0.6)
    outil = np.sin((x * 0.72 + y * 0.69 + 2 * bruit(g + 13, 2.0, 10, 60)) * 2 * np.pi / (7 * mm))
    h_p = (0.0018 * np.sqrt(np.clip(d / (6 * mm), 0, 1))
           + bombe * (0.007 + g1 * 0.0026) - boucharde * 0.0014 * (1 - ciselure)
           + outil * 0.00035 * ciselure + (v2 - 0.5) * 0.003 + g1 * 0.0003)
    base = melange(base, base * 1.35, ciselure * 0.8)

    # epaufrures aux aretes
    casse = seuil(bruit(g + 14, 2.0, 12, 200) - 0.07 * d, 0.035, 0.08) * face
    base = melange(base, (0.30, 0.265, 0.205), casse * 0.75)
    h_p = h_p - casse * (0.005 + 0.001 * g1)

    grav = flou(bruit(g + 15, 0.8, 50, 320), 0.7)
    mortier = plein((0.050, 0.043, 0.036)) * (1 + 0.35 * grav)[..., None]
    c = melange(mortier, base, face)
    r = melange(0.93, 0.78 + 0.05 * g2, face)
    h = melange(-0.0045 + grav * 0.0005, h_p, face)

    # croute noire de gypse et de suie ; la pluie lave des bandes plus claires
    croute = bruit(g + 16, 2.8, 5, 120) + 0.20 * grain_scan("ambientcg", "Concrete034", "Color", g + 17) \
        + 0.5 * (par_cellule(g + 18, num, nb) - 0.5) - 0.2 * np.clip(g1, -1, 1) + 1.3 * (dv / haut - 0.55)
    s = seuil(croute, 0.44, 0.75)
    lave = lisse(0.7, 2.0, bruit(g + 19, 2.1, 5, 140, etire=(1, 9)))
    s = s * (1 - 0.55 * lave)
    c, r = suie(c, r, s, 0.58)
    c, r = suie(c, r, 0.34 * (1 - lave))
    sous = np.clip(coulures(1 - face, 14) * 2.5 - 0.12, 0, 1) * face
    c, r = suie(c, r, sous, 0.6)
    noir = lisse(0.7, 2.4, bruit(g + 20, 2.0, 6, 180, etire=(1, 10)))
    c, r = suie(c, r, noir, 0.45)
    r = r - 0.22 * s * lisse(0.0, 1.5, bruit(g + 21, 2.0, 10, 200))

    k = np.maximum((1 - face) * 0.8, creux(h.astype(F32), ((3, 0.0015), (14, 0.006))))
    return fiche(c, h, r, 0.75 * s + 0.4 * noir + casse, k, taille)


# ---------------------------------------------------------------- pave

def pave():
    """Paves de laitier moule 10 x 20 cm, bombes, joints creux et noirs."""
    g = 3200
    taille = taille_de("pave", 2.0)
    mm = N / (taille * 1000.0)
    rng = alea(g)
    rangs, cols = int(round(taille / 0.1)), int(round(taille / 0.2))
    hauts = np.diff(np.round(np.linspace(0, N, rangs + 1))).astype(int)
    assises = []
    dec = 0.0
    for i in range(rangs):
        dec = (dec + N / cols * (0.5 + (rng.random() - 0.5) * 0.34)) % (N / cols)
        j = np.round(np.linspace(0, N, cols + 1) + np.r_[0, rng.standard_normal(cols - 1) * 4, 0])
        assises.append((hauts[i], dec, list(np.diff(j.astype(int)))))
    x, y = grille()
    num, du, dv, larg, haut = appareil(assises, x + 0.9 * bruit(g + 1, 2.6, 4, 80),
                                       y + 1.1 * bruit(g + 2, 2.8, 6, 80))
    nb = rangs * cols
    v = [par_cellule(g + 10 + i, num, nb) for i in range(7)]
    # pose : chaque pave tourne un peu, glisse, et a sa propre taille
    u = du - larg / 2
    w = dv - haut / 2
    a = (v[0] - 0.5) * 0.055
    u2 = u * np.cos(a) + w * np.sin(a) + (v[1] - 0.5) * 3 * mm
    w2 = -u * np.sin(a) + w * np.cos(a) + (v[2] - 0.5) * 3 * mm
    lu = larg - (9 + 7 * v[3]) * mm
    lw = haut - (8 + 6 * v[4]) * mm
    d = bord_arrondi(u2 + lu / 2, w2 + lw / 2, lu, lw, 11 * mm)
    d = d + 0.8 * bruit(g + 3, 1.6, 30, 300)
    face = lisse(-0.9, 0.9, d)

    roc = grain_scan("ambientcg", "Rock030", "Displacement", g + 4)
    fin = grain_scan("ambientcg", "Asphalt031", "Color", g + 5)
    g1 = par_bloc(roc, num, x * 1.6, y * 1.6, g + 6, nb)
    g2 = par_bloc(fin, num, x, y, g + 8, nb)

    # bombe : bord roule puis dessus en coussin
    roule = np.sqrt(np.clip(1 - (1 - np.clip(d / (22 * mm), 0, 1)) ** 2, 0, 1))
    coussin = np.clip(1 - (2 * u2 / lu) ** 2, 0, 1) * np.clip(1 - (2 * w2 / lw) ** 2, 0, 1)
    pose = (v[5] - 0.5) * 0.009 + (u / larg) * (v[6] - 0.5) * 0.008 + (w / haut) * (v[0] - 0.5) * 0.006
    souffl = piqures(g + 7, 0.22, 0.55)
    h_p = 0.014 * roule + 0.006 * np.sqrt(coussin) + pose + g1 * 0.0007 + g2 * 0.0003 - souffl * 0.0018

    base = melange(plein((0.060, 0.063, 0.068)), (0.092, 0.082, 0.070), lisse(0.5, 0.95, v[1]))
    base = melange(base, (0.036, 0.041, 0.040), lisse(0.6, 1.0, v[2]))
    veine = par_bloc(bruit(g + 9, 2.3, 4, 80, etire=(3, 1)), num, x, y, g + 20, nb)
    base = melange(base, (0.085, 0.052, 0.038), lisse(0.8, 2.0, veine) * (v[3] > 0.55))
    base = base * (1 + 0.13 * g2 + 0.07 * g1 + 0.06 * veine + (v[4] - 0.5) * 0.20)[..., None]
    paillette = lisse(2.2, 3.0, bruit(g + 21, 0.5, 100, 340))
    base = melange(base, (0.23, 0.25, 0.27), paillette * 0.55)
    base = melange(base, (0.012, 0.012, 0.012), souffl * 0.8)

    # usure : le sommet est poli par les roues et les semelles de fonte
    passage = lisse(-1.2, 1.3, bruit(g + 22, 2.4, 3, 30))
    poli = lisse(0.35, 0.95, roule * (0.55 + 0.45 * np.sqrt(coussin))) * (0.35 + 0.65 * passage)
    poli = poli * np.clip(0.75 + 0.28 * g1, 0, 1) * face
    base = melange(base, base * 1.65 + 0.012, poli * 0.65)
    r_p = 0.70 + 0.05 * g2 - 0.38 * poli - 0.12 * paillette

    # eraflures de cerclages de roues
    ray = rayures(g + 23, 220, (10, 90), 1.5708, 0.25, 1.0) * poli
    base = melange(base, (0.20, 0.20, 0.19), ray * 0.45)

    # joints : creux noirs, grenaille de machefer
    grav = flou(bruit(g + 24, 0.9, 50, 300), 0.6)
    _, _, ng, _, _ = cellules(g + 25, 190, 190, 1.0)
    vg = par_cellule(g + 26, ng, 190 * 190)
    f1g = cellules(g + 25, 190, 190, 1.0)[0]
    grain = (1 - lisse(0.25, 0.55, f1g)) * (vg > 0.55)
    j_c = melange(plein((0.009, 0.008, 0.007)) * (1 + 0.4 * grav)[..., None], (0.055, 0.042, 0.030), grain * 0.7)
    h_j = -0.004 + grain * 0.0035 + grav * 0.0006 + bruit(g + 27, 2.2, 8, 90) * 0.0012

    c = melange(j_c, base, face)
    r = melange(0.94, r_p, face)
    h = melange(h_j, h_p, face)

    # boue de suie au pied des paves et taches d'huile
    pied = (1 - lisse(1.0, 17 * mm, d)) * face
    c, r = suie(c, r, pied * np.clip(0.65 + 0.35 * bruit(g + 28, 1.8, 14, 260), 0, 1), 0.75)
    s = seuil(bruit(g + 29, 2.5, 3, 120), 0.30, 1.0) * (1 - 0.6 * poli)
    c, r = suie(c, r, s, 0.45)
    huile = seuil(bruit(g + 30, 2.2, 6, 160) + 0.3 * bruit(g + 31, 1.2, 40, 300), 0.055, 0.15)
    c = melange(c, c * 0.45, huile * 0.8)
    r = melange(r, 0.16, huile * 0.85)

    k = np.maximum((1 - face), pied * 0.55)
    return fiche(c, h, r, s + pied * 0.6 + huile * 0.7 + (1 - face) * 0.6, k, taille)


# ---------------------------------------------------------------- beton de machefer

def machefer(graine, nx, part, xy):
    """Grains de machefer noyes : (masque, numero, profil) sur une grille de nx."""
    f1, f2, num, _, _ = cellules(graine, nx, nx, 1.0, xy)
    garde = par_cellule(graine + 1, num, nx * nx) < part
    rayon = 0.22 + 0.34 * par_cellule(graine + 2, num, nx * nx)
    m = (1 - lisse(rayon - 0.05, rayon + 0.02, f1)) * garde * lisse(0.02, 0.12, f2 - f1)
    return m.astype(F32), num, np.clip(1 - f1 / rayon, 0, 1)


def beton():
    g = 3300
    taille = taille_de("beton", 2.0)
    sc = grain_scan("ambientcg", "Concrete034", "Color", g)
    sd = grain_scan("ambientcg", "Concrete034", "Displacement", g + 1)
    nuage = bruit(g + 2, 2.8, 3, 60)
    fin = bruit(g + 3, 0.9, 60, 340)
    c = plein((0.150, 0.133, 0.112)) * (1 + 0.14 * sc + 0.11 * nuage + 0.05 * fin)[..., None]
    c = melange(c, (0.19, 0.155, 0.115), lisse(0.3, 2.0, bruit(g + 4, 2.4, 4, 90)) * 0.6)
    r = 0.83 + 0.04 * sc
    h = sd * 0.0004 + nuage * 0.0007 + fin * 0.00008

    xy = tordre(g + 5, 5, 20, 200)
    for i, (nx, part) in enumerate(((34, 0.22), (80, 0.35), (170, 0.35))):
        m, num, prof = machefer(g + 10 + 4 * i, nx, part, xy)
        v = par_cellule(g + 30 + i, num, nx * nx)
        teinte = melange(plein((0.035, 0.033, 0.034)), (0.135, 0.070, 0.045), lisse(0.65, 0.8, v))
        teinte = melange(teinte, (0.27, 0.25, 0.22), lisse(0.88, 0.95, v))
        teinte *= (1 + 0.25 * fin)[..., None]
        c = melange(c, teinte, m * 0.92)
        r = melange(r, 0.55 + 0.4 * v, m)
        h = h + m * (np.sqrt(prof) * (v - 0.55) * 0.0022)

    pores = np.maximum(piqures(g + 40, 0.45, 0.5), piqures(g + 41, 0.05, 0.62))
    c = melange(c, (0.016, 0.013, 0.011), pores * 0.85)
    h = h - pores * 0.0016

    # reprises de coulee tous les 50 cm, legerement en saillie
    x, y = grille()
    yy = (y + 3.0 * bruit(g + 42, 2.4, 3, 30, etire=(4, 1))) % (N / int(round(taille / 0.5)))
    d = yy - N / int(round(taille / 0.5)) / 2
    lit = np.exp(-(d / 2.6) ** 2)
    c = melange(c, c * 0.5, lit * 0.8)
    h = h + lisse(-3, 3, d) * (1 - lisse(3, 40, d)) * 0.0016 - lit * 0.0012

    # fissures
    f1, f2, _, _, _ = cellules(g + 43, 4, 4, 1.0, tordre(g + 44, 34, 5, 160))
    zone = seuil(bruit(g + 45, 2.4, 3, 30), 0.35, 0.5)
    fis = (1 - lisse(0.002, 0.011, f2 - f1)) * zone
    c = melange(c, (0.014, 0.011, 0.009), fis * 0.9)
    h = h - fis * 0.0022

    s = seuil(bruit(g + 46, 2.5, 3, 120) + 0.3 * sc, 0.33, 0.8)
    c, r = suie(c, r, s, 0.55)
    noir = lisse(0.6, 2.3, bruit(g + 47, 2.0, 5, 180, etire=(1, 9)))
    c, r = suie(c, r, noir, 0.5)
    sous = np.clip(coulures(lit + fis * 0.5, 30) * 4, 0, 1)
    c, r = suie(c, r, sous * np.clip(0.5 + 0.5 * bruit(g + 48, 1.6, 20, 260, etire=(1, 6)), 0, 1), 0.55)
    bave = seuil(bruit(g + 49, 2.2, 5, 160, etire=(1, 5)), 0.035, 0.6)
    c = melange(c, (0.16, 0.070, 0.025), bave * 0.45)
    k = np.maximum(pores * 0.8 + fis, creux(h.astype(F32), ((2, 0.001), (10, 0.003))))
    return fiche(c, h, r, 0.6 * s + 0.4 * noir + fis + bave, k, taille)


# ---------------------------------------------------------------- refractaire

def refractaire():
    """Briques de four 22 x 6,5 cm en panneresses, coulis mince."""
    g = 3400
    taille = taille_de("refractaire", 1.2)
    mm = N / (taille * 1000.0)
    rangs, cols = int(round(taille / 0.075)), int(round(taille / 0.23))
    hauts = np.diff(np.round(np.linspace(0, N, rangs + 1))).astype(int)
    largs = list(np.diff(np.round(np.linspace(0, N, cols + 1))).astype(int))
    rng = alea(g)
    assises = [(h_, (i % 2) * N / (2 * cols) + rng.standard_normal() * 5, largs) for i, h_ in enumerate(hauts)]
    x, y = grille()
    num, du, dv, larg, haut = appareil(assises, x + 1.0 * bruit(g + 1, 2.4, 6, 90),
                                       y + 1.0 * bruit(g + 2, 2.4, 6, 90))
    nb = rangs * cols
    d = bord_arrondi(du, dv, larg, haut, 5 * mm) - 2.6 * mm + 1.0 * bruit(g + 3, 1.7, 24, 300)
    face = lisse(-0.8, 0.8, d)
    sc = grain_scan("ambientcg", "Concrete034", "Color", g + 4)
    roc = grain_scan("ambientcg", "Rock030", "Displacement", g + 5)
    g1 = par_bloc(sc, num, x * 1.5, y * 1.5, g + 6, nb)
    g2 = par_bloc(roc, num, x * 1.4, y * 1.4, g + 8, nb)
    v = [par_cellule(g + 10 + i, num, nb) for i in range(4)]

    base = melange(plein((0.40, 0.255, 0.125)), (0.34, 0.16, 0.085), lisse(0.45, 0.9, v[0]))
    base = melange(base, (0.46, 0.36, 0.20), lisse(0.65, 1.0, v[1]))
    base *= (1 + 0.09 * g1 + 0.04 * g2 + (v[2] - 0.5) * 0.18)[..., None]
    fer = piqures(g + 20, 0.30, 0.42)
    base = melange(base, (0.065, 0.030, 0.018), fer * 0.8)
    chamotte = lisse(1.9, 2.6, bruit(g + 21, 0.6, 80, 300))
    base = melange(base, (0.55, 0.47, 0.33), chamotte * 0.5)

    bombe = np.sqrt(np.clip(d / (6 * mm), 0, 1))
    h_b = 0.0022 * bombe + (v[3] - 0.5) * 0.0025 + g2 * 0.00045 + g1 * 0.00018 - fer * 0.0007
    casse = seuil(bruit(g + 22, 1.9, 14, 220) - 0.08 * d, 0.045, 0.08) * face
    base = melange(base, (0.47, 0.30, 0.16), casse * 0.6)
    h_b = h_b - casse * (0.004 + 0.0007 * g2)

    grav = flou(bruit(g + 23, 0.8, 50, 320), 0.7)
    coulis = plein((0.21, 0.175, 0.125)) * (1 + 0.22 * grav)[..., None]
    c = melange(coulis, base, face)
    r = melange(0.93, 0.80 + 0.04 * g1, face)
    h = melange(-0.0028 + grav * 0.0004, h_b, face)

    # coups de feu, mache-fer vitrifie, fissures
    feu = seuil(bruit(g + 24, 2.1, 7, 120) + 0.25 * g1, 0.42, 1.0)
    c = melange(c, c * np.array([0.42, 0.30, 0.24], F32), feu * 0.8)
    verre = seuil(bruit(g + 25, 2.4, 4, 90) + 0.5 * feu - 0.5 + 0.25 * bruit(g + 26, 1.4, 40, 300), 0.055, 0.25)
    c = melange(c, melange(plein((0.040, 0.030, 0.018)), (0.090, 0.050, 0.018), lisse(-0.5, 1.5, g2)), verre * 0.9)
    r = melange(r, 0.20 + 0.06 * g2, verre)
    h = h + verre * 0.0009 * flou(verre, 3)
    f1, f2, _, _, _ = cellules(g + 27, 9, 9, 1.0, tordre(g + 28, 14, 10, 200))
    fis = (1 - lisse(0.006, 0.028, f2 - f1)) * seuil(bruit(g + 29, 2.2, 4, 40), 0.3, 0.4)
    c = melange(c, (0.022, 0.014, 0.009), fis * 0.85)
    h = h - fis * 0.0022
    noir = lisse(0.6, 2.3, bruit(g + 30, 2.0, 5, 180, etire=(1, 7)))
    c, r = suie(c, r, noir, 0.45)
    liseret = (1 - lisse(0.0, 6 * mm, d)) * face
    c, r = suie(c, r, liseret, 0.4)
    c, r = suie(c, r, 0.14 + 0.0 * feu)
    k = np.maximum((1 - face) * 0.8 + fis, creux(h.astype(F32), ((3, 0.0012), (12, 0.004))))
    return fiche(c, h, r, 0.8 * feu + verre + 0.5 * noir + fis, k, taille)


# ---------------------------------------------------------------- carreau de ciment

def carreau_ciment():
    """Carreaux 20 x 20 cm a motif, poses en rosaces de quatre."""
    g = 3500
    taille = taille_de("carreau_ciment", 1.6)
    mm = N / (taille * 1000.0)
    cote = N / 8
    x, y = grille()
    xw = x + 0.6 * bruit(g, 2.6, 6, 80)
    yw = y + 0.6 * bruit(g + 1, 2.6, 6, 80)
    i = np.floor(xw / cote).astype(int) % 8
    j = np.floor(yw / cote).astype(int) % 8
    u = np.mod(xw, cote) / cote
    v = np.mod(yw, cote) / cote
    num = j * 8 + i
    a = np.where(i % 2 == 0, u, 1 - u)
    b = np.where(j % 2 == 0, v, 1 - v)
    px = 1.0 / cote

    def dedans(f, seuil_):
        return 1 - lisse(seuil_ - px, seuil_ + px, f)

    r0 = np.sqrt(a * a + b * b)
    r1 = np.sqrt((1 - a) ** 2 + (1 - b) ** 2)
    diag = (a + b) * 0.7071
    trav = np.abs(a - b) * 0.7071
    petale = dedans(((diag - 0.62) / 0.33) ** 2 + (trav / 0.115) ** 2, 1.0)
    feuille_a = dedans(((a - 0.70) / 0.25) ** 2 + (b / 0.11) ** 2, 1.0)
    feuille_b = dedans(((b - 0.70) / 0.25) ** 2 + (a / 0.11) ** 2, 1.0)

    creme = (0.42, 0.345, 0.215)
    noir = (0.030, 0.027, 0.026)
    rouge = (0.185, 0.052, 0.030)
    vert = (0.055, 0.095, 0.075)
    c = plein(creme)
    c = melange(c, vert, np.maximum(feuille_a, feuille_b))
    c = melange(c, noir, petale)
    c = melange(c, rouge, dedans(r0, 0.34))
    c = melange(c, creme, dedans(r0, 0.25))
    c = melange(c, noir, dedans(r0, 0.17))
    c = melange(c, creme, dedans(r0, 0.055))
    c = melange(c, noir, dedans(r1, 0.30))
    c = melange(c, creme, dedans(r1, 0.23))
    c = melange(c, rouge, dedans(r1, 0.17))

    v1 = par_cellule(g + 2, num, 64)
    v2 = par_cellule(g + 3, num, 64)
    v3 = par_cellule(g + 4, num, 64)
    sc = grain_scan("ambientcg", "Concrete034", "Color", g + 5)
    g1 = par_bloc(sc, num, x * 2, y * 2, g + 6, 64)
    c = c * (1 + 0.075 * g1 + (v1 - 0.5) * 0.18)[..., None]

    d = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * cote
    d = d - 0.9 * mm - 0.5 + 0.7 * bruit(g + 8, 1.7, 30, 300)
    face = lisse(-0.7, 0.7, d)

    # usure : le pigment s'en va dans les passages, le ciment gris reparait
    passage = bruit(g + 9, 2.6, 3, 50) + 0.45 * bruit(g + 10, 1.6, 30, 300)
    use = seuil(passage, 0.32, 0.7)
    c = melange(c, (0.185, 0.165, 0.135), use * 0.55)
    mite = seuil(passage + 1.3 * bruit(g + 11, 0.9, 60, 320), 0.05, 0.25)
    c = melange(c, (0.21, 0.19, 0.16), mite * 0.85)
    r = 0.36 + 0.28 * use + 0.3 * mite + 0.03 * g1

    h = face * 0.0015 + (v2 - 0.5) * 0.0010 + ((u - 0.5) * (v3 - 0.5) + (v - 0.5) * (v1 - 0.5)) * 0.0014 \
        + g1 * 0.00006 - mite * 0.0003 + np.sqrt(np.clip(d / (3 * mm), 0, 1)) * 0.0004

    # carreaux fendus et angles brises
    f1, f2, _, _, _ = cellules(g + 12, 5, 5, 1.0, tordre(g + 13, 9, 10, 220))
    fendu = (par_cellule(g + 14, num, 64) > 0.80).astype(F32)
    fis = (1 - lisse(0.003, 0.014, f2 - f1)) * fendu * face
    c = melange(c, (0.015, 0.012, 0.010), fis * 0.9)
    h = h - fis * 0.0008
    casse = seuil(bruit(g + 15, 1.9, 16, 220) - 0.10 * d, 0.02, 0.06) * face
    c = melange(c, (0.13, 0.11, 0.09), casse)
    r = melange(r, 0.85, casse)
    h = h - casse * 0.0020

    joint = plein((0.022, 0.019, 0.016)) * (1 + 0.35 * flou(bruit(g + 16, 0.8, 50, 320), 0.7))[..., None]
    c = melange(joint, c, face)
    r = melange(0.92, r, face)

    ray = rayures(g + 17, 340, (8, 110), 0.3, 1.8, 0.8, 0.5)
    c = melange(c, (0.34, 0.31, 0.26), ray * 0.30)
    r = r + ray * 0.16
    liseret = (1 - lisse(0.0, 7 * mm, d)) * face
    c, r = suie(c, r, liseret * np.clip(0.6 + 0.4 * bruit(g + 18, 1.8, 12, 240), 0, 1), 0.55)
    s = seuil(bruit(g + 19, 2.6, 3, 110), 0.34, 1.0) * (1 - 0.7 * use)
    c, r = suie(c, r, s, 0.50)
    mouche = flou(lisse(2.6, 3.3, bruit(g + 20, 0.6, 90, 280)), 0.6)
    c, r = suie(c, r, mouche, 0.7)
    huile = seuil(bruit(g + 21, 2.3, 6, 160), 0.04, 0.3)
    c = melange(c, c * 0.5, huile * 0.6)
    r = melange(r, 0.15, huile * 0.8)
    k = np.maximum(1 - face, fis)
    return fiche(c, h, r, 0.5 * use + mite + fis + casse + 0.5 * s + 0.4 * liseret, k, taille)


# ---------------------------------------------------------------- charbon, cendre, bitume

def morceaux(graine, nx, base, rayon, pente, faces=5, presence=1.0, xy=None):
    """Tas de polyedres en z-tampon.

    Rend (hauteur en unites de cellule de la grille 10, numero, orientation de face).
    """
    rng = alea(graine)
    jx = rng.random((ny := nx, nx)).astype(F32)
    jy = rng.random((ny, nx)).astype(F32)
    pres = rng.random((ny, nx)) < presence
    h0 = (rng.random((ny, nx)) * 0.55).astype(F32)
    taille = (0.65 + 0.7 * rng.random((ny, nx)) ** 1.5).astype(F32)
    ang = (rng.random((faces, ny, nx)) * 0.9 + np.arange(faces)[:, None, None]) * (2 * np.pi / faces)
    inc = (pente * (0.65 + 1.1 * rng.random((faces, ny, nx)))).astype(F32)
    off = (rayon * (0.35 + 0.65 * rng.random((faces, ny, nx)))).astype(F32)
    ca, sa = np.cos(ang).astype(F32), np.sin(ang).astype(F32)
    x, y = grille() if xy is None else xy
    u = x * (nx / N)
    v = y * (nx / N)
    iu = np.floor(u).astype(int)
    iv = np.floor(v).astype(int)
    H = np.full((N, N), -9.0, F32)
    num = np.zeros((N, N), np.int32)
    face = np.zeros((N, N), np.int32)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            ci = (iu + di) % nx
            cj = (iv + dj) % nx
            dx = u - (iu + di + jx[cj, ci])
            dy = v - (iv + dj + jy[cj, ci])
            t = taille[cj, ci]
            hh = np.full((N, N), 0.55 * rayon, F32) * t      # sommet plat
            fk = np.zeros((N, N), np.int32)
            for k in range(faces):
                hk = (off[k][cj, ci] * t - (dx * ca[k][cj, ci] + dy * sa[k][cj, ci]) * inc[k][cj, ci] / t)
                plus_bas = hk < hh
                hh = np.where(plus_bas, hk, hh)
                fk = np.where(plus_bas, k + 1, fk)
            dist = np.sqrt(dx * dx + dy * dy) / t
            hh = hh - np.maximum(dist - 1.0 * rayon, 0) * 6.0
            ok = pres[cj, ci] & (hh > 0)
            z = np.where(ok, base + h0[cj, ci] * (10.0 / nx) * 2 + hh * (10.0 / nx), -9.0)
            dessus = z > H
            H = np.where(dessus, z, H)
            num = np.where(dessus, cj * nx + ci, num)
            face = np.where(dessus, (cj * nx + ci) * faces + fk, face)
    return H.astype(F32), num, face


def charbon():
    g = 3600
    taille = taille_de("charbon", 1.0)
    xy = tordre(g, 2.2, 14, 160)
    H = np.full((N, N), 0.0, F32)
    face = np.zeros((N, N), np.int32)
    num = np.zeros((N, N), np.int32)
    couche = np.zeros((N, N), np.int32)
    H += 0.08 * bruit(g + 1, 1.6, 20, 260)
    for i, (nx, base, ray, pente, pres) in enumerate((
            (28, 0.05, 0.9, 1.15, 1.0), (15, 0.22, 0.9, 1.0, 0.9), (9, 0.30, 0.85, 0.85, 0.7),
            (60, 0.08, 0.8, 1.2, 0.5))):
        h, n, f = morceaux(g + 10 + i, int(round(nx * taille / 0.8)), base, ray, pente, 6, pres, xy)
        dessus = h > H
        H = np.where(dessus, h, H)
        face = np.where(dessus, f, face)
        num = np.where(dessus, n + i * 5000, num)
        couche = np.where(dessus, i + 1, couche)
    cassure = bruit(g + 2, 1.5, 24, 320)
    feuil = bruit(g + 3, 1.2, 30, 300, etire=(1, 5))
    roc = grain_scan("ambientcg", "Rock030", "Displacement", g + 4)
    vf = par_cellule(g + 5, face, 30011)
    vn = par_cellule(g + 6, num, 20011)
    morceau = (couche > 0).astype(F32)
    h = H * (taille / 10.0) * 0.62 + morceau * (cassure * 0.00012 + flou(roc, 2.5) * 0.00007 + feuil * 0.00009 * (vn > 0.5))

    c = plein((0.020, 0.0195, 0.021)) * (1 + (vn - 0.5) * 0.55 + (vf - 0.5) * 0.80 + 0.07 * cassure)[..., None]
    c = melange(c, (0.038, 0.030, 0.024), lisse(0.85, 0.97, vn) * 0.8)
    c = melange(c, (0.075, 0.072, 0.070), lisse(1.4, 2.6, feuil + 0.4 * cassure) * (vf > 0.6) * 0.55)
    r = 0.24 + 0.36 * vf * vf + 0.03 * cassure + 0.22 * (vn > 0.72)
    r = melange(0.9, r, morceau)

    fond = np.clip((flou(h, 14) - h) / 0.012, 0, 1)
    poussiere = lisse(0.25, 0.85, fond + 0.18 * bruit(g + 7, 2.6, 6, 120)) + (1 - morceau)
    poussiere = np.clip(poussiere, 0, 1)
    grain = flou(bruit(g + 8, 0.8, 60, 320), 0.6)
    c = melange(c, plein((0.0085, 0.0075, 0.007)) * (1 + 0.5 * grain)[..., None], poussiere)
    r = melange(r, 0.94, poussiere)
    h = h + lisse(0.6, 1.0, poussiere) * grain * 0.00025
    cendre = seuil(bruit(g + 9, 2.2, 8, 260) + 0.5 * grain, 0.05, 0.4) * (1 - poussiere * 0.5)
    c = melange(c, (0.085, 0.078, 0.070), cendre * 0.55)
    r = melange(r, 0.95, cendre)
    k = np.maximum(fond, 1 - morceau)
    return fiche(c, h, r, poussiere * 0.8 + cendre * 0.5, k, taille)


def cendre():
    """Sol de scorie et de cendre tassee."""
    g = 3700
    taille = taille_de("cendre", 2.0)
    grav = grain_scan("ambientcg", "Gravel022", "Displacement", g)
    nuage = bruit(g + 1, 2.6, 3, 80)
    poudre = flou(bruit(g + 2, 0.9, 60, 340), 0.6)
    h = nuage * 0.004 + bruit(g + 3, 2.6, 14, 100) * 0.0012 + flou(grav, 1.6) * 0.0006 + poudre * 0.00006
    c = plein((0.100, 0.090, 0.080)) * (1 + 0.11 * nuage + 0.13 * poudre + 0.13 * grav)[..., None]
    c = melange(c, (0.175, 0.160, 0.140), lisse(0.3, 2.0, bruit(g + 4, 2.4, 4, 90)) * 0.65)
    r = 0.92 + 0.02 * poudre
    xy = tordre(g + 5, 6.0, 20, 200)
    vus = np.zeros((N, N), F32)
    for i, (nx, pres) in enumerate(((20, 0.24), (44, 0.38), (90, 0.4))):
        H, num, face = morceaux(g + 10 + i, int(round(nx * taille / 1.5)), 0.0, 0.62, 0.9, 6, pres, xy)
        m = lisse(0.0, 0.05, H)
        hm = np.where(H > 0, H, 0) * (taille / 10.0) * 0.30
        v = par_cellule(g + 20 + i, num, 20011)
        vf = par_cellule(g + 30 + i, face, 30011)
        teinte = melange(plein((0.032, 0.029, 0.029)), (0.135, 0.062, 0.033), lisse(0.55, 0.75, v))
        teinte = melange(teinte, (0.25, 0.23, 0.205), lisse(0.84, 0.94, v))
        teinte *= (1 + (vf - 0.5) * 0.35 + 0.22 * poudre)[..., None]
        c = melange(c, teinte, m)
        r = melange(r, 0.55 + 0.4 * v, m)
        h = h + m * hm * (1 - 0.35 * vus) + m * 0.001
        vus = np.maximum(vus, m)
    bulles = piqures(g + 40, 0.55, 0.5) * vus
    c = melange(c, (0.012, 0.010, 0.009), bulles * 0.8)
    h = h - bulles * 0.0012
    vitre = lisse(2.4, 3.1, bruit(g + 41, 0.6, 90, 300))
    r = melange(r, 0.15, vitre * 0.8)
    c = melange(c, (0.16, 0.17, 0.17), vitre * 0.4)
    # fine cendre pale dans les creux, trainees de suie
    bas = np.clip((flou(h.astype(F32), 9) - h) / 0.004, 0, 1)
    c = melange(c, (0.155, 0.145, 0.132), bas * 0.45 * (1 - vus))
    s = seuil(bruit(g + 42, 2.5, 3, 110), 0.34, 1.0)
    c, r = suie(c, r, s, 0.45)
    h = h.astype(F32)
    k = creux(h, ((3, 0.002), (14, 0.007)))
    return fiche(c, h, r, 0.5 + 0.5 * s - 0.3 * vus, k, taille)


def bitume():
    g = 3800
    taille = taille_de("bitume", 1.5)
    ag = grain_scan("ambientcg", "Asphalt031", "Color", g)
    ad = grain_scan("ambientcg", "Asphalt031", "Displacement", g + 1)
    nuage = bruit(g + 2, 2.8, 3, 60)
    c = plein((0.030, 0.028, 0.027)) * (1 + 0.20 * ag + 0.14 * nuage)[..., None]
    c = melange(c, (0.135, 0.122, 0.105), lisse(0.9, 2.0, ag) * 0.65)
    r = 0.66 + 0.06 * ag + 0.05 * nuage
    h = ad * 0.00055 + ag * 0.00025 + bruit(g + 3, 3.0, 3, 30) * 0.003

    # rustines de goudron coule : noires, lisses, a bord fige
    champ = bruit(g + 4, 2.4, 9, 60, etire=(1, 2)) + 0.10 * bruit(g + 5, 1.5, 40, 260)
    piece = seuil(champ, 0.045, 0.10)
    c = melange(c, plein((0.015, 0.014, 0.014)) * (1 + 0.14 * ag)[..., None], piece * 0.65)
    r = melange(r, 0.34 + 0.06 * nuage, piece)
    h = h * (1 - 0.75 * piece) + piece * 0.0018 + np.clip(piece - flou(piece, 4), 0, 1) * 0.001

    # fissures colmatees : cordons luisants
    f1, f2, _, _, _ = cellules(g + 6, 5, 5, 1.0, tordre(g + 7, 30, 6, 180))
    zone = seuil(bruit(g + 8, 2.4, 3, 30), 0.65, 0.3)
    cordon = (1 - lisse(0.016, 0.034, f2 - f1)) * zone
    ouverte = (1 - lisse(0.002, 0.009, f2 - f1)) * (1 - zone)
    c = melange(c, (0.007, 0.0065, 0.0065), cordon)
    r = melange(r, 0.18, cordon)
    h = h + cordon * 0.0028 - ouverte * 0.003
    c = melange(c, (0.005, 0.004, 0.004), ouverte)

    poussiere = seuil(bruit(g + 9, 2.3, 4, 160) + 0.5 * bruit(g + 10, 1.0, 50, 320), 0.28, 1.0) * (1 - piece)
    bas = np.clip((flou(h.astype(F32), 6) - h) / 0.0012, 0, 1)
    pd = np.clip(poussiere * (0.35 + 0.65 * bas), 0, 1)
    c = melange(c, (0.072, 0.063, 0.052), pd * 0.75)
    r = melange(r, 0.95, pd)
    huile = seuil(bruit(g + 11, 2.2, 6, 160), 0.05, 0.25)
    c = melange(c, c * 0.45, huile * 0.8)
    r = melange(r, 0.12, huile * 0.85)
    h = h.astype(F32)
    k = np.maximum(ouverte, creux(h, ((2, 0.001), (10, 0.003))))
    return fiche(c, h, r, pd + 0.6 * ouverte + 0.4 * huile, k, taille)


MINERAUX = dict(brique=brique, pierre=pierre, pave=pave, beton=beton, refractaire=refractaire,
                carreau_ciment=carreau_ciment, charbon=charbon, cendre=cendre, bitume=bitume)
