"""Agence des Matricules (VIL-INT-AGEN). Rue des Rivets, angle du Puisard. Façade au plan y = 0, +X vers l'est.
Corps : tour ronde de verre à l'angle est (tambour à casiers), pignon des tubes, liaison au compresseur,
aile ouest en sheds et en retrait, corps arrière au réservoir d'air, remise basse sur cour à l'est."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from archi import *; from machines import *
import numpy as np
demarrer('agence_matricules', 'batiment')
rng = np.random.default_rng(1152)
I = Matrix()
def Z_(a): return Matrix.Rotation(a, 4, 'Z')

# ------------------------------------------------------------------ parement de carreaux
def carreaux(Mx, x0, x1, z0, z1, trous=(), noir=600.0, graine=0, lw=58.0, lh=34.0):
    """carreaux émaillés posés un à un sur le nu d'un mur ; au-dessus du bras du laveur la suie prend"""
    L = Lot('Carreaux', Mx); g = np.random.default_rng(graine + 11); j = 0; z = z0
    while z < z1 - 6:
        h = min(lh, z1 - z); x = x0 - (lw / 2 if j % 2 else 0)
        while x < x1 - 4:
            a, b = max(x, x0), min(x + lw, x1); x += lw
            if b - a < 8: continue
            morceaux = [(a, b)]
            for (u, v, p, q) in trous:
                if z + h > p and z < q: morceaux = [m for c, d in morceaux for m in ((c, min(d, u)), (max(c, v), d)) if m[1] - m[0] > 7]
            for c, d in morceaux:
                seuil = noir + 34 * math.sin(c * .021) + g.uniform(-22, 22); r = g.random()
                if r < .012: continue                                    # carreau tombé : le joint noir reste
                if z + h / 2 > seuil:
                    m = 'peinture_noire' if r < .30 else 'fonte' if r < .36 else 'brique_vernissee' if r < .39 else 'cendre'
                elif z + h / 2 > seuil - 60: m = 'brique_vernissee' if r < .6 else 'porcelaine'
                else: m = 'brique_vernissee' if r < .10 else 'peinture_creme' if r < .14 else 'porcelaine'
                if z < 45: m = 'fonte'
                L.bosse(c + .7, d - .7, z + .7, z + h - .7, 1.1, m, 1.1)
        z += h; j += 1
    L.fin()

def roue_legere(nom, m, z, ep, Mx, mat, tours, bras=0, trou=0.0, moyeu=0.0):
    """denture à flancs droits (4 points par dent), mêmes module et entraxe qu'une développante, inscrite au registre"""
    rp = m * z / 2; g = 2 * math.pi / z; pts = []
    for i in range(z):
        c = i * g
        for r, da in ((rp - 1.16 * m, -.36), (rp + m, -.15), (rp + m, .15), (rp - 1.16 * m, .36)):
            pts.append((r * math.cos(c + da * g), r * math.sin(c + da * g)))
    L = [pts]
    if trou: L.append([(trou * math.cos(t), trou * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 12)[:-1]])
    if bras:
        ro, ri, w = rp - 5 * m, moyeu, 7.0
        for i in range(bras):
            a0 = 2 * math.pi * i / bras; a1 = a0 + 2 * math.pi / bras
            L.append([(ro * math.cos(a), ro * math.sin(a)) for a in np.linspace(a0 + w / ro, a1 - w / ro, 8)] + [(ri * math.cos(a), ri * math.sin(a)) for a in (a1 - w / ri, a0 + w / ri)])
    o = plaque(nom, L, ep, Mx, mat, min(.3, ep * .1)); piv = rotor(o, tours) if tours else o
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return piv if tours else o

def mur_carrele(Mx, l, h, baies=(), z=0.0, interieur=None, graine=0, noir=600.0, chants='h', col=True, arcs='fonte'):
    mur(Mx, l, h, baies, 'cendre', 36, interieur=interieur, z=z, arcs=arcs, appui='pierre', linteau='fer', chants=chants, col=col)
    T = [(b['x'] - b['l'] / 2 - 2, b['x'] + b['l'] / 2 + 2, b['z'] - 14, b['z'] + b['h'] + (26 if b['f'] else 22)) for b in baies]
    carreaux(Mx, -l / 2, l / 2, z, z + h, T, noir, graine)

# ================================================================== 1. REZ-DE-CHAUSSÉE (x -830..410)
F = pan((-210, 0, 0))                                   # local x = monde x + 210
loc = lambda x: x + 210
porte_b = baie_porte(loc(-560), 'P3', imposte=62)
fen = [baie(loc(-285), 95, 140, 265, 'arc', verre='vitre_sale'), baie(loc(-55), 95, 170, 275, 'cintre'),
       baie(loc(-765), 150, 70, 150, 'arc')]
niche = baie(loc(290), 0, 164, 298, 'droit', nu=True)
mur_carrele(F, 1240, 500, [porte_b, niche] + fen, interieur='brique_vernissee', graine=1, chants='hg')
piv_porte = porte(F, porte_b, etat='battante', mat='peinture_verte', matricule='VI-0417', graine=3, vers='interieur', allumee=.9, fond=False)
D_ = Lot('Revers_porte', F)                             # la face côté salle du vantail : tôle peinte, traverses et béquille
x_ = loc(-560); D_.boite(x_ - 49, x_ + 49, 19, 22, 3, 219, 'peinture_verte')
for a_, c_ in ((14, 90), (116, 208)): D_.bosse(-x_ - 36, -x_ + 36, a_, c_, 2.0, 'peinture_verte', 1.6, -22) if False else D_.boite(x_ - 36, x_ + 36, 22, 24, a_, c_, 'fonte', '-y')
for c_ in (6, 100, 212): D_.boite(x_ - 46, x_ + 46, 22, 25, c_, c_ + 5, 'fer_noir', '-y')
D_.boite(x_ - 40, x_ - 26, 24, 30, 102, 106, 'laiton', '')
attacher(D_.fin(), piv_porte)
for i, b in enumerate(fen):
    fenetre(F, b, (4, 5) if b['l'] > 100 else (2, 3), graine=21 + i, allumee=.9 if i < 2 else 0, fond=(i == 2), usure=.06, retrait=20)
    L = Lot('Grille_basse', F)                              # barreaux scellés, un tordu
    for u in np.linspace(b['x'] - b['l'] / 2 + 12, b['x'] + b['l'] / 2 - 12, max(3, int(b['l'] / 24))):
        tord = 7 if (i == 1 and abs(u - b['x'] - 24) < 13) else 0
        L.tube([(u, -5, b['z'] - 2), (u + tord, -7 - tord, b['z'] + 55), (u, -5, b['z'] + 125)], 1.4, 'fer_noir', 5, bouts=True)
    for zz in (b['z'] + 6, b['z'] + 112):
        L.boite(b['x'] - b['l'] / 2 - 6, b['x'] + b['l'] / 2 + 6, -7, -3, zz, zz + 4, 'fer_noir')
        for s in (-1, 1): L.boite(b['x'] + s * (b['l'] / 2 + 3) - 2, b['x'] + s * (b['l'] / 2 + 3) + 2, -4, 1, zz, zz + 4, 'fer_noir')
    L.fin()

# socle de fonte boulonné, interrompu par porte et niche
S = Lot('Socle')
for a, b in ((-832, -621), (-499, 206), (374, 411)):
    S.boite(a, b, -7, 1, 0, 42, 'fonte', '+y-z'); S.boite(a, b, -9.5, 1, 42, 47, 'fonte', '+y')
    S.rivets([(u, -7.2, 30) for u in np.arange(a + 12, b - 6, 46)], (0, -1, 0), 2.2, 'acier')
    S.col(a, b, -9, 1, 0, 45)
S.fin()

# ---- niche du guichetier à tiroirs (x = 290)
N = Lot('Niche')
N.boite(206, 374, 46, 54, -2, 306, 'trou', '')
for a, b in ((206, 210), (370, 374)): N.boite(a, b, 30, 48, 0, 300, 'fonte', '-z')
N.boite(206, 374, 30, 48, 298, 306, 'fonte')
for s in (-1, 1):                                                       # jambages de fonte à cannelures
    u = 290 + s * 90
    N.boite(u - 9, u + 9, -10, 1, 0, 298, 'fonte', '+y-z'); N.boite(u - 12, u + 12, -13, 1, 0, 46, 'fonte', '+y-z')
    for d in (-3.5, 3.5): N.boite(u + d - 1.2, u + d + 1.2, -12, -10, 60, 270, 'fer_noir', '+y')
    N.boite(u - 12, u + 12, -13, 1, 282, 298, 'fonte', '+y')
    N.bande([(-2, 298), (6, 302), (22, 322), (25, 334), (-2, 334)], u - 6, u + 6, 'fonte')
N.boite(188, 392, -16, 1, 300, 316, 'fonte', '+y'); N.rivets([(u, -16.2, 308) for u in np.linspace(196, 384, 9)], (0, -1, 0), 1.8, 'laiton')
N.add('zinc', [(184, -42, 334), (396, -42, 334), (396, 0, 356), (184, 0, 356)], [(0, 1, 2, 3), (3, 2, 1, 0)])   # auvent de la niche
N.boite(184, 396, -43, -40, 328, 336, 'zinc')
N.boite(196, 384, -30, 1, 0, 3, 'plaque_sol'); N.boite(214, 366, -30, -27, 3, 4.6, 'acier_poli')          # dalle polie par la file
for u in (228, 290, 352): N.boite(u - 1.5, u + 1.5, 44, 47, 0, 298, 'fer_noir', '+y')
for z in (12, 150, 286): N.rivets([(u, 45.6, z) for u in np.arange(220, 366, 21)], (0, -1, 0), 1.6, 'bronze')
for z in (96, 184):                                                     # crémaillère horizontale des deux bras courts
    N.boite(206, 374, 38, 46, z - 7, z + 7, 'acier')
    for u in np.arange(210, 370, 9): N.boite(u, u + 4, 32, 38, z - 5, z + 1, 'laiton_mat', '+y')
N.cyl((214, 2, 150), (214, 46, 150), 4, 'laiton', 8)
N.boite(330, 366, 40, 46, 214, 258, 'peinture_noire', '+y'); N.rev([(13, 0), (13, 4), (9, 5)], (348, 40, 236), -UY, 'laiton', 12); N.rev([(12, 4.5), (.1, 4.5)], (348, 40, 236), -UY, 'email_blanc', 12, False)
N.tube(coudes([(348, 44, 214), (348, 44, 120), (366, 44, 120)], 8), 2.2, 'cuivre', 6)
N.fin()
plaque_id((290, -16.5, 317), (0, -1, 0), [('POCHOIR REMPLI : DÉPOSEZ.', 7.5), ('BLANC : REPARTEZ.', 7.5)], 150, 26, 'email_blanc')
boite_col((290, 12, 149), (150, 68, 298))
lampe((290, -30, 326), 45, portee=4, groupe='rue')
A = Lot('Ampoule_niche'); A.cyl((290, -34, 345), (290, -30, 325), 1.4, 'fer_noir', 5); A.rev([(3, 0), (12, -8), (12, -10), (2.5, -2)], (290, -30, 334), UZ, 'peinture_verte', 10, False); A.rev([(2, -9), (4, -13), (2.6, -17), (.3, -18)], (290, -30, 334), UZ, 'lampe', 8); A.fin()
ancre('interaction', (290, -55, 120), (0, -1, 0), action='pochoir')
for r, x in enumerate((290, 205, 120, 35, -50, -135, -220, -305, -390, -470)):
    ancre('file', (x, -78 - (6 if r % 3 == 1 else 0), 0), (1, .25 if r else 1.6, 0), rang=r)

