"""Peintures sur fer, emaux vitrifies, porcelaine et carreaux emailles."""
import numpy as np

from outils import (N, F32, ROUILLE, ROUILLE_CLAIRE, ROUILLE_SOMBRE, alea, appareil, bord_arrondi,
                    bruit, cellules, coulures, couleur_rouille, creux, flou, grille, lisse, melange,
                    par_cellule, pinces, plein, rayures, seuil, suie, taille_de, tordre)
from metaux import piqures, rayures_scan
from sources import voile


def peinture(graine, couleur, ecaille=0.075, rug=0.40, taille=1.0):
    taille = taille_de("peinture_noire", taille)
    """Couche de peinture sur fer : coups de brosse, ecailles, rouille qui bave, suie."""
    g = graine
    couleur = np.asarray(couleur, F32)
    x, y = grille()

    # film de peinture : ton inegal, farinage, brosse
    nuance = bruit(g, 2.6, 3, 80)
    brosse = bruit(g + 1, 1.0, 20, 300, etire=(1, 18))
    peau = flou(bruit(g + 2, 0.6, 60, 300), 0.8)
    c = plein(couleur) * (1 + 0.085 * nuance + 0.028 * brosse)[..., None]
    farine = lisse(0.3, 2.0, bruit(g + 3, 2.4, 4, 160))
    c = melange(c, couleur * 1.35 + 0.018, farine * 0.55)
    r = rug + 0.05 * nuance + 0.02 * brosse + 0.14 * farine
    h = 0.00045 + brosse * 0.000022 + peau * 0.000014 + bruit(g + 4, 3.0, 3, 30) * 0.00025

    # ecailles : plaques anguleuses groupees la ou le champ est fort
    xy = tordre(g + 5, 8, 12, 160)
    _, _, num, _, _ = cellules(g + 6, 90, 90, 1.0, xy)
    eclat = par_cellule(g + 7, num, 8100) - 0.5
    champ = bruit(g + 8, 2.3, 4, 120) + 0.35 * bruit(g + 9, 1.3, 40, 340) + 0.55 * eclat
    trou = seuil(champ, ecaille, 0.03)
    trou = np.maximum(trou, piqures(g + 10, 0.07, 0.5) * 0.95)
    soulevee = np.clip(seuil(champ, ecaille * 1.9, 0.25) - trou, 0, 1)

    fond = melange(plein((0.040, 0.033, 0.030)), couleur_rouille(g + 11),
                   lisse(-0.9, 0.5, bruit(g + 12, 2.0, 12, 260)))
    # sous-couche au minium, visible en lisere sur certains bords
    liser = np.clip(seuil(champ, ecaille * 1.35, 0.05) - trou, 0, 1) * lisse(0.0, 1.0, bruit(g + 13, 2.2, 5, 80))
    c = melange(c, (0.16, 0.055, 0.028), liser * 0.85)
    c = melange(c, fond, trou)
    r = melange(r, 0.74 + 0.08 * brosse, trou)
    h = h + soulevee * 0.00012 - trou * 0.00045 + trou * bruit(g + 14, 1.5, 30, 300) * 0.00006

    # craquelures autour des zones malades
    f1, f2, _, _, _ = cellules(g + 15, 70, 70, 1.0, tordre(g + 16, 5, 20, 200))
    fissure = (1 - lisse(0.02, 0.10, f2 - f1)) * seuil(champ, ecaille * 3.2, 0.4) * (1 - trou)
    c = melange(c, (0.018, 0.012, 0.009), fissure * 0.7)
    r = melange(r, 0.8, fissure)
    h = h - fissure * 0.00018

    # bavures de rouille sous les ecailles
    bave = np.clip(coulures(trou, 34) * 3.0, 0, 1) * np.clip(0.55 + 0.5 * bruit(g + 17, 1.6, 20, 260, etire=(1, 8)), 0, 1)
    bave = bave * (1 - trou)
    c = melange(c, ROUILLE, bave * 0.62)
    r = melange(r, 0.7, bave * 0.7)

    # eraflures qui entament le film
    ray = rayures(g + 18, 60, (20, 200), 0.4, 1.6, 1.0, 0.6)
    scan = rayures_scan("Scratches003", (g * 13 % N, g * 29 % N), g % 2 == 1)
    ray = np.clip(ray + scan * 0.6, 0, 1) * (1 - trou)
    c = melange(c, couleur * 1.5 + 0.06, ray * 0.45)
    r = r + ray * 0.12
    h = h - ray * 0.00008

    # crasse : traces de pinces, coulures noires, voile de suie
    o = pinces(g + 19, 8, taille) * (1 - trou)
    c = melange(c, c * 0.55, o * 0.7)
    r = melange(r, 0.18, o * 0.8)
    noir = lisse(0.7, 2.3, bruit(g + 20, 1.9, 6, 180, etire=(1, 11)))
    c, r = suie(c, r, noir, 0.42)
    voile_s = seuil(bruit(g + 21, 2.8, 3, 90), 0.30, 1.0)
    c, r = suie(c, r, voile_s, 0.30)
    mouche = flou(lisse(2.7, 3.4, bruit(g + 22, 0.6, 90, 280)), 0.6)
    c, r = suie(c, r, mouche, 0.7)

    p = np.clip(trou + 0.55 * bave + 0.5 * fissure + 0.35 * liser + 0.25 * voile_s, 0, 1)
    h = h.astype(F32)
    return dict(c=c, h=h, r=np.clip(r, 0.12, 0.95), p=p, k=creux(h, ((2, 0.0004), (10, 0.0015))),
                taille=taille)


