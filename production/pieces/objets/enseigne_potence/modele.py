# Enseigne en potence d'un ajusteur (VIL-ARCHI-SIGN-03) : deux panneaux dos à dos, pendus par deux chaînes à un palonnier
# qui tourne, et dessous la pièce morte du métier : une pince à quatre doigts, louée à la Fonderie.
# Énergie : la vapeur de la façade, ouverte au robinet le matin (vanne fermée = enseigne arrêtée = boutique fermée).
# Transformation : un jet sur une turbine à huit godets (0,9 tr/s), deux étages 12:36, module 2 mm, entraxe 48 mm.
# Mouvement : la broche tourne à 0,1 tr/s ; les deux faces passent devant la rue. Chaleur perdue : tube d'échappement et goutte.
# Entretien : graisseurs sur la broche et la turbine, roues à découvert, ridoirs pour retendre la potence.
# Repère : platine contre le mur en y = 0, l'enseigne avance vers -Y ; z = 0 au bout des doigts.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('enseigne_potence', 'objet')

def use(o, suie=None, huile=None):
    if suie is not None: o['suie'] = suie
    if huile is not None: o['huile'] = huile
    return o
def bar(nom, a, b, r, mat, n=6): return barre(nom, a, b, r, mat, 0, n=n)
def plat(nom, pts, larg, ep, mat, ferme=False):          # fer plat forgé suivant un tracé du plan YZ
    return balayage(nom, pts, [(-larg/2, -ep/2), (larg/2, -ep/2), (larg/2, ep/2), (-larg/2, ep/2)], mat, haut=UX, ferme=ferme)
def bloc(nom, c, d, mat):                           # pavé à arêtes vives : douze triangles
    return maillage(nom, [V3(c)+V3((x*d[0], y*d[1], z*d[2]))/2 for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)],
        [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=25)
def tete(p, n, r=.6, mat='acier'):                  # tête carrée en dix triangles
    Mx = repere(p, n, (p[1]*3+p[2]*7) % 1.5)
    V = [Mx@V3((q*math.cos(math.pi/2*i), q*math.sin(math.pi/2*i), h)) for q, h in ((r*1.2, -r*.35), (r*.95, r*.7)) for i in range(4)]
    maillage('Vis', V, [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)]+[(4, 5, 6, 7)], mat, lisse=25)
def tube(nom, pts, r, mat, n=5, bouts=False): return tuyau(nom, pts, r, mat, lisse=False, n=n, bouts=bouts)
def anneau(nom, c, e, f, a, b, r, mat, k=8, n=4):
    c = V3(c); return tube(nom, [c+e*(a*math.cos(t))+f*(b*math.sin(t)) for t in np.linspace(0, 2*math.pi, k+1)], r, mat, n)
def graisse(p, n, r=.5): tour('Graisseur', [(r*.6, -r*.6), (r*.6, r*.6), (r, r*1.1), (r*.7, r*2), (0, r*2.3)], repere(p, n), 'laiton', 6)
def denture(nom, m, z, ep, Mx, mat, trou, tours, bras=0):     # denture à quatre points par dent, inscrite au contrôle
    rp = m*z/2; rr = rp-1.16*m; ra = rp+m; p = []
    for i in range(z):
        c = 2*math.pi*i/z; g = math.pi/z
        p += [(rr, c-g*.64), (ra, c-g*.23), (ra, c+g*.23), (rr, c+g*.64)]
    L = [[(r*math.cos(a), r*math.sin(a)) for r, a in p], [(trou*math.cos(-a), trou*math.sin(-a)) for a in np.arange(8)*math.pi/4]]
    ro, ri = rr-1.6*m, max(trou*1.7, rp*.28)
    for i in range(bras):
        a0 = 2*math.pi*i/bras; a1 = a0+2*math.pi/bras; w = .07*rp+.25*m
        L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 3)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    o = plaque(nom, L, ep, Mx, mat, 0); r_ = rotor(o, tours); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return r_