# ---- entrée : marquise, plaque, seuil, boîte à livrets
marquise(pan((-560, 0, 0)), 0, 372, l=214, sail=88, allumee=False, graine=4)
plaque_id((-560, -1.5, 400), (0, -1, 0), [('AGENCE DES MATRICULES', 9.5), ('ANNEXE DU SECTEUR', 4.6)], 196, 34, 'laiton_mat')
S = Lot('Seuil'); S.boite(-624, -496, -30, 40, -2, 2.2, 'fonte'); S.boite(-590, -530, -30, -6, 1.8, 2.8, 'acier_poli')
for u in np.arange(-614, -500, 12): S.boite(u, u + 3, -26, 30, 2, 3, 'fonte')
S.fin()
lanterne((-560, -44, 362), 26, 70, 7)
boite_livrets(pan((-662, 0, 0)), 0, 126, graine=2)
affiche(pan((-440, 0, 0)), 0, 108, 'numero_2', 24) if False else None
affiche(I, -470, 150, 'numero_2', 22)
affiche(I, -665, 190, 'aff_reclamer', 56, graine=3)
affiche(I, -170, 128, 'aff_livret_perdu', 40, graine=4)
compteur(I, -718, 120, .63, 'courant', graine=2)
G = Lot('Cale_compteur'); G.boite(-728, -708, -4, 1, 112, 134, 'fer_noir'); G.fin()
fusibles(I, -790, 62, (3, 2), graine=5) if False else None
compteur(I, 57, 30, .41, 'vapeur', graine=7) if False else None

# ---- ossature du rez : colonnes de fonte et poutre rivetée
for x in (-690, -398, 162, 400):
    colonne((x, -17, 0), 478, 9.5, 'fonte', 0, n=6)
    boite_col((x, -17, 240), (22, 22, 480))
    E = Lot('Attache_colonne'); 
    for zz in (170, 468): E.boite(x - 6, x + 6, -12, 1, zz - 4, zz + 4, 'fer_noir', '+y')
    E.fin()
P = Lot('Poutre_rez')
P.boite(-832, 412, -5, 2, 478, 512, 'fer_noir', '+y'); P.boite(-832, 412, -28, 2, 474, 480, 'fer_noir', '+y'); P.boite(-832, 412, -28, 2, 512, 517, 'fer_noir', '+y')
for u in np.arange(-810, 400, 62):
    P.boite(u - 2, u + 2, -9, -4, 480, 512, 'fer_noir', '+y')
P.rivets([(u, -5.2, z) for u in np.arange(-822, 405, 29) for z in (485, 506)], (0, -1, 0), 1.7, 'fonte')
P.fin()

# flancs du rez : côté loge (60 cm de jour) et arrière, brique nue et rapiécée
Wg = pan((-830, 850, 0), (-1, 0, 0))
bg = [baie(u, 170, 80, 140, 'arc') for u in (-520, 300)]
mur(Wg, 1700, 500, bg, 'brique', 36, suie=.7, chants='h')
for i, b in enumerate(bg): fenetre(Wg, b, (2, 3), graine=130 + i, allumee=.15, detail=0, rideau=False)
Ar = pan((-210, 1694, 0), (0, 1, 0))
ba = [baie(120, 150, 90, 160, 'arc')]
mur(Ar, 1240, 500, ba, 'brique', 36, suie=.8, chants='h')
for i, b in enumerate(ba): fenetre(Ar, b, (2, 3), graine=140 + i, allumee=.2, detail=0, rideau=False)
rapiecage(Ar, -90, 330, 110, 80, 'tole_rouillee', graine=13)

# ================================================================== 2. LE BRAS DU LAVEUR (course 6 m)
R = Lot('Rails_laveur')
for x in (-372, 140):
    R.boite(x - 4, x + 4, -38, -33, 62, 622, 'fer_noir')
    for zz in (70, 240, 410, 600): R.boite(x - 3, x + 3, -34, 1, zz - 3, zz + 3, 'fer_noir', '+y'); R.boulon((x, -38.2, zz), -UY, 2.2, 'acier')
    R.boite(x - 9, x + 9, -46, -30, 616, 632, 'peinture_rouge'); R.cyl((x, -35, 632), (x, -35, 646), 3, 'laiton', 8)   # butée : la course s'arrête là
R.cyl((-372, -30, 640), (140, -30, 640), 1.2, 'acier', 5)
R.fin()
C = Lot('Bras_laveur', Matrix.Translation((0, 0, 470)))                                            # traverse, brosse, rampe à eau
C.boite(-386, 154, -52, -42, -5, 7, 'peinture_verte')
C.rivets([(u, -52.2, 1) for u in np.arange(-370, 150, 36)], (0, -1, 0), 1.6, 'laiton')
for x in (-372, 140):
    C.boite(x - 11, x + 11, -44, -30, -16, 18, 'fonte')
    for zz in (-10, 12): C.cyl((x - 11, -37, zz), (x + 11, -37, zz), 4.5, 'bronze', 8)
C.cyl((-340, -20, -26), (108, -20, -26), 10, 'mailles', 10)
for u in np.arange(-336, 108, 22): C.rev([(13.2, -3), (15, 0), (13.2, 3)], (u, -20, -26), UX, 'laine_laitier', 10, False)
C.cyl((-352, -20, -26), (120, -20, -26), 2.4, 'acier', 6)
for x in (-346, -116, 112): C.barreau((x, -20, -26), (x, -47, 0), 5, 4, 'fer_noir', UX)
C.cyl((-340, -40, -10), (108, -40, -10), 2, 'cuivre', 6)
C.boite(-60, -14, -66, -50, -12, 16, 'peinture_noire'); C.cyl((-37, -66, 2), (-37, -72, 2), 6, 'laiton', 10)
C.tube([(-28, -58, 14), (-20, -60, 40), (60, -42, 52), (128, -38, 20)], 1.8, 'fer_noir', 6, bouts=True)
anime(C.fin(), I, (0, -35, 470), (0, 0, 1), 'glisse', 1 / 26.0, 100, 0.0, nom='laveur')
chaine([(-362, -30, 66), (-362, -30, 640)], 6, 3, False) if False else None
W = Lot('Treuil_laveur')
W.boite(128, 160, -34, 1, 632, 668, 'fonte', '+y'); W.cyl((144, -38, 650), (144, -28, 650), 13, 'acier', 12); W.cyl((150, -30, 640), (150, -30, 66), .8, 'acier', 4)
W.fin()

# ================================================================== 3. PIGNON DES TUBES (x -360..200, jusqu'à 12 m)
B1 = pan((-80, 0, 0))
b1 = [baie(-170, 1096, 66, 96, 'arc'), baie(222, 690, 74, 150, 'cintre'), baie(230, 930, 66, 120, 'arc'),
      baie(-242, 540, 62, 100, 'arc')]
mur_carrele(B1, 560, 690, b1, z=512, graine=2, chants='hgd', col=False)
for i, b in enumerate(b1): fenetre(B1, b, (2, 4), graine=40 + i, allumee=.45)
for d, x, y in (((-1, 0, 0), -360, 300), ((1, 0, 0), 200, 300)):
    q = pan((x, y, 0), d); bb = [baie(-120 if d[0] < 0 else 130, 940 if d[0] < 0 else 1070, 80, 100, 'arc')]
    mur(q, 600, 690, bb, 'brique', 36, z=512, arcs='refractaire', col=False, suie=.7); [fenetre(q, b, (2, 3), graine=50, allumee=.5) for b in bb]
B1_ = bow_fonte(B1, -148, 740, l=190, h=280, sail=84, graine=2, allumee=.8, dome=True)
# pilastres de brique noircie et corniche
for x in (-270, 270):
    pilastre(B1, x, 517, 1200, l=30, sail=10, mat='brique', orne='fonte', base=True, chapiteau=True, table=False)
corniche(B1, 560, 1200, sail=30, h=46, genre='brique', onglets='gd', pas=60)
# pignon : fronton, horloge des casiers, ferme apparente
fronton(B1, 0, 560, 1246, h=300, genre='triangle', mat='brique', orne='fonte', oculus=0, ep=30)
horloge_tambours(B1, -150, 1310, valeur=1152, rangs=4, r=25, l=24, tours=1 / 48.0, sail=18, puissance=40)
ferme((-352, -20, 1250), (192, -20, 1250), fleche=282, n=4)
T_ = Lot('Ferme_attaches')
for x in (-352, -80, 192): T_.boite(x - 8, x + 8, -24, 2, 1238, 1262, 'fer_noir', '+y'); T_.boulon((x, -24.2, 1250), -UY, 3, 'acier')
T_.fin()
pente = math.degrees(math.atan(300 / 280))
for d, x, gr in (((-1, 0, 0), -376, 1), ((1, 0, 0), 216, 2)):
    T, S_ = pan_zinc(pan((x, 290, 0), d), 640, 296, pente=pente, z=1236, graine=gr, faite=True, col=False)
# lanterneau de faîte à lames
K = Lot('Lanterneau')
K.boite(-116, -44, 90, 500, 1530, 1600, 'zinc', '')
for u in np.arange(105, 480, 62):
    for zz in (1548, 1566, 1584): K.boite(-119, -41, u, u + 44, zz, zz + 6, 'fer_noir')
K.add('cuivre', [(-136, 70, 1598), (-80, 70, 1646), (-24, 70, 1598), (-136, 520, 1598), (-80, 520, 1646), (-24, 520, 1598)], [(0, 1, 2), (5, 4, 3), (1, 0, 3, 4), (2, 1, 4, 5), (0, 2, 5, 3)])
K.rev([(5, 0), (7, 6), (2, 20), (5, 26), (.3, 44)], (-80, 72, 1642), UZ, 'laiton', 8)
K.fin()

# ---- sept tubes de 60 : du comptage (toit) jusqu'aux guichets
TU = Lot('Tubes'); r = 3.0
guich = (-470, -150, 170)
entrees = [-262, -226, -190, -154, 18, 54]                    # x d'entrée dans le mur, au-dessus du bras
for i in range(7):
    u = 36 + (i - 3) * 10.0
    if i < 6:
        v = [-300, -262, -224, 46, 84, 122][i]; zc = 896 - abs(i - 2.5) * 30
        zc = [930, 900, 870, 870, 900, 930][i]; v = [-58, -30, -2, 74, 104, 134][i]
        P_ = [(u, -20, 1206), (u, -20, zc), (v, -20, zc - 90), (v, -20, 668), (v, 12, 668)]
        TU.tube(coudes(P_, 22), r, 'laiton' if i != 4 else 'cuivre', 8, bouts=True)
        TU.rev([(6.4, 0), (6.4, 3)], (v, -3, 668), UY, 'fonte', 9)
        TU.rev([(4.6, -12), (4.6, 12)], (v, -20, 720 + (i % 3) * 14), UZ, 'verre', 9, False); TU.cyl((v, -20, 712 + (i % 3) * 14), (v, -20, 728 + (i % 3) * 14), 3.4, 'peinture_rouge', 8)
        for s in (-1, 1): TU.rev([(5.2, -2), (5.2, 2)], (v, -20, 720 + (i % 3) * 14 + s * 14), UZ, 'laiton_mat', 9)
    else:                                                   # septième ligne : au guichetier de la rue
        P_ = [(u, -20, 1206), (u, -20, 1010), (188, -20, 910), (188, -20, 150), (214, -20, 150), (214, 2, 150)]
        TU.tube(coudes(P_, 24), r, 'laiton', 8, bouts=True)
        TU.rev([(5.5, 0), (8.5, 10), (7, 12)], (214, -2, 150), -UY, 'laiton', 10)
        for zz in (200, 330, 450, 560, 800):
            TU.boite(182, 194, -18, 2, zz - 2.5, zz + 2.5, 'fer_noir', '+y'); TU.rev([(4.6, -3), (4.6, 3)], (188, -20, zz), UZ, 'fer_noir', 8, False)
        TU.rev([(4.8, -12), (4.8, 12)], (188, -20, 244), UZ, 'verre', 9, False)