def peinture_noire():
    return peinture(2000, (0.017, 0.016, 0.0155), ecaille=0.085, rug=0.36)


def peinture_verte():
    return peinture(2100, (0.022, 0.082, 0.050), ecaille=0.07, rug=0.38)


def peinture_rouge():
    return peinture(2200, (0.235, 0.046, 0.024), ecaille=0.09, rug=0.48)


def peinture_creme():
    return peinture(2300, (0.54, 0.45, 0.27), ecaille=0.065, rug=0.40)


def peinture_bleue():
    return peinture(2400, (0.012, 0.050, 0.128), ecaille=0.07, rug=0.37)


def eclats(graine, nombre, rmin, rmax):
    """Eclats d'email : disques irreguliers. Rend (email noir de fond, fer nu)."""
    rng = alea(graine)
    x, y = tordre(graine + 1, 9, 10, 140)
    champ = np.full((N, N), 9.0, F32)
    foyers = rng.random((max(3, nombre // 6), 2)) * N
    for i in range(nombre):
        if rng.random() < 0.3:
            cx, cy = foyers[rng.integers(len(foyers))] + rng.standard_normal(2) * 55
        else:
            cx, cy = rng.random(2) * N
        ray = rmin + (rmax - rmin) * rng.random() ** 2.6
        dx = np.mod(x - cx + N / 2, N) - N / 2
        dy = np.mod(y - cy + N / 2, N) - N / 2
        champ = np.minimum(champ, np.sqrt(dx * dx + dy * dy) / ray)
    champ = champ + 0.10 * bruit(graine + 2, 1.4, 40, 300)
    return 1 - lisse(0.96, 1.04, champ), 1 - lisse(0.58, 0.70, champ)


def email(graine, couleur, nombre):
    taille = taille_de("email_blanc", 1.0)
    """Email vitrifie sur tole : lisse et brillant, eclats ronds rouilles."""
    g = graine
    couleur = np.asarray(couleur, F32)
    nuance = bruit(g, 3.0, 3, 50)
    orange = bruit(g + 1, 2.0, 30, 160)
    c = plein(couleur) * (1 + 0.040 * nuance + 0.006 * orange)[..., None]
    r = 0.13 + 0.025 * nuance
    h = 0.0006 + orange * 0.000018 + bruit(g + 2, 3.2, 3, 20) * 0.0004

    noyau, fer = eclats(g + 3, nombre, 4, 23)
    petits = piqures(g + 4, 0.06, 0.45)
    bord = np.clip(noyau - fer, 0, 1)
    halo = np.clip(flou(noyau, 7) * 2.6, 0, 1) * (1 - noyau)
    c = melange(c, (0.30, 0.17, 0.065), halo * lisse(-0.8, 1.2, bruit(g + 5, 1.8, 20, 260)) * 0.6)
    c = melange(c, (0.015, 0.016, 0.022), bord)
    r = melange(r, 0.24, bord)
    rouille = melange(couleur_rouille(g + 6), (0.035, 0.028, 0.025), lisse(0.5, 1.6, bruit(g + 7, 2.0, 10, 200)))
    c = melange(c, rouille, fer)
    r = melange(r, 0.76, fer)
    c = melange(c, ROUILLE_SOMBRE, petits * 0.85)
    r = melange(r, 0.6, petits)
    h = h - noyau * 0.00030 - fer * 0.00028 - petits * 0.00015 + fer * bruit(g + 8, 1.4, 30, 300) * 0.00007

    bave = np.clip(coulures(np.maximum(fer, petits * 0.5), 52) * 3.2, 0, 1)
    bave *= np.clip(0.5 + 0.55 * bruit(g + 9, 1.6, 20, 260, etire=(1, 9)), 0, 1) * (1 - noyau)
    c = melange(c, (0.23, 0.095, 0.028), bave * 0.7)
    r = melange(r, 0.55, bave)

    # fil de craquelure dans le verre, autour des chocs
    f1, f2, _, _, _ = cellules(g + 10, 16, 16, 1.0, tordre(g + 11, 7, 12, 120))
    fil = (1 - lisse(0.004, 0.022, f2 - f1)) * np.clip(flou(noyau, 22) * 4, 0, 1) * (1 - noyau)
    c = melange(c, (0.05, 0.035, 0.022), fil * 0.75)
    r = melange(r, 0.45, fil)

    # suie grasse deposee sur le brillant
    ray = rayures(g + 12, 50, (20, 160), 0.2, 1.6, 0.7, 0.6)
    r = r + ray * 0.14
    noir = lisse(0.8, 2.4, bruit(g + 13, 1.9, 6, 180, etire=(1, 11)))
    c, r = suie(c, r, noir, 0.33)
    voile_s = seuil(bruit(g + 14, 2.8, 3, 90), 0.28, 1.1)
    c, r = suie(c, r, voile_s, 0.22)
    mouche = flou(lisse(2.6, 3.3, bruit(g + 15, 0.6, 90, 280)), 0.6)
    c, r = suie(c, r, mouche, 0.75)
    o = pinces(g + 16, 7, taille)
    r = melange(r, 0.30, o * 0.6)
    c = melange(c, c * 0.62, o * 0.5 * (1 - fer))

    p = np.clip(noyau + 0.6 * bave + petits + 0.5 * fil + 0.2 * voile_s, 0, 1)
    h = h.astype(F32)
    return dict(c=c, h=h, r=np.clip(r, 0.07, 0.95), p=p, k=creux(h, ((2, 0.0004), (10, 0.0015))), taille=taille)


def email_blanc():
    return email(2500, (0.66, 0.64, 0.57), 110)


def email_bleu():
    return email(2600, (0.014, 0.058, 0.235), 90)


def faiencage(graine, nx, largeur=0.035):
    """Reseau de craquelures fines d'une glacure."""
    f1, f2, _, _, _ = cellules(graine, nx, nx, 1.0, tordre(graine + 1, 4, 16, 160))
    return 1 - lisse(largeur * 0.3, largeur * 1.6, f2 - f1)


def porcelaine():
    g = 2700
    nuance = bruit(g, 3.0, 3, 50)
    c = plein((0.73, 0.715, 0.665)) * (1 + 0.022 * nuance)[..., None]
    c = melange(c, (0.66, 0.68, 0.69), lisse(-0.3, 1.8, bruit(g + 1, 2.8, 3, 40)) * 0.6)
    r = 0.11 + 0.02 * nuance
    h = bruit(g + 2, 3.0, 4, 80) * 0.00016 + bruit(g + 3, 2.0, 40, 140) * 0.000008
    zone = seuil(bruit(g + 4, 2.6, 3, 40), 0.5, 0.8)
    a = faiencage(g + 5, 18, 0.022) * zone
    b = faiencage(g + 7, 52, 0.04) * seuil(bruit(g + 9, 2.4, 3, 60), 0.22, 0.6)
    fil = np.clip(a + b * 0.6, 0, 1)
    c = melange(c, (0.17, 0.125, 0.075), fil * 0.72)
    r = melange(r, 0.3, fil)
    h = h - fil * 0.00004
    voile_s = seuil(bruit(g + 10, 2.5, 5, 90), 0.36, 1.2)
    c, r = suie(c, r, voile_s, 0.22)
    mouche = flou(lisse(2.8, 3.5, bruit(g + 11, 0.6, 90, 280)), 0.6)
    c, r = suie(c, r, mouche, 0.6)
    ray = rayures(g + 12, 40, (20, 120), 0.9, 1.6, 0.6, 0.5)
    r = r + ray * 0.16
    p = np.clip(0.6 * fil + 0.4 * voile_s + mouche, 0, 1)
    h = h.astype(F32)
    return dict(c=c, h=h, r=np.clip(r, 0.06, 0.9), p=p, k=np.clip(fil * 0.5, 0, 1), taille=taille_de("porcelaine", 1.0))


def brique_vernissee():
    """Carreaux 15 x 7,5 cm a joints noirs, en quinconce."""
    g = 2800
    taille = taille_de("brique_vernissee", 1.2)
    mm = N / (taille * 1000.0)
    cols, rangs = int(round(taille / 0.15)), int(round(taille / 0.075))
    hauts = np.diff(np.round(np.linspace(0, N, rangs + 1))).astype(int)
    largs = np.diff(np.round(np.linspace(0, N, cols + 1))).astype(int)
    assises = [(h_, (i % 2) * N / cols / 2, list(largs)) for i, h_ in enumerate(hauts)]
    x, y = grille()
    x = x + 0.6 * bruit(g, 2.6, 4, 60)
    y = y + 0.6 * bruit(g + 1, 2.6, 4, 60)
    num, du, dv, larg, haut = appareil(assises, x, y)
    nb = cols * rangs
    d = bord_arrondi(du, dv, larg, haut, 4 * mm)
    joint_px = 1.7 * mm
    eclat_bord = bruit(g + 2, 1.6, 30, 300)
    carreau = lisse(joint_px - 0.7, joint_px + 0.7, d + 0.5 * eclat_bord)

    v1 = par_cellule(g + 3, num, nb)
    v2 = par_cellule(g + 4, num, nb)
    v3 = par_cellule(g + 5, num, nb)
    email_c = melange(plein((0.58, 0.50, 0.31)), (0.66, 0.60, 0.43), v1)
    email_c = melange(email_c, (0.44, 0.35, 0.19), lisse(0.84, 1.0, v2) * 0.7)
    email_c *= (1 + 0.04 * bruit(g + 6, 2.4, 6, 120))[..., None]
    # glacure plus epaisse et plus soutenue pres des chants
    chant = 1 - lisse(joint_px, joint_px + 9 * mm, d)
    email_c = melange(email_c, email_c * np.array([0.80, 0.72, 0.55], F32), chant * 0.7)

    # relief : bord bombe, pose legerement de travers
    bombe = np.sqrt(np.clip((d - joint_px) / (6 * mm), 0, 1))
    pente = ((du / larg - 0.5) * (v2 - 0.5) + (dv / haut - 0.5) * (v3 - 0.5)) * 0.0012
    h_c = 0.0026 * bombe + pente + (v1 - 0.5) * 0.0004 + bruit(g + 7, 2.8, 8, 60) * 0.00007
    sable = flou(bruit(g + 8, 0.6, 60, 300), 0.8)
    mortier = plein((0.020, 0.017, 0.015)) * (1 + 0.45 * sable)[..., None]

    c = melange(mortier, email_c, carreau)
    r = melange(0.90 + 0.03 * sable, 0.12 + 0.05 * (v3 - 0.5) + 0.02 * bruit(g + 9, 2.0, 10, 200), carreau)
    h = melange(sable * 0.00025, h_c, carreau)

    fil = faiencage(g + 10, 34, 0.028) * carreau * (par_cellule(g + 12, num, nb) > 0.6)
    c = melange(c, (0.16, 0.115, 0.06), fil * 0.55)
    r = melange(r, 0.35, fil)

    casse = bruit(g + 13, 1.8, 14, 260) + 1.6 * chant + 1.4 * (par_cellule(g + 14, num, nb) - 0.5)
    casse = seuil(casse, 0.022, 0.06) * carreau
    terre = melange(plein((0.23, 0.11, 0.060)), (0.10, 0.05, 0.032), lisse(-0.5, 1.2, sable))
    c = melange(c, terre, casse)
    r = melange(r, 0.82, casse)
    h = h - casse * (0.0013 + 0.0002 * sable)

    # crasse : bave des joints, coulures, suie
    bave = np.clip(coulures(1 - carreau, 16) * 2.2 - 0.12, 0, 1) * lisse(-0.6, 1.4, bruit(g + 15, 1.8, 8, 200, etire=(1, 6)))
    bave = bave * carreau
    c, r = suie(c, r, bave, 0.6)
    liseret = (1 - lisse(joint_px, joint_px + 5 * mm, d)) * carreau
    c, r = suie(c, r, liseret * np.clip(0.55 + 0.45 * bruit(g + 16, 1.8, 12, 260), 0, 1), 0.55)
    noir = lisse(0.8, 2.4, bruit(g + 17, 2.0, 5, 160, etire=(1, 7)))
    voile_s = seuil(bruit(g + 18, 2.6, 3, 90), 0.32, 1.0)
    c, r = suie(c, r, np.clip(noir + voile_s * 0.6, 0, 1), 0.40)
    mouche = flou(lisse(2.7, 3.4, bruit(g + 19, 0.6, 90, 280)), 0.6)
    c, r = suie(c, r, mouche, 0.7)
    k = np.clip(np.maximum(1 - carreau, creux(h.astype(F32))) , 0, 1)
    p = np.clip(casse + 0.5 * fil + bave + 0.4 * voile_s + 0.4 * liseret, 0, 1)
    return dict(c=c, h=h.astype(F32), r=np.clip(r, 0.07, 0.95), p=p, k=k, taille=taille)


PEINTS = dict(peinture_noire=peinture_noire, peinture_verte=peinture_verte, peinture_rouge=peinture_rouge,
              peinture_creme=peinture_creme, peinture_bleue=peinture_bleue, email_blanc=email_blanc,
              email_bleu=email_bleu, porcelaine=porcelaine, brique_vernissee=brique_vernissee)