YS = -50.0      # broche
ZB = 94.0       # axe du bras
YI, YT = YS-4.8, YS-9.6     # axe intermédiaire, axe de la turbine

# ====================== 1. PLATINE de fonte au mur, quatre scellements
def mur(y): return base3((0, y, 0), UX, -UY)
def lum(x, z0, z1, a=1.3): return [(x-a, z0+a), (x, z0), (x+a, z0+a), (x+a, z1-a), (x, z1), (x-a, z1-a)]
P = [(-4.2, 63), (4.2, 63), (5.9, 66), (5.9, 75), (3.8, 79), (3.8, 87), (5.9, 91), (5.9, 107.5), (3.6, 110), (-3.6, 110), (-5.9, 107.5), (-5.9, 91), (-3.8, 87), (-3.8, 79), (-5.9, 75), (-5.9, 66)]
use(plaque('Platine', [P, lum(-3.6, 95, 103, .8), lum(0, 79, 87, 1.2)], 1.3, mur(-.65), 'fonte', .3), .5)
for x, z, m in ((-4.1, 106.6, 'acier'), (4.1, 106.6, 'acier'), (-4.1, 67, 'acier'), (4.1, 67, 'laiton_mat')):
    tete((x, -1.3, z), -UY, .85 if m == 'acier' else .7, m)
for x, z, l in ((-4.1, 66, 5.), (4.3, 105.6, 7.)):      # coulures sous les scellements
    maillage('Coulure', [(x-.6, -1.31, z), (x+.6, -1.31, z), (x+.1, -1.3, z-l), (x-.2, -1.3, z-l*.7)], [(0, 3, 2, 1)], 'tole_rouillee')

# ====================== 2. POTENCE : bras, jambe de force, volutes, deux tirants à ridoir
use(boite('Bras', (0, -42.7, ZB), (2.8, 83.4, 3.2), 'fer_noir', .4), .3)
# crosse forgée au bout
use(plat('Crosse', [V3((0, -83.5, ZB+.6)), V3((0, -86.5, ZB+.8)), V3((0, -88.8, ZB-.6)), V3((0, -89.3, ZB-3.2)), V3((0, -87.8, ZB-5.2)), V3((0, -85.6, ZB-4.8)), V3((0, -85.0, ZB-3.0)), V3((0, -86.4, ZB-2.4))], 1.5, 1.2, 'fer_noir'), .3)
use(plat('Jambe', [V3((0, -.9, 67.5)), V3((0, -3.2, 69.8)), V3((0, -17.0, 90.6)), V3((0, -20.0, 92.8))], 2.2, 1.6, 'fer_noir'), .45)
def volute(yc, zc, R0, a0, sens, tours, nom):
    pts = []
    for i in range(int(tours*11)+1):
        t = i/(tours*11); a = a0+sens*2*math.pi*tours*t; r = R0*(1-.66*t)
        pts.append(V3((0, yc+r*math.cos(a), zc+r*math.sin(a))))
    use(plat(nom, pts, 1.4, .75, 'fer_noir'), .5)
    tete((.4, pts[-1].y, pts[-1].z), UX, .65, 'laiton_mat')
volute(-7.0, 86.4, 6.0, math.pi/2, -1, 1.7, 'Volute_haute')
volute(-3.9, 76.6, 2.9, math.pi, 1, 1.5, 'Volute_basse')
for p in ((-.6, 86.6, 0), (-7, 92.3, 1), (-3.9, 73.9, 2)):   # frettes qui lient les volutes au bâti
    y, z, k = p
    bloc('Frette', (0, y if k else -1.3, z), (2.2, 1.6 if k else 1.4, 1.2 if k else 1.8), 'bronze')
for s in (-1, 1):
    x = s*5.45; a = V3((x, -1.0, 107.2)); b = V3((x, -80.0, 95.0))
    use(bar('Tirant', a, b, .34, 'acier', 5), .4)
    bar('Chape_mur', (x, -.9, 107.2), (x, -3.6, 106.8), .75, 'fer_noir', 5)
    m0, m1 = a.lerp(b, .27), a.lerp(b, .36)                 # ridoir : deux écrous et une cage
    bar('Ridoir', m0, m1, .55, 'laiton_mat', 5)
    for t in (.27, .36):
        q = a.lerp(b, t); d = (b-a).normalized(); bar('Ecrou', q-d*.6, q+d*.6, .82, 'bronze', 5)