# boîte de départ en tête et traverses
TU.boite(-10, 82, -34, 2, 1198, 1248, 'fonte', '+y'); TU.bosse(-2, 74, 1204, 1242, 2.4, 'peinture_rouge', 1, -34)
TU.rivets([(x, -34.4, z) for x in (-6, 78) for z in (1202, 1244)], (0, -1, 0), 2, 'laiton')
for zz, a, b in ((1120, -2, 76), (990, -2, 76), (760, -68, 144)):
    TU.boite(a, b, -15, -10, zz - 3, zz + 3, 'fer_noir')
    for x in (a + 3, (a + b) / 2, b - 3): TU.boite(x - 2, x + 2, -11, 2, zz - 2, zz + 2, 'fer_noir', '+y')
TU.boite(30, 42, -30, 2, 1246, 1262, 'fonte', '+y')
TU.tube(coudes([(36, -20, 1244), (36, -20, 1262), (150, -20, 1262), (150, 320, 1262), (150, 660, 1262), (80, 760, 1330)], 26), 8, 'cuivre', 9, bouts=True)
TU.fin()
for x in (-30, 104): vapeur((x, -23, 682), (0, -1, -.4), .2, .08, .4, 'goutte', .5)
vapeur((188, -28, 150), (0, -1, 0), .25, .08, .8, 'vapeur', .12)

# ================================================================== 4. LIAISON AU COMPRESSEUR (x 200..410, 10,5 m)
B2 = pan((305, 0, 0))
b2 = [baie(2, 600, 96, 170, 'cintre'), baie(-8, 850, 70, 110, 'arc')]
mur_carrele(B2, 210, 514, b2, z=516, graine=5, chants='hd', col=False)
fenetre(B2, b2[0], (3, 4), graine=61, allumee=.7); fenetre(B2, b2[1], (2, 3), graine=62, allumee=.1)
volets(B2, b2[1], ouverture=1.0, mat='fonte', graine=4, travers=True, cote='g')
corniche(B2, 210, 1030, sail=20, h=30, genre='brique', onglets='d', pas=46)
q = pan((410, 300, 0), (1, 0, 0)); bb = [baie(-170, 660, 80, 150, 'arc'), baie(110, 700, 90, 180, 'cintre')]
mur(q, 600, 560, bb, 'brique', 36, z=500, arcs='refractaire', col=False, suie=.6); [fenetre(q, b, (3, 4), graine=63, allumee=.5) for b in bb]
terrasse(200, 410, 0, 590, 1060, acrotere=34, mur_mat='brique', sauf='g ar', col=False)

# compresseur de 3 kW sous auvent, sur la terrasse de liaison
zt = 1062
K = Lot('Compresseur_bati')
K.boite(236, 388, 40, 120, zt, zt + 12, 'fonte', '-z')
K.cyl((246, 80, zt + 46), (306, 80, zt + 46), 26, 'peinture_verte', 14)            # moteur électrique
K.boite(256, 296, 62, 98, zt + 10, zt + 26, 'fonte')
for u in (252, 262, 272, 282, 292, 302): K.rev([(28.5, -1.6), (28.5, 1.6)], (u, 80, zt + 46), UX, 'fer_noir', 12, False)
K.boite(338, 376, 58, 102, zt + 10, zt + 50, 'fonte')                              # carter
K.cyl((357, 80, zt + 48), (357, 80, zt + 112), 17, 'acier', 12)
for zz in np.arange(zt + 58, zt + 108, 9): K.rev([(23, -1.4), (23, 1.4)], (357, 80, zz), UZ, 'fer_noir', 12)
K.boite(338, 376, 62, 98, zt + 110, zt + 122, 'fonte')
K.tube(coudes([(357, 80, zt + 120), (357, 80, zt + 148), (392, 80, zt + 148), (392, 300, zt + 130), (300, 560, zt + 130), (250, 640, zt + 130)], 14), 4.5, 'cuivre', 8)
K.cyl((357, 78, zt + 134), (357, 58, zt + 134), 8, 'laiton', 12)
K.boite(231, 243, 30, 42, zt, zt + 70, 'fonte'); K.boite(232, 242, 29, 31, zt + 44, zt + 66, 'ardoise' if False else 'porcelaine')
K.tube([(237, 36, zt + 70), (237, 44, zt + 96), (252, 80, zt + 72)], 1.6, 'fer_noir', 5)
K.fin()
V_ = Lot('Volant_compresseur')
o = V3((322, 46, zt + 52)); F_ = -UY
V_.rev([(36, -5), (42, -4), (42, 4), (36, 5), (36, -5)], o, F_, 'fonte', 20, False)
for k in range(6):
    t = k * math.pi / 3; V_.barreau(o, o + V3((math.cos(t), 0, math.sin(t))) * 38, 6, 5, 'peinture_rouge', UY)
V_.rev([(8, -7), (8, 7)], o, F_, 'laiton', 10); V_.cyl(o + V3((0, 40, 0)), o - V3((0, 8, 0)), 3.5, 'acier_poli', 8)
anime(V_.fin(), I, o, (0, 1, 0), 'tourne', .9, nom='volant_compresseur')
pi_ = Lot('Tige_compresseur'); pi_.cyl((357, 66, zt + 62), (357, 66, zt + 96), 3, 'acier_poli', 8); pi_.boite(349, 365, 58, 70, zt + 92, zt + 100, 'bronze')
anime(pi_.fin(), I, (357, 66, zt + 80), (0, 0, 1), 'glisse', 1.8, 9, nom='piston_compresseur')
K = Lot('Auvent_compresseur')
for x in (222, 396):
    for y, h in ((14, 190), (200, 224)): K.boite(x - 3, x + 3, y - 3, y + 3, zt - 2, zt + h, 'fer_noir'); K.boite(x - 8, x + 8, y - 8, y + 8, zt - 1, zt + 4, 'fonte')
    K.barreau((x, 14, zt + 188), (x, 200, zt + 222), 5, 5, 'fer_noir')
    K.barreau((x, 14, zt + 130), (x, 70, zt + 198), 4, 2, 'fer_noir', UX)
pts = 9
for i in range(pts):
    a, b = 208 + i * (202 / pts), 208 + (i + 1) * (202 / pts); m = 'tole_rouillee' if i in (2, 3, 7) else 'tole'; zz = 2.4 if i % 2 else 0
    zz = .4 * (i % 2)
    K.add(m, [(a - 2, -14, zt + 186 + zz), (b + 2, -14, zt + 186 - zz), (b + 2, 230, zt + 232 - zz), (a - 2, 230, zt + 232 + zz)], [(0, 1, 2, 3), (3, 2, 1, 0)])
K.barreau((222, 100, zt + 207), (398, 100, zt + 207), 6, 5, 'fer_noir')
K.fin()
vapeur((357, 56, zt + 140), (0, -1, .3), .5, .12, 1.6, 'vapeur', .7)
# condensats : du compresseur à la bouche de purge
descente(I, 396, 46, 1040, r=4.0, mat='cuivre', y=-13, cuvette=True, dauphin=False, graine=3) if False else None
G = Lot('Condensats'); G.tube(coudes([(392, 56, zt + 20), (392, -16, zt + 20), (392, -16, 46), (392, -16, 24), (392, -30, 20)], 12), 3, 'cuivre', 7, bouts=True)
for zz in (140, 330, 560, 760, 960): G.boite(388, 396, -15, 1, zz - 2, zz + 2, 'fer_noir', '+y'); G.rev([(4.5, -2.5), (4.5, 2.5)], (392, -16, zz), UZ, 'laiton_mat', 8, False)
G.fin()
vapeur((392, -34, 18), (0, -1, -.3), .3, .1, .6, 'goutte', .4)

# ================================================================== 5. AILE OUEST (x -830..-360, retrait de 1,4 m, sheds)
W1 = pan((-595, 140, 0))
bw = [baie(-150, 590, 100, 180, 'arc'), baie(-12, 590, 62, 180, 'arc'), baie(140, 580, 120, 210, 'cintre')]
mur_carrele(W1, 470, 390, bw, z=510, graine=7, noir=600, chants='hg', col=False)
for i, b in enumerate(bw): fenetre(W1, b, (3, 4) if b['l'] > 80 else (2, 4), graine=70 + i, allumee=.3 if i != 2 else .9)
corniche(W1, 470, 860, sail=26, h=40, genre='brique', onglets='', pas=56)
terrasse(-830, -362, 4, 140, 514, acrotere=2, sauf='ar av g d', col=False)
garde_corps([(-826, 138, 516), (-826, 4, 516), (-364, 4, 516)], h=100, pas=92, mat='fer_noir', genre='tube', col=False)
q = pan((-830, 920, 0), (-1, 0, 0))
bb = [baie(u, 640, 74, 130, 'arc') for u in (-620, -400, -90, 280, 560)]
mur(q, 1560, 400, bb, 'brique', 36, z=500, col=False, suie=.6, detail=0); [fenetre(q, b, (2, 3), graine=80 + i, allumee=.2, detail=0, rideau=False) for i, b in enumerate(bb)]
mur(pan((-595, 1700, 0), (0, 1, 0)), 473, 400, [], 'brique', 36, z=500, col=False, suie=.8)
sheds(-830, -360, 150, 1690, 900, n=3, h=190, allumee=.6, graine=2)
# tringle de rayonnage des casiers clos, hissés par la trappe : poutre et palan sur l'aile
palan(W1, -90, 840, sail=150, charge=190, crochet=True)

