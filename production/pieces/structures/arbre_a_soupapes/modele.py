"""Arbre à soupapes : collecteur de décharge des Presses, debout sur un massif de brique.
Énergie : trop-plein des Capillaires (soupapes à 4,5 bar). Transformation : pression en levée, détente en jet.
Mouvement : leviers, contrepoids, tringles, rochet du compteur. Chaleur perdue : six jets, buée du pot, condensat.
Entretien : contrôleur de la compagnie (échelons, robinets, boîte de renvois, coffret à serrure).
Origine : au sol, au centre du massif. L'avant (coffret) regarde -Y."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('arbre_a_soupapes', 'structure')
g = np.random.default_rng(417)

def radial(a): a = math.radians(a); return V3((math.cos(a), math.sin(a), 0))
def P(a, r, z, t=0.): u = radial(a); return u*r + UZ.cross(u)*t + UZ*z
def sm(x): x = min(max(x, 0.), 1.); return x*x*(3-2*x)

def anneau(L, c, axe, R, r, mat, n=10, m=4):
    """tore léger (maillon, poignée, joint)"""
    c, axe = V3(c), V3(axe).normalized(); a = axe.orthogonal().normalized(); b = axe.cross(a)
    L.tube([c+(a*math.cos(t)+b*math.sin(t))*R for t in np.arange(n)*2*np.pi/n], r, mat, m, True)

# ================================================================= 1. massif : briques posées une à une
M = Lot('Massif')
def assises(x0, x1, y0, y1, z0, n, hb=6.0, L0=21.0, recul=0.0):
    for k in range(n):
        z = z0+k*(hb+.8); d = recul*k
        for axe, (a0, a1, f0, f1) in enumerate(((x0+d, x1-d, y0+d, y1-d), (y0+d, y1-d, x0+d, x1-d))):
            for face, f in enumerate((f0, f1)):
                p = a0 + (10.5 if (k+axe) % 2 else 0)
                if (k+axe) % 2: brique(axe, face, a0, a0+9.7, f, z, hb)
                while p < a1-2:
                    q = min(p+L0, a1); brique(axe, face, p, q-.8, f, z, hb); p = q
def brique(axe, face, a, b, f, z, hb):
    j = g.uniform(-.35, .35); e = 9.0
    r = g.random(); mat = 'refractaire' if r < .07 else ('brique', float(round(g.uniform(0, .5), 1))) if z < 20 else 'brique'
    u0, u1 = (f+j, f+e) if face == 0 else (f-e, f-j)
    if axe == 0: M.boite(a, b, u0, u1, z, z+hb, mat)
    else: M.boite(u0, u1, a+(9 if a == 0 else 0), b, z, z+hb, mat)
# socle bas, large et déporté ; dé de fondation en retrait ; talon de l'ancien robinet à droite
assises(-47, 47, -37, 43, 0, 3)
M.boite(-41, 41, -31, 37, 0, 19.6, 'beton', '-z')
M.boite(-48.5, 48.5, -38.5, 44.5, 20, 23.5, 'pierre')
assises(-31, 31, -25, 35, 23.5, 4, recul=.5)
M.boite(-23, 23, -17, 27, 23.5, 50.6, 'beton')
M.boite(-33, 33, -27, 37, 50.7, 58, 'pierre')
M.col(-48.5, 48.5, -38.5, 44.5, 0, 23.5); M.col(-33, 33, -27, 37, 23.5, 58)
# bride de pied en fonte, quatre ancrages à tête carrée, cale de fer sous un angle
M.boite(-23, 23, -18, 26, 57.6, 62, 'fonte')
for sx in (-19, 19):
    for sy in (-14, 22):
        M.rev([(2.4, 61.5), (2.2, 63)], (sx, sy, 0), UZ, 'fer_noir', 8); M.rev([(1.2, 62.5), (1.2, 68)], (sx, sy, 0), UZ, 'acier', 6); M.boite(sx-1.9, sx+1.9, sy-1.9, sy+1.9, 63, 65.6, 'tole_rouillee' if sx > 0 else 'fer_noir')
M.boite(17, 27, -20, -13, 57.4, 59, 'tole_rouillee')
# cornière d'arête cassée et agrafes : le coin que les gabarits heurtent
M.boite(-49.6, -44, -39.6, -38.4, 0, 24, 'fer_noir', '-z'); M.boite(-49.6, -48.4, -39.6, -34, 0, 24, 'fer_noir', '-z')
M.rivets([(-46.5, -39.6, z) for z in (5, 19)], (0, -1, 0), 1.1, 'bronze')
M.fin()

# ================================================================= 2. ballon collecteur et arrivées
C = Lot('Collecteur'); c0 = V3((0, 4, 0))
C.rev([(17, 62), (19.5, 63), (19.5, 66), (16.5, 67), (18, 72), (18, 100), (16.5, 106), (13, 111), (11.5, 113), (11.5, 118)], c0, UZ, 'fonte', 20, False)
for z in (74, 98):
    C.rev([(17.8, z-2), (19.2, z-1), (19.2, z+1), (17.8, z+2)], c0, UZ, 'fer_noir', 20, False)
    for a in np.arange(11)*360/11+6: C.rivets([c0+P(a, 19.2, z)], radial(a), .75, 'bronze')
for z in np.linspace(77, 95, 5): C.rivets([c0+P(48, 18, z), c0+P(56, 18, z)], radial(52), .7, 'bronze')
C.fin()
def capillaire(pts, nom, mat='cuivre', gaine=None):
    T = Lot(nom); Q = coudes(pts, 7.0); T.tube(Q, 2.0, mat, 8)
    for p in (V3(pts[0]),): T.rev([(4.6, 0), (4.4, 1.6), (2.6, 2.4)], p, UZ, 'fonte', 10, False)
    if gaine: T.tube(Q[gaine[0]:gaine[1]], 3.4, 'laine_laitier', 9, bouts=True); [anneau(T, Q[i], Q[i+1]-Q[i], 3.4, .45, 'fer_noir', 9) for i in range(gaine[0]+1, gaine[1]-1, 2)]
    T.fin()
capillaire([(-41, 8, 23), (-41, 8, 88), (-16, 6, 88)], 'Capillaire_g')
capillaire([(10, 41, 23), (10, 41, 82), (5, 20, 82)], 'Capillaire_ar', 'cuivre')
capillaire([(-26, 41, 23), (-26, 41, 72), (-26, 20, 72), (-12, 12, 72)], 'Capillaire_pirate', 'acier')
for p, d, n, nom in (((-41, 8, 48), (0, 0, 1), (0, -1, 0), 'r1'), ((10, 41, 52), (0, 0, 1), (1, 0, 0), 'r2')): robinet(p, d, n, 2.0) if nom == 'r1' else None
# manchon dépareillé sur l'arrivée pirate, collier de fortune boulonné
F = Lot('Fortune'); F.rev([(3.2, -5), (3.2, 5)], (-26, 41, 40), UZ, 'tole_rouillee', 8); F.boite(-31, -29, 39.6, 42.4, 37, 43, 'fer_noir'); F.boulon((-31, 41, 40), (-1, 0, 0), .9)
F.barreau((-26, 41, 62), (-22, 30, 58), 2.4, .8, 'fer_noir'); F.boite(-24, -20, 27, 33, 57, 59, 'fer_noir'); F.fin()

# ================================================================= 3. tronc riveté, couronnes (pivot : il vibre)
tronc = pivot('tronc', (0, 4, 114), axe=UZ)
BAS, HAUT = (-30, 90, 210), (30, 150, 270)
with pris(tronc):
    T = Lot('Tronc'); o = V3((0, 4, 0))
    T.rev([(16, 113), (16, 117), (12.6, 118), (12.6, 121)], o, UZ, 'fonte', 18)
    for z0, z1, m in ((118, 262, 'fer_noir'), (262, 402, 'acier'), (402, 506, 'fer_noir')): T.rev([(10, z0), (10, z1)], o, UZ, m, 18, False)
    for z in (190, 262, 402):
        T.rev([(9.8, z-4), (10.9, z-3), (10.9, z+3), (9.8, z+4)], o, UZ, 'tole' if z != 402 else 'tole_rouillee', 18, False)
        for a in np.arange(7)*360/7+11: T.rivets([o+P(a, 10.9, z-1.6), o+P(a+20, 10.9, z+1.6)], radial(a), .55, 'bronze')
    for a in (-104, 76):   # joints verticaux rivés au pas de 2 cm
        for z0, z1 in ((122, 186), (195, 257), (268, 321), (340, 397), (408, 461)):
            T.rivets([o+P(a, 10, z) for z in np.arange(z0, z1, 4.6)], radial(a), .5, 'bronze', True)
    # couronnes : manchon à six pans de brides
    for z in (330, 470):
        T.rev([(10, z-12), (14, z-10), (14.6, z-8), (14.6, z+8), (14, z+10), (10, z+12)], o, UZ, 'fonte', 18, False)
        for a in np.arange(9)*40+15: T.boulon(o+P(a, 14.5, z), radial(a), .9)
    # tête : calotte de détente, évent coiffé
    T.rev([(10, 504), (15, 506), (15.6, 509), (12.5, 510), (12.8, 522), (11, 528), (7.5, 532), (3.6, 534), (3.2, 551)], o, UZ, 'fonte', 18, False)
    T.rev([(12.3, 514), (14, 515), (14, 517), (12.3, 518)], o, UZ, 'laiton_mat', 18, False)
    T.rev([(11, 546), (10.5, 548), (3, 556), (1, 557), (1.4, 558.6), (.3, 560)], o, UZ, 'cuivre', 14)
    for a in (30, 150, 270): T.barreau(o+P(a, 3, 544), o+P(a, 9, 548.5), 1.2, .5, 'fer_noir')
    # échelons du contrôleur, hors de portée des passants
    for i, z in enumerate(np.arange(238, 456, 27)):
        if abs(z-330) < 14: z += 16
        T.tube([o+P(150, 9.6, z, -7), o+P(150, 18, z, -7), o+P(150, 18, z, 7), o+P(150, 9.6, z, 7)], .9, 'acier_poli' if i % 3 == 0 else 'fer_noir', 5)
    T.fin()
    # coulures blanches de tartre sous les couronnes
    K = Lot('Coulures')
    for z, A in ((318, BAS), (458, HAUT)):
        for a in A:
            for d, L_ in ((-9, g.uniform(20, 55)), (-2, g.uniform(40, 95)), (7, g.uniform(12, 40))):
                zs = z; K.add('porcelaine', [o+P(a+d-3.5, 10.16, zs), o+P(a+d+3.5, 10.16, zs), o+P(a+d+1, 10.16, zs-L_*.6), o+P(a+d, 10.16, zs-L_), o+P(a+d-1.4, 10.16, zs-L_*.55)], [(0, 4, 3, 2, 1)])
    K.fin()

# ================================================================= 4. branches, soupapes, leviers, tringles
leviers, tringles, jets = [], [], []
AGES = ['fonte', 'tole_rouillee', 'acier_poli', 'fer_noir', 'laiton_mat', 'tole_rouillee']
def branche(i, a, z):
    o = V3((0, 4, 0)); u = radial(a); t = UZ.cross(u); Q = lambda r, zz, tt=0.: o+P(a, r, zz, tt)
    age = AGES[i]
    with pris(tronc):
        B = Lot(f'Branche_{i+1}')
        # bride à six vis : l'âge des prises
        B.rev([(5.6, 0), (5.6, 2.2), (3.4, 3.2), (3.0, 6)], Q(13.6, z), u, age, 14)
        for k in np.arange(5)*72+17*i: B.boulon(Q(15.8, z)+t*4.2*math.cos(math.radians(k))+UZ*4.2*math.sin(math.radians(k)), u, .65, 'acier_poli' if age == 'acier_poli' else 'fer_noir')
        B.tube(coudes([Q(14, z), Q(38, z+1.2), Q(52, z+14), Q(58, z+19), Q(58, z+27)], 6.0), 2.0, 'acier' if i != 4 else 'cuivre', 7)
        B.barreau(Q(13, z-9), Q(34, z-.6), 2.4, 1.0, 'fer_noir', haut=t)          # jambe de force contre le recul
        B.rev([(2.8, -1.4), (2.8, 1.4)], Q(34, z+1), u, 'fer_noir', 9)
        # corps de soupape en bronze, chapeau de clapet, bec d'échappement coudé
        B.rev([(2.4, 0), (3.6, 1), (3.6, 2.4), (2.9, 3), (4.4, 5), (4.6, 7.5), (3.6, 10), (4.0, 11), (1.6, 14)], Q(58, z+25), UZ, 'bronze', 10)
        B.tube(coudes([Q(58, z+32), Q(66, z+32.5), Q(66, z+46)], 3.5), 2.0, 'bronze', 7)
        B.rev([(2.0, 0), (2.9, .3), (2.9, 2), (2.2, 2.2), (2.0, 1)], Q(66, z+45), UZ, 'laiton', 10, False); B.rev([(.1, .8), (1.9, .8)], Q(66, z+45), UZ, 'trou', 10, False)
        # chapeau de cuivre Ø 15 sur trois pattes, neige fondante au sommet
        for k in (a+60, a+180, a+300):
            B.tube([Q(66, z+44)+radial(k)*2.6, Q(66, z+49)+radial(k)*5.2, Q(66, z+51.4)+radial(k)*5.6], .35, 'fer_noir', 4)
        B.rev([(7.5, 0), (7.6, .7), (6.2, 1.6), (2.4, 4.6), (.8, 5.2), (.2, 6.8)], Q(66, z+51), UZ, 'cuivre', 12)
        # chape du levier : deux joues et goupille
        for s in (-1, 1): B.boite(-1.4, 1.4, -.45, .45, 0, 7.4, 'laiton', T=base3(Q(58, z+35.5, -4)+u*s*1.3, t, UZ))
        B.barreau(Q(58, z+36, -4), Q(58, z+36), 2.2, 1.2, 'bronze')
        # support d'équerre sous la branche
        B.barreau(Q(50, z+12), Q(55, z+8, 8), 1.6, .6, 'fer_noir', haut=u)
        B.fin()
    piv = pivot(f'levier_{i+1}', Q(58, z+41, -4), tronc, u)
    with pris(piv):
        L = Lot(f'Levier_{i+1}')
        L.barreau(Q(58, z+41, -5.6), Q(58, z+41, 26), 1.8, 1.1, 'acier_poli' if i == 0 else 'acier')
        L.rev([(.8, -2.4), (.8, 2.4), (.4, 2.8)], Q(58, z+41, -4), u, 'acier_poli', 8)
        L.cyl(Q(58, z+39.2), Q(58, z+41), 1.0, 'acier_poli', 8)
        for j, tt in enumerate((22.0,) if i != 4 else (22.0, 15.2, 9.5)):     # la branche « Trois-Poids »
            c = Q(58, z+36.0, tt); r = 3.0 if j == 0 else 2.6
            L.rev([(r*math.sin(x), -r*math.cos(x)) for x in np.linspace(.1, math.pi-.1, 6)], c, UZ, 'fonte' if j != 2 else 'tole_rouillee', 8)
            L.tube([c+UZ*r*.9, Q(58, z+40.6, tt)], .5, 'fer_noir', 5); anneau(L, Q(58, z+41, tt), t, 1.4, .3, 'fer_noir', 6, 3)
        # fil et plombs de la compagnie
        L.tube([Q(58, z+40.4, 24), Q(56.6, z+34, 24.6), Q(57.4, z+29, 23)], .14, 'acier_poli', 4)
        for k in range(1+i % 3): L.rev([(.95, -.4), (.95, .4)], Q(57.4, z+29+k*1.5, 23), u, 'zinc' if k else 'laiton_mat', 7)
        L.fin()
    leviers.append(piv)
    # tringle : descente sous le levier, renvoi vers le tronc, longue tige jusqu'à la boîte de renvois
    tp = pivot(f'tringle_{i+1}', Q(58, z+8, 8), tronc, UZ); tringles.append(tp)
    with pris(tp):
        R_ = Lot(f'Tringle_{i+1}')
        R_.tube([Q(58, z+41, 8), Q(57, z+8, 8)], .55, 'acier', 6); R_.tube([Q(57, z+8, 8), Q(19, z+8, 8)], .55, 'acier', 6)
        R_.tube([Q(19, z+8, 8), Q(19.4, 232, 8), Q(19.4, 224, 8)], .6, 'acier', 6)
        for p_ in (Q(58, z+41, 8), Q(57, z+8, 8), Q(19, z+8, 8)):
            anneau(R_, p_, u, .9, .4, 'laiton', 6, 3)
        R_.fin()
    with pris(tronc):
        G = Lot(f'Guides_{i+1}')
        for zz in (z+8, *([300] if i >= 3 else []), *([378] if i >= 3 else []), 262):
            if zz > z+8: continue
            G.barreau(Q(9.6, zz, 4), Q(19, zz, 8), 1.4, .6, 'fer_noir'); anneau(G, Q(19.2, zz, 8), UZ, 1.3, .45, 'bronze', 6, 3)
        G.fin()
    jets.append((Q(66, z+47), u))
    return Q

Qb = []
for i, a in enumerate(BAS): Qb.append(branche(i, a, 330))
for i, a in enumerate(HAUT): branche(i+3, a, 470)
with pris(tronc):
    # collier de réparation sur la branche à gauche (fissure au pied), boulons dépareillés
    Q = Qb[2]; X = Lot('Reparation'); X.rev([(3.0, 0), (3.0, 9)], Q(22, 330.4), radial(210), 'tole', 9); X.boite(-1, 1, -3, 3, 2, 6, 'tole', T=base3(Q(26, 334), radial(210), UZ))
    X.boulon(Q(24, 332.9), (0, 0, 1), .9, 'laiton'); X.boulon(Q(28, 333.0), (0, 0, 1), .8, 'fer_noir'); X.fin()

# ================================================================= 5. boîte de renvois, six tiges vers le coffret
with pris(tronc):
    N = Lot('Boite_renvois'); o = V3((0, 4, 0))
    N.rev([(10, 209), (23, 212), (24, 213.5), (24, 225), (22.5, 226.5), (10, 228)], o, UZ, 'tole', 20, False)
    N.rev([(23.6, 218), (24.6, 219), (23.6, 220)], o, UZ, 'laiton_mat', 20, False)
    for a in np.arange(10)*36+9: N.boulon(o+P(a, 24, 215.5), radial(a), .8)
    N.boite(-8, 8, -1.2, .6, -4, 4, 'laiton', T=base3(o+P(-90, 24, 219), V3((1, 0, 0)), UZ))
    for k in range(3): N.boite(-6.5+k*5, -3.5+k*5, -1.5, -1.0, -2.6, 2.6, 'trou', T=base3(o+P(-90, 24, 219), V3((1, 0, 0)), UZ))
    N.fin()
BOUTS = [V3((-12.5+5*i, -27.0, 176)) for i in range(6)]
S = Lot('Tiges_coffret')
for i, q in enumerate(BOUTS):
    a = V3((-13+5.2*i, -17.5, 212.6)); S.tube([a, a+V3((0, -1.5, -10)), q+UZ*8, q], .55, 'acier', 6)
    S.rev([(1.5, 0), (1.5, 2), (.9, 3.4)], q, UZ, 'laiton', 8); anneau(S, a+UZ*-2, UZ, .9, .35, 'laiton', 8, 4)
S.barreau((-15.5, -20.4, 196), (15.5, -20.4, 196), 2.0, 1.6, 'fer_noir'); S.barreau((-6, -20, 196), (-4, -5.4, 196), 2.4, .8, 'fer_noir'); S.barreau((6, -20, 196), (4, -5.4, 196), 2.4, .8, 'fer_noir')
S.fin()

# ================================================================= 6. coffret du compteur
Y0, Y1 = -34.0, -15.0; K = Lot('Coffret')
K.boite(-20, 20, Y1-1.6, Y1, 110, 174, 'peinture_verte')
for x in (-20, 18.4): K.boite(x, x+1.6, Y0+1, Y1-1.6, 110, 174, 'peinture_verte')
K.boite(-18.4, 18.4, Y0+1, Y1-1.6, 110, 111.6, 'peinture_verte'); K.boite(-18.4, 18.4, Y0+1, Y1-1.6, 172.4, 174, 'peinture_verte')
# auvent de zinc, console sous le coffret, oreille de serrure
K.add('zinc', [(-23, Y0-4, 174.6), (23, Y0-4, 174.6), (23, Y1+1, 178.4), (-23, Y1+1, 178.4), (-23, Y0-4, 173.4), (23, Y0-4, 173.4), (23, Y1+1, 176), (-23, Y1+1, 176)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4)])
for x in (-15, 15):
    K.barreau((x, -30, 110), (x, -14, 92), 2.4, 1.4, 'fer_noir', haut=(1, 0, 0)); K.boite(x-2.4, x+2.4, -16, -12, 86, 118, 'fer_noir')
K.col(-21, 21, -38, -14, 108, 178); K.fin()
# façade percée : fenêtre des roues en bas, fond du cadran en haut
plaque('Porte_coffret', [rectangle(39, 63.6, 2.0), rectangle(22, 17, 2.5, -3.5, -11)], 1.0, base3(V3((0, Y0+.5, 142)), V3((1, 0, 0)), V3((0, -1, 0))), 'peinture_verte', .2)
D = Lot('Coffret_details', base3(V3((0, Y0, 142)), V3((1, 0, 0)), V3((0, -1, 0))))   # local : x, y vers le haut, z vers la rue
def cadre(x0, x1, y0, y1, w, mat):
    D.boite(x0, x1, y0, y0+w, 0, .7, mat); D.boite(x0, x1, y1-w, y1, 0, .7, mat); D.boite(x0, x0+w, y0+w, y1-w, 0, .7, mat); D.boite(x1-w, x1, y0+w, y1-w, 0, .7, mat)
cadre(-16, 9, -21, -1, 1.6, 'laiton')
for x in (-15.2, 8.2):
    for y in (-20.2, -1.8): D.boulon((x, y, .7), (0, 0, 1), .45, 'acier')
for y in (-24, 22): D.boite(-20.6, -18, y-3.6, y+3.6, -.2, 1.2, 'fer_noir'); D.cyl((-20.2, y-4, .6), (-20.2, y+4, .6), 1.0, 'acier_poli', 8)
D.boite(12.5, 17.5, -14, -4, 0, 1.0, 'laiton'); D.boite(14.4, 15.6, -10.5, -7, 1.0, 1.2, 'trou'); D.rev([(1.5, 0), (1.3, .8)], (15, -12, 1), (0, 0, 1), 'laiton_mat', 8)
D.tube([(15, -13, 1.6), (17, -18, 2.4), (16, -21, 1.4)], .18, 'acier_poli', 4); D.rev([(1.3, -.4), (1.3, .4)], (16, -21.6, 1.4), (0, 0, 1), 'zinc', 7)
# rayures devant le chiffre des unités
for y, L_ in ((-6, 4), (-7.6, 6), (-9, 3)): D.add('porcelaine', [(10.2, y, .06), (10.2+L_*.5, y+2.2, .06), (10.2+L_*.5, y+2.34, .06)], [(0, 1, 2)])
D.fin()
# platine, roues : rochet de 100, pignon de 12 et roue de 120 (module 0,5, entraxe 33 mm)
nx = V3((0, -1, 0)); FA = base3(V3((-7.2, Y0+2.3, 131.5)), V3((1, 0, 0)), nx)
boite('Platine', (-3.5, Y0+5.0, 131), (24, .8, 20), 'peinture_noire', 0)
def denture(nom, contour, ep, Mx, mat):
    """disque denté léger : face avant et chant, sans dos (contre la platine)"""
    n = len(contour); V = [(x, y, z) for z in (-ep/2, ep/2) for x, y in contour]; F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))]
    o = maillage(nom, np.array(V), F, mat); o.matrix_world = Mx; return o
m = .05; FP = FA@Matrix.Translation((0, 0, -1.6)); VIT = .005         # six dents toutes les douze secondes de relève
B2, ph2 = engrener(FP, m, 12, 120, 0.0, 0.0)
def profil(z):
    p = []
    for i in range(z):
        c = 2*math.pi*i/z; q = math.pi/z
        for r_, d in ((m*z/2-1.16*m, -.75), (m*z/2+m, -.28), (m*z/2+m, .28), (m*z/2-1.16*m, .75)): p.append((r_*math.cos(c+d*q), r_*math.sin(c+d*q)))
    return p
for nom_, z_, Mx_, mat_, v_ in (('Report_12', 12, FP, 'acier', VIT), ('Report_120', 120, B2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', -VIT*.1)):
    o_ = denture(nom_, profil(z_), .45, Mx_, mat_); ENGRENAGES.append(dict(o=o_, m=m, z=z_, ep=.45, tours=v_, M=Mx_.copy())); piv_ = rotor(o_, v_)
    with pris(piv_):
        if z_ > 100:
            for k_ in range(5): barre('Ajour', Mx_@V3((1.6*math.cos(k_*1.2566), 1.6*math.sin(k_*1.2566), .1)), Mx_@V3((1.6*math.cos(k_*1.2566), 1.6*math.sin(k_*1.2566), .3)), .62, 'trou', n=8)
    barre('Arbre', Mx_@V3((0, 0, -1.2)), Mx_@V3((0, 0, .6)), .16 if z_ < 20 else .4, 'acier_poli')
dents = [((2.5+(.24 if k % 2 else 0))*math.cos(2*math.pi*(k//2+(0, .04)[k % 2])/100), (2.5+(.24 if k % 2 else 0))*math.sin(2*math.pi*(k//2+(0, .04)[k % 2])/100)) for k in range(200)]
o_ = denture('Rochet_100', dents, .45, FA@Matrix.Translation((0, 0, .1)), 'laiton')
rochet = rotor(o_, VIT)
with pris(rochet):
    tour('Moyeu_rochet', [(.9, 0), (.9, .7), (.45, 1.0), (0, 1.1)], FA@Matrix.Translation((0, 0, .2)), 'acier', 10)
    for k_ in range(4): barre('Ajour_r', FA@V3((1.55*math.cos(k_*1.5708), 1.55*math.sin(k_*1.5708), .2)), FA@V3((1.55*math.cos(k_*1.5708), 1.55*math.sin(k_*1.5708), .36)), .42, 'trou', n=8)
for x, z in ((-13, 123.5), (6, 123.5), (-13, 138.5), (6, 138.5)): barre('Entretoise', (x, Y0+5, z), (x, Y1-1.2, z), .6, 'acier')
barre('Axe_rochet', FA@V3((0, 0, -3)), FA@V3((0, 0, .8)), .42, 'acier_poli')
ax2 = V3((-4.0, Y0+2.1, 138.2)); cliquet = pivot('cliquet', ax2, axe=nx)
with pris(cliquet):
    a_ = FA.translation+V3((1.0, 0, 2.55)); barre('Cliquet', ax2+V3((0, 0, 0)), V3((a_.x, Y0+2.1, a_.z)), .4, 'acier'); tour('Axe_cliquet', [(.8, -.5), (.8, .5), (0, .7)], repere(ax2, nx), 'laiton', 10)
tuyau('Ressort_cliquet', [(-4, Y0+2.1, 138.6), (-1.5, Y0+2.1, 140), (-3.5, Y0+4.6, 141.4)], .16, 'acier_poli', n=4)
# barre de commande des six tiges, qui pousse le cliquet
tuyau('Bielle_cliquet', [(-4, Y0+2.4, 139), (-4, Y0+6, 150), (-4, -24, 172)], .35, 'acier', n=5)
boite('Palonnier', (0, -24.5, 171.6), (30, 3, 1.8), 'acier', .2)
# vitre posée sur la fenêtre, et cadran émaillé des levées
# grille de laiton devant les roues : la glace a été cassée, la compagnie a posé des barreaux
for x in (-11.5, -1.0, 4.0): barre('Barreau_glace', (x, Y0-.35, 122.5), (x, Y0-.35, 139.5), .28, 'laiton', n=6)
cadran(repere(V3((0, Y0+.4, 156)), nx), 10.5, 1000, 900, 417, divisions=50)
plaque_id((-.5, Y0+.02, 169.4), nx, [('LEVÉES', 2.0)], 16, 3.6)
plaque_id((-3.5, Y0+.02, 115.6), nx, [('1 LEVÉE : 4 TH', 2.1), ('PAYÉE LE 3', 1.6)], 27, 6.6, 'email_blanc')
plaque_id((10.5, Y0+.02, 142.6), nx, [('4-2217', 1.3)], 9, 2.6)

# lanterne à filament sous bras, qui éclaire le cadran la nuit
B_ = Lot('Bras_lampe'); B_.tube(coudes([(18, -16, 178), (27, -18, 192), (27, -36, 194), (16, -40, 192)], 5), .9, 'fer_noir', 6); B_.boite(16, 22, -18, -13, 172, 180, 'fer_noir')
B_.rev([(7.2, 0), (6.6, 1.4), (2.6, 4.6), (1.6, 6), (1.6, 8)], (16, -40, 185), UZ, 'peinture_verte', 14, False); B_.fin()
tour('Douille', [(.5, -1.9), (1.45, -1.7), (1.45, .4), (.5, .6)], repere(V3((16, -40, 191)), UZ), 'laiton_mat', 8)
lampe_ampoule((16, -40, 191), (0, 0, -1), r=1.7, cage=False, puissance=45, portee=6.0)

# ================================================================= 7. grande plaque de consigne, manomètre, fabricant
A = Lot('Potence_plaque'); CP = V3((-44, -17, 150))
A.boite(-73, -15, -17, -15.6, 131.5, 168.5, 'fonte')
for z in (136, 164):
    A.barreau((-15, -15, z), (-16, -2, z), 2.0, 1.0, 'fer_noir'); A.barreau((-16, -2, z), (-9, 3, z), 2.0, 1.0, 'fer_noir')
for x in (-71, -17):
    for z in (133.6, 166.4): A.boulon((x, -17, z), (0, -1, 0), .8, 'laiton')
A.barreau((-60, -16, 132), (-17, -3, 100), 2.0, 1.0, 'fer_noir', haut=(0, 0, 1))
A.col(-73, -15, -18, -14, 130, 170); A.fin()
boite('Email_consigne', (-44, -17.2, 150), (55, .6, 34), 'email_blanc', .1)
panneau('cons_soupape', (-44, -17.6, 150), (0, -1, 0), 54)
ma = V3((-16, -11, 240))
tuyau('Siphon', [(-7, 0, 222), (-13, -6, 219), (-16, -9, 222), (-17, -11, 228), (-16, -11.2, 233.8)], .8, 'cuivre', n=6)
nm = V3((-.35, -1, 0)).normalized(); tour('Fond_mano', [(.1, -.6), (7.5, -.2), (7.5, .2), (.1, .2)], repere(ma, nm), 'laiton', 14)
cadran(repere(ma, nm), 7.0, 6, 4.5, 3.6, divisions=30, animer=(.07, 1.7))
B2 = Lot('Robinet_mano'); B2.rev([(1.5, -1.6), (1.6, 1.6)], (-13, -6, 219), (-1, -1, -.4), 'laiton', 8); B2.tube([(-13, -6, 219), (-11, -9.5, 219)], .5, 'laiton', 6); B2.boite(-12.4, -9.6, -10.4, -9.6, 217.6, 220.4, 'peinture_rouge'); B2.fin()
with pris(tronc):
    plaque_id((0, -6.02, 246), (0, -1, 0), [('FONDERIE', 1.7), ('4-0071', 1.4)], 11, 9, 'laiton')
    tour('Affiche_ronde', [(.1, 0), (6, 0), (6.4, .3), (6.4, .7), (.1, .9)], repere(V3((0, 4, 0))+P(-132, 9.7, 292), radial(-132)), 'email_bleu', 14)
    AF = Lot('Vis_affiche'); [AF.boulon(V3((0, 4, 0))+P(-132, 10.4, 292, q), radial(-132), .5, 'laiton') for q in (-4.4, 4.4)]; AF.fin()

# ================================================================= 8. pot de purge, évacuation, auréole et glace
R_ = Lot('Pot_purge'); po = V3((36, -16, 0))
R_.rev([(9, 23.5), (13, 25), (13.6, 27), (12, 28.5), (12.5, 30), (12.5, 44), (13.8, 45), (13.8, 47.5), (10, 49), (6, 52), (2.4, 53), (2.4, 56)], po, UZ, 'fonte', 18)
for a in np.arange(8)*45+10: R_.boulon(po+P(a, 12.4, 46.6)+UZ*.8, UZ, .9)
R_.rev([(12.6, 34), (13.2, 35), (13.2, 37), (12.6, 38)], po, UZ, 'cuivre', 18, False)
R_.tube(coudes([(17, -2, 80), (30, -6, 80), (36, -16, 76), (36, -16, 55)], 5), 2.2, 'cuivre', 8)
R_.tube(coudes([po+V3((10, -5, 30)), (50, -24, 30), (50, -24, 6), (50, -34, 4)], 4), 1.25, 'cuivre', 8)
R_.rev([(1.9, -1), (1.9, 1)], (50, -34, 4), (0, -1, 0), 'laiton', 8)
R_.boite(48, 52, -27, -23, 0, 1.4, 'fer_noir'); R_.tube([(50, -24.0, 1), (50, -24, 8)], .5, 'fer_noir', 5)
R_.col(22, 50, -30, -2, 23.5, 56); R_.fin()
robinet((36, -16, 66), (0, 0, 1), (1, -.4, 0), 2.2)
# niveau à verre du pot
tuyau('Niveau', [(44, -25.5, 31), (44, -25.5, 43)], .9, 'verre', lisse=False, n=7)
for z in (31, 43): barre('Prise_niveau', (44, -25.6, z), (41, -22, z), .8, 'laiton')
def flaque(nom, cx, cy, rx, ry, z, mat, graine):
    h = np.random.default_rng(graine); n = 26; V = [(cx, cy, z+.25)]+[(cx+rx*math.cos(t)*k, cy+ry*math.sin(t)*k, z) for t, k in zip(np.arange(n)*2*np.pi/n, h.uniform(.7, 1.0, n))]
    V = [(min(max(x, -74), 74), min(max(y, -74), 74), zz) for x, y, zz in V]
    maillage(nom, np.array(V), [(0, 1+i, 1+(i+1) % n) for i in range(n)], mat)
flaque('Aureole_verte', 50, -46, 23, 24, .15, 'peinture_verte', 3); flaque('Glace', 51, -50, 16, 17, .5, 'verre', 5); flaque('Glace_blanche', 54, -52, 6, 8, .55, 'porcelaine', 9)
# stalactite sous le bec
for x, y, L_ in ((50, -35.6, 3.2), (48.8, -34.4, 1.8)): tour('Glacon', [(0, -L_), (.45, -L_*.4), (.6, 0)], repere(V3((x, y, 3.2+0)), UZ), 'verre', 6)

# ================================================================= 9. haubans à ridoirs : l'effort descend au massif
H = Lot('Haubans'); o = V3((0, 4, 0))
for a, q in ((45, (29, 33, 58)), (135, (-29, 33, 58)), (222, (-29, -23, 58)), (318, (29, -23, 58))):
    h = o+P(a, 11, 276); q = V3(q); mi = q.lerp(h, .2); d = (h-q).normalized()
    H.tube([q+UZ*2, h], .7, 'acier', 6); H.cyl(mi-d*7, mi+d*7, 1.6, 'laiton_mat', 6); H.cyl(mi-d*8, mi-d*6, 2.0, 'fer_noir', 6); H.cyl(mi+d*6, mi+d*8, 2.0, 'fer_noir', 6)
    anneau(H, q+UZ*2.4, (1, 0, 0), 1.9, .7, 'fer_noir', 10, 5); H.boite(q.x-3, q.x+3, q.y-3, q.y+3, 57.8, 59.4, 'fonte')
    H.boulon((q.x+1.8, q.y+1.8, 59.4), (0, 0, 1), .8)
H.rev([(10, 271), (12, 273), (12, 279), (10, 281)], o, UZ, 'fer_noir', 16, False); H.fin()

# ================================================================= 10. chaînette d'essai, neige, suie, pendeloques
chp = pivot('chainette', (0, 0, 0), tronc)
Q = Qb[0]; haut_ch = Q(58, 370.4, 14)
with pris(chp):
    E = Lot('Chainette'); z = haut_ch.z; k = 0
    while z > 186:
        E.tube([V3((haut_ch.x, haut_ch.y, z))+V3(((math.cos(t)*1.3) if k % 2 else 0, 0 if k % 2 else (math.cos(t)*1.3), math.sin(t)*3.0-2.5)) for t in np.arange(6)*np.pi/3], .38, 'acier' if z > 215 else 'acier_poli', 3, True)
        z -= 4.9; k += 1
    anneau(E, (haut_ch.x, haut_ch.y, z-5.5), (0, 1, 0), 5.5, .9, 'laiton', 14, 5)
    E.rev([(2.2, -1.4), (2.2, 1.4)], (haut_ch.x, haut_ch.y, z-11.6), (0, 0, 1), 'zinc', 8); E.fin()
POIGNEE = V3((haut_ch.x, haut_ch.y, z-5.5))
# neige sale sur les ressauts, là où la buée ne la fond pas
depot(-48, -10, 24, 44, 23.4, 4.0, 'neige', 2); depot(16, 48, 8, 44, 23.4, 5.0, 'neige', 4); depot(-46, -26, -38, -20, 23.4, 2.4, 'neige', 6); depot(-32, -20, 8, 36, 58, 2.6, 'neige', 8)
# clés et bidon d'huile du contrôleur, plombs coupés au pied
O = Lot('Burette'); O.rev([(4.5, 0), (4.8, 1), (4.8, 9), (2, 12), (1, 13)], (-38, -30, 23.5), UZ, 'fer_blanc', 12); O.tube([(-38, -30, 35), (-34, -32, 40), (-30, -33, 40.5)], .35, 'laiton', 5); anneau(O, (-42.4, -28, 30), (.5, 1, 0), 3.2, .5, 'fer_blanc', 10, 4)
for x, y in ((-20, -33), (-16, -35.5), (-23, -36)): O.rev([(1.1, 23.5), (.9, 24.2)], (x, y, 0), UZ, 'zinc', 7)
O.tube([(-12, -34, 24), (-2, -35, 24)], .6, 'acier', 6); anneau(O, (.4, -35.2, 24.1), (0, 0, 1), 2.2, .7, 'acier', 10, 4); O.fin()

# ================================================================= 11. collisions, émetteurs, lampes, ancres
boite_col((0, 4, 340), (22, 22, 440)); boite_col((0, -4, 92), (40, 40, 70))
for k, (p, u) in enumerate(jets):
    vapeur(p, (u*.22+UZ).normalized(), debit=1.3, taille=.14, vitesse=4.0, rythme=(.033, .041, .029, .05, .037, .045)[k], parent=tronc)
vapeur((36, -16, 57), (0, 0, 1), debit=.3, taille=.08, vitesse=.6, rythme=.4)
vapeur((50, -35.6, 3.4), (0, 0, -1), debit=.4, taille=.03, vitesse=.8, genre='goutte', rythme=.5)
vapeur(Qb[2](16, 334), radial(210)+UZ*.4, debit=.25, taille=.05, vitesse=.8, parent=tronc)

for r, (x, y) in enumerate(((0, -88), (-82, -52), (-90, 34), (84, 34))):
    ancre('file', (x, y, 0), V3((-x, -y, 0)).normalized(), rang=r)
ancre('interaction', POIGNEE, (0, -1, 0), action='lester')
ancre('interaction', (0, -40, 140), (0, -1, 0), action='lire_compteur')
ancre('accroche', (24, -38, 194), (0, -1, 0), sorte='lanterne')
ancre('prise_vapeur', (-41, 8, 48), (-1, 0, 0))

# ================================================================= 12. cycles
def poser(l, vib=(0.0, 0.0)):
    for i in range(6):
        tourner(leviers[i], z=l[i]*6.0); placer(tringles[i], dz=l[i]*.85)
    placer(chp, dz=l[0]*1.9); tourner(tronc, x=vib[0], y=vib[1])
def repos(t):
    poser([.07*max(0, math.sin(2*math.pi*(3*t+i*.29)))**2+.03*math.sin(2*math.pi*(7*t+i*.17)) for i in range(6)])
    tourner(cliquet)
def travail(t):
    l = []
    for k in range(6):
        i = (0, 3, 1, 4, 2, 5)[k]; u = (t-k/6) % 1.0; v = sm(u/.012)*(1-sm((u-.12)/.02)) if u < .5 else 0
        rb = .18*math.sin((u-.14)*260)*math.exp(-(u-.14)*40) if .14 < u < .3 else 0
        l.append((i, v+rb))
    L_ = [0]*6
    for i, v in l: L_[i] = v
    poser(L_); tourner(cliquet, z=5.0*max(L_))
def peur(t):
    l = [.85+.15*math.sin(2*math.pi*(5*t+i*.37)) for i in range(6)]
    poser(l, vib=(.32*math.sin(2*math.pi*17*t), .26*math.sin(2*math.pi*13*t+1)))
    tourner(cliquet, z=5.0*abs(math.sin(2*math.pi*6*t)))
cycle('repos', 4.0, repos); cycle('travail', 12.0, travail); cycle('peur', 3.0, peur)
exporter(dict(titre='Arbre à soupapes', resume='Collecteur de décharge des Presses : six soupapes, un compteur, la chaleur déjà payée', fiche='docs/bestiaire/flore-mecanique/arbre-a-soupapes.md', metier='décharge du réseau'), taille=(150, 150, 560), tolerer=('Graduation', 'Filament'))