bar('Axe_tirants', (-6.0, -80, 94.8), (6.0, -80, 94.8), .75, 'acier_poli', 7)
for s in (-1, 1): tete((s*6.0, -80, 94.8), V3((s, 0, 0)), .65)
# réparation : le bras a fendu, deux éclisses boulonnées, d'une autre tôle, quatre vis dépareillées
for s in (-1, 1):
    use(bloc('Eclisse', (s*1.62, -27, ZB-.1), (.55, 11.5, 2.7), 'tole_rouillee'), .4)
    for i, y in enumerate((-31.3, -28.4, -25.4, -22.7)):
        tete((s*1.85, y, ZB+(.5 if i % 2 else -.6)), V3((s, 0, 0)), .55 if i != 2 else .75, 'laiton_mat' if i == 2 else 'acier')
tuyau('Cordon_soudure', [(0, -33.0+.0, ZB+1.55), (.5, -32.7, ZB+1.7), (-.5, -32.4, ZB+1.65), (.2, -32.1, ZB+1.6), (-.9, -31.9, ZB+1.55)], .28, 'acier', lisse=False, n=4)

# ====================== 3. MÉCANISME : broche, deux étages 12:36, turbine
use(tour('Boitard', [(0, -2.3), (1.75, -2.3), (2.0, -1.9), (2.0, 1.7), (2.5, 1.9), (2.5, 2.6), (1.2, 2.9), (0, 2.9)], repere((0, YS, ZB), UZ), 'bronze', 10), .2, .7)
graisse((1.9, YS, ZB), UX, .45)
M = .2
AT = base3((0, YT, 101.3), UX, UZ)
denture('Pignon_turbine', M, 12, 1.15, AT, 'acier', .45, .9)
AI, ph = engrener(AT, M, 12, 36, math.pi/2)
use(denture('Roue_intermediaire', M, 36, 1.0, AI@Matrix.Rotation(ph, 4, 'Z'), 'laiton', .55, -.3), None, .3)
AI2 = base3((0, YI, 98.9), UX, UZ)
denture('Pignon_intermediaire', M, 12, 1.15, AI2, 'acier', .55, -.3)
AS, ph2 = engrener(AI2, M, 12, 36, math.pi/2)
broche = denture('Roue_broche', M, 36, 1.0, AS@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', .9, .1, 4)
bar('Arbre_inter', (0, YI, 95.0), (0, YI, 103.6), .58, 'acier_poli', 7)
bar('Arbre_turbine', (0, YT, 95.0), (0, YT, 108.2), .48, 'acier_poli', 7)
for y in (YI, YT): tour('Crapaudine', [(1.5, 0), (1.3, 1.3), (.6, 1.4)], repere((0, y, ZB+1.4), UZ), 'bronze', 8)
# pont des paliers, sur deux colonnettes
bar('Colonnette', (0, -43.2, 95.0), (0, -43.2, 103.4), .7, 'fer_noir', 5)
bar('Colonnette', (0, -69.0, 95.0), (0, -69.0, 103.4), .7, 'fer_noir', 5)
use(plaque('Pont', [[(-1.5, -70.2), (1.5, -70.2), (1.5, -64.0), (.8, -61), (1.5, -57.6), (1.5, -48.4), (.9, -46), (1.5, -42), (-1.5, -42), (-.9, -46), (-1.5, -48.4), (-1.5, -57.6), (-.8, -61), (-1.5, -64.0)]], .9, base3((0, 0, 103.5), UX, UZ), 'fer_noir', .2), .3, .4)
for y in (YS, YI, YT):
    tour('Chapeau', [(1.05, 0), (.95, .55), (0, .7)], repere((0, y, 103.9), UZ), 'bronze', 6)
graisse((0, YS, 104.6), UZ, .45); 
# turbine : moyeu, huit godets de fer-blanc, capot ouvert côté rue
tr = rotor(tour('Moyeu_turbine', [(0, -.9), (1.1, -.9), (1.1, .9), (.5, 1.2), (0, 1.2)], repere((0, YT, 106.2), UZ), 'laiton', 8), .9)
with pris(tr):
    for i in range(8):
        a = i*math.pi/4; u = V3((math.cos(a), math.sin(a), 0)); v = V3((-u.y, u.x, 0)); c = V3((0, YT, 106.2))
        q = [c+u*.8-UZ*.8, c+u*3.7-UZ*1.0+v*.1, c+u*3.55-UZ*1.0+v*1.25, c+u*3.55+UZ*1.0+v*1.25, c+u*3.7+UZ*1.0+v*.1, c+u*.8+UZ*.8]
        maillage('Godet', q, [(0, 1, 4, 5), (1, 2, 3, 4), (5, 4, 1, 0), (4, 3, 2, 1)], 'fer_blanc', lisse=20)
def capot(a0, a1, R1, z0, z1, n=12):
    V = []; F = []
    for i, a in enumerate(np.linspace(a0, a1, n+1)):
        for r, z in ((R1, z0), (R1, z1), (R1-.35, z1), (R1-.35, z0)): V.append((r*math.cos(a), YT+r*math.sin(a), z))
    for i in range(n):
        b = i*4; F += [(b+k, b+4+k, b+4+(k+1) % 4, b+(k+1) % 4) for k in range(4)]
    F += [(0, 1, 2, 3), (n*4+3, n*4+2, n*4+1, n*4)]
    return maillage('Capot_turbine', V, F, 'tole', lisse=30)
use(capot(math.radians(-140), math.radians(40), 4.6, 104.0, 106.4, 9), .55)
use(plat('Ferrure_capot', [V3((0, -69.0, 103.8)), V3((0, -67.4, 104.4)), V3((0, -66.4, 105.2))], 1.0, .7, 'fer_noir'), .3)
for a in (-.5,): tete((4.6*math.cos(a), YT+4.6*math.sin(a), 105.4), V3((math.cos(a), math.sin(a), 0)), .3, 'cuivre')

# ====================== 4. VAPEUR : piquage au mur, robinet, buse, échappement
use(tube('Conduite', [(2.6, -.3, 90.0), (2.6, -4.0, 90.0), (2.55, -6.0, 90.6), (2.35, -8.8, 93.4), (2.3, -10.5, 94.0), (2.3, -66.6, 94.0), (2.6, -68.0, 95.0), (2.9, -68.0, 97.0), (3.4, -68.0, 104.8), (3.35, -67.2, 106.0), (3.2, -65.4, 106.2), (2.6, -64.4, 106.2)], .55, 'cuivre', 4), .2)
tour('Buse', [(.75, 0), (.6, 1.2), (.3, 1.8)], repere((2.95, -65.0, 106.2), (-.4, 1, 0)), 'laiton', 7)
tour('Bride_mur', [(1.8, 0), (1.8, .6), (.9, 1.0)], repere((2.6, -.9, 90.0), -UY), 'laiton_mat', 9)
for y in (-18, -38, -60, -75):
    if y > -67: bloc('Collier', (1.9, y, 94), (1.3, 1.1, 1.6), 'laiton_mat')
tour('Corps_vanne', [(.7, -1.8), (.9, -1.6), (.9, -1.0), (1.25, -.7), (1.25, .7), (.9, 1.0), (.9, 1.6), (.7, 1.8)], repere((2.3, -13.5, 94.0), UY), 'laiton', 8)
bar('Tige_vanne', (2.3, -13.5, 94.0), (5.2, -13.5, 94.0), .35, 'acier_poli', 5)
anneau('Volant', (5.0, -13.5, 94.0), UY, UZ, 2.3, 2.3, .38, 'peinture_rouge', 10, 4)
for d in (UY, UZ): bar('Rayon', V3((5.0, -13.5, 94.0))-d*2.3, V3((5.0, -13.5, 94.0))+d*2.3, .22, 'peinture_rouge', 4)
# échappement : du capot vers le bas, au-delà du palonnier
use(tube('Echappement', [(-1.2, -66.4, 104.6), (-2.0, -69.5, 104.7), (-2.3, -73.0, 104.3), (-2.3, -75.3, 102.8), (-2.3, -76.0, 100.5), (-2.3, -76.0, 90.0)], .65, 'cuivre', 5), .6)
bloc('Collier', (-1.7, -76.0, 94.2), (1.8, 1.6, 1.2), 'laiton_mat')
use(tour('Bec_echappement', [(.7, 0), (1.15, 1.6), (.85, 1.5)], repere((-2.3, -76.0, 90.4), -UZ), 'cuivre', 8), .8)
vapeur((-2.3, -76.0, 88.6), (0, -.2, -1), .25, .03, .35, 'vapeur', .8)
vapeur((-2.3, -76.3, 88.7), (0, 0, -1), .12, .01, .1, 'goutte', .2)
ancre('prise_vapeur', (2.6, -1.0, 90.0), (0, -1, 0))
ancre('interaction', (4.6, -13.5, 94.0), (1, 0, 0), action='ouvrir_enseigne')

# ====================== 5. CE QUI TOURNE : broche, palonnier, chaînes, panneaux, pince
def maillon(c, plan, mat='acier', r=.34, L=1.7, l=.95):
    c = V3(c); e = plan
    pts = [c+e*(l*math.cos(a))+UZ*(L*math.sin(a)) for a in np.linspace(0, 2*math.pi, 6)]
    return tube('Maillon', pts, r, mat, 3)
def chainette(y, z0, z1, rep=-1):
    n = max(2, int(round((z0-z1)/3.1))); pas = (z0-z1)/n
    for i in range(n+1):
        z = z0-pas*i; e = UY if i % 2 else UX
        if i == rep:                                       # maillon refait : fil de cuivre tortillé et ligaturé
            use(maillon((0, y, z), e, 'cuivre', .34, pas*.5+.3, .9), .2)
            tour('Ligature', [(.45, -.45), (.75, 0), (.45, .45)], repere((0, y, z), UZ), 'cuivre', 6)
        else: maillon((0, y, z), e, 'acier' if i % 3 else 'fer_noir', L=pas*.5+.2)
with pris(broche):
    use(bar('Broche', (0, YS, 85.6), (0, YS, 104.4), .95, 'acier_poli', 8), .1, .8)
    tour('Collerette', [(.8, 0), (2.4, .3), (2.4, 1.0), (.8, 1.4)], repere((0, YS, 89.6), UZ), 'laiton_mat', 10)
    use(plat('Palonnier', [V3((0, YS-23.6, 87.0)), V3((0, YS-18, 86.4)), V3((0, YS, 86.8)), V3((0, YS+18, 86.4)), V3((0, YS+23.6, 87.0))], 1.8, 1.7, 'fer_noir'), .3, .5)
    bar('Ecrou_broche', (0, YS, 84.6), (0, YS, 86.2), 1.6, 'acier', 6)
    for s in (-1, 1):
        y = YS+s*22.5
        bar('Axe_chaine', (-1.4, y, 86.7), (1.4, y, 86.7), .45, 'acier_poli', 4)
        chainette(y, 85.4, 73.4, rep=3 if s < 0 else -1)
        anneau('Piton', (0, y, 72.9), UY, UZ, .95, .95, .4, 'fer_noir', 7)
    # deux panneaux émaillés dos à dos, sur une âme de tôle, cadre de fer peint
    Z0, Z1 = 47.6, 71.6
    use(bloc('Ame', (0, YS, (Z0+Z1)/2), (1.2, 60.0, Z1-Z0), 'tole'), .45)
    for z in (Z0, Z1): use(bloc('Cadre_h', (0, YS, z), (2.6, 62.4, 1.9), 'peinture_rouge'), .4)
    for y in (YS-30.4, YS+30.4): use(bloc('Cadre_v', (0, y, (Z0+Z1)/2), (2.6, 1.9, Z1-Z0+1.9), 'peinture_rouge'), .4)
    for y in (-30.4, 30.4):                                # équerres d'angle et boules de bout
        for z in (Z0, Z1):
            for s in (-1, 1): tete((s*1.3, YS+y*.99, z), V3((s, 0, 0)), .55, 'laiton_mat')
        tour('Pommeau', [(.5, 0), (1.15, .9), (.5, 1.8), (0, 2.1)], repere((0, YS+y, Z1+.8), UZ), 'laiton', 8)
    for y in (-22.5, 22.5): bloc('Semelle_piton', (0, YS+y, Z1+1.0), (2.0, 4.2, .7), 'fer_noir')
    # champ émaillé crème (le texte du jeu se pose dessus), éclats au coin du choc, rustine rivetée sur le trou d'un crochet
    use(bloc('Champ', (0, YS, (Z0+Z1)/2), (1.36, 55.4, 22.4), 'peinture_creme'), .5)
    for s in (-1, 1):
        for y, z, k in ((YS-s*24.5, Z1-3.0, 1.0), (YS+s*25.5, Z0+3.2, .6)):
            maillage('Eclat', [(s*.70, y+a*k, z+b*k) for a, b in ((-2.6, -.3), (-.6, -1.6), (2.2, -.6), (1.3, .9), (.2, .5), (-1.1, 1.7))], [(0, 1, 2, 3, 4, 5) if s > 0 else (5, 4, 3, 2, 1, 0)], 'tole_rouillee', lisse=10)
    use(bloc('Rustine', (1.0, YS+24.6, Z0+3.4), (.75, 8.4, 6.0), 'tole_rouillee'), .4)
    for y, z in ((21.3, 1.3), (27.9, 1.6), (27.6, 5.4)): tete((1.42, YS+y, Z0+z), UX, .42, 'cuivre')
    # fronton forgé entre les chaînes
    plat('Fronton', [V3((0, YS+y, z)) for y, z in ((-17, 72.4), (-14, 75.6), (-9, 76.8), (-4, 75.0), (0, 79.0), (4, 75.0), (9, 76.8), (14, 75.6), (17, 72.4))], 1.0, .9, 'fer_noir')
    tour('Fleuron', [(.3, 0), (1.3, 1.1), (.5, 2.0), (0, 3.0)], repere((0, YS, 78.6), UZ), 'laiton', 8)
    # éclats du cadre : la rouille là où la perche de l'apprenti accroche (arête du bas, côté rue)
    for y, l in ((YS-23, 5.0), (YS-14.5, 2.0), (YS+27, 3.0)):
        for s in (-1, 1):
            maillage('Eclat', [(s*1.31, y, Z0-.6), (s*1.31, y+l, Z0-.3), (s*1.31, y+l*.7, Z0+.7), (s*1.31, y+l*.2, Z0+.45)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'tole_rouillee')
    use(bloc('Poli_perche', (0, YS-27.0, Z0-.75), (2.0, 4.0, .6), 'acier_poli'), 0)
    # ---- pièce morte : poignet d'ajusteur à quatre doigts, pendu par deux courtes chaînes
    for s in (-1, 1): chainette(YS+s*6.2, Z0-1.8, 41.6)
    use(bloc('Traverse_pince', (0, YS, 40.4), (3.6, 16.0, 2.2), 'fer_noir'), .4, .3)
    use(tour('Poignet', [(0, 28.2), (3.6, 28.2), (4.2, 29.4), (4.2, 30.6), (3.5, 31.0), (3.5, 36.4), (4.6, 37.0), (4.6, 39.0), (0, 39.6)], repere((0, YS, 0), UZ), 'laiton_mat', 10), .35, .6)
    for k in range(4):
        a = k*math.pi/2+.3; tete((3.9*math.cos(a), YS+3.9*math.sin(a), 39.2), UZ, .45)
    for s in (-1, 1):                                      # durites sectionnées
        use(tube('Durite', [(s*2.6, YS+s*2.0, 38.5), (s*3.1, YS+s*4.8, 37.8), (s*3.5, YS+s*6.7, 35.5), (s*3.4, YS+s*7.4, 32.5), (s*3.0, YS+s*6.4, 28.6)], .6, 'bitume', 4), .2, .9)
        tour('Raccord', [(.75, 0), (.75, 1.3), (.45, 1.6)], repere((s*3.0, YS+s*6.4, 28.9), (s*-.1, -s*.5, -1)), 'laiton', 6)
    use(boite('Paume', (0, YS, 25.2), (6.4, 11.4, 6.8), 'fer_noir', 1.0), .3, .7)
    for s in (-1, 1): tete((s*3.3, YS-s*3.2, 26.6), V3((s, 0, 0)), .7)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x = sx*1.9; A = V3((x, YS+sy*5.0, 23.6)); B = V3((x, YS+sy*12.0, 14.0)); C = V3((x, YS+sy*(9.4 if (sx, sy) != (1, 1) else 10.4), 6.0)); D = V3((x, YS+sy*(3.0 if (sx, sy) != (1, 1) else 6.0), .9 if (sx, sy) != (1, 1) else 3.4))
            for p, q, e, m in ((A, B, 2.3, 'acier'), (B, C, 2.0, 'acier')):
                use(plat('Phalange', [p, q], e, 1.7, m), .4, .4)
            use(plat('Ongle', [C, D], 1.5, 1.4, 'acier_poli' if (sx, sy) != (1, 1) else 'bronze'), .2)
            for p, r in ((A, 1.45), (B, 1.3), (C, 1.05)):
                bar('Axe_doigt', p-UX*1.35, p+UX*1.35, r, 'bronze', 4)
                if p is A: tete(p+UX*sx*1.35, UX*sx, r*.5)
    for sy in (-1, 1):                                     # vérin vidé et tringle de rappel
        bar('Verin', (0, YS+sy*2.0, 22.6), (0, YS+sy*5.6, 18.2), 1.0, 'laiton', 5)
        bar('Tige', (0, YS+sy*5.0, 19.0), (0, YS+sy*11.6, 14.2), .45, 'acier_poli', 5)
        bar('Entretoise', (-1.9, YS+sy*11.8, 14.1), (1.9, YS+sy*11.8, 14.1), .45, 'fer_noir', 5)
    # plaques : location (face +X) et numéro (face -X), plombées
    bloc('Support_plaque', (3.7, YS, 33.6), (.9, 8.6, 5.0), 'fer_noir')
    bloc('Plaque_id', (4.25, YS, 33.6), (.25, 9.6, 5.0), 'laiton_mat')
    for t, h, z in (('4-7718', 1.7, 34.8), ('FONDERIE', 1.15, 32.4)):
        o = texte(t, base3((4.41, YS, z), UY, UX), h); o.data.resolution_u = 1; o.data.extrude = 0
    for y in (-4.1, 4.1): tete((4.4, YS+y, 35.2), UX, .3)
    tube('Fil_plomb', [(3.8, YS+3.9, 35.6), (4.6, YS+5.4, 32.8), (4.4, YS+5.2, 30.6)], .14, 'acier', 3)
    tour('Plomb', [(0, -.8), (.9, -.4), (.9, .4), (0, .8)], repere((4.4, YS+5.2, 30.2), UX), 'zinc', 8)
for s in (-1, 1): panneau('ens_ajusteur', (s*.76, YS, 59.6), (s, 0, 0), 53.0, parent=broche)

exporter(dict(titre='Enseigne en potence', resume='enseigne d\'ajusteur à deux faces, tournée par une turbine à vapeur et deux étages d\'engrenages, pince réformée pendue dessous', fiche='docs/ville/architecture/signaletique-et-enseignes.md'), au_sol=False, taille=(12, 90, 110), tolerer=('Coulure', 'Eclat', 'Texte'))