# ================================================================== 6. CORPS ARRIÈRE (x -360..410, y 600..1700, 11,5 m)
q = pan((410, 1150, 0), (1, 0, 0)); bb = [baie(u, 640, 90, 190, 'cintre') for u in (-380, -90)] + [baie(250, 700, 90, 150, 'arc')]
mur(q, 1100, 640, bb, 'brique', 36, z=500, col=False, suie=.7, detail=0); [fenetre(q, b, (3, 4), graine=90 + i, allumee=.4, detail=0, rideau=False) for i, b in enumerate(bb)]
for u in (-540, -240, 100, 520): pilastre(q, u, 500, 1110, l=44, sail=13, mat='brique', orne='fonte', base='cul', chapiteau=True, table=False)
bb = [baie(u, 660, 80, 140, 'arc') for u in (-220, 60, 260)]
mur(pan((25, 1700, 0), (0, 1, 0)), 770, 640, bb, 'brique', 36, z=500, col=False, suie=.8); [fenetre(pan((25, 1700, 0), (0, 1, 0)), b, (2, 3), graine=95 + i, allumee=.3, detail=0, rideau=False) for i, b in enumerate(bb)]
mur(pan((305, 600, 0)), 210, 80, [], 'brique', 36, z=1060, col=False, suie=.5)
mur(pan((-360, 1150, 0), (-1, 0, 0)), 1100, 240, [], 'brique', 36, z=900, col=False, suie=.7)
terrasse(-360, 410, 600, 1700, 1140, acrotere=50, mur_mat='brique', col=False)
# réservoir d'air des tubes
reservoir((40, 800, 1140), l=380, r=82, h=150, lacet=0, graine=3)
souche((300, 1500, 1138), l=130, prof=70, h=330, conduits=3, graine=2, fumee=2)
souche((-260, 1340, 1138), l=80, prof=64, h=520, conduits=2, mitres='girouette', graine=5, fumee=1)
ventilateur((310, 1010, 1138), r=42, h=120, d=(1, -.4, 0), tours=1.1)
# treuil et potence : les casiers montent de la remise
T_ = Lot('Treuil')
T_.boite(330, 560, 690, 712, 1330, 1352, 'fer_noir'); T_.boite(330, 352, 690, 712, 1140, 1352, 'fer_noir')
T_.barreau((352, 701, 1190), (500, 701, 1330), 12, 8, 'fer_noir', UY)
T_.boite(322, 366, 678, 724, 1138, 1150, 'fonte')
T_.cyl((300, 672, 1192), (300, 730, 1192), 24, 'fonte', 14); T_.boite(276, 340, 668, 676, 1140, 1210, 'fonte'); T_.boite(276, 340, 726, 734, 1140, 1210, 'fonte')
T_.cyl((300, 665, 1192), (300, 650, 1192), 4, 'acier', 6); T_.cyl((300, 652, 1192), (300, 652, 1224), 3, 'acier_poli', 6); T_.cyl((300, 652, 1224), (300, 636, 1224), 3, 'laiton', 8)
T_.cyl((541, 694, 1320), (541, 708, 1320), 17, 'laiton_mat', 14); T_.boite(532, 550, 696, 706, 1316, 1334, 'fer_noir')
T_.cyl((300, 701, 1214), (540, 701, 1337), 1.3, 'acier', 5); T_.cyl((557, 701, 1320), (557, 701, 640), 1.3, 'acier', 5)
T_.rev([(5, 0), (8, -10), (3, -22)], (557, 701, 640), UZ, 'fer_noir', 8)
T_.boite(515, 600, 670, 735, 540, 610, 'tole'); T_.boite(513, 602, 668, 737, 604, 612, 'fer_noir')
for x in (522, 593): T_.barreau((557, 701, 632), (x, 701, 608), 3, 2, 'fer_noir', UY)
for x in (532, 560): T_.boite(x, x + 22, 668, 670, 560, 592, 'laiton_mat')
T_.fin()

# ================================================================== 7. REMISE SUR COUR (x 410..830, y 420..1700, 4,4 m)
q = pan((620, 420, 0))
bb = [baie(-90, 0, 130, 250, 'arc', nu=False), baie(100, 150, 90, 120, 'arc')]
mur(q, 420, 420, bb, 'brique', 36, col=True, suie=.5, chants='hd'); fenetre(q, bb[1], (3, 3), graine=100, allumee=.3)
volets(q, bb[0], ouverture=0.0, mat='fonte', graine=7, travers=False)
q2 = pan((830, 1060, 0), (1, 0, 0))
bb = [baie_porte(-400, 'P4'), baie(-60, 140, 110, 160, 'arc'), baie(200, 140, 110, 160, 'arc'), baie(470, 190, 80, 90, 'rond')]
mur(q2, 1280, 420, bb, 'brique', 36, col=True, suie=.5, chants='h')
porte(q2, bb[0], etat='fermee', mat='tole_rouillee', matricule='VI-1152', graine=9, detail=1)
for i, b in enumerate(bb[1:3]): fenetre(q2, b, (3, 4), graine=101 + i, allumee=.35); grille_barreaux(q2 @ V3((b['x'], -6, b['z'] + 62)), 104, 124, 7, 1.4) if False else None
oeil_de_boeuf(q2, bb[3], graine=4, allumee=.6)
for u in (-600, -230, 70, 340, 610): pilastre(q2, u, 0, 420, l=42, sail=8, mat='brique', orne='pierre', base=True, chapiteau=True, table=False)
corniche(q2, 1280, 420, sail=14, h=34, genre='brique', onglets='', pas=50)
corniche(q, 420, 420, sail=14, h=34, genre='brique', onglets='d', pas=50)
mur(pan((620, 1700, 0), (0, 1, 0)), 424, 420, [], 'brique', 36, col=True, suie=.8)
terrasse(410, 816, 434, 1690, 450, acrotere=36, sauf='g', col=False)
gouttiere(q, 420, 446, sail=18, graine=2, glacons=False)
descente(q, 190, 0, 440, r=5, graine=6, y=-12)
affiche(q, 100, 300, 'aff_quarante', 80, graine=8)
# caisses de casiers clos sur le toit de la remise, sous le crochet
T_ = Lot('Caisses_toit')
for x, y, w, h, m in ((470, 640, 90, 60, 'tole'), (600, 800, 70, 46, 'peinture_verte'), (480, 790, 62, 40, 'tole_rouillee'), (486, 652, 58, 38, 'fer_blanc')):
    z = 450 if m != 'fer_blanc' else 508
    T_.boite(x, x + w, y, y + w * .7, z, z + h, m); T_.boite(x - 2, x + w + 2, y - 2, y + w * .7 + 2, z + h - 6, z + h - 1, 'fer_noir')
    T_.boite(x + w * .35, x + w * .65, y - 1.5, y, z + h * .35, z + h * .6, 'laiton_mat')
T_.fin()
# clôture de la cour entre tour et remise
grille_barreaux((622, 372, 130), 400, 250, 17, 1.8) if False else None

# ================================================================== 8. LA TOUR DU TAMBOUR (centre 620, 120 ; Ø 4,2 m ; 18 m)
CX, CY, RT = 620.0, 120.0, 208.0
C0 = V3((CX, CY, 0))
pol = lambda r, a, z: V3((CX + r * math.cos(a), CY + r * math.sin(a), z))
NS = 16; A0 = math.radians(-90 - 11.25); AS = [A0 + 2 * math.pi * i / NS for i in range(NS)]
L = Lot('Tour_socle')
L.rev([(198, -1), (216, 0), (216, 20), (212, 24), (212, 34), (207, 38), (200, 38), (198, -1)], C0, UZ, 'fonte', 32, False)
L.rev([(199, 0), (.5, 2)], C0, UZ, 'plaque_sol', 16, False)
L.rivets([pol(213, a, 12) for a in np.linspace(0, 2 * math.pi, 45)[:-1]], None, 3, 'acier') if False else None
for a in np.linspace(0, 2 * math.pi, 17)[:-1]:
    L.boulon(pol(215.5, a, 11), V3((math.cos(a), math.sin(a), 0)), 2.6, 'acier') if math.sin(a) < .75 else None
L.fin()
# montants, traverses, verre armé
L = Lot('Tour_ossature'); G = Lot('Tour_verre')
niveaux = [35, 215, 420, 630, 840, 1050, 1250, 1450, 1630, 1790]
for i, a in enumerate(AS):
    u = V3((math.cos(a), math.sin(a), 0)); t = V3((-u.y, u.x, 0))
    L.boite(-4.5, 4.5, -5, 5, 30, 1795, 'fonte', T=base3(pol(RT, a, 0), u, UZ))
    for z in niveaux[1:-1]:
        L.boite(-7, 7, -7, 7, z - 9, z + 9, 'fonte', T=base3(pol(RT, a, 0), u, UZ)); (L.boulon(pol(RT + 7, a, z), u, 2.4, 'laiton') if z < 300 else None)
    b = AS[(i + 1) % NS] + (2 * math.pi if i == NS - 1 else 0)
    for z in niveaux:
        L.barreau(pol(RT, a, z), pol(RT, b, z), 8 if z not in (420, 1050, 1450) else 16, 8, 'fonte' if z not in (420, 1050, 1450) else 'fer_noir', u)
    for k, (z0, z1) in enumerate(zip(niveaux, niveaux[1:])):
        p, q = pol(RT - 1.5, a, z0), pol(RT - 1.5, b, z0); p1, q1 = V3((p.x, p.y, z1)), V3((q.x, q.y, z1))
        if (i, k) == (15, 1):                               # verre fendu : plaque de fer-blanc rivée
            m = (p + q) / 2; n_ = V3((m.x - CX, m.y - CY, 0)).normalized()
            G.add('fer_blanc', [p, q, q1, p1], [(0, 1, 2, 3)])
            L.rivets([p.lerp(q, f) + V3((0, 0, h)) - n_ * .5 for f in (.12, .5, .88) for h in (14, (z1 - z0) / 2, z1 - z0 - 14)], n_, 2.2, 'bronze'); continue
        if k >= 7 and i % 4 == 2:                           # haut de tour : panneaux à ouïes
            G.add('zinc', [p, q, q1, p1], [(0, 1, 2, 3)])
            for zz in np.arange(z0 + 30, z1 - 20, 22): L.barreau(V3((p.x, p.y, zz)) + u * 3, V3((q.x, q.y, zz)) + u * 3, 9, 3, 'fer_noir', (u + UZ).normalized())
            continue
        G.add('verre', [p, q, q1, p1], [(0, 1, 2, 3)])
        m0 = (z0 + z1) / 2
        L.barreau(V3((p.x, p.y, m0)), V3((q.x, q.y, m0)), 1.6, 1.6, 'fer_noir', u)
L.fin(); G.fin()
# couronne en encorbellement et cône de zinc
L = Lot('Tour_coiffe')
L.rev([(206, 1788), (216, 1794), (216, 1826), (222, 1836), (222, 1852), (228, 1858), (228, 1872), (196, 1878)], C0, UZ, 'fonte', 32, False)
for a in AS:
    u = V3((math.cos(a), math.sin(a), 0))
    L.boite(0, 22, -5, 5, 1760, 1830, 'fonte', T=base3(pol(208, a, 0), u, UZ))
L.rev([(224, 1868), (225, 1876), (168, 1950), (96, 2056), (44, 2150), (14, 2200)], C0, UZ, 'zinc', 32, False)
for i in range(16):
    a = AS[i]
    L.tube([pol(r_ + 1, a, z) for r_, z in ((224, 1877), (168, 1951), (96, 2057), (44, 2151), (14, 2200))], 2.4, 'zinc', 5)
L.rev([(16, 2192), (19, 2204), (12, 2212), (6, 2222), (4, 2262), (10, 2270), (10, 2280), (4, 2288), (.6, 2300)], C0, UZ, 'cuivre', 10)
# lucarne de visite du cône, tournée vers la rue
T = base3(pol(150, math.radians(-112), 1960), V3((math.sin(math.radians(112)), math.cos(math.radians(112)), 0)) if False else V3((math.cos(math.radians(-22)), math.sin(math.radians(-22)), 0)), UZ)
L.boite(-26, 26, -30, 28, -4, 62, 'zinc', T=T); L.boite(-18, 18, -32, -30, 6, 50, 'lueur' if False else 'trou', T=T)
L.boite(-32, 32, -40, 30, 60, 68, 'cuivre', T=T); L.boite(-1.4, 1.4, -33, -30, 6, 50, 'fer_noir', T=T)
L.fin()
for x, y in ((CX, CY),):
    boite_col((x, y, 450), (330, 330, 900)); boite_col((x, y, 450), (330, 330, 900), None) if False else None
    for k in (0,):
        T = Matrix.Translation((x, y, 450)) @ Z_(math.radians(45)); boite_col((0, 0, 0), (318, 318, 900), T)

