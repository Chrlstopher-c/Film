"""Metaux : albedo mesure, puis oxydation, piqures, rayures, huile et suie.

Regle suivie partout : la rugosite varie plus fort que la couleur.
"""
import numpy as np

from outils import (N, F32, ROUILLE, ROUILLE_SOMBRE, alea, bruit, cellules,
                    couleur_rouille, creux, echantillon, flou, grille, lisse, luminance,
                    melange, par_cellule, pinces, plein, rayures, seuil, suie, taille_de, tordre)
from sources import gris, lire, voile

LAITON = (0.85, 0.66, 0.36)
CUIVRE = (0.90, 0.56, 0.45)
BRONZE = (0.64, 0.45, 0.27)
FER = (0.53, 0.50, 0.47)
CAMBOUIS = (0.032, 0.019, 0.009)       # suie grasse, plus brune que la suie seche


def rayures_scan(nom, decalage=(0, 0), tourne=False):
    a = voile(nom, haut=99.3)
    if tourne:
        a = a.T
    return np.roll(a, decalage, (0, 1))


def piqures(graine, densite, rayon_max=0.45):
    """Petits trous ronds : masque [0,1]."""
    f1, _, num, _, _ = cellules(graine, 150, 150, 1.0)
    garde = par_cellule(graine + 1, num, 150 * 150) < densite
    r = 0.12 + rayon_max * par_cellule(graine + 2, num, 150 * 150) ** 2
    amas = lisse(-0.6, 1.2, bruit(graine + 3, 2.0, 3, 30))
    return (1 - lisse(r * 0.6, r, f1)) * garde * amas


def bosses(graine, amplitude):
    """Ondulation de tole ou de capot, pour briser les reflets."""
    return bruit(graine, 3.2, 3, 24) * amplitude