# ---- massif, crapaudine, roue de 160 et pignon de 16 au module 20
L = Lot('Crapaudine')
L.rev([(52, 0), (52, 14), (40, 18), (30, 30), (30, 44), (22, 46)], C0, UZ, 'fonte', 20)
L.rev([(27, 30), (31, 32), (31, 40), (27, 42)], C0, UZ, 'bronze', 20, False)
for k in range(8): a = k * math.pi / 4; L.boulon(pol(45, a, 16), UZ, 4, 'acier')
L.fin()
M0 = Matrix.Translation((CX, CY, 50))
roue_160 = roue_legere('Roue_160', 2.0, 160, 8, M0, 'acier', 1 / 96.0, bras=6, trou=16, moyeu=36)
phi = math.radians(-128)
Mp, p2 = engrener(M0, 2.0, 160, 16, phi, 0.0)
roue('Pignon_16', 2.0, 16, 9, Mp @ Z_(p2), 'laiton_mat', -10 / 96.0, trou=5)
px, py = Mp.translation.x, Mp.translation.y
L = Lot('Reducteur')
L.cyl((px, py, 0), (px, py, 62), 4.6, 'acier_poli', 8); L.rev([(9, 56), (9, 62), (4, 66)], (px, py, 0), UZ, 'laiton', 8)
L.boite(px - 21, px + 21, py - 21, py + 21, 0, 34, 'peinture_verte', '-z'); L.rev([(12, 34), (10, 42), (6, 44)], (px, py, 0), UZ, 'fonte', 10)
tg = V3((-math.sin(phi), math.cos(phi), 0))
m0_ = V3((px, py, 20)) - tg * 20; m1_ = V3((px, py, 20)) - tg * 74
L.cyl(m0_, m1_, 17, 'peinture_noire', 14)
for f in (.2, .4, .6, .8): L.rev([(19, -1.4), (19, 1.4)], m0_.lerp(m1_, f), -tg, 'fer_noir', 14)
L.boite(-22, 22, -12, 12, -20, -15, 'fonte', T=base3((m0_ + m1_) / 2 - V3((0, 0, 0)), tg, UZ))
L.tube([m1_, m1_ - tg * 6 + V3((0, 0, 24)), pol(196, phi - .5, 60), pol(198, phi - .6, 200)], 2.4, 'fer_noir', 6)
L.fin()

# ---- le tambour : arbre, 24 couronnes de 48 tiroirs, attaché à la roue
L = Lot('Arbre')
L.cyl((CX, CY, 36), (CX, CY, 1745), 13, 'acier_poli', 14)
L.rev([(34, 53), (34, 66), (18, 72)], C0, UZ, 'fonte', 16)
for z in (206, 960): 
    for k in range(6):
        a = k * math.pi / 3; L.barreau(pol(8, a, z), pol(146, a, z), 9, 10, 'fer_noir')
    L.rev([(19, z - 14), (19, z + 14)], C0, UZ, 'fonte', 14)
for k in range(6):
    a = k * math.pi / 3 + .3; L.cyl(pol(108, a, 54), pol(108, a, 206), 4.5, 'fer_noir', 8)
L.rev([(141, 212), (141, 948)], C0, UZ, 'fer_noir', 32, False)
g = np.random.default_rng(24)
NT = 48; da = 2 * math.pi / NT
for k in range(25):
    z = 216 + 30 * k
    L.rev([(140, z - 2.2), (153.5, z - 2.2), (153.5, z + 2.2), (140, z + 2.2)], C0, UZ, 'fer_noir' if k % 8 else 'bronze', 16, False)
for k in range(24):
    z = 216 + 30 * k + 2.8
    for j in range(NT):
        a = j * da + .002; T = base3(pol(150, a, z), V3((-math.sin(a), math.cos(a), 0)), UZ)    # x tangent, -y vers l'extérieur
        r = g.random()
        m = 'tole' if r < .03 else 'laiton' if r < (.60 if k < 8 else .22) else 'cuivre' if r > .96 else 'laiton_mat'
        L.add(m, [(-9.2, 0, 0), (9.2, 0, 0), (9.2, 0, 24.4), (-9.2, 0, 24.4), (-7.9, -2.2, 1.3), (7.9, -2.2, 1.3), (7.9, -2.2, 23.1), (-7.9, -2.2, 23.1)],
              [(0, 1, 5, 4), (4, 5, 6, 7)], T=T)
        if k < 8: L.add('laiton' if k < 6 else 'fer_noir', [(-4, -5, 7), (4, -5, 7), (4, -5, 10), (-4, -5, 10), (-4, -2, 10), (4, -2, 10)], [(0, 1, 2, 3), (3, 2, 5, 4)], T=T)
        if (j + k) % 6 == 0 and k < 18: L.add('porcelaine' if r > .03 else 'peinture_rouge', [(-4.6, -1.9, 14), (4.6, -1.9, 14), (4.6, -2.8, 19), (-4.6, -2.8, 19)], [(0, 1, 2, 3)], T=T)
        if (k, j) == (10, 35): L.add('email_blanc', [(-5.4, -2.0, 16), (5, -2.0, 15.4), (5.2, -3.2, 21.6), (-5.2, -3.2, 22.2)], [(0, 1, 2, 3)], T=T)
L.rev([(150, 946), (153, 952), (40, 966), (20, 968)], C0, UZ, 'tole', 24, False)
attacher(L.fin(), roue_160)

# ---- montant, crémaillère et lecteur
th = math.radians(-58); ur = V3((math.cos(th), math.sin(th), 0)); tn = V3((-ur.y, ur.x, 0))
L = Lot('Montant_lecteur')
base_ = pol(190, th, 0)
L.boite(-7, 7, -4, 4, 30, 1010, 'fer_noir', T=base3(base_ - tn * 4, tn, UZ))
for z in (40, 420, 630, 840, 990):
    L.barreau(pol(188, th, z), pol(206, th - .07, z), 6, 5, 'fer_noir')
L.fin()
K = Lot('Cremaillere')
Tc = base3(base_ + tn * 3.6 - ur * 3.5, tn, UZ)
K.boite(-3.6, -.9, -1.5, 1.5, 200, 980, 'acier', T=Tc)
for k in range(int(775 / (math.pi * 1.6))):
    z = 202 + k * math.pi * 1.6
    V_ = [(x, y, q) for y in (-1.5, 1.5) for x, q in ((-.93, z), (.8, z + .5), (.8, z + 1.3), (-.93, z + 1.8))]
    K.add('acier_poli', V_, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)])  if False else K.add('acier_poli', V_[0:4] + V_[4:8], [(0, 1, 2, 3), (1, 5, 6, 2)], T=Tc)
K.fin()
C = Lot('Chariot_lecteur')
def P_(u, v, w): return base_ + tn * u + ur * v + UZ * (w + 590)
T = base3(P_(0, 0, 0), tn, UZ)          # x tangent, +y vers l'axe de la tour
C.boite(-8, 42, -10, -6, -25, 25, 'acier', T=T); C.boite(-10, 44, -11, -5, 23, 29, 'laiton_mat', T=T); C.boite(-10, 44, -11, -5, -29, -23, 'laiton_mat', T=T)
C.boite(-10, 2, -6, 8, -18, -8, 'bronze', T=T); C.boite(-10, 2, -6, 8, 8, 18, 'bronze', T=T)
C.cyl(P_(30, -10, 4), P_(30, -10, 4) + ur * 16, 8, 'peinture_noire', 10)
C.cyl(P_(30, 2, -15), P_(30, -12, -15), 6, 'laiton', 12)
# bras à trois doigts tirant le tiroir
C.boite(-32, 8, 4, 12, -4, 4, 'laiton', T=T)
C.cyl(P_(-30, 8, 0), P_(-30, 26, 0), 3, 'laiton', 8)
for dz in (-7, 0, 7): C.cyl(P_(-30, 18, dz), P_(-30, 33, dz * .6), 1.4, 'laiton', 6)
C.fin_obj = C.fin()
D = Lot('Tiroir_tire')
Td = base3(P_(-30, 33, 0), tn, UZ)
D.boite(-9.2, 9.2, -1, 0, -12, 12.4, 'laiton', T=Td); D.boite(-8.6, 8.6, 0, 30, -11, -9.6, 'laiton_mat', T=Td)
D.boite(-9, -7.8, 0, 30, -11, 8, 'laiton_mat', T=Td); D.boite(7.8, 9, 0, 30, -11, 8, 'laiton_mat', T=Td)
for u in (4, 9, 14, 20): D.boite(-7, 7, u, u + 1.2, -9, 9, 'fer_blanc', T=Td)
D.boite(-5, 5, -2, -1, 3, 9, 'porcelaine', T=Td)
chariot_o = list(C.fin_obj) + list(D.fin())
e_ch = anime(chariot_o, I, base_ + V3((0, 0, 590)), (0, 0, 1), 'glisse', 1 / 48.0, 360, 0.0, nom='lecteur')
r1 = roue_legere('Pignon_lecteur', .8, 16, 2.4, base3(P_(10.0, -3, 0) - V3((0, 0, 0)), UZ, ur), 'laiton', 0)
r2 = roue_legere('Pignon_moteur', .8, 16, 2.4, base3(P_(22.8, -3, 0), UZ, ur), 'bronze', 0)
attacher([r1, r2], e_ch)
# contrepoids du lecteur : il descend quand le lecteur monte
th2 = math.radians(-22)
L = Lot('Guides_contrepoids')
for d in (-.07, .07): L.cyl(pol(190, th2 + d, 980), pol(190, th2 + d, 1740), 2.2, 'acier', 6)
for z in (1050, 1450, 1735):
    for d in (-.07, .07): L.barreau(pol(188, th2 + d, z), pol(207, th2 + d, z), 4, 4, 'fer_noir')
L.cyl(pol(166, th2, 1730), pol(196, th2, 1730), 3, 'acier', 6); L.rev([(17, -3), (19, 0), (17, 3)], pol(188, th2, 1730), V3((math.cos(th2), math.sin(th2), 0)), 'laiton_mat', 12)
L.cyl(pol(188, th2, 1747), pol(188, th, 1006), .9, 'acier', 4)
L.fin()
L = Lot('Contrepoids')
T = base3(pol(188, th2, 1360), V3((-math.sin(th2), math.cos(th2), 0)), UZ)
for k in range(6): L.boite(-13, 13, -10, 10, -54 + 18 * k, -38 + 18 * k, 'fonte', T=T)
L.cyl(pol(188, th2, 1410), pol(188, th2, 1732 - 8), .9, 'acier', 4)
anime(L.fin(), I, pol(188, th2, 1360), (0, 0, 1), 'glisse', 1 / 48.0, 300, 0.5, nom='contrepoids')
# haut de tour : planchers annulaires à claire-voie, palier haut, échelle, cloche de rechange
L = Lot('Haut_de_tour')
for z in (1050, 1450):
    L.rev([(150, z - 3), (200, z - 3), (200, z + 1), (150, z + 1), (150, z - 3)], C0, UZ, 'tole', 24, False) if False else None
    for a in np.linspace(0, 2 * math.pi, 25)[:-1]:
        if abs(math.atan2(math.sin(a - th), math.cos(a - th))) < .4 or abs(math.atan2(math.sin(a - th2), math.cos(a - th2))) < .3: continue
        L.barreau(pol(150, a, z), pol(204, a, z), 7, 3, 'fer_noir')
    for r_ in (152, 200):
        L.tube([pol(r_, a, z - 2) for a in np.linspace(0, 2 * math.pi, 17)], 2.6, 'fer_noir', 5)
    L.tube([pol(152, a, z + 92) for a in np.linspace(0, 2 * math.pi, 17)], 2.2, 'laiton_mat', 6)
    for a in np.linspace(0, 2 * math.pi, 13)[:-1]: L.cyl(pol(152, a, z - 2), pol(152, a, z + 92), 1.6, 'fer_noir', 5)
for k in range(4):
    a = k * math.pi / 2 + .5; L.barreau(pol(14, a, 1720), pol(206, a, 1760), 14, 16, 'fonte')
L.rev([(30, 1694), (30, 1724), (20, 1736), (15, 1760)], C0, UZ, 'fonte', 16); L.rev([(23, 1700), (25, 1712), (23, 1716)], C0, UZ, 'bronze', 16, False)
for d in (-20, 20):
    L.cyl(pol(196, math.radians(60) + d / 196, 40), pol(196, math.radians(60) + d / 196, 1700), 2, 'fer_noir', 5)
for z in np.arange(70, 1690, 34): L.cyl(pol(196, math.radians(60) - 20 / 196, z), pol(196, math.radians(60) + 20 / 196, z), 1.3, 'fer_noir', 4)
# couronnes de rechange et tiroirs en attente sur le premier palier
for k, dz in enumerate((8, 16, 24)):
    L.tube([pol(176 - k * 3, a, 1052 + dz) for a in np.linspace(math.radians(150), math.radians(250), 12)], 3.2, 'bronze', 6, bouts=True)
for k in range(7):
    a = math.radians(-150 + k * 8.5); T = base3(pol(178, a, 1054), V3((-math.sin(a), math.cos(a), 0)), UZ)
    L.boite(-9, 9, -18, 18, 0, 24 if k % 3 else 49, 'laiton_mat' if k % 2 else 'tole', T=T)
L.fin()
for z in (300, 760): lampe(pol(182, math.radians(-105), z), 90, portee=5, groupe='atelier')
lampe(pol(120, math.radians(-90), 1400), 110, portee=7, groupe='atelier')
L = Lot('Lampes_tour')
for z, a, r_ in ((300, math.radians(-105), 182), (760, math.radians(-105), 182), (1400, math.radians(-90), 120)):
    p = pol(r_, a, z); L.barreau(pol(206, a, z + 16), p + V3((0, 0, 16)), 3, 3, 'fer_noir')
    L.rev([(4, 16), (15, 6), (15, 3), (3, 12)], p, UZ, 'peinture_verte', 10, False); L.rev([(4.2, 12.5), (4.5, 3), (3, -3), (.3, -5)], p, UZ, 'lampe', 8)
L.fin()
vapeur((CX - 20, CY - 20, 2290), (0, 0, 1), .15, .2, .5, 'chaleur')
ancre('interaction', (CX - 140, CY - 180, 110), (-.45, -.9, 0), action='casier')
affiche(Matrix.Translation(pol(218, math.radians(-118), 0)) @ Z_(math.radians(-28)), 0, 6, 'cote_vis', 22) if False else None
plaque_id(pol(212.3, math.radians(-100), 30), V3((math.cos(math.radians(-100)), math.sin(math.radians(-100)), 0)), [('TAMBOUR · 1152 CASIERS', 3.4), ('NE PAS ARRÊTER', 3.4)], 74, 14, 'laiton_mat')

# ================================================================== 9. SALLE (x -700..374, y 36..836, h 480)
sol_carreau(-700, 374, 36, 836, 1.0, graine=3, usure=.12, col=True)
E = pan((410, 436, 0), (1, 0, 0))                                   # mur est : la fenêtre sur le tambour
ve = baie(-316, 46, 160, 392, 'arc', verre='verre')
mur(E, 800, 500, [ve], 'brique', 36, interieur='brique_vernissee', arcs='fonte', col=True, chants='g', suie=.3)
fenetre(E, ve, (2, 4), graine=110, fond=False, usure=0, retrait=12, rideau=False)
cloison(pan((-700, 436, 0), (1, 0, 0)), 800, 480)
cloison(pan((-163, 836, 0), (0, -1, 0)), 1088, 480)
for y in (30, 836):
    pass
voutains(-700, 374, 34, 840, 462, pas=179, fleche=16)
V_ = Lot('Coque'); V_.boite(-700, 374, 34, 844, 480, 500, 'cendre', ''); V_.fin()
for x in (-330, 30):
    colonne((x, 290, 1), 461, 11, 'fonte', 0, n=6); boite_col((x, 290, 230), (26, 26, 460))
# comptoir des trois guichets : fonte, zinc, grille de laiton
YG = 560.0
G_ = Lot('Guichets')
x0 = -700
for xg in guich:
    for a, b in ((x0, xg - 55),):
        if b > a: G_.boite(a, b, YG, YG + 12, 0, 300, 'peinture_verte', '-z'); G_.col(a, b, YG, YG + 12, 0, 300)
    x0 = xg + 55
    G_.boite(xg - 55, xg + 55, YG, YG + 12, 0, 104, 'fonte', '-z'); G_.col(xg - 55, xg + 55, YG - 26, YG + 12, 0, 300)
    for u in (-30, 30): G_.bosse(xg + u - 22, xg + u + 22, 16, 88, 2.4, 'peinture_verte', 1.6, YG)
    G_.boite(xg - 60, xg + 60, YG - 30, YG + 24, 104, 110, 'zinc'); G_.boite(xg - 60, xg + 60, YG - 32, YG - 28, 103, 111, 'laiton')
    G_.boite(xg - 24, xg + 8, YG - 26, YG - 2, 110, 111, 'acier_poli')                    # creux poli
    for u in np.linspace(-52, 52, 12):
        if abs(u) < 17: G_.cyl((xg + u, YG + 4, 146), (xg + u, YG + 4, 232), 1.1, 'laiton', 5)
        else: G_.cyl((xg + u, YG + 4, 110), (xg + u, YG + 4, 232), 1.1, 'laiton', 5)
    for zz in (146, 232): G_.boite(xg - 55, xg + 55, YG + 1, YG + 7, zz - 2.5, zz + 2.5, 'laiton_mat')
    G_.boite(xg - 62, xg + 62, YG - 8, YG + 14, 234, 262, 'fonte'); G_.boite(xg - 55, xg + 55, YG, YG + 12, 262, 300, 'peinture_verte')
    G_.boite(xg - 55, xg - 49, YG - 3, YG + 10, 104, 236, 'fonte'); G_.boite(xg + 49, xg + 55, YG - 3, YG + 10, 104, 236, 'fonte')
    G_.cyl((xg + 40, YG - 8, 170), (xg + 40, YG - 20, 170), 2, 'laiton', 8); G_.rev([(5, -3), (6, 0), (5, 3)], (xg + 40, YG - 22, 170), UY, 'porcelaine', 10)   # tirette
    G_.boite(xg - 3, xg + 3, YG - 12, YG, 156, 160, 'laiton')
x1g = x0
if x1g < 260: G_.boite(x1g, 260, YG, YG + 12, 0, 300, 'peinture_verte', '-z'); G_.col(x1g, 260, YG, YG + 12, 0, 300)
G_.boite(-700, 262, YG - 4, YG + 14, 298, 312, 'fer_noir')
for u in np.arange(-690, 260, 38): G_.cyl((u, YG + 5, 312), (u, YG + 5, 372), 1.3, 'fer_noir', 5)
G_.boite(-700, 262, YG + 1, YG + 9, 370, 377, 'fer_noir')
G_.boite(254, 268, YG - 2, YG + 16, 0, 312, 'fonte', '-z'); G_.col(254, 268, YG - 2, YG + 16, 0, 312)                    # montant du passage de service
G_.fin()
for n_, xg in enumerate(guich):
    plaque_id((xg, YG - 7.98, 248), (0, -1, 0), [('GUICHET %d' % (n_ + 1), 9)], 74, 17, 'email_blanc')
    ancre('interaction', (xg, YG - 45, 115), (0, -1, 0), action='pochoir')
    ancre('poste', (xg, YG + 70, 0), (0, -1, 0), metier='commis_matricules')
    for r_ in range(1): ancre('file', (xg, YG - 80, 0), (0, 1, 0), rang=0, guichet=n_ + 1) if False else None
    # tube : descend du plafond à la bouche du guichet
    D_ = Lot('Bouche_tube')
    for d in (0, 1):
        xt = xg + 68 + d * 10
        D_.tube(coudes([(xt, YG + 30, 462), (xt, YG + 30, 150 + d * 24), (xt - 30, YG + 30, 150 + d * 24), (xg + 30 + d * 3, YG + 22, 150 + d * 24)], 14), 3, 'laiton', 8, bouts=True)
        D_.rev([(4.6, -10), (4.6, 10)], (xt, YG + 30, 196), UZ, 'verre', 9, False)
        for zz in (186, 206, 340): D_.rev([(5, -2), (5, 2)], (xt, YG + 30, zz), UZ, 'laiton_mat', 8)
    D_.boite(xg + 64, xg + 84, YG + 26, YG + 42, 380, 386, 'fer_noir'); D_.cyl((xg + 73, YG + 40, 383), (xg + 73, YG + 40, 466), 1.2, 'fer_noir', 5)
    D_.boite(xg + 16, xg + 36, YG + 14, YG + 30, 110, 128, 'laiton_mat')      # panier à cartouches
    D_.boite(xg - 40, xg - 26, YG + 2, YG + 18, 110, 122, 'fonte'); D_.cyl((xg - 33, YG + 10, 122), (xg - 33, YG + 10, 146), 2, 'acier', 6); D_.rev([(6, 0), (6, 4)], (xg - 33, YG + 10, 146), UZ, 'fonte', 8)   # presse à plomber
    D_.fin()
    lampe_ampoule((xg - 30, YG + 2, 214), (0, -.3, -1), 3.2, cage=False, puissance=45, portee=4.5)
    D_ = Lot('Col_lampe'); D_.tube([(xg - 30, YG + 6, 236), (xg - 30, YG + 2, 228), (xg - 30, YG + 2, 205)], 1.2, 'laiton', 5); D_.fin()
affiche(pan((-700, 420, 0), (1, 0, 0)), -40, 250, 'aff_neuf_dos', 70, graine=14)
affiche(pan((-300, 36, 0), (0, 1, 0)), 130, 175, 'aff_livret_perdu', 56, graine=15)
C_ = Lot('Conduits_salle')                                     # gaine et tube d'air sous les voûtains, côté ouest
C_.tube(coudes([(-700, 120, 420), (-676, 120, 420), (-676, 760, 420), (-700, 760, 420)], 10), 5, 'toile', 8)
for y in (140, 300, 460, 620, 740): C_.boite(-702, -672, y - 3, y + 3, 411, 414, 'fer_noir'); C_.rev([(6.4, -2), (6.4, 2)], (-676, y, 420), UY, 'laiton_mat', 8, False)
C_.fin()
# derrière le guichet : meubles à pochoirs, poêle du plombeur
rayonnage(pan((-500, 836, 0)), 0, l=300, h=250, n=4, prof=44, graine=11)
M_ = Lot('Meuble_pochoirs')
for i in range(8):
    for j in range(6):
        x = -250 + i * 48; z = 30 + j * 36
        M_.boite(x + 2, x + 44, 804, 836, z, z + 32, 'peinture_verte', '+y') 
        M_.boite(x + 16, x + 30, 801, 804, z + 10, z + 15, 'laiton' if j in (2, 3) else 'fer_noir', '+y')
        None