def base_metal(graine, teinte, ternie, profonde, *, couv_ternie, couv_profonde, rug,
               rug_ternie=0.52, rayer=1.0, angle=0.0, huile=1.0, suie_couv=0.2,
               taille=0.8, trous=0.25, bosse=0.00025):
    """Socle commun des metaux nus. Rend (c, h, r, p).

    La couleur reste calme ; ce sont la rugosite, les rayures et les traces
    qui racontent l'age de la piece.
    """
    n1 = bruit(graine, 2.9, 5, 70)
    n2 = bruit(graine + 1, 2.0, 16, 260)
    n3 = bruit(graine + 2, 1.2, 80, 360)
    nuage = bruit(graine + 3, 2.4, 4, 40)
    teinte = np.asarray(teinte, F32)
    ternie = np.asarray(ternie, F32)

    c = plein(teinte) * (1 + 0.022 * bruit(graine + 4, 2.6, 3, 60) + 0.006 * n3)[..., None]
    r = rug + 0.030 * n2 + 0.045 * nuage + 0.012 * n3
    h = bosses(graine + 5, bosse) + 0.000004 * n3

    # voile d'oxydation : grandes nappes aux bords fondus, a peine liserees
    tache = n1 + 0.06 * n2 + 0.35 * nuage
    t = seuil(tache, couv_ternie, 1.0)
    c = melange(c, melange(teinte, ternie, 0.58), t * np.clip(0.85 + 0.12 * n2, 0, 1))
    r = melange(r, rug_ternie + 0.025 * n3, t)
    lisere = np.exp(-((t - 0.45) / 0.14) ** 2) * lisse(-0.2, 1.4, bruit(graine + 7, 2.0, 6, 80))
    c = melange(c, ternie, lisere * 0.25)

    # oxydation profonde : petits foyers au milieu des nappes
    d = seuil(0.7 * tache + 1.1 * bruit(graine + 6, 2.8, 8, 120), couv_profonde, 1.3)
    c = melange(c, melange(ternie, profonde, 0.6), d * 0.6)
    r = melange(r, 0.66 + 0.04 * n3, d)
    h += d * 0.00005

    # piqures
    q = flou(piqures(graine + 10, trous * 0.28), 0.5)
    c = melange(c, profonde, q * 0.85)
    r = melange(r, 0.7, q)
    h -= q * 0.00012

    # micro-rayures : brossage fin, balafres moyennes, arcs longs
    etire = (14, 1) if angle == 0 else (1, 14)
    grain = bruit(graine + 11, 0.9, 40, 420, etire=etire)
    fines = rayures(graine + 12, int(1500 * rayer), (12, 110), angle, 0.05, 0.7)
    moyennes = rayures(graine + 13, int(150 * rayer), (40, 300), angle + 0.5, 0.9, 0.9, 0.35)
    longues = rayures(graine + 14, int(16 * rayer), (180, 560), angle - 0.2, 1.4, 1.2, 1.1)
    scan = rayures_scan("Scratches003", (graine * 37 % N, graine * 91 % N), (graine // 100) % 2 == 0)
    ray = flou(np.clip(fines * 0.6 + moyennes * 0.9 + longues + scan * 0.9, 0, 1), 0.45)
    clair = np.clip(teinte * 1.14 + 0.02, 0, 0.95)
    c = melange(c, clair, ray * (0.20 + 0.55 * t))
    r = r + 0.026 * grain + ray * (0.22 - 0.40 * t)
    h -= ray * 0.000045 - grain * 0.000002

    # traces de pinces huileuses et aureoles grasses
    o = pinces(graine + 20, int(11 * huile), taille)
    c = melange(c, c * np.array([0.74, 0.66, 0.50], F32), o * 0.9)
    r = melange(r, 0.11, o * 0.9)
    gras = lisse(0.7, 1.7, bruit(graine + 21, 2.6, 6, 60, etire=(1, 2.5)) + 0.25 * n2) * min(huile, 1.5)
    c = melange(c, c * np.array([0.86, 0.78, 0.62], F32), gras * 0.4)
    r = r - 0.07 * gras

    # suie : voile par nappes, plus dense par endroits, et quelques mouchetures
    s = seuil(bruit(graine + 22, 2.8, 6, 90), suie_couv, 1.1) * np.clip(0.85 + 0.08 * n3, 0, 1)
    c = melange(c, CAMBOUIS, s * 0.45)
    r = melange(r, 0.80, s * 0.45)
    mouchetis = flou(lisse(2.9, 3.6, bruit(graine + 23, 0.6, 90, 260)) * lisse(-0.2, 1.2, nuage), 0.6)
    c, r = suie(c, r, mouchetis, 0.7)
    h += s * 0.000015

    p = np.clip(0.38 * t + 0.6 * d + 0.7 * q + 0.7 * s + 0.6 * mouchetis - 0.2 * ray, 0, 1)
    return c, h.astype(F32), np.clip(r, 0.07, 0.97), p


def _fiche(c, h, r, p, taille, k=None):
    return dict(c=c, h=h, r=r, p=p, k=creux(h) if k is None else k, taille=taille)


def laiton():
    taille = taille_de("laiton", 0.9)
    c, h, r, p = base_metal(100, LAITON, (0.42, 0.24, 0.065), (0.11, 0.055, 0.016),
                            couv_ternie=0.36, couv_profonde=0.06, rug=0.27, rug_ternie=0.45,
                            suie_couv=0.07, taille=taille)
    return _fiche(c, h, r, p, taille)


def laiton_mat():
    taille = taille_de("laiton_mat", 0.8)
    c, h, r, p = base_metal(200, (0.66, 0.50, 0.26), (0.30, 0.185, 0.066), (0.085, 0.055, 0.026),
                            couv_ternie=0.58, couv_profonde=0.17, rug=0.43, rug_ternie=0.58,
                            rayer=0.6, huile=0.7, suie_couv=0.24, taille=taille, trous=0.4)
    # reste de vert-de-gris brun-olive dans les taches les plus vieilles
    v = seuil(bruit(201, 2.0, 8, 260) + 0.7 * bruit(202, 1.0, 60, 400), 0.035, 0.3)
    c = melange(c, (0.10, 0.14, 0.075), v * 0.75)
    r = melange(r, 0.72, v)
    return _fiche(c, h, r, np.maximum(p, v), taille)


def cuivre():
    taille = taille_de("cuivre", 0.8)
    c, h, r, p = base_metal(300, CUIVRE, (0.40, 0.17, 0.095), (0.125, 0.048, 0.028),
                            couv_ternie=0.55, couv_profonde=0.14, rug=0.29, rug_ternie=0.49,
                            angle=1.5708, rayer=0.8, suie_couv=0.14, taille=taille)
    # vert-de-gris : plaques a bord croute et coulures, la ou l'eau a sejourne
    nappe = bruit(301, 2.4, 3, 80) + 0.5 * bruit(302, 1.7, 30, 340)
    coul = bruit(303, 2.2, 4, 110, etire=(1, 6))
    base = nappe + 0.45 * coul
    v = seuil(base, 0.085, 0.12)
    halo = np.clip(seuil(base, 0.17, 0.4) - v, 0, 1)
    vert = melange(plein((0.085, 0.235, 0.170)), (0.22, 0.42, 0.33), lisse(-0.4, 1.6, bruit(304, 1.3, 40, 400)))
    vert = melange(vert, (0.035, 0.095, 0.070), lisse(0.5, 2.0, bruit(305, 2.0, 16, 300)))
    c = melange(c, (0.12, 0.085, 0.055), halo * 0.65)
    c = melange(c, vert, v)
    r = melange(melange(r, 0.62, halo * 0.6), 0.82, v)
    h = h + v * (0.00018 + 0.00009 * bruit(306, 1.2, 60, 400))
    return _fiche(c, h.astype(F32), r, np.maximum(p * 0.6, np.maximum(v, halo * 0.5)), taille)


def bronze():
    taille = taille_de("bronze", 0.6)
    c, h, r, p = base_metal(400, BRONZE, (0.27, 0.165, 0.075), (0.065, 0.052, 0.030),
                            couv_ternie=0.50, couv_profonde=0.13, rug=0.36, rug_ternie=0.50,
                            rayer=0.5, huile=1.8, suie_couv=0.2, taille=taille, trous=0.5)
    # passes de tour regulieres : stries serrees d'usinage
    _, y = grille()
    stries = np.sin((y + 1.2 * bruit(401, 2.0, 3, 30, etire=(6, 1))) * 2 * np.pi * 150 / N)
    fort = lisse(-1.2, 1.0, bruit(402, 2.0, 3, 40))
    h = h + stries * fort * 0.000028
    r = r + stries * fort * 0.035
    c = c * (1 + 0.035 * stries * fort)[..., None]
    return _fiche(c, h.astype(F32), np.clip(r, 0.08, 0.95), p, taille)


def martelage(graine, nx, profondeur):
    """Coups de marteau qui se recouvrent : facettes en creux."""
    xy = tordre(graine + 1, 7.0)
    f1, f2, num, dx, dy = cellules(graine, nx, nx, 0.9, xy)
    pente_x = par_cellule(graine + 2, num, nx * nx) - 0.5
    pente_y = par_cellule(graine + 3, num, nx * nx) - 0.5
    h = (f1 ** 2 - 0.35) * profondeur + (pente_x * dx + pente_y * dy) * profondeur * 0.8
    arete = 1 - lisse(0.0, 0.16, f2 - f1)
    return flou(h.astype(F32), 2.2), flou(arete, 1.4)


def fer_noir():
    taille = taille_de("fer_noir", 0.8)
    c, h, r, p = base_metal(500, (0.052, 0.048, 0.045), (0.030, 0.026, 0.023), (0.050, 0.022, 0.011),
                            couv_ternie=0.40, couv_profonde=0.07, rug=0.46, rug_ternie=0.60,
                            rayer=0.35, huile=1.0, suie_couv=0.18, taille=taille, trous=0.5)
    hm, arete = martelage(510, 11, 0.0014)
    h = h + hm
    # les aretes du martelage sont polies : le fer nu reapparait
    u = flou(arete, 3) * lisse(0.0, 2.0, bruit(511, 2.8, 4, 80))
    u = np.clip(u * 1.4, 0, 1)
    c = melange(c, (0.22, 0.20, 0.185), u * 0.4)
    r = melange(r, 0.30, u * 0.7)
    calamine = lisse(0.1, 1.4, bruit(513, 2.0, 10, 280))
    c = melange(c, (0.060, 0.062, 0.070), calamine * 0.5)
    p = np.clip(p * 0.8 - u * 0.6, 0, 1)
    return _fiche(c, h.astype(F32), np.clip(r, 0.1, 0.95), p, taille)


def fonte():
    taille = taille_de("fonte", 1.0)
    g = 600
    c, h, r, p = base_metal(g, (0.165, 0.155, 0.145), (0.095, 0.075, 0.060), (0.095, 0.036, 0.015),
                            couv_ternie=0.42, couv_profonde=0.075, rug=0.50, rug_ternie=0.62,
                            rayer=0.25, huile=1.4, suie_couv=0.28, taille=taille, trous=0.25)
    # peau de moulage : grain de sable arrondi, soufflures
    peau = flou(bruit(g + 40, 0.3, 60, 260), 1.0)
    moyen = bruit(g + 41, 2.0, 20, 120)
    h = h + peau * 0.00011 + moyen * 0.00016
    soufflure = piqures(g + 42, 0.10, 0.6)
    h = h - soufflure * 0.0005
    c = melange(c, (0.02, 0.016, 0.013), soufflure * 0.85)
    sommet = lisse(0.7, 2.0, peau + 0.4 * moyen)
    c = melange(c, (0.26, 0.245, 0.23), sommet * 0.55)
    r = melange(r, 0.36, sommet * 0.6)
    return _fiche(c, h.astype(F32), np.clip(r + 0.03 * peau, 0.15, 0.95), np.maximum(p, soufflure), taille)


def acier():
    taille = taille_de("acier", 0.7)
    c, h, r, p = base_metal(700, (0.56, 0.545, 0.52), (0.25, 0.20, 0.145), (0.13, 0.062, 0.028),
                            couv_ternie=0.16, couv_profonde=0.035, rug=0.34, rug_ternie=0.50,
                            rayer=0.9, huile=1.2, suie_couv=0.15, taille=taille, trous=0.2)
    # stries d'usinage : passes d'outil fines et irregulieres
    fil = 0.55 * bruit(701, 0.6, 30, 420, etire=(60, 1))
    passes = 0.45 * bruit(702, 1.2, 12, 120, etire=(200, 1))
    h = h + fil * 0.000010 + passes * 0.000018
    r = r + 0.05 * fil + 0.035 * passes
    c = c * (1 + 0.028 * fil + 0.035 * passes)[..., None]
    return _fiche(c, h.astype(F32), np.clip(r, 0.1, 0.95), p, taille)


def acier_poli():
    taille = taille_de("acier_poli", 0.7)
    c, h, r, p = base_metal(800, (0.60, 0.585, 0.565), (0.36, 0.30, 0.22), (0.13, 0.08, 0.045),
                            couv_ternie=0.09, couv_profonde=0.012, rug=0.14, rug_ternie=0.30,
                            rayer=0.4, huile=1.6, suie_couv=0.07, taille=taille, trous=0.07, bosse=0.00004)
    fil = bruit(801, 0.5, 40, 450, etire=(120, 1))
    r = r + 0.022 * fil
    c = c * (1 + 0.012 * fil)[..., None]
    return _fiche(c, h.astype(F32), np.clip(r - 0.015, 0.07, 0.9), p, taille)


def tole():
    taille = taille_de("tole", 1.0)
    g = 900
    c, h, r, p = base_metal(g, (0.31, 0.305, 0.295), (0.155, 0.14, 0.125), (0.085, 0.055, 0.035),
                            couv_ternie=0.45, couv_profonde=0.10, rug=0.46, rug_ternie=0.60,
                            rayer=0.6, huile=0.8, suie_couv=0.27, taille=taille, bosse=0.0007)
    # calamine bleutee du laminage
    cal = lisse(0.2, 1.3, bruit(g + 40, 2.3, 3, 140, etire=(2, 1)))
    c = melange(c, (0.135, 0.145, 0.165), cal * 0.55)
    # aureoles seches et quelques points de rouille
    aur = bruit(g + 41, 2.4, 5, 160)
    bord = np.clip(1 - np.abs(aur - 0.75) / 0.10, 0, 1) * lisse(-0.5, 1.0, bruit(g + 42, 2, 3, 40))
    c = melange(c, (0.085, 0.065, 0.045), bord * 0.6)
    r = melange(r, 0.7, bord)
    rr = seuil(bruit(g + 43, 1.6, 16, 320) + 0.8 * aur, 0.035, 0.3)
    c = melange(c, couleur_rouille(g + 44), rr)
    r = melange(r, 0.8, rr)
    coul = lisse(0.9, 2.2, bruit(g + 45, 1.8, 8, 200, etire=(1, 14)))
    c, r = suie(c, r, coul, 0.45)
    return _fiche(c, h.astype(F32), r, np.maximum(p, np.maximum(rr, bord * 0.6)), taille)


def tole_rouillee():
    taille = taille_de("tole_rouillee", 1.0)
    g = 1000
    sc = lire("polyhaven", "rusty_metal_04", "diff")
    s4 = lire("ambientcg", "Rust004", "Color")
    c, h, r, _ = base_metal(g, (0.29, 0.28, 0.265), (0.14, 0.11, 0.085), (0.09, 0.045, 0.022),
                            couv_ternie=0.5, couv_profonde=0.15, rug=0.50, rug_ternie=0.62,
                            rayer=0.4, huile=0.3, suie_couv=0.1, taille=taille, bosse=0.0009)
    rouge = couleur_rouille(g + 1)
    grain = gris("ambientcg", "Rust004", "Displacement", bruit(g + 2, 1.4, 20, 360))
    if s4 is not None:
        rouge = melange(rouge, np.clip(np.roll(s4, (311, 157), (0, 1)) * 1.5, 0, 1), 0.55)
    if sc is not None:
        lum = luminance(sc)
        champ = -(lum - lum.mean()) / (lum.std() + 1e-6) + (sc[..., 0] - sc[..., 2]) * 4
        champ = (champ - champ.mean()) / (champ.std() + 1e-6)
    else:
        champ = bruit(g + 3, 1.9, 4, 300)
    champ = 0.65 * champ + 0.6 * bruit(g + 4, 2.0, 7, 90) + 0.25 * grain
    m = seuil(champ, 0.66, 0.18)
    halo = np.clip(seuil(champ, 0.82, 0.5) - m, 0, 1)
    c = melange(c, (0.23, 0.10, 0.035), halo * 0.75)
    c = melange(c, rouge, m)
    r = melange(melange(r, 0.62, halo), 0.83 + 0.05 * grain, m)
    # rouille feuilletee : cloques et ecailles tombees
    epais = seuil(champ + 0.5 * bruit(g + 5, 2.0, 8, 200), 0.24, 0.12)
    c = melange(c, c * np.array([0.55, 0.45, 0.40], F32), np.clip(epais - flou(epais, 5), 0, 1))
    c = melange(c, ROUILLE_SOMBRE, epais * lisse(0.0, 1.5, bruit(g + 6, 1.5, 30, 300)) * 0.7)
    h = h + m * (0.00015 + 0.00010 * grain) + epais * (0.0006 + 0.00025 * grain)
    coul = lisse(0.8, 2.0, bruit(g + 7, 1.8, 6, 200, etire=(1, 12)))
    c = melange(c, ROUILLE, coul * (1 - m) * 0.6)
    s = seuil(bruit(g + 8, 2.1, 3, 200), 0.18, 0.7)
    c, r = suie(c, r, s, 0.7)
    p = np.clip(m + 0.7 * halo + 0.6 * s, 0, 1)
    return _fiche(c, h.astype(F32), np.clip(r, 0.2, 0.97), p, taille)


def zinc():
    taille = taille_de("zinc", 1.5)
    g = 1100
    c, h, r, p = base_metal(g, (0.36, 0.385, 0.40), (0.22, 0.235, 0.245), (0.10, 0.10, 0.095),
                            couv_ternie=0.5, couv_profonde=0.08, rug=0.47, rug_ternie=0.62,
                            rayer=0.35, huile=0.0, suie_couv=0.22, taille=taille, bosse=0.0008)
    # fleurage du zinc : grands cristaux a peine visibles
    xy = tordre(g + 1, 9, 8, 90)
    _, f21, num, _, _ = cellules(g + 2, 26, 26, 1.0, xy)
    v = par_cellule(g + 3, num, 26 * 26) - 0.5
    visible = lisse(-0.8, 1.0, bruit(g + 4, 2.0, 3, 30))
    c = c * (1 + 0.16 * v * visible)[..., None]
    r = r + 0.14 * v * visible
    # rouille blanche en coulures le long de la pente
    blanc = lisse(0.7, 2.1, bruit(g + 5, 1.9, 6, 240, etire=(1, 9)) + 0.4 * bruit(g + 6, 1.2, 60, 400))
    c = melange(c, (0.50, 0.52, 0.52), blanc * 0.6)
    r = melange(r, 0.82, blanc)
    noir = lisse(0.8, 2.0, bruit(g + 7, 1.8, 5, 200, etire=(1, 12)))
    c, r = suie(c, r, noir, 0.55)
    # joints debout tous les 50 cm, legerement ondules, sens de la pente
    x, y = grille()
    joints = max(1, int(round(taille / 0.5)))
    pas = N / joints
    mm = N / (taille * 1000.0)
    xx = (x + 1.5 * bruit(g + 8, 2.5, 2, 12, etire=(1, 3)) + 0.25 * pas) % pas
    d = np.abs(xx - pas / 2) / mm
    joint = 1 - lisse(6, 12, d)
    h = h + joint * 0.009 * np.sqrt(np.clip(1 - (d / 13) ** 2, 0, 1))
    pied = np.exp(-((d - 16) / 8.0) ** 2)
    c, r = suie(c, r, pied * np.clip(0.6 + 0.4 * bruit(g + 9, 1.5, 20, 300), 0, 1), 0.6)
    c = melange(c, (0.46, 0.48, 0.49), joint * (1 - lisse(2, 6, d)) * 0.5)
    r = melange(r, 0.36, joint * 0.5)
    k = np.maximum(creux(h, ((4, 0.001), (14, 0.006))), pied * 0.7)
    return _fiche(c, h.astype(F32), np.clip(r, 0.2, 0.95), np.maximum(p, blanc), taille, k=k)


def fer_blanc():
    taille = taille_de("fer_blanc", 0.9)
    g = 1200
    c, h, r, p = base_metal(g, (0.60, 0.59, 0.555), (0.34, 0.29, 0.20), (0.15, 0.085, 0.040),
                            couv_ternie=0.30, couv_profonde=0.045, rug=0.26, rug_ternie=0.46,
                            rayer=0.8, huile=1.0, suie_couv=0.19, taille=taille, trous=0.2, bosse=0.0009)
    xy = tordre(g + 1, 16, 10, 120)
    _, _, num, _, _ = cellules(g + 2, 40, 40, 1.0, xy)
    v = par_cellule(g + 3, num, 1600) - 0.5
    c = c * (1 + 0.075 * v)[..., None]
    r = r + 0.09 * v
    # la rouille perce l'etamage aux points et le long des rayures
    ray = rayures(g + 4, 90, (20, 160), 0.7, 1.5, 1.4, 0.8)
    amas = bruit(g + 5, 2.0, 5, 200)
    pts = seuil(bruit(g + 6, 1.0, 40, 360) + 1.1 * amas, 0.030, 0.25)
    perce = np.clip(pts + ray * lisse(0.0, 1.2, amas), 0, 1)
    aur = np.clip(flou(perce, 5) * 3, 0, 1) * (1 - perce)
    c = melange(c, (0.33, 0.17, 0.06), aur * 0.75)
    c = melange(c, couleur_rouille(g + 7), perce)
    r = melange(melange(r, 0.6, aur), 0.82, perce)
    h = h + perce * 0.00008
    return _fiche(c, h.astype(F32), np.clip(r, 0.1, 0.95), np.maximum(p, np.maximum(perce, aur * 0.7)), taille)


def plaque_sol():
    taille = taille_de("plaque_sol", 1.0)
    """Tole larmee : larmes en quinconce alternee, pas de 5 cm."""
    g = 1300
    cases = 2 * int(round(taille / 0.1))
    pas = N / cases
    c, h, r, p = base_metal(g, (0.20, 0.19, 0.18), (0.085, 0.066, 0.050), (0.11, 0.045, 0.018),
                            couv_ternie=0.55, couv_profonde=0.14, rug=0.52, rug_ternie=0.66,
                            rayer=0.7, huile=0.7, suie_couv=0.30, taille=taille, bosse=0.0004)
    x, y = grille()
    i = np.floor(x / pas)
    j = np.floor(y / pas)
    u = x - (i + 0.5) * pas
    v = y - (j + 0.5) * pas
    sens = np.where((i + j) % 2 == 0, 1.0, -1.0)
    a = (u + sens * v) * 0.7071
    b = (-sens * u + v) * 0.7071
    la, lb = 0.40 * pas, 0.105 * pas
    d = np.sqrt((a / la) ** 2 + (b / (lb * np.sqrt(np.clip(1 - (a / (la * 1.15)) ** 2, 0.05, 1)))) ** 2)
    larme = 1 - lisse(0.72, 1.12, d)
    num = ((j % cases) * cases + (i % cases)).astype(np.int32)
    use = par_cellule(g + 1, num, cases * cases)
    passage = lisse(-1.0, 1.2, bruit(g + 2, 2.2, 3, 40))
    poli = (1 - lisse(0.45, 1.0, d)) * np.clip(0.35 + 0.8 * passage + 0.4 * (use - 0.5), 0, 1)
    poli = poli * np.clip(0.75 + 0.3 * bruit(g + 3, 1.0, 60, 420), 0, 1)
    pied = np.clip(flou(larme, 6) * 2.2, 0, 1) * (1 - larme)
    rouille = seuil(bruit(g + 4, 1.8, 8, 300) + 1.3 * pied, 0.20, 0.35) * (1 - larme)
    c = melange(c, couleur_rouille(g + 5), rouille * 0.85)
    r = melange(r, 0.82, rouille)
    boue = pied * np.clip(0.7 + 0.4 * bruit(g + 6, 1.4, 30, 360), 0, 1)
    c, r = suie(c, r, boue, 0.85)
    c = melange(c, (0.40, 0.375, 0.35), poli * 0.9)
    r = melange(r, 0.26 + 0.05 * bruit(g + 7, 1.2, 40, 400), poli)
    h = h + larme * 0.0022 * (1 - 0.18 * poli)
    k = np.maximum(pied, creux(h))
    p = np.clip(p + rouille + boue - 1.2 * poli, 0, 1)
    return _fiche(c, h.astype(F32), np.clip(r, 0.15, 0.95), p, taille, k=k)


METAUX = dict(laiton=laiton, laiton_mat=laiton_mat, cuivre=cuivre, bronze=bronze, fer_noir=fer_noir,
              fonte=fonte, acier=acier, acier_poli=acier_poli, tole=tole, tole_rouillee=tole_rouillee,
              zinc=zinc, fer_blanc=fer_blanc, plaque_sol=plaque_sol)