M_.boite(-252, 136, 802, 836, 0, 30, 'fonte', '-z+y'); M_.boite(-252, 136, 798, 836, 282, 292, 'fonte', '+y'); M_.col(-252, 136, 802, 836, 0, 290)
M_.fin()
P_o = Lot('Poele')
P_o.rev([(30, 0), (34, 4), (22, 14), (30, 30), (32, 90), (24, 104), (26, 112), (10, 116)], (210, 790, 1), UZ, 'fonte', 16)
P_o.boite(196, 224, 756, 760, 36, 66, 'fer_noir'); P_o.boite(202, 218, 754.6, 756, 44, 54, 'braise')
P_o.tube(coudes([(210, 790, 114), (210, 790, 420), (210, 834, 450), (210, 900, 500)], 20), 9, 'tole', 10)
P_o.rev([(12, 0), (14, 6), (9, 8)], (210, 790, 116), UZ, 'fer_noir', 10); P_o.col(176, 244, 756, 824, 0, 120)
P_o.fin()
lampe((210, 745, 52), 25, (1, .42, .12), 3, groupe='logis'); vapeur((210, 790, 130), (0, 0, 1), .25, .12, .3, 'chaleur')
# côté public : tiroir d'appel des casiers, barrière de file, bancs, radiateur à la Veine
Q_ = Lot('Appel_casier')                                                  # pupitre à molettes devant la fenêtre du tambour
Q_.boite(318, 372, 214, 268, 0, 8, 'fonte', '-z'); Q_.cyl((345, 241, 6), (345, 241, 96), 9, 'fonte', 10)
Q_.boite(312, 372, 212, 270, 94, 108, 'peinture_verte'); Q_.boite(310, 374, 210, 272, 106, 110, 'laiton_mat')
for k in range(4): Q_.rev([(8, -5.5), (8, 5.5)], (341, 221 + k * 13, 116), UX if False else UY, 'porcelaine', 12)
Q_.cyl((341, 214, 116), (341, 268, 116), 2, 'acier', 6)
Q_.cyl((356, 262, 108), (356, 262, 150), 2.4, 'acier_poli', 6); Q_.rev([(3, 0), (5, 5), (3, 10)], (356, 262, 148), UZ, 'laiton', 8)
Q_.col(310, 374, 210, 272, 0, 112); Q_.fin()
ancre('interaction', (290, 241, 112), (-1, 0, 0), action='casier')
plaque_id((373.98, 292, 262), (-1, 0, 0), [('VOTRE CASIER TOURNE', 7), ('ATTENDEZ 96 SECONDES', 5.5)], 140, 30, 'laiton_mat')
garde_corps([(-520, 380, 1), (-250, 380, 1)], h=100, pas=90, col=True)
garde_corps([(-130, 450, 1), (120, 450, 1)], h=100, pas=84, col=True)
banc_veine(pan((-700, 250, 0), (1, 0, 0)), 0, 220, veine=True, graine=3)
rayonnage(pan((-700, 660, 0), (1, 0, 0)), 0, l=150, h=230, n=5, prof=40, graine=12)
R_ = Lot('Radiateur')
for u in np.arange(-240, -90, 16): R_.boite(u, u + 11, 40, 58, 18, 82, 'fonte'); R_.cyl((u + 5.5, 49, 2), (u + 5.5, 49, 18), 2.4, 'fonte', 6)
R_.tube(coudes([(-236, 49, 75), (-262, 49, 75), (-262, 49, 500)], 10), 3.4, 'cuivre', 8)
R_.tube(coudes([(-96, 49, 24), (-70, 49, 24), (-70, 49, 6), (-70, 30, 6)], 8), 2.4, 'cuivre', 7)
R_.col(-244, -88, 36, 60, 0, 84); R_.fin()
affiche(pan((374, 420, 0), (-1, 0, 0)), 0, 150, 'aff_reclamer', 62, graine=12)
affiche(pan((-700, 450, 0), (1, 0, 0)), 0, 170, 'aff_quarante', 90, graine=13)
for p in ((-480, 250, 462), (-150, 300, 462), (190, 250, 462)):
    suspension(p, chute=122, puissance=115, portee=8, groupe='atelier')
suspension((-240, 700, 462), chute=140, puissance=80, portee=6)
CH = [(-560, 60, 0), (-590, 210, 0), (-590, 490, 0), (-320, 494, 0), (150, 494, 0), (318, 500, 0), (318, 690, 0)]
for k_, p in enumerate(CH):
    ancre('chemin', p, id='s%d' % k_, liens=','.join('s%d' % v for v in (k_ - 1, k_ + 1) if 0 <= v < len(CH)))

# ================================================================== 10. vapeur de la Veine, purge, eaux, trottoir
V_ = Lot('Arrivee_veine')                                   # de la rue au radiateur
V_.tube(coudes([(-815, -28, 0), (-815, -28, 436), (-790, -28, 456), (-262, -28, 456), (-262, -28, 466), (-262, 49, 466)], 16), 6.5, 'toile', 10, bouts=True)
for u in (-700, -610, -510, -400, -300):
    V_.rev([(8, -2), (8, 2)], (u, -28, 456), UX, 'laiton_mat', 10, False); V_.boite(u - 2, u + 2, -28, 1, 458, 466, 'fer_noir', '+y')
for z in (60, 200, 340): V_.rev([(8, -2.5), (8, 2.5)], (-815, -28, z), UZ, 'fer_noir', 10, False); V_.boite(-818, -812, -24, 1, z - 2, z + 2, 'fer_noir', '+y')
V_.boite(-826, -804, -40, -17, -2, 6, 'fonte'); V_.col(-824, -806, -38, 1, 0, 200)
V_.fin()
robinet((-815, -28, 128), (0, 0, 1), (0, -1, 0), 6.5)
cadran(repere((-815, -40, 176), -UY), 9, 8, 6, 3.4, animer=(3, 2.2))
G = Lot('Piquage_cadran'); G.cyl((-815, -28, 176), (-815, -46, 176), 2.2, 'laiton', 8); G.fin()
purge(I, -748, 455, h=50, graine=3, debit=.5) if False else None
G = Lot('Purge_veine'); G.tube(coudes([(-740, -28, 456), (-740, -28, 76), (-740, -28, 40), (-740, -40, 30)], 8), 2.6, 'cuivre', 7, bouts=True)
G.rev([(8, 0), (10, 4), (10, 22), (7, 26)], (-740, -28, 40), UZ, 'fonte', 10)
for z in (150, 300): G.boite(-743, -737, -27, 1, z - 2, z + 2, 'fer_noir', '+y')
G.fin()
vapeur((-740, -44, 26), (0, -1, -.2), .5, .12, 1.0, 'vapeur', .15)
gouttiere(pan((-595, 4, 0)), 470, 512, sail=14, graine=4, glacons=False) if False else None
descente(I, -353, 517, 1186, r=5.5, graine=8, y=-12)
descente(I, -353, 0, 500, r=5.5, graine=9, y=-46) if False else None
G = Lot('Descente_rez'); G.tube(coudes([(-353, -12, 540), (-353, -34, 505), (-430, -34, 462), (-430, -16, 440), (-430, -16, 40), (-430, -30, 14)], 14), 5.5, 'zinc', 9)
for z in (90, 250, 400): G.boite(-437, -423, -15, 1, z - 3, z + 3, 'fer_noir', '+y'); G.rev([(7, -3), (7, 3)], (-430, -16, z), UZ, 'fer_noir', 9, False)
G.rev([(7.5, -14), (9, 0), (7, 14)], (-430, -16, 70), UZ, 'fonte', 9); G.fin()
rapiecage(I, -330, 60, 52, 40, 'tole_rouillee', graine=4) if False else None
rapiecage(I, 70, 380, 74, 52, 'tole', graine=9)
rapiecage(I, -740, 350, 60, 70, 'tole_rouillee', graine=10)
applique(I, -640, 290, 'hublot', puissance=50, portee=6, graine=1)
applique(I, 80, 420, 'abat', puissance=80, portee=8, sail=30, graine=2) if False else None
chasse_roue((-822, -55, 0)) if False else None
T_ = Lot('Trottoir'); T_.boite(-832, 832, -30, 2, -3, .4, 'pave', '-z'); T_.fin()
# cendres et coulures au pied
depot(-830, -640, -26, -6, .4, e=5, graine=3)
depot(-396, 180, -16, -4, .4, e=4, graine=5)

# ================================================================== 11. SALLE : embrasures, soubassement, casiers d'attente, numéro appelé
E_ = Lot('Embrasures', F)                              # dormants de fonte vus de la salle, tablettes, petits fers
for b in fen:
    x, z0, l, h = b['x'], b['z'], b['l'], b['h']; hr = h - b['f']
    for u in (x - l / 2 - 5, x + l / 2 + 5): E_.boite(u - 5, u + 5, 36, 42, z0 - 4, z0 + hr, 'fonte', '-y')
    E_.boite(x - l / 2 - 14, x + l / 2 + 14, 36, 54, z0 - 12, z0 - 3, 'fonte', '-y')
    E_.boite(x - l / 2 - 10, x + l / 2 + 10, 36, 42, z0 + hr, z0 + hr + 9, 'fer_noir', '-y')
    for k in range(1, 3 if l < 120 else 4):
        u = x - l / 2 + l * k / (3 if l < 120 else 4); E_.boite(u - 1.6, u + 1.6, 33, 36, z0, z0 + hr, 'fer_noir', '-y')
    for zz in (z0 + hr * .36, z0 + hr * .7): E_.boite(x - l / 2, x + l / 2, 33, 36, zz - 1.6, zz + 1.6, 'fer_noir', '-y')
E_.fin()
def soubassement(nom, Mx, x0, x1, sans=()):
    """plinthe haute de fonte à panneaux rivetés et lisse de laiton, sur un nu qui regarde -Y local"""
    Q = Lot(nom, Mx); n = max(1, round((x1 - x0) / 74.0)); w = (x1 - x0) / n
    for k in range(n):
        a, b = x0 + k * w, x0 + (k + 1) * w
        if any(a < v and b > u for u, v in sans): continue
        Q.boite(a, b, -2.6, 0, 1, 112, 'peinture_verte', '+y-z'); Q.bosse(a + 9, b - 9, 16, 92, 2.2, 'fonte', 1.6, -2.6)
        Q.boite(a, a + 5, -5, -2.6, 1, 112, 'fonte', '+y'); Q.boite(a, b, -7, 0, 112, 120, 'laiton_mat', '+y'); Q.boite(a, b, -5, 0, 1, 14, 'fer_noir', '+y-z')
    Q.fin()
soubassement('Plinthe_sud', pan((0, 36, 0), (0, 1, 0)), -372, 693, sans=((495, 625),))     # local x = -monde x
soubassement('Plinthe_est', pan((374, 0, 0), (-1, 0, 0)), -556, -215, sans=())
soubassement('Plinthe_ouest', pan((-700, 0, 0), (1, 0, 0)), 370, 800)
# meubles de casiers d'attente entre les guichets : tiroirs de laiton, étiquettes de porcelaine
g_ = np.random.default_rng(57)
M_ = Lot('Casiers_attente')
for a, b in ((-690, -532), (-408, -212), (-88, 108), (222, 250)):
    nc = max(1, int((b - a) // 31)); w = (b - a) / nc
    M_.boite(a - 4, b + 4, YG - 5, YG, 112, 288, 'fer_noir', '+y'); M_.boite(a - 8, b + 8, YG - 12, YG, 288, 297, 'fonte', '+y'); M_.col(a - 4, b + 4, YG - 10, YG, 104, 297); M_.boite(a - 8, b + 8, YG - 10, YG, 104, 113, 'zinc', '+y')
    for i in range(nc):
        for j in range(6):
            u, z = a + i * w, 117 + j * 28.5; t = g_.random(); tire = 16 if t < .045 else 0; y = YG - 8 - tire
            M_.boite(u + 1.6, u + w - 1.6, y, YG - 5, z, z + 25, 'laiton_mat' if t < .7 else 'cuivre' if t > .9 else 'tole', '+y' if not tire else '')
            M_.add('porcelaine' if t > .06 else 'peinture_rouge', [(u + w * .3, y - .02, z + 14), (u + w * .7, y - .02, z + 14), (u + w * .7, y - .02, z + 20), (u + w * .3, y - .02, z + 20)], [(0, 1, 2, 3)])
M_.fin()
affiche(pan((0, 36, 0), (0, 1, 0)), 170, 150, 'aff_neuf_dos', 58, graine=41)
affiche(pan((0, 36, 0), (0, 1, 0)), -170, 150, 'aff_quarante', 72, graine=42)
applique(pan((0, 36, 0), (0, 1, 0)), 560, 340, 'abat', puissance=70, portee=6, sail=30, graine=43, groupe='atelier')
# éventail des sept lignes sous les voûtains : du mur de la tour aux guichets
T_ = Lot('Tubes_salle')
for k in range(7):
    z = 430 + (k % 2) * 9; yy = 470 + k * 9; xx = 352 - k * 10
    T_.tube(coudes([(374, 330 + k * 14, z), (xx, 330 + k * 14, z), (xx, yy, z), ((-470, -150, 170)[k % 3] + 62 + k * 3, yy, z), ((-470, -150, 170)[k % 3] + 62 + k * 3, 556, z)], 16), 3.6, 'cuivre' if k == 4 else 'laiton', 5)
for x in (-380, -110, 140, 320):
    T_.boite(x - 3, x + 3, 462, 532, 421, 425, 'fer_noir'); T_.cyl((x, 466, 425), (x, 466, 463), 1.4, 'fer_noir', 5)
T_.fin()

# le tambour éclairé, vu de la fenêtre est
for z_ in (262, 520):
    lampe(pol(186, math.radians(172), z_), 120, portee=5, groupe='atelier')
    Q = Lot('Lampe_tambour'); p = pol(186, math.radians(172), z_); Q.barreau(pol(206, math.radians(172), z_ + 14), p + V3((0, 0, 14)), 3, 3, 'fer_noir'); Q.rev([(4, 14), (13, 5), (13, 2), (3, 10)], p, UZ, 'peinture_verte', 8, False); Q.rev([(4, 10), (4.2, 2), (.3, -3)], p, UZ, 'lampe', 6); Q.fin()

# ================================================================== 12. FLANC EST SUR LA VENELLE : arbre de transmission, volant, tuyaux
q2 = pan((830, 1060, 0), (1, 0, 0))
Q = Lot('Soubassement_est', q2)
for a, b in ((-640, -492), (-308, 640)):
    Q.boite(a, b, -6, 1, 0, 54, 'fonte', '+y-z'); Q.boite(a, b, -9, 1, 54, 61, 'fer_noir', '+y'); Q.rivets([(u, -6.2, z) for u in np.arange(a + 14, b - 6, 52) for z in (14, 42)], (0, -1, 0), 2.2, 'acier')
    Q.col(a, b, -8, 1, 0, 60)
Q.fin()
A_ = Lot('Paliers_arbre', q2)
for u in (-552, -250, 30, 310, 570):
    A_.boite(u - 6, u + 6, -34, 1, 320, 330, 'fonte'); A_.barreau((u, 0, 268), (u, -28, 322), 7, 6, 'fonte', UX); A_.boite(u - 9, u + 9, -41, -23, 328, 350, 'fonte'); A_.boite(u - 8, u + 8, -38, -26, 350, 356, 'bronze')
A_.fin()
S_ = Lot('Arbre_transmission', q2); S_.cyl((-572, -32, 339), (590, -32, 339), 5.5, 'acier_poli', 8)
for u in (-540, -238, 298, 558): S_.cyl((u, -32, 339), (u + 8, -32, 339), 9, 'fer_noir', 10)
S_.fin()
def poulie(nom, u, z, R, ep, tours, mat='fonte', n=20, k=6):
    Q = Lot(nom, q2); o = V3((u, -32, z))
    Q.rev([(R - R * .14, -ep), (R, -ep), (R - 1.5, 0), (R, ep), (R - R * .14, ep), (R - R * .14, -ep)], o, UY, mat, n, False)
    for i in range(k):
        t = 2 * math.pi * i / k; Q.barreau(o, o + V3((math.cos(t), 0, math.sin(t))) * (R * .9), R * .12 + 1.5, ep * .9, 'peinture_rouge', UY)
    Q.rev([(R * .16 + 3, -ep - 3), (R * .16 + 3, ep + 3)], o, UY, 'laiton', 10)
    anime(Q.fin(), q2, (u, -32, z), (0, 1, 0), 'tourne', tours, nom=nom)
for i, (u, R) in enumerate(((-480, 34), (262, 44), (480, 30))): poulie('poulie_est_%d' % i, u, 339, R, 7, .8, n=14, k=5)
poulie('volant_est', 70, 152, 88, 10, .32, n=28, k=6)
poulie('poulie_menante', 70, 339, 30, 8, .94, n=14, k=4)
B_ = Lot('Courroie_bati', q2)
for s in (-1, 1): B_.barreau((70 + s * 87, -32, 152), (70 + s * 30, -32, 339), 3, 14, 'bitume', UY)
B_.cyl((70, -40, 152), (70, 1, 152), 7, 'acier', 10)
for s in (-1, 1): B_.barreau((70 + s * 62, -14, 58), (70, -14, 152), 9, 8, 'fonte', UY)
B_.boite(56, 84, -24, 1, 140, 164, 'fonte'); B_.boite(-6, 146, -26, 1, 54, 66, 'fonte')
B_.boite(150, 232, -40, -6, 61, 118, 'peinture_verte'); B_.cyl((150, -24, 92), (118, -24, 92), 13, 'peinture_noire', 10)
for u in (166, 184, 202, 220): B_.boite(u - 3, u + 3, -43, -40, 68, 112, 'fer_noir', '+y')
B_.col(-10, 236, -46, 1, 0, 245)
for s in (-1, 1):                                                   # garde de fer autour du volant
    B_.cyl((70 + s * 104, -52, 0), (70 + s * 104, -52, 108), 2.6, 'fer_noir', 6)
for z in (62, 106): B_.cyl((-34, -52, z), (174, -52, z), 2, 'laiton_mat', 6)
B_.fin()
V_ = Lot('Vapeur_est', q2)                                         # conduite calorifugée : de la remise au trottoir
V_.tube(coudes([(-620, -16, 0), (-620, -16, 270), (-590, -16, 296), (-30, -16, 296), (-12, -16, 280), (-12, -16, 250)], 14), 7, 'toile', 9, bouts=True)
for u in (-540, -440, -340, -240, -140): V_.rev([(9, -2.5), (9, 2.5)], (u, -16, 296), UX, 'laiton_mat', 9, False); V_.boite(u - 2, u + 2, -16, 1, 302, 308, 'fer_noir', '+y')
V_.tube(coudes([(590, -13, 430), (590, -13, 40), (590, -30, 16)], 10), 6, 'zinc', 8, bouts=True)
for z in (90, 220, 370): V_.boite(584, 596, -12, 1, z - 3, z + 3, 'fer_noir', '+y')
V_.fin()
compteur(q2, -528, 140, .7, 'vapeur', graine=21)
boite_livrets(q2, -262, 124, graine=9)
affiche(q2, -228, 150, 'numero_2', 26, graine=31)
affiche(q2, -150, 120, 'aff_reclamer', 52, graine=32)
affiche(q2, 292, 130, 'aff_neuf_dos', 60, graine=33)
affiche(q2, 392, 112, 'aff_livret_perdu', 56, graine=34)
applique(q2, -270, 232, 'hublot', puissance=55, portee=6, graine=11)
applique(q2, 372, 250, 'hublot', puissance=55, portee=6, graine=12)
vapeur((830 + 34, 1060 + 590, 14), (1, 0, -.2), .4, .1, .6, 'vapeur', .15)

# ================================================================== 13. PONT DES TUBES : les sept lignes passent de la tour au pignon, à ciel ouvert
TA = Lot('Pont_tubes')
for y_ in (96, 144):
    TA.barreau((416, y_, 1500), (-44, y_, 1560), 8, 8, 'fer_noir'); TA.barreau((416, y_, 1580), (-44, y_, 1640), 6, 6, 'fer_noir')
    for k in range(9):
        f0, f1 = k / 8, (k + 1) / 8; x0, z0 = 416 - 460 * f0, 1500 + 60 * f0
        TA.barreau((x0, y_, z0), (x0, y_, z0 + 80), 4, 4, 'fer_noir', UX)
        if k < 8: TA.barreau((x0, y_, z0), (416 - 460 * f1, y_, 1500 + 60 * f1 + 80), 3, 2, 'fer_noir', UY)
    TA.barreau((412, y_, 1390), (290, y_, 1516), 7, 7, 'fer_noir')
for k in range(0, 9, 2): TA.boite(413 - 57.5 * k, 419 - 57.5 * k, 92, 148, 1497 + 7.5 * k, 1503 + 7.5 * k, 'fer_noir')
for k in range(7):                                                  # sept arches de hauteurs différentes
    y_ = 102 + 6 * k; zt = 1660 + 46 * k; xa = 372 - 22 * k; xb = -52 - 9 * (6 - k)
    TA.tube(coudes([(420, y_, 1520 + 30 * k), (xa, y_, 1520 + 30 * k), (xa - 46, y_, zt), (xb + 60, y_, zt), (xb, y_, zt - 50), (xb, y_, 1650)], 34), 7.5, 'cuivre' if k == 4 else 'zinc' if k % 2 else 'laiton', 6)
    TA.rev([(11, -5), (11, 5)], (xb, y_, 1668), UZ, 'fonte', 9)
    TA.rev([(10.5, -6), (10.5, 6)], ((xa + xb) / 2, y_, zt), UX, 'fer_noir', 9, False)
# boîte de répartition sur le lanterneau
TA.boite(-134, -26, 90, 156, 1622, 1662, 'fonte'); TA.boite(-140, -20, 86, 160, 1614, 1624, 'fer_noir'); TA.rivets([(u, 89.6, 1642) for u in np.arange(-124, -30, 18)], (0, -1, 0), 2.4, 'laiton')
for u in (-124, -36): TA.boite(u - 6, u + 6, 100, 146, 1590, 1620, 'fer_noir')
TA.fin()

import bpy
for o_ in bpy.context.scene.objects:
    if o_.type == 'FONT': o_.data.resolution_u = 1
exporter(dict(titre='Agence des Matricules', resume='le casier de chaque corps tourne dans une tour de verre ; les pochoirs descendent par sept tubes',
              fiche='docs/ville/interieurs/agence-des-matricules.md'), taille=(1660, 1700, 2300), tolerer=('Fenetre_trou', 'Fenetre_lueur', 'Fenetre_toile', 'Fenetre_laine_laitier', 'Graduation', 'Filament', 'Applique_verre_ambre', 'Applique_lampe', 'Casiers_attente_porcelaine', 'Casiers_attente_peinture_rouge', 'Grille_laiton_mat', 'Grille_bronze', 'Compteur_email_blanc', 'Compteur_laiton', 'Compteur_encre'))
