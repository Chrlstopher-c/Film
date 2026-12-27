# Caissière aux tubes (Eudoxie), BES-FIX-CAISSE. Kiosque octogonal Ø 300, haut de 560, façade client vers -Y.
# Silhouette : lanterne à huit pans coiffée d'un toit à ouïes d'où jaillit une couronne inégale de huit cols de cygne en laiton.
# Masses : socle vitré lourd (soufflante, horlogerie), lanterne claire (buste, boulier), toit sombre, gerbe de tubes.
# Asymétrie : pan avant droit condamné (tôle rivée, clé de 9 sur l'étagère), un tube aveuglé et court, grande lentille verte.
# Énergie : 110 V à l'arrière, moteur 4 kW et roue à aubes devant, collecteur annulaire, huit montées ; barillet et balancier à gauche.
# Geste : le buste pivote vers le tube qui frappe, prend, compte d'un coup sec au boulier, renvoie, le clapet claque.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import random; rnd = random.Random(417)
demarrer('caissiere_aux_tubes', 'structure', tol=.6)
# budget : 2 000 petites vis, les rondelles ne se voient qu'au-dessus de 1 cm de tête ; gaines annelées au pas large
import meca as M_
_vis0, _flex0, _riv0 = M_.vis, M_.flexible, rivets_ligne
_tour0, _arr0 = tour, arrondir
def tour(nom, profil, Mx, mat, n=None, mod=None): return _tour0(nom, profil, Mx, mat, max(8, int(n*.55)) if n and n > 9 else n, mod)
def arrondir(pts, b=.05, s=None, ferme=False): return list(pts)
_barre0, _boite0 = barre, boite
def barre(nom, a, b, r, mat, bv=.04, n=None): return _barre0(nom, a, b, r, mat, bv if r >= 2.4 else 0, max(5, n-1) if n else (6 if r < 1.6 else 9))
_dev0 = M_._developpante
def _dev(m, z, pa=14.5, trou=0., bras=0, moyeu=0., jante=0., k=None): return _dev0(m, z, pa, trou, bras, moyeu, jante, 2)
M_._developpante = _dev
_cv0 = couronne_vis
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    for i in range(max(3, int(n*.7))):
        a = a0+i*2*math.pi/max(3, int(n*.7)); vis(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), Mx.to_3x3()@UZ, r, mat, tete, False)
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if nom == 'COL' or (max(dims) > 60 and min(dims) >= 3) or (max(dims) > 40 and biseau >= .6): return _boite0(nom, centre, dims, mat, biseau, Mx, sans)
    c, h = V3(centre), V3(dims)*.5
    V = [(c.x+sx*h.x, c.y+sy*h.y, c.z+sz*h.z) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    o = maillage(nom, V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
_texte0 = texte
def texte(txt, Mx, h, mat='encre'):
    o = _texte0(txt, Mx, h, mat); o.data.resolution_u = 1; return o
def plaque_id(p, n, lignes, w, h, mat='laiton_mat', haut=UZ):
    F = base3(p, V3(haut).cross(V3(n)), n); plaque('Plaque_id', [rectangle(w, h, min(w, h)*.08)], .14, F, mat, .03); k = len(lignes)
    for i, (t, sz) in enumerate(lignes): texte(t, F@Matrix.Translation((0, h*(.5-(i+.5)/k)*.82, .072)), sz)
    for sx in (-1, 1): vis(F@V3((sx*(w/2-.9), 0, .07)), n, .35, rondelle=False)
import base as B_, anim as A_
B_.barre = M_.barre = barre
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    if rondelle and r >= 1.3: return _vis0(p, n, r, mat, tete, True)
    if r < .6: return
    _tour_v('Vis', [(r*1.3, -r*.25), (r*.95, r*1.15), (0, r*1.15)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4)
M_.vis = vis
def flexible(pts, r=.38, mat='fer_noir'): return _flex0(pts, r, mat, r > .9, r*7)
def rivets_ligne(a, b, n, pas, r, mat='bronze'):
    a, b = V3(a), V3(b); n = V3(n).normalized(); k = max(2, int((b-a).length/(pas*2.1))+1); r *= 1.15
    u = n.orthogonal().normalized(); v = n.cross(u); V = []; F = []
    for i in range(k):
        c = a.lerp(b, i/(k-1)); o = len(V); V += [tuple(c+(u*math.cos(t)+v*math.sin(t))*r-n*r*.2) for t in np.arange(5)*2*math.pi/5]+[tuple(c+n*r*.65)]
        F += [(o+j, o+(j+1) % 5, o+5) for j in range(5)]
    maillage('Rivets', V, F, mat, lisse=75.)
from base import tour as _tour_v
FO, FN, LA, LM, VE, AC, AP = 'fonte', 'fer_noir', 'laiton', 'laiton_mat', 'peinture_verte', 'acier', 'acier_poli'
pi = math.pi; RAD = math.radians

def P(a, r, z): return V3((r*math.sin(RAD(a)), -r*math.cos(RAD(a)), z))
def DIR(a): return V3((math.sin(RAD(a)), -math.cos(RAD(a)), 0))
def TAN(a): return V3((math.cos(RAD(a)), math.sin(RAD(a)), 0))
COINS = [22.5+45*k for k in range(8)]
CI = math.cos(RAD(22.5))

def octo(nom, prof, mat, lisse=20.):
    """solide de révolution à huit pans : profil [(rayon aux angles, z)] montant"""
    V = [tuple(P(a, r, z)) for r, z in prof for a in COINS]; F = []
    for i in range(len(prof)-1):
        for j in range(8): F.append((i*8+j, i*8+(j+1) % 8, (i+1)*8+(j+1) % 8, (i+1)*8+j))
    return maillage(nom, V, F, mat, lisse=lisse)
def anneau(nom, r0, r1, z0, z1, mat, b=.8):
    return octo(nom, [(r0, z0), (r1-b, z0), (r1, z0+b), (r1, z1-b), (r1-b, z1), (r0, z1), (r0, z0)], mat)
def Fa(a, r=150*CI): return Matrix.Rotation(RAD(a), 4, 'Z')@Matrix.Translation((0, -r, 0))   # repère de pan : x le long, -y dehors
def bx(nom, M, x, y, z, l, p, h, mat, b=.3): return boite(nom, (x, y, z), (l, p, h), mat, b, M)
def riv_pan(M, x0, z0, x1, z1, y, pas, r=.75, mat='bronze'):
    a = M@V3((x0, y, z0)); b = M@V3((x1, y, z1)); n = M.to_3x3()@(-UY); rivets_ligne(a, b, n, pas, r, mat)
def vism(M, x, y, z, r=.8, mat=AC): vis(M@V3((x, y, z)), M.to_3x3()@(-UY), r, mat, rondelle=False)
def cyl(nom, a, b, r, mat, n=None): return barre(nom, a, b, r, mat, min(.3, r*.12), n)
def torique(nom, c, R_, r, mat, axe=UZ, n=40, ns=5):
    F = repere(c, axe); return tuyau(nom, [F@V3((R_*math.cos(t), R_*math.sin(t), 0)) for t in np.linspace(0, 2*pi, n+1)], r, mat, lisse=False, n=ns, bouts=False)

# ================================================================ assise et ossature
anneau('Dalle_socle', 96, 164, 0, 7, FO, 1.6); anneau('Moulure_socle', 138, 158, 6.5, 13, FO, 2.0)
octo('Plancher_bas', [(0, 6), (100, 6), (100, 9), (0, 9)], 'plaque_sol')
for a in (0, 90, 180, 270):
    for s in (-1, 1): boite('Traverse_sol', P(a, 70, 4)+TAN(a)*s*22, (7, 100, 4), FO, .4, None) if a % 180 == 0 else boite('Traverse_sol', P(a, 70, 4)+TAN(a)*s*22, (100, 7, 4), FO, .4)
for k, a in enumerate(COINS):
    M = Matrix.Rotation(RAD(a), 4, 'Z')
    bx('Poteau', M, 0, -148, 174, 9, 9, 326, FO, 1.4)
    bx('Poteau_pied', M, 0, -149, 18, 14, 13, 12, FO, 1.2)
    for z in (134, 326): bx('Bague_poteau', M, 0, -148.6, z, 12, 12, 4.5, LM, .7)
    bx('Gorge_poteau', M, 0, -153.2, 230, 2.2, 1.6, 172, LM, .4)
    for z in (20, 116, 154, 300): vis(P(a, 152.3 if z > 30 else 155.3, z), DIR(a), 1.3, AC)
    graisseur(P(a, 152.6, 70), DIR(a), .7) if k % 3 == 0 else None
# ceintures : haut du socle, platelage, corniche
anneau('Sabliere_socle', 132, 153, 124, 132, FO, 1.2); anneau('Jonc_socle', 147, 156.5, 131.5, 135.5, LM, 1.2)
anneau('Platelage', 36, 145, 134, 140, FO, .8)
for a in range(0, 360, 45):
    M = Fa(a)
    riv_pan(M, -48, 128, 48, 128, -2.4, 8.0, .9)
    bx('Seuil', Matrix.Rotation(RAD(a), 4, 'Z'), 0, -88, 140.5, 5, 100, 1.2, 'plaque_sol', .2)
    for x in (-32, 32): vis(Matrix.Rotation(RAD(a), 4, 'Z')@V3((x, -112, 140)), UZ, .9, FN, rondelle=False)
for k in range(24): a = k*15+4; vis(P(a, 42, 140), UZ, .7, AC, rondelle=False)

# ================================================================ pans du socle (vitrés ou tôlés)
def cadre_pan(a, mat=FO, z0=13, z1=124, l=104):
    M = Fa(a)
    for x in (-l/2, l/2): bx('Montant_pan', M, x, -1, (z0+z1)/2, 5, 6, z1-z0+2, mat, .7)
    for z in (z0+2, z1-2): bx('Lisse_pan', M, 0, -1, z, l+3, 6, 5, mat, .7)
    for x in (-l/2, l/2):
        for z in (z0+2, z1-2): vism(M, x, -3.7, z, 1.1, AC)
    return M
for a in (0, 90, 270, 45, 315):
    M = cadre_pan(a)
    bx('Vitre_socle', M, 0, -.4, 68.5, 101, .5, 106, 'verre', 0)
    for x in ((-45, 45) if a in (0,) else (-17, 17)): bx('Petit_fer', M, x, -1.6, 68.5, 1.8, 2.2, 106, LM, .25)
    for z in ((28, 112) if a == 0 else (68,)):
        bx('Petit_fer_h', M, 0, -1.6, z, 101, 2.2, 1.8, LM, .25)
        for x in (-44, -17, 17, 44): vism(M, x, -2.8, z, .55, AC)
    # équerres d'angle ajourées
    for sx in (-1, 1):
        for sz, z in ((1, 17.5), (-1, 119.5)):
            x = sx*49.5; lp = [(x, z), (x-sx*15, z), (x-sx*12, z+sz*3), (x-sx*3, z+sz*12), (x, z+sz*15)]
            if sx*sz < 0: lp = lp[::-1]
            tri = [(x-sx*2.5, z+sz*2.5), (x-sx*8, z+sz*2.5), (x-sx*2.5, z+sz*8)]
            if sx*sz > 0: tri = tri[::-1]
            plaque('Equerre', [lp, tri], 1.2, M@base3((0, -2.6, 0), UX, -UY), LM, .2)
for a in (135, 180, 225):
    M = cadre_pan(a)
    bx('Tole_socle', M, 0, .5, 68.5, 101, 1.6, 108, VE if a != 225 else 'tole_rouillee', .3)
    for x in (-44, 44): riv_pan(M, x, 22, x, 116, -.3, 9.4, .8)
    riv_pan(M, -36, 68, 36, 68, -.3, 9.0, .8)
    for i in range(7): bx('Ouie_socle', M, 0, -1.2, 80+i*4.6, 46, 2.6, 1.6, FN, .4)
    bx('Cadre_ouies', M, 0, -.8, 94, 54, 1.4, 36, LM, .3) if a == 135 else None
M = Fa(225); bx('Piece_rapportee', M@Matrix.Translation((-14, 0, 40))@Matrix.Rotation(.11, 4, 'Y'), 0, -.8, 0, 42, 1.4, 30, 'tole', .4)
for x, z in ((-18, 13), (18, 13), (-18, -13), (18, -13), (0, 13), (0, -13)): vism(M@Matrix.Translation((-14, 0, 40))@Matrix.Rotation(.11, 4, 'Y'), x, -1.45, z, 1.0, AC if x else 'bronze')

# ================================================================ soufflante à découvert (pan avant)
def spi(t): return 33.5+8.0*(t/(2*pi))
ext = [(spi(t)*math.cos(t), spi(t)*math.sin(t)) for t in np.linspace(0, 2*pi, 56)]
int_ = [((spi(t)-2.4)*math.cos(t), (spi(t)-2.4)*math.sin(t)) for t in np.linspace(.0, 2*pi, 56)]
C0 = V3((0, -100, 73)); Fv = base3(C0, UX, -UY)    # local x = X, y = Z, z = vers le client
plaque('Carter_fond', [ext], 2.0, Fv@Matrix.Translation((0, 0, -11)), FO, .4)
plaque('Carter_virole', [ext, int_], 21, Fv, VE, .5)
plaque('Carter_joue', [ext, cercle(0, 0, 25.5)], 1.8, Fv@Matrix.Translation((0, 0, 11)), VE, .4)
torique('Ouie_aspiration', Fv@V3((0, 0, 12)), 25.5, 1.6, LA, -UY, 40)
for t in np.linspace(.15, 2*pi-.1, 17): vis(Fv@V3(((spi(t)-1.3)*math.cos(t), (spi(t)-1.3)*math.sin(t), 12)), -UY, .85, AC, rondelle=False)
for k in range(3):
    t = RAD(90+120*k); barre('Croisillon', Fv@V3((25.5*math.cos(t), 25.5*math.sin(t), 13)), Fv@V3((0, 0, 14.5)), 1.1, LM, n=6)
tour('Palier_avant', arrondir([(0, 0), (5, 0), (5, 3), (3, 4), (0, 4)], .4), Fv@Matrix.Translation((0, 0, 12.5)), 'bronze')
graisseur(Fv@V3((0, 3.6, 15)), UZ, .9)
# roue à aubes de 600, tourne à l'ordre seulement
Wr = pivot('roue_aubes', C0, None, -UY)
with pris(Wr):
    for z in (-7, 7): plaque('Flasque_roue', [cercle(0, 0, 29.5), cercle(0, 0, 23)], .8, Fv@Matrix.Translation((0, 0, z)), 'tole', .2)
    plaque('Disque_roue', [cercle(0, 0, 24)]+[cercle(14*math.cos(t), 14*math.sin(t), 6) for t in np.arange(6)*pi/3], 1.0, Fv@Matrix.Translation((0, 0, -7)), 'tole', .2)
    for i in range(16):
        t = i*pi/8; pts = [(11+19*u, t+.55*u*u) for u in (0, .35, .7, 1.0)]
        c = [(r*math.cos(a), r*math.sin(a)) for r, a in pts]; c2 = [((r)*math.cos(a+.6/r), (r)*math.sin(a+.6/r)) for r, a in pts]
        plaque('Aube', [c+c2[::-1]], 13.4, Fv, 'laiton_mat' if i == 5 else 'tole', .1)
    tour('Moyeu_roue', arrondir([(0, -9), (8, -9), (9, -6), (9, 6), (6, 9), (3, 10), (0, 10)], .5), Fv, LA)
    couronne_vis(Fv, 6, 6, .8, 9)
    boite('Plombage', Fv@V3((0, 27, 8)), (5, 1.6, 4), 'bronze', .3)
cyl('Arbre_soufflante', (0, -112, 73), (0, -40, 73), 2.2, AP)
# moteur de 4 kW derrière la roue
Fm = repere((0, -86, 73), UY)
tour('Moteur', arrondir([(0, 17), (13, 17), (15, 19), (15, 21), (13.5, 22)]+[q for i in range(6) for q in ((13.5, 23+i*4.5), (16, 23.6+i*4.5), (16, 25+i*4.5), (13.5, 25.6+i*4.5))]+[(13.5, 50), (15, 51), (15, 54), (11, 56), (5, 57), (0, 57)], .15), Fm, FN, 16)
couronne_vis(Fm, 12.5, 8, .9, 55)
bx('Chassis_moteur', Matrix.Identity(4), 0, -50, 33, 30, 40, 5, FO, .8)
for x in (-12, 12):
    for y in (-66, -34): bx('Jambe_moteur', Matrix.Identity(4), x, y, 20, 5, 6, 24, FO, .6); vis((x, y-0, 35.5), UZ, 1.2)
bx('Sellette', Matrix.Identity(4), 0, -50, 46, 18, 26, 22, FO, 1.5)
boite('Boite_bornes', (16.5, -48, 80), (8, 12, 10), LM, .8)
flexible([(20, -48, 80), (34, -30, 66), (30, 40, 30), (10, 100, 24), (4, 134, 24)], 1.6)
# volute vers collecteur : gaine montante, manomètre, soupape de décharge
tuyau('Refoulement', coudes([(36, -100, 74), (56, -100, 74), (56, -50, 88), (56, -45, 112)], 9), 5.4, 'tole', lisse=False, n=12)
bride((45, -100, 74), UX, 5.4, FO, 8); bride((56, -46, 107), UZ, 5.4, FO, 8)
robinet((56, -62, 85), (0, 1, .25), (1, 0, .3), 2.4)
conduite([(56, -100, 77), (56, -106, 90), (60, -112, 96)], .9, 'cuivre')
Fc = base3((62, -116, 100), UX, P(28, 1, 0)); cadran(Fc, 6.0, 1.0, .7, .5, 20, animer=(.02, 4)); tour('Dos_mano', [(6.35, 0), (0, 0)], Fc, LA, 20)
cyl('Col_mano', (60, -112, 96), (62, -116.6, 98), 1.4, LA)
Ps = V3((56, -82, 80)); cyl('Soupape_corps', (56, -82, 74), (56, -82, 92), 3.2, LA); cyl('Soupape_tete', (56, -82, 91), (56, -82, 95), 4.2, LM)
boite('Levier_soupape', (64, -82, 96), (22, 2.4, 2), AC, .4); tour('Contrepoids', arrondir([(0, -4), (3.6, -3), (3.6, 3), (0, 4)], .8), repere((73, -82, 93), UZ), FO)
tuyau('Depart_soupape', [(56, -82, 78), (56, -100, 74)], 2.6, 'tole')
vapeur((56, -82, 97), (.3, -.2, 1), .5, .12, 1.0, rythme=.12)
# grille suie et cuvette d'huile sous le palier
for i in range(9): boite('Grille_suie', (-24+i*6, -116, 40), (1.6, 2.0, 24), FN, .3)
boite('Cadre_grille', (0, -116, 52.5), (54, 3, 3), FN, .4); boite('Cadre_grille_b', (0, -116, 28), (54, 3, 3), FN, .4)
for x in (-27, 27): boite('Potelet_grille', (x, -116, 30), (3, 3, 48), FN, .4)
boite('Cuvette_huile', (0, -106, 8), (26, 18, 4), 'bronze', 1.0); vapeur((0, -112, 56), (0, 0, -1), .08, .02, .3, 'goutte', .5)
for x in (-30, 30): boite('Pied_carter', (x, -100, 24), (8, 16, 33), FO, 1.0); boite('Semelle', (x, -100, 10), (14, 22, 4), FO, .6); [vis((x+s*4.5, -108, 12), UZ, 1.1) for s in (-1, 1)]

# ================================================================ collecteur annulaire, montées, cames et tringles
torique('Collecteur', (0, 0, 118), 72, 4.6, 'cuivre', UZ, 56, 10)
for a in range(0, 360, 45):
    bride_p = P(a, 72, 118); tour('Frette_coll', [(5.0, -2), (6.2, -1.6), (6.2, 1.6), (5.0, 2)], repere(bride_p, TAN(a)), LM, 14)
    cyl('Suspente_coll', P(a, 72, 122), P(a, 72, 135), 1.1, FN, 6)
CAM = 108
for a in COINS:
    cyl('Montee', P(a, 72, 118), P(a, 72, 192), 2.6, 'cuivre')
    for z in (143, 168): tour('Collier_montee', [(2.3, -1.4), (3.9, -1), (3.9, 1), (2.3, 1.4)], repere(P(a, 72, z), UZ), LA, 12)
    tour('Platine_montee', arrondir([(0, 0), (7, 0), (7, 1.6), (4, 3), (0, 3)], .4), repere(P(a, 72, 139.5), UZ), FO, 14)
    # tringle : came au centre, équerre, tige vers le clapet
    a2 = a+6.5
    cyl('Tringle_h', P(a2, 33, CAM), P(a2, 62, CAM), .9, AC, 6)
    tour('Galet_came', [(0, -1.6), (2.4, -1.2), (2.4, 1.2), (0, 1.6)], repere(P(a2, 33, CAM), UZ), 'bronze', 12)
    plaque('Equerre_renvoi', [[(-4, -3), (5, -3), (5, -.5), (-.5, 7), (-4, 7)], cercle(-1, 0, 1.0)], 1.4, base3(P(a2, 62, CAM), DIR(a2), TAN(a2)), LM, .2)
    cyl('Axe_renvoi', P(a2, 61, CAM)-TAN(a2)*2.5, P(a2, 61, CAM)+TAN(a2)*2.5, .9, AP, 6)
    cyl('Chape_renvoi', P(a2, 61, CAM), P(a2, 68, 118), 1.4, FN, 6)
    cyl('Tringle_v', P(a2, 61, CAM+6), P(a2, 61, 206), .75, AC, 6)
    tour('Guide_tringle', [(1.0, -2), (2.2, -1.5), (2.2, 1.5), (1.0, 2)], repere(P(a2, 61, 141), UZ), 'bronze', 10)

# ================================================================ pivot du buste : arbre, grande couronne, came
cyl('Arbre_pivot', (0, 0, 20), (0, 0, 165), 2.5, AP)
tour('Crapaudine', arrondir([(0, 8), (14, 8), (14, 14), (8, 20), (5, 24), (3, 24)], .8), repere((0, 0, 0), UZ), 'bronze', 24)
for a in (60, 180, 300): cyl('Bras_palier', P(a, 4, 96), P(a, 98, 11), 2.6, FO, 8); tour('Pied_bras', arrondir([(0, 0), (5, 0), (5, 2), (0, 3)], .3), repere(P(a, 96, 9), UZ), FO, 12)
tour('Collet_haut', arrondir([(2.6, -5), (7, -5), (7, -3), (4, 4), (2.6, 4)], .5), repere((0, 0, 96), UZ), 'bronze', 20)
MG = .8
B = pivot('buste', (0, 0, 141), None, None)
Pn = pivot('pignon_buste', P(115, (56+14)*MG/2, 128), None, None)
with pris(B):
    roue('Couronne_buste', MG, 56, 4.2, repere((0, 0, 128), UZ), LA, trou=2.6, bras=5)
    tour('Moyeu_couronne', arrondir([(2.6, -4), (7, -4), (7, 4), (2.6, 4)], .5), repere((0, 0, 128), UZ), FO, 20)
    plaque('Came_clapets', [[((30+(5.0 if abs(((t-pi/2+pi) % (2*pi))-pi) < .2 else 0))*math.cos(t), (30+(5.0 if abs(((t-pi/2+pi) % (2*pi))-pi) < .2 else 0))*math.sin(t)) for t in np.linspace(0, 2*pi, 72, endpoint=False)], cercle(0, 0, 2.6)]+[cercle(17*math.cos(t), 17*math.sin(t), 6) for t in np.arange(5)*2*pi/5], 2.6, repere((0, 0, CAM), UZ), LM, .4)
    tour('Moyeu_came', arrondir([(2.6, -3), (6, -3), (6, 3), (2.6, 3)], .4), repere((0, 0, CAM), UZ), LA, 18)
pp = P(115, 28, 128); ph = math.atan2(pp.y, pp.x)
_, ph2 = engrener(repere((0, 0, 128), UZ), MG, 56, 14, ph, 0.)
with pris(Pn):
    roue('Pignon_buste', MG, 14, 5.0, repere(pp, UZ)@Matrix.Rotation(ph2, 4, 'Z'), AC, trou=1.6)
    cyl('Arbre_pignon', pp-UZ*14, pp+UZ*4, 1.6, AP); tour('Tete_pignon', [(0, 0), (2.6, 0), (2.6, 2), (0, 2.6)], repere(pp+UZ*3.6, UZ), LM, 6)
tour('Moteur_pivot', arrondir([(0, -12), (6, -12), (7, -10), (7, 6), (5, 8), (2, 9), (0, 9)], .6), repere(pp-UZ*24, UZ), FN, 20)
for i in range(4): tour('Ailette', [(7, -.5), (8.4, -.3), (8.4, .3), (7, .5)], repere(pp-UZ*(30-i*3.4), UZ), FN, 16)
cyl('Console_moteur', pp-UZ*24, P(90, 96, 104), 2.4, FO); cyl('Console_montant', P(90, 96, 104), P(90, 96, 135), 2.4, FO)
flexible([pp-UZ*36, P(120, 50, 60), P(150, 90, 30), P(175, 128, 24)], .9)

# ================================================================ horlogerie de l'esprit : barillet, train, balancier (pan gauche)
Fh = base3(P(270, 112, 46), (0, -1, 0), (-1, 0, 0))   # local x = -Y, y = Z, z = dehors
def Lh(x, y, z=0.): return Fh@V3((x, y, z))
plaque('Platine_horloge', [[(-44, -20), (30, -20), (42, -6), (42, 56), (30, 66), (-30, 66), (-44, 48)], cercle(-20, 2, 7), cercle(26, 30, 8), cercle(-30, 34, 9), cercle(0, 52, 8)], 2.2, Fh@Matrix.Translation((0, 0, -8)), FN, .4)
for x, y in ((-40, -16), (37, -10), (37, 54), (-38, 46), (26, 62), (-28, 62)): cyl('Pilier_platine', Lh(x, y, -8), Lh(x, y, 4), 1.4, AC, 8); vis(Lh(x, y, 4), (-1, 0, 0), 1.0)
for x in (-30, 26): cyl('Jambe_platine', (-99, -x, 6), Lh(x, -14, -8), 2.2, FO)
A0 = Fh@Matrix.Translation((-22, 14, 0))
axes, w = train('Horloge', A0, [(.4, 80, 14, RAD(8)), (.4, 60, 12, RAD(70))], .004, (LA, LM, LA), ep=2.2)
with pris(None):
    pass
a0 = A0.translation
tour('Barillet', arrondir([(0, -7), (11.5, -7), (13, -5.5), (13, -2.5), (0, -2.5)], .5), A0, LA, 40)
tour('Carre_cle', [(2.6, -7), (2.6, 9), (0, 9)], A0, AC, 4)
tour('Couvercle_barillet', arrondir([(4, 3), (7.5, 3), (7.5, 4.2), (4, 4.6)], .2), A0, LM, 24)
for i in range(3): torique('Spire_ressort', A0@V3((0, 0, 3.2)), 8.6+i*1.5, .45, FN, (-1, 0, 0), 30, 4)
for A_ in axes: cyl('Palier_train', A_@V3((0, 0, -7.6)), A_@V3((0, 0, -.6)), 2.2, 'bronze', 10); cyl('Moyeu_train', A_@V3((0, 0, -1.5)), A_@V3((0, 0, 4.2)), 1.35, AC, 9)
Ab = Fh@Matrix.Translation((27, 36, 5))
E = pivot('balancier', Ab.translation, None, (-1, 0, 0))
with pris(E):
    torique('Balancier', Ab.translation, 17, 1.5, LA, (-1, 0, 0), 40, 8)
    for t in (0, pi*2/3, pi*4/3): cyl('Rayon_balancier', Ab.translation, Ab@V3((17*math.cos(t), 17*math.sin(t), 0)), .8, LM, 6)
    for t in np.arange(8)*pi/4: tour('Masselotte', [(0, -1.6), (1.6, -1.2), (1.6, 1.2), (0, 1.6)], Ab@Matrix.Translation((18.4*math.cos(t), 18.4*math.sin(t), 0)), AC, 10)
    tour('Virole', [(0, -2), (3, -2), (3, 2), (0, 2.4)], Ab, AC, 14)
    pts = [Ab@V3(((2.5+i*.11)*math.cos(i*.42), (2.5+i*.11)*math.sin(i*.42), 2.4)) for i in range(70)]; tuyau('Spiral', pts, .25, AP, lisse=False, n=4)
for o in [E]: pass
_o = tour('Axe_balancier', [(0, -13), (1.2, -13), (1.2, 4), (0, 4)], Ab, AP, 8)
cyl('Coq', Ab@V3((0, 0, 3.6)), Lh(37, 54, 3), 1.6, LM, 8); cyl('Coq2', Ab@V3((0, 0, 3.6)), Lh(37, -10, 3), 1.2, LM, 8)
anc = pivot('ancre_echap', Lh(10, 36, 1), None, (-1, 0, 0))
with pris(anc): plaque('Ancre_ech', [[(-2, -3), (11, -1.2), (11, 1.2), (2, 3), (-3, 10), (-5, 8), (-2, 0), (-6, -8), (-3, -9)], cercle(0, 0, .8)], 1.2, Fh@Matrix.Translation((10, 36, 1)), AC, .15)
cyl('Axe_ancre', Lh(10, 36, -8), Lh(10, 36, 2), .8, AP, 6)
plaque_id(Lh(2, -12, -6.86), (-1, 0, 0), [('BARILLET 30 H', 2.6), ('CLE CARREE 9', 2.2)], 30, 8, haut=UZ)

# fusibles et arrivée 110 V (arrière), prise de courant
M = Fa(180, 118)
bx('Ardoise', M, 22, 0, 74, 36, 3, 44, 'peinture_noire', .8)
for x, z in ((12, 62), (22, 62), (32, 62), (12, 82), (22, 82), (32, 82)):
    tour('Porte_fusible', arrondir([(0, 0), (3.2, 0), (3.2, 4), (2, 5), (2, 7), (0, 7)], .5), M@repere((x, -1.5, z), -UY), 'porcelaine', 14)
for z in (68, 76): bx('Barre_cuivre', M, 22, -2.0, z, 28, 1.2, 2.2, 'cuivre', .3)
for x in (8, 36): cyl('Fixe_ardoise', M@V3((x, 1, 56)), M@V3((x, 1, 9)), 1.6, FO)
Me = Fa(180)
bx('Prise', Me, 0, -4, 28, 22, 8, 20, FN, 1.2)
for x in (-5, 5): tour('Borne_prise', arrondir([(0, 0), (3, 0), (3, 2), (1.8, 2), (1.8, 4), (0, 4)], .3), Me@repere((x, -7.5, 28), -UY), LA, 14)
flexible([Me@V3((0, -2, 34)), Me@V3((8, 8, 52)), M@V3((22, -2, 56))], 1.6)
ancre('prise_courant', Me@V3((0, -12, 28)), DIR(180))

# ================================================================ huit départs : boîtes à clapet et tubes
H = [548, 512, 532, 470, 556, 494, 540, 520]      # sommet de chaque col de cygne
ouv = {}
CONDAMNE = 1     # corner 67,5 : départ aveuglé
def trajet(a, h):
    q = [(68, 192), (84, 192), (104, 195), (121, 205), (131, 226), (132, 262), (132, 310), (132, 362), (129, 398), (129, h-86), (141, h-44), (161, h-14), (185, h-3), (207, h-10), (222, h-28)]
    return [P(a, r, z) for r, z in q]
for k, a in enumerate(COINS):
    h = H[k]; cond = k == CONDAMNE; pts = trajet(a, h)
    if cond: pts = [p for p in pts[:11]]; 
    tuyau('Tube_%d' % (k+1), pts, 3.0, LM if k % 3 else LA, lisse=True, n=9)
    # boîte à clapet à la bouche
    u, d, t = P(a, 68, 192), DIR(a), TAN(a)
    tour('Boite_clapet', arrondir([(3.0, -1), (5.6, -1), (6.2, 0), (6.2, 8), (5.2, 9), (5.2, 12), (3.0, 13)], .5), repere(u, d), FO, 20)
    tour('Levre_bouche', [(2.6, -1.0), (3.2, -2.6), (4.2, -2.4), (4.4, -1.0)], repere(u, d), LA, 20)
    couronne_vis(repere(u-d*.6, -d), 5.0, 4, .6, 0.)
    cyl('Potence_boite', P(a, 72, 186), P(a, 72, 192), 3.2, FO)
    # clapet de fonte sur charnière haute
    hg = P(a, 64.2, 198.5)
    C = pivot('clapet_%d' % (k+1), hg, None, TAN(a), None) if False else pivot('clapet_%d' % (k+1), hg, None, None)
    ouv[k] = C
    with pris(C):
        if not cond:
            tour('Clapet', arrondir([(0, 0), (4.8, 0), (4.8, 1.2), (3, 2.0), (0, 2.2)], .3), repere(P(a, 66.2, 192), -d), FO if k != 4 else AC, 20)
            cyl('Patte_clapet', P(a, 65, 193), hg, .9, FO, 6)
            cyl('Levier_clapet', hg, P(a+2.8, 61, 204), .7, AC, 6)
        else:
            tour('Bouchon_cond', arrondir([(0, 0), (5.6, 0), (5.6, 1.6), (0, 2.2)], .3), repere(P(a, 66, 192), -d), 'tole_rouillee', 16)
    cyl('Charniere', hg-t*4.4, hg+t*4.4, .9, AP, 8)
    for s in (-1, 1): cyl('Joue_charniere', P(a, 68.5, 196)+t*s*4.2, hg+t*s*4.2, .9, FO, 6)
    if not cond: ancre('accroche', trajet(a, h)[-1], d, sorte='depart_tube', tube=k+1)
    else: ancre('accroche', pts[-1], d, sorte='depart_condamne', tube=k+1)
    ancre('interaction', P(a, 66, 192), -d, action='depart_tube', tube=k+1, etat='condamne' if cond else 'en_service')
    # lèvre polie et collier en bout ; brides en route ; passe-toit
    path = lissage(pts, 80)
    def at(z, mont=True):
        q = min((p for p in path if (p.z > 250)), key=lambda p: abs(p.z-z)); i = path.index(q); return q, (path[min(i+1, 79)]-path[max(i-1, 0)]).normalized()
    for z, mat in ((252, LA), (372, FO)):
        q, dv = at(z); tour('Bride_tube', arrondir([(3, -1.8), (5.2, -1.8), (5.2, 1.8), (3, 1.8)], .4), repere(q, dv), mat, 16); couronne_vis(repere(q, dv), 4.2, 4, .55, 1.8)
    tour('Passe_toit', arrondir([(3.0, -3), (7.6, -3), (6, 1), (4.2, 4), (3.0, 5)], .4), repere(P(a, 132, 356), UZ), 'zinc', 16)
    if not cond:
        e, dv = pts[-1], (pts[-1]-pts[-2]).normalized()
        tour('Pavillon', [(3.0, -5), (4.3, -4), (4.6, 1), (6.4, 3), (6.0, 4.4), (4.4, 3.8), (3.0, 3.4), (2.6, 0)], repere(e, dv), LA, 18)
        tour('Collier_bout', arrondir([(3, -1.4), (5.0, -1.4), (5.0, 1.4), (3, 1.4)], .3), repere(e-dv*11, dv), FO, 14)
        cyl('Oreille', e-dv*11+UZ*4, e-dv*11+UZ*9, 1.0, FO, 6); torique('Anneau_suspente', e-dv*11+UZ*11, 2.6, .7, FO, TAN(a), 14, 5)
        plaque_id(P(a, 150, h-9)+DIR(a)*0, d, [('ETAL %d' % (k+1), 2.4)], 12, 5) if False else None
        tq = e-dv*17; cyl('Chainette', tq, tq-UZ*9, .35, AC, 4)
        plaque_id(tq-UZ*13, d, [('%d' % (k+1), 4.4)], 8, 8)
    else:
        e, dv = path[-1], (path[-1]-path[-3]).normalized()
        tour('Bride_aveugle', arrondir([(0, 0), (6.2, 0), (6.2, 2.6), (0, 2.6)], .4), repere(e-dv*.5, dv), 'tole_rouillee', 20); couronne_vis(repere(e-dv*.5, dv), 4.7, 6, .7, 2.6, 'bronze')
        tour('Collier_bout', [(3, -2), (5.0, -1.6), (5.0, 1.6), (3, 2)], repere(e-dv*6, dv), 'tole_rouillee', 14)

# ================================================================ buste pivotant
for a in (45, 135, 225, 315): boite('Croisillon_pivot', P(a, 24, 138), (5, 5, 4), FO, .5) if False else bx('Croisillon_pivot', Matrix.Rotation(RAD(a), 4, 'Z'), 0, -22, 137.6, 6, 32, 4.4, FO, .6)
tour('Grain_pivot', [(2.6, 135.5), (12, 135.5), (13, 137), (13, 141), (2.6, 141)], repere((0, 0, 0), UZ), 'bronze', 24)
ZB = 141
def Vb(x, y, z): return V3((x, y, z))
with pris(B):
    tour('Embase_buste', arrondir([(2.6, 0), (15, 0), (15, 3), (11, 5), (9, 12), (10, 14), (10, 17), (7, 19)], .7), repere((0, 0, ZB), UZ), FO, 32)
    couronne_vis(repere((0, 0, ZB+3), UZ), 12.8, 10, .9, 0.)
    tour('Came_arret', arrondir([(7, 19), (11.5, 19), (11.5, 21.5), (7, 21.5)], .4), repere((0, 0, ZB), UZ), AC, 24, mod=None)
    tour('Taille', arrondir([(7, 20), (8, 23), (7, 27), (6.6, 31), (8.4, 34)], .6), repere((0, 0, ZB), UZ), LM, 28)
    for z, rj in ((24, 7.6), (27, 7.0), (30, 6.8)): torique('Jonc_taille', (0, 0, ZB+z), rj, .6, AC, UZ, 24, 5)
    # torse de laiton repoussé, aplati avant arrière
    prof = [(0, 172), (8.4, 174), (10, 180), (9.4, 188), (11, 198), (13.5, 210), (14.5, 219), (12.5, 227), (7, 231), (4.5, 233), (0, 234)]
    o = tour('Torse', arrondir(prof, .8), repere((0, 0, 0), UZ), LA, 32)
    o.scale = (1.0, .72, 1.0)
    for z, r in ((180, 10.1), (219, 14.6)):
        tuyau('Ceinture_buste', [V3((r*math.cos(t), r*.73*math.sin(t), z)) for t in np.linspace(0, 2*pi, 33)], .8, LM, lisse=False, n=5, bouts=False)
    for t in np.linspace(0, 2*pi, 18, endpoint=False): tour('Rivet_buste', [(0, .6), (.55, .4), (.7, -.3)], repere((14.0*math.cos(t), 14.0*.72*math.sin(t), 217), (math.cos(t), math.sin(t), 0)), 'bronze', 6)
    # boîte à parole à fente, sur la poitrine
    boite('Boite_parole', (0, -9.6, 209), (11, 4, 11), LM, 1.2)
    for x in (-4.4, 4.4):
        for z in (205, 213): vis((x, -11.7, z), -UY, .55, AC, rondelle=False)
    boite('Fond_fente', (0, -11.3, 209), (7.6, 1.0, 7.2), 'trou', .2)
    boite('Cale_plaque', (0, -7.4, 191), (13, 2.9, 6), LM, .5)
    plaque_id((0, -8.9, 191), (0, -1, 0), [('CAISSE VI-0273', 1.5), ('PROPRIETE DE LA FONDERIE', .9), ('SCELLEE AN 31', 1.0)], 15.5, 8.4)
    # plaque rapportée sur le flanc droit et épaule polie
    boite('Greffe_flanc', (11.2, -3.5, 200), (2.2, 9, 14), 'cuivre', .8)
    for z in (195, 205): vis((12.4, -6.4, z), (1, -.3, 0), .7, AC, rondelle=False)
    # essieux des deux paires d'épaules
    cyl('Essieu_haut', (-18, 0, 220), (18, 0, 220), 2.2, AP); cyl('Essieu_bas', (-15.5, 0, 199), (15.5, 0, 199), 1.9, AP)
    for s in (-1, 1):
        for z, x in ((220, 14.5), (199, 11.5)):
            tour('Platine_epaule', arrondir([(0, 0), (6, 0), (6, 2), (3, 3.4), (0, 3.4)], .5), repere((s*(x-2.5), 0, z), (s, 0, 0)), LM, 20)
            couronne_vis(repere((s*(x-.5), 0, z), (s, 0, 0)), 4.4, 6, .55, 0.)
            tour('Moteur_epaule', arrondir([(0, -4), (2.7, -4), (3.2, -3), (3.2, 3), (2.7, 4), (0, 4)], .4), repere((s*(x-4), 5.8, z), (s, 0, 0)), FN, 16)
    flexible([(-10, 6.5, 176), (-9, 12, 192), (-12, 9, 208), (-11, 6, 215)], .9)
    flexible([(8, 7, 175), (14, 10, 196), (8, 9, 222), (3, 4, 236)], .7)
    # étage de cadrans au dos : came de comptage et rouleaux du compte
    for i, z in enumerate((185, 196)):
        tour('Rouleau_compte', arrondir([(0, -7), (4.2, -7), (4.2, 7), (0, 7)], .3), repere((0, 10.5, z), UX), 'fer_blanc', 24)
        for s in (-1, 1): tour('Flasque_rouleau', [(0, -.6), (5, -.6), (5, .6), (0, .6)], repere((s*7.4, 10.5, z), (s, 0, 0)), LA, 20); boite('Support_rouleau', (s*8.6, 8.4, z), (1.4, 6, 3), LM, .3)
        boite('Plomb', (8.8, 11.6, z), (1.6, 1.6, 2), 'zinc', .3)

# ---------------- tête à cadran : deux optiques inégales, aiguille
TZ = 253
T = pivot('tete', (0, 0, 236), B, None)
with pris(T):
    cyl('Cou', (0, 0, 231), (0, 0, 243), 4.2, AC)
    for z in (235.5, 237.5, 239.5): torique('Soufflet_cou', (0, 0, z), 4.9, .9, FN, UZ, 18, 5)
    Ft = base3((0, 0, TZ), UX, -UY)   # local y = Z, z = avant
    tour('Caisse_tete', arrondir([(0, -8), (7, -8), (10.6, -6.5), (13, -4), (13, 4), (13.6, 5), (13.6, 7), (12, 8), (11.2, 6.4), (10.8, 5.2)], .7), Ft, LA, 40)
    tour('Face', [(10.9, 5.4), (0, 5.4)], Ft, LM, 40)
    couronne_vis(Ft, 12.3, 8, .55, 7.6, AC, a0=.3)
    # petit cadran des thermes, en guise de bouche
    plaque('Email_cadran', [[(7.0*math.cos(t), -5.6+7.0*math.sin(t)) for t in np.linspace(RAD(4), RAD(176), 20)]+[(-7.0, -7.4), (7.0, -7.4)]], .3, Ft@Matrix.Translation((0, 0, 5.5)), 'email_blanc', 0)
    for i in range(17):
        an = RAD(154-i*8); r0 = 4.4 if i % 4 == 0 else 5.2; c, s = math.cos(an), math.sin(an)
        maillage('Gradu', [(r0*c-.16*s, -5.6+r0*s+.16*c, 5.5), (r0*c+.16*s, -5.6+r0*s-.16*c, 5.5), (6.4*c+.16*s, -5.6+6.4*s-.16*c, 5.8), (6.4*c-.16*s, -5.6+6.4*s+.16*c, 5.8)], [(0, 1, 2, 3)], 'encre_rouge' if i > 13 else 'encre').matrix_world = Ft
    texte('THERMES', Ft@Matrix.Translation((0, -9.3, 5.652)), 1.5)
    for x in (-8, 8): boite('Ouie_tete', (12.8*np.sign(x), 0, TZ), (1.8, 7, 8), FN, .3)
    # grande lentille verte à gauche, petite à droite : bonnettes à vis, visière rivée
    def optique(x, z, r, L, verte, pente):
        Fo = repere((x, -3, z), (0, -1, 0))
        tour('Tube_optique', arrondir([(0, -3), (r*1.12, -3), (r*1.12, L*.45), (r*1.34, L*.5), (r*1.34, L*.7), (r*1.14, L*.76), (r*1.14, L), (r*1.3, L+.3), (r*1.3, L+1.4), (r, L+1.6), (r*.95, L+.6)], .25), Fo, LA, 28)
        tour('Fond_optique', [(r*1.02, L+.7), (0, L+.7)], Fo, 'peinture_verte' if verte else 'peinture_noire', 24)
        tour('Iris', [(r*.68, L+.6), (r*.62, L+1.15), (r*.42, L+1.0)], Fo, FN, 24)
        tour('Prunelle', [(r*.44, L+.6), (r*.4, L+1.2), (0, L+1.55)], Fo, 'lampe', 16)
        couronne_vis(Fo, r*1.17, 6, r*.11, L+1.5, AC)
        arc = [V3((x+r*1.55*math.cos(t+pente), -3-L-.6, z+r*1.55*math.sin(t+pente))) for t in np.linspace(RAD(28), RAD(152), 11)]
        tuyau('Visiere', arc, r*.22, FN, lisse=False, n=6)
        for q in (arc[0], arc[-1]): cyl('Patte_visiere', q, V3((q.x, -5, q.z)), r*.16, FN, 6)
    optique(-5.0, TZ+4.2, 4.5, 6.5, True, RAD(9)); optique(6.3, TZ+3.4, 2.8, 6.0, False, RAD(-15))
    tour('Timbre', [(0, 5.4), (1.4, 5.2), (3.4, 3.8), (4.2, 1.6), (4.4, 0), (3.8, 0)], repere((0, 1, TZ+14.4), UZ), 'bronze', 24)
    cyl('Tige_timbre', (0, 1, TZ+11), (0, 1, TZ+20), .5, AC, 6)
ancre('regard', (0, -13, TZ+4), (0, -1, 0), parent=T)
Ag = pivot('aiguille', (0, -6.2, TZ-5.6), T, None)
with pris(Ag):
    maillage('Aiguille_compte', [(-.55, -6.25, TZ-7.0), (.55, -6.25, TZ-7.0), (.16, -6.25, TZ+.4), (-.16, -6.25, TZ+.4)], [(0, 1, 2, 3)], 'encre')
    tour('Pivot_aiguille', [(1.1, 5.4), (1.1, 6.6), (.6, 7.1), (0, 7.2)], repere((0, 0, TZ-5.6), (0, -1, 0)), LA, 14)
# fente de parole : quatre lames qui battent
VL = []
for i in range(4):
    z = 206.4+i*1.75
    V_ = pivot('lame_%d' % i, (0, -11.9, z), B, None); VL.append(V_)
    with pris(V_): boite('Lame_parole', (0, -12.0, z), (7.4, .5, 1.25), LA, .15)

# ---------------- boulier à billes d'acier : dix tiges, dix billes Ø 1,6
Fb = base3((0, -36, 178), UX, V3((0, -.62, .78)))     # local x = X, y = tiges montantes, z = face
BIL = []
with pris(B):
    for x, y, l, hh in ((0, 14.6, 42, 3), (0, -14.6, 42, 3), (-19.6, 0, 3, 30), (19.6, 0, 3, 30)):
        boite('Cadre_boulier', (x, y, 0), (l, hh, 3.4), LA, .6, Fb)
    for x in (-19.6, 19.6):
        for y in (-14.6, 14.6): tour('Coin_boulier', [(2.0, -2.1), (2.3, -1.6), (2.3, 1.6), (1.4, 2.6), (0, 2.8)], Fb@Matrix.Translation((x, y, 0)), LM, 12)
    for i in range(10):
        y = -12.2+i*2.7; cyl('Tige_boulier', Fb@V3((-19, y, 0)), Fb@V3((19, y, 0)), .28, AP if i > 4 else AC, 5)
    for s in (-1, 1):
        a = V3((s*5, -3, 175)); b = Fb@V3((s*19.6, -8, -1)); cyl('Bras_boulier', a, V3((s*17, -18, 165)), 1.4, FO, 8); cyl('Bras_boulier2', V3((s*17, -18, 165)), b, 1.4, FO, 8); tour('Noix', [(0, -2), (2.1, -1.4), (2.1, 1.4), (0, 2)], repere(V3((s*17, -18, 165)), UX), FO, 12)
prof_b = [(.24, -.72), (.82, -.2), (.82, .2), (.24, .72)]
for i in range(10):
    y = -12.2+i*2.7; nd = (3, 7, 2, 9, 5, 1, 6, 4, 8, 0)[i]
    xs = [-17.9+j*1.68 for j in range(nd)]+[17.9-j*1.68 for j in range(10-nd)]
    grp = None
    if i in (2, 5, 7):
        grp = pivot('billes_%d' % i, Fb@V3((0, y, 0)), B, None); BIL.append(grp)
    with pris(grp if grp else B):
        for j, x in enumerate(xs):
            o = tour('Bille', prof_b, Fb@Matrix.Translation((x, y, 0))@Matrix.Rotation(pi/2, 4, 'Y'), AP if (i+j) % 17 else LM, 8)
ancre('interaction', (0, -50, 188), (0, -1, 0), action='lire_le_compte')

# ================================================================ quatre bras fins
def doigts(W, dv, lat, ferme=.0):
    """pince à trois doigts de laiton au bout du poignet W, pointée selon dv"""
    dv = V3(dv).normalized(); lat = V3(lat); lat = (lat-dv*lat.dot(dv)).normalized(); up = dv.cross(lat)
    tour('Paume', arrondir([(0, -1.6), (2.2, -1.6), (2.9, 0), (2.9, 1.6), (0, 2.0)], .4), repere(W, dv), LM, 14)
    for k, an in enumerate((pi/2, pi*7/6, pi*11/6)):
        r = lat*math.cos(an)+up*math.sin(an)
        p0 = W+dv*1.6+r*1.8; p1 = W+dv*4.8+r*3.2; p2 = W+dv*8.2+r*(2.9-ferme)
        for u, v in ((p0, p1), (p1, p2)): cyl('Phalange', u, v, .42, LA, 5)
        for q, rr in ((p0, .7), (p1, .65)): tour('Noeud', [(0, -rr), (rr, -rr*.5), (rr, rr*.5), (0, rr)], repere(q, up if k == 0 else dv.cross(r)), AC, 8)
        tour('Bout_noirci', [(.45, -.6), (.6, .2), (0, 1.0)], repere(p2, p2-p1), FN, 8)
BRAS = {}
def bras(nom, S, W, pli, l1=30., l2=30., main=True, episse=False):
    S, W = V3(S), V3(W); E = cinematique2(S, W, l1, l2, pli); dv = (W-E).normalized()
    ax = (E-S).cross(W-E); ax = ax.normalized() if ax.length > .1 else UX
    U = pivot(nom+'_epaule', S, B, None); C = pivot(nom+'_coude', E, U, None); Po = pivot(nom+'_poignet', W, C, None)
    with pris(U):
        tour('Rotule', [(0, -3.0), (2.4, -2.6), (3.2, -.6), (3.2, .6), (2.4, 2.6), (0, 3.0)], repere(S, ax), AC, 16)
        dd = (E-S).normalized()
        for s in (-1, 1): cyl('Humerus', S+ax*s*1.9, E+ax*s*1.9, .9, AC, 8)
        for q in (.25, .72): boite_ = tour('Entretoise', arrondir([(0, -.8), (3.0, -.8), (3.0, .8), (0, .8)], .3), repere(S+(E-S)*q, dd), LM, 10)
        tour('Moteur_bras', arrondir([(0, -3.6), (1.8, -3.6), (2.3, -2.6), (2.3, 2.6), (1.8, 3.6), (0, 3.6)], .3), repere(S+(E-S)*.48, dd), LA, 12)
        up = dd.cross(ax).normalized()
        flexible([S+up*3.4, S+(E-S)*.5+up*4.6, E+up*2.6], .42, FN)
    with pris(C):
        tour('Coude', arrondir([(0, -3.4), (2.6, -3.4), (2.6, -1.4), (3.1, -1), (3.1, 1), (2.6, 1.4), (2.6, 3.4), (0, 3.4)], .4), repere(E, ax), LA, 18)
        for s in (-1, 1): vis(E+ax*s*3.3, ax*s, .9, AC, rondelle=False)
        cyl('Radius', E, W-dv*1.2, 1.25, AC, 10); cyl('Gaine_radius', E+dv*3, E+dv*11, 1.9, FN if episse else LM, 10)
        up = dv.cross(ax).normalized()
        flexible([E+up*2.8, E+(W-E)*.55+up*3.8, W-dv*2+up*1.2], .36, FN)
        cyl('Tendon', E-up*2.2, W-dv*1.5-up*1.6, .25, AP, 4)
        if episse:
            for k in range(5): torique('Epissure', E+(W-E)*(.5+k*.035)+up*3.6, .5, .35, 'cuivre' if k % 2 else LA, dv, 10, 4)
    with pris(Po):
        if main: doigts(W, dv, ax)
    BRAS[nom] = dict(S=S, E=E, W=W, U=U, C=C, Po=Po, l1=l1, l2=l2, pli=V3(pli), dv=dv)
    return Po
bras('recoit_g', (-18.5, 0, 220), (-30, -34, 241), (-1, .3, -.3))
bras('recoit_d', (18.5, 0, 220), (38, -30, 201), (1, .3, -.1), episse=True)
bras('compte', (16, 0, 199), (13, -36, 195), (1, 0, -.1), 28., 28.)
bras('renvoie', (-16, 0, 199), (-29, -30, 184), (-1, .1, -.3), 28., 28.)
main_d = BRAS['renvoie']['W']+BRAS['renvoie']['dv']*9
ancre('main', main_d, (0, -1, 0), parent=BRAS['renvoie']['Po'], cote='gauche')

# ================================================================ cartouches Ø 5,6 x 20, panier de mailles
def cartouche(p, d, bour=True):
    F = repere(p, d)
    tour('Corps_cartouche', [(2.3, -8), (2.5, -7), (2.5, 7), (2.3, 8)], F, LM, 16)
    for s in (-1, 1):
        G = repere(V3(p)+V3(d).normalized()*s*8.4, V3(d).normalized()*s)
        tour('Calotte', arrondir([(0, -1.6), (2.75, -1.6), (2.8, .2), (2.2, 1.2), (.9, 1.6), (0, 1.6)], .25), G, LA, 16)
        tour('Bourrelet', [(2.5, -2.6), (2.8, -2.2), (2.8, -1.7), (2.5, -1.4)], G, 'toile', 16)
    tour('Bouton', [(.8, 9.8), (.8, 10.6), (0, 10.8)], F, FN, 8)
Cz_ = Cz = pivot('cartouche', main_d, None, None)
with pris(Cz): cartouche(main_d, BRAS['renvoie']['dv'])
pc = P(-67.5, 101, 139.6); zp = 141
for z, r in ((1, 17), (12, 19), (24, 20.5)): torique('Cercle_panier', pc+UZ*z, r, .9 if z == 24 else .6, LM if z == 24 else FN, UZ, 32, 5)
for k in range(12):
    t = k*pi/6; cyl('Brin', pc+V3((17*math.cos(t), 17*math.sin(t), 1)), pc+V3((20.5*math.cos(t+.5), 20.5*math.sin(t+.5), 24)), .28, AC, 4); cyl('Brin2', pc+V3((17*math.cos(t), 17*math.sin(t), 1)), pc+V3((20.5*math.cos(t-.5), 20.5*math.sin(t-.5), 24)), .28, AC, 4)
tour('Fond_panier', [(0, 0), (17, 0), (17, 1.4), (0, 1.4)], repere(pc-UZ*.5, UZ), 'mailles', 32)
for p, d in (((-4, 2, 3.0), (1, .3, 0)), ((3, -5, 3.0), (.7, -.6, 0)), ((-2, 4, 7.8), (.4, 1, .05))): cartouche(pc+V3(p), d)

# ================================================================ balance à jetons, tablette du guichet, jetons
bp = V3((38, -100, 140))
tour('Pied_balance', arrondir([(0, 0), (8, 0), (8, 1.6), (3, 3), (1.4, 5), (1.2, 30), (2, 31), (0, 32)], .5), repere(bp, UZ), LA, 20)
Fl = pivot('fleau', bp+UZ*31, None, None)
with pris(Fl):
    boite('Fleau', bp+UZ*31, (30, 1.4, 2), LA, .4); tour('Aiguille_balance', [(.6, 0), (.1, 9)], repere(bp+UZ*31, UZ), FN, 6)
    for s in (-1, 1):
        c = bp+V3((s*14, 0, 17))
        for t in (0, 2.1, 4.2): cyl('Fil_plateau', bp+V3((s*14, 0, 31)), c+V3((6*math.cos(t), 6*math.sin(t), 0)), .22, AC, 4)
        tour('Plateau', [(0, -.6), (6.6, -.4), (7, .6), (6, .2), (0, 0)], repere(c, UZ), LM, 24)
    for i in range(2): tour('Poids', [(0, 0), (2.4, 0), (2.4, 1.6), (0, 2)], repere(bp+V3((14, 0, 17+i*1.7)), UZ), FO, 14)
# tablette extérieure, auge à jetons
M = Fa(0)
bx('Tablette', M, 0, -18, 140.5, 100, 34, 3.4, FO, .8); bx('Nez_tablette', M, 0, -35, 141, 104, 3.4, 5, LA, 1.4)
bx('Dessus_zinc', M, 4, -18, 142.6, 76, 27, .8, 'zinc', .2)
for x in (-44, 44):
    plaque('Console_tablette', [[(0, 0), (30, 0), (30, -3), (20, -8), (7, -17), (4, -28), (0, -28)], cercle(8, -8, 3.4), cercle(17, -4.6, 2.0), cercle(4.4, -18, 2.0)], 2.2, M@base3((x, -2.6, 139.5), -UY, -UX), LM, .4)
    for z in (137, 115): vism(M, x, -5, z, 1.1)
riv_pan(M, -46, 142.3, 46, 142.3, -6, 0, .0) if False else None
for x in np.linspace(-44, 44, 9): vis(M@V3((x, -32.4, 142.2)), UZ, .8, AC, rondelle=False)
bx('Sebile', M, -30, -20, 143.6, 20, 16, 1.6, 'bronze', .5)
for x in (-40.5, -19.5): bx('Bord_sebile', M, x, -20, 145, 1.4, 17, 2.6, 'bronze', .4)
for y in (-28.5, -11.5): bx('Bord_sebile_b', M, -30, y, 145, 22, 1.4, 2.6, 'bronze', .4)
def jeton(p, mat='zinc'):
    tour('Jeton', [(0, -.35), (2.1, -.35), (2.3, 0), (2.1, .35), (1.4, .28), (1.2, .5), (0, .5)], repere(p, UZ), mat, 16)
for x, y in ((-34, -22), (-29, -17), (-26, -23), (-31, -24)): jeton(M@V3((x, y, 144.6)), rnd.choice(('zinc', LM, AC)))
Jt = pivot('jeton', M@V3((8, -22, 143.3)), None, None)
with pris(Jt): jeton(M@V3((8, -22, 143.3)), LA); texte('1', Matrix.Translation(M@V3((8, -22, 143.79))), 2.4)
bx('Fente_jeton', M, 8, -6.2, 143.4, 14, 3, 1.4, LA, .4); bx('Noir_fente', M, 8, -6.2, 144.2, 9, .9, .2, 'trou', 0)
ancre('interaction', M@V3((8, -36, 143)), DIR(0), action='payer')
ancre('poste', (0, 0, 141), (0, -1, 0), metier='caissiere')
for i, d in enumerate((200, 275, 350)): ancre('file', M@V3((0, -d*.6-30, 0)), (0, 1, 0), rang=i)

# ================================================================ lanterne vitrée : pans, guichet, pan condamné, porte scellée
def meneaux(a, guichet=False):
    M = Fa(a)
    for x in (-52, 52): bx('Montant_vitre', M, x, -1, 229, 4.4, 5.6, 178, FO, .7)
    zt = 310 if guichet else 270      # le guichet client monte plus haut : la tête doit se voir depuis l'étal
    bx('Traverse_haute', M, 0, -1.2, zt, 106, 5.6, 4, FO, .7); bx('Jonc_traverse', M, 0, -4, zt, 104, 1.6, 1.6, LA, .4)
    bx('Vitre_imposte', M, 0, .3, (zt+320)/2, 101, .5, 317-zt, 'verre', 0)
    for x in (-25, 0, 25): bx('Fer_imposte', M, x, -.6, (zt+320)/2, 1.6, 2.2, 318-zt, LM, .25)
    # imposte en plein cintre rayonnant
    tuyau('Cintre_imposte', [M@V3((48*math.cos(t), -1, zt+2+(40 if not guichet else 7)*math.sin(t))) for t in np.linspace(0, pi, 13)], 1.3, LM, lisse=False, n=6)
    for x in (-52, 52):
        for z in (146, 196, 246, zt, 312): vism(M, x, -4, z, .9, AC)
    if not guichet:
        bx('Allege', M, 0, .2, 150, 101, 1.8, 22, VE, .3); bx('Jonc_allege', M, 0, -1.6, 162, 102, 2.6, 2.6, LA, .6)
        riv_pan(M, -44, 145, 44, 145, -.6, 8.0, .75)
    return M
for a in (315, 90, 270):
    M = meneaux(a)
    bx('Vitre_pan', M, 0, .3, 215, 101, .5, 104, 'verre', 0)
    for x in (-33, 33): bx('Fer_pan', M, x, -.7, 215, 1.8, 2.4, 106, LM, .25)
    bx('Fer_pan_h', M, -42 if a == 90 else 42, -.7, 232, 18, 2.4, 1.8, LM, .25)
M = Fa(270)  # un carreau remplacé par une tôle
bx('Carreau_tole', M, -42.5, -.4, 186, 17, 1.2, 44, 'tole', .3)
for x in (-49, -36):
    for z in (168, 204): vism(M, x, -1.0, z, .7, AC)
for a in (135, 225):
    M = meneaux(a); bx('Vitre_pan', M, 0, .3, 215, 101, .5, 104, 'verre', 0); bx('Fer_pan', M, 0, -.7, 215, 1.8, 2.4, 106, LM, .25)
# pan condamné
M = meneaux(45)
bx('Tole_condamnee', M, 0, -1.4, 207, 101, 2.0, 92, 'tole_rouillee', .4)
bx('Couvre_joint', M, 0, -2.8, 207, 8, 1.2, 92, 'tole', .3)
for x in (-46, -3, 3, 46): riv_pan(M, x, 167, x, 250, -2.4, 8.2, .9)
for z in (165.5, 250): riv_pan(M, -40, z, 40, z, -2.4, 8.0, .9)
bx('Cache_guichet', M@Matrix.Translation((-22, 0, 214))@Matrix.Rotation(-.09, 4, 'Y'), 0, -3.6, 0, 38, 1.6, 46, 'tole', .5)
for x, z in ((-16, 20), (16, 20), (-16, -20), (16, -20), (0, 20), (0, -20)): vism(M@Matrix.Translation((-22, 0, 214))@Matrix.Rotation(-.09, 4, 'Y'), x, -4.4, z, 1.1, 'bronze')
plaque_id(M@V3((-22, -4.45, 214)), DIR(45), [('GUICHET 8', 3.8), ('CONDAMNE', 3.8)], 30, 14, mat='fer_blanc')
bx('Etagere_cle', M, 20, -10, 176, 46, 17, 2.4, FO, .6); bx('Rebord_etagere', M, 20, -18.4, 177.8, 46, 1.4, 1.6, LM, .4)
for x in (2, 38):
    plaque('Console_etagere', [[(0, 0), (13, 0), (0, -13)], cercle(3.6, -3.6, 2.0)], 1.6, M@base3((x, -2.4, 174.8), -UY, -UX), LM, .3)
# la clé de remontage : carré de 9 au bout, poignée en T
kz = 179.4
cyl('Cle_tige', M@V3((8, -11, kz)), M@V3((32, -11, kz)), 2.1, AP, 10); cyl('Cle_traverse', M@V3((32, -18, kz)), M@V3((32, -4, kz)), 2.2, LA, 10)
bx('Cle_carre', M, 7, -11, kz, 6, 4.8, 4.8, AC, .5); bx('Cle_trou', M, 3.9, -11, kz, .3, 1.8, 1.8, 'trou', 0)
for y in (-18.4, -3.6): tour('Pomme_cle', [(0, -2.6), (3.0, -1.2), (3.0, 1.2), (0, 2.6)], repere(M@V3((32, y, kz)), M.to_3x3()@UY), LA, 12)
ancre('interaction', M@V3((20, -24, 178)), DIR(45), action='remonter_au_carre_9')
# totalisateur des envois, contre la porte : fond noir qui détache le buste, train de laiton (module 1,2)
Ftot = base3((0, 125, 250), UX, -UY)          # local x = X, y = Z - 250, z = vers le guichet
plaque('Platine_total', [[(-40, -48), (40, -48), (46, -40), (46, 30), (30, 46), (-30, 46), (-46, 30), (-46, -40)]], 1.6, Ftot, 'fonte', .4)
for x, y in ((-42, -42), (42, -42), (-42, 28), (42, 28), (-27, 43), (27, 43)):
    cyl('Entretoise_total', Ftot@V3((x, y, 0)), Ftot@V3((x, y, -13)), 1.5, FO, 8); vis(Ftot@V3((x, y, .8)), -UY, 1.3, LM)
for x in (-42, 42): boite('Lisse_total', (x, 137.5, 250), (6, 3, 86), FO, .6)
MT = 2.0
A1 = Ftot@Matrix.Translation((-19, -18, 4)); roue('Total_22', MT, 22, 2.4, A1, LA, .03, trou=3.0, bras=5)
a1 = RAD(55); A2, p2 = engrener(A1, MT, 22, 12, a1, 0.); roue('Total_12', MT, 12, 3.0, A2@Matrix.Rotation(p2, 4, 'Z'), AC, -.03*22/12, trou=2.4)
A3, p3 = engrener(A2, MT, 12, 16, RAD(0), p2); roue('Total_16', MT, 16, 2.4, A3@Matrix.Rotation(p3, 4, 'Z'), LM, .03*22/16, trou=2.6)
for A_ in (A1, A2, A3):
    cyl('Axe_total', A_@V3((0, 0, -4)), A_@V3((0, 0, 3.0)), 2.0, AP, 10)
    tour('Ecrou_total', [(0, 1.4), (3.2, 1.4), (3.2, 2.6), (0, 3.6)], A_, FO, 8)
for i in range(5):
    x = -40+i*6.8; tour('Chiffre_total', arrondir([(0, -3.4), (5.2, -3.4), (5.2, 3.4), (0, 3.4)], .3), repere(Ftot@V3((x, 28, 3.4)), UX), 'email_blanc', 16)
    texte('30817'[i], base3(Ftot@V3((x, 28, 8.56)), UX, -UY), 4.6)
cyl('Axe_chiffres', Ftot@V3((-44.5, 28, 3.4)), Ftot@V3((-8.5, 28, 3.4)), 1.0, AP, 8)
for x in (-44.2, -8.6): boite('Palier_chiffres', (Ftot@V3((x, 28, 2.2))), (2.4, 4.4, 5), LM, .4)

# pan arrière : porte de scellement
M = meneaux(180)
bx('Porte_scellee', M, 0, -.8, 214, 98, 2.4, 108, VE, .6)
for x in (-44, 44): riv_pan(M, x, 168, x, 262, -2.0, 8.6, .9)
for z in (185, 243):
    bx('Penture', M, -30, -3, z, 44, 1.6, 6, FN, .5); tour('Gond', arrondir([(0, -6), (2.6, -6), (2.6, 6), (0, 6)], .5), M@Matrix.Translation((-52, -3.4, z)), FO, 14)
    for x in (-44, -30, -16): vism(M, x, -3.8, z, 1.0)
for z in (175, 214, 253):
    bx('Patte_scelle', M, 44, -3.2, z, 16, 1.6, 7, FO, .5); tour('Plomb_scelle', [(0, 0), (3.2, 0), (2.8, 1.6), (0, 2)], M@repere((48, -4, z), -UY), 'zinc', 16); vism(M, 39, -4, z, 1.0)
    cyl('Fil_scelle', M@V3((39, -4.5, z)), M@V3((48, -5, z)), .35, AC, 4)
tour('Judas', arrondir([(7, 0), (9, 0), (9, 2), (7.4, 2.4), (7, 0)], .4), M@repere((0, -2, 232), -UY), LA, 28); tour('Judas_verre', [(8.2, 1), (0, 1.6)], M@repere((0, -2, 232), -UY), 'verre_ambre', 28)
plaque_id(M@V3((0, -2.05, 196)), DIR(180), [('CAISSE VI-0273', 4.0), ('PROPRIETE DE LA FONDERIE', 2.4)], 44, 14)
# guichet du client : arc de laiton ajouré, barreaux hauts, lambrequin
M = meneaux(0, guichet=True)
for x in (-48, 48):
    bx('Jambage', M, x, -3, 222, 6, 7, 160, LA, 1.2)
    for z in np.arange(150, 300, 18): vism(M, x, -6.4, z, 1.0, 'bronze')
tuyau('Arc_guichet', [M@V3((48*math.cos(t), -4, 289+16*math.sin(t))) for t in np.linspace(0, pi, 31)], 2.4, LA, lisse=False, n=8)
for x in np.linspace(-40, 40, 11):
    top = 309; bas = 289+16*math.sqrt(max(1-(x/48)**2, 0))
    cyl('Barreau_guichet', M@V3((x, -3.4, bas)), M@V3((x, -3.4, top)), .8, AC, 6)
    tour('Pointe', [(0, -2.6), (1.3, -1), (.8, 0)], repere(M@V3((x, -3.4, bas+.5)), UZ), LA, 8)
# panneau du tarif et lampe de guichet au col de cygne
panneau('tarif_jetons', M@V3((-18, -7.3, 130)), DIR(0), 30)
bx('Support_tarif', M, -18, -5.6, 130, 33, 3, 16, LM, .5)
tuyau('Col_lampe', [M@V3(q) for q in ((52, -4, 262), (52, -12, 276), (48, -20, 277), (45, -22, 270.4))], 1.2, LA, n=8)
tour('Abat_jour', [(2, 5), (4, 4), (9, -1), (10, -2), (8.6, -2), (3, 3), (0, 3.6)], repere(M@V3((45, -22, 268)), UZ), VE, 24)
lampe_ampoule(M@V3((45, -22, 271)), (0, 0, -1), 1.6, cage=False, puissance=40., portee=4.)

# ================================================================ corniche, toit à ouïes
anneau('Frise', 130, 156, 318, 334, VE, 1.2); anneau('Jonc_frise_bas', 148, 160, 315, 320, LA, 1.4); anneau('Larmier', 130, 167, 334, 340, FO, 1.6)
anneau('Jonc_larmier', 160, 169, 339, 342, LM, .8)
for a in range(0, 360, 45):
    M = Fa(a)
    for x in np.linspace(-50, 50, 7):
        bx('Denticule', M, x, -8.5, 331.5, 5, 6, 5, FO, .8)
    riv_pan(M, -52, 322, 52, 322, -5.0, 7.5, .9)
    # lambrequin de tôle découpée
    if a not in (0,):
        pts = [(-52, 0)]+[(-52+i*4, -4-4*abs(math.sin(i*pi/4))) for i in range(27) if i % 4 == 0]+[(52, 0)]
        plaque('Lambrequin', [pts]+[[(x-1.4, -3), (x, -4.4), (x+1.4, -3), (x, -1.6)] for x in range(-44, 48, 22)], 1.0, M@base3((0, -6.8, 316.5), UX, -UY), 'zinc', .2)
M = Fa(0)
bx('Enseigne_nom', M, 0, -8.6, 326, 62, 3, 14, LA, .8); texte('EUDOXIE', base3(M@V3((0, -10.3, 326)), UX, -UY), 8.6)
for x in (-28, 28): vism(M, x, -10.2, 326, 1.2, AC)
# toit à huit pans, arêtiers, puis lanterneau à ouïes
octo('Toit', [(167, 341), (150, 349), (128, 356), (108, 366), (90, 372)], 'zinc', 12)
for a in COINS:
    tuyau('Aretier', [P(a, r, z+1.2) for r, z in ((167, 341), (150, 349), (128, 356), (108, 366), (90, 372))], 2.2, LM, lisse=False, n=6)
    tour('Epi', [(0, 0), (3, .5), (2, 4), (3, 6), (0, 9)], repere(P(a, 163, 342), UZ), LA, 12)
for a in range(0, 360, 45):
    for t in (-.3, .3):
        cyl('Joint_debout', P(a, 162*CI, 344)+TAN(a)*t*125, P(a, 90*CI, 373)+TAN(a)*t*68, .7, 'zinc', 4)
anneau('Bahut', 68, 92, 370, 376, FO, 1.0)
octo('Ame_lanterneau', [(64, 375), (64, 402)], 'trou')
for a in COINS: bx('Poteau_lanterneau', Matrix.Rotation(RAD(a), 4, 'Z'), 0, -80, 389, 6, 7, 28, FO, 1.0)
for a in range(0, 360, 45):
    for i in range(4):
        bx('Lame_ouie', Fa(a, 76*CI)@Matrix.Translation((0, 0, 380+i*6))@Matrix.Rotation(RAD(38), 4, 'X'), 0, 0, 0, 60, 10, 1.2, 'tole' if (a+i) % 7 else 'tole_rouillee', .3)
anneau('Sabliere_lanterneau', 60, 90, 402, 408, LM, 1.2)
octo('Chapeau', [(96, 407), (90, 411), (64, 420), (30, 430), (8, 434), (0, 434.5)], 'zinc', 12)
for a in COINS: tuyau('Aretier_chapeau', [P(a, r, z+.8) for r, z in ((95, 408), (64, 420.5), (30, 430.5), (8, 434.5))], 1.6, LM, lisse=False, n=6)
vapeur((0, -74, 392), (0, -1, .6), .7, .5, .6, 'chaleur'); vapeur((74, 0, 394), (1, 0, .8), .35, .25, .5, 'vapeur', .15)
# mât, couronne de haubans qui tient les huit tubes
cyl('Mat', (0, 0, 432), (0, 0, 492), 3.0, FO, 12)
tour('Boule', arrondir([(0, 0), (5, 2), (7, 7), (5, 12), (2, 14), (3, 17), (1, 19), (.6, 34), (0, 36)], .8), repere((0, 0, 488), UZ), LA, 24)
torique('Couronne_haubans', (0, 0, 436), 129, 1.4, FO, UZ, 64, 6)
for a in COINS:
    cyl('Hauban', (0, 0, 470), P(a, 128, 436), .7, AC, 6)
    q = P(a, 129, 436); tour('Attache_tube', [(3, -2.6), (5.0, -2.2), (5.0, 2.2), (3, 2.6)], repere(q, UZ), LA, 16); tour('Ridoir', [(0, -4), (1.6, -3), (1.6, 3), (0, 4)], repere(V3((0, 0, 470)).lerp(q, .72), q-V3((0, 0, 470))), LM, 8)
for k in range(4): a = 45+90*k; cyl('Jambe_couronne', P(a, 129, 436), P(a, 60, 421), 1.3, FO, 8)
tour('Moyeu_mat', arrondir([(3, -5), (7, -4), (7, 4), (3, 5)], .6), repere((0, 0, 470), UZ), FO, 20)
# plafond et lampe de la loge
anneau('Plafond', 30, 140, 317, 320, 'tole', .4); octo('Trappe', [(0, 318), (32, 318), (32, 320), (0, 320)], FO)
for a in COINS: cyl('Nervure_plafond', P(a, 30, 317), P(a, 146, 317), 1.6, FO, 6)
cyl('Tige_lampe', (26, 24, 318), (26, 24, 303), .8, LA, 6)
tour('Abat_loge', [(2, 7), (6, 5), (14, -1), (15, -2.4), (13.4, -2.4), (4, 4), (0, 5)], repere((26, 24, 297), UZ), VE, 28)
lampe_ampoule((26, 24, 303), (0, 0, -1), 2.6, puissance=110., portee=6.)
ancre('lampe', (0, -74, 292), (0, 0, -1), UY, puissance=45, couleur=[1.0, .66, .3], portee=3.0, angle=360, ombre=False, groupe='rue')
# chemin de câbles d'un poteau : 110 V sur porcelaine
for z in (60, 110, 170, 230, 290):
    tour('Isolateur', [(0, 0), (2.4, 0), (2.4, 1.4), (1.4, 2), (2.4, 2.8), (2.0, 4.6), (0, 5)], repere(P(202.5, 152, z), DIR(202.5)), 'porcelaine', 12)
tuyau('Cable_110', [P(202.5, 156, z) for z in (30, 60, 110, 170, 230, 290, 316)], 1.0, 'peinture_noire', lisse=False, n=6)
flexible([P(202.5, 156, 30), P(196, 152, 22), Fa(180)@V3((8, -6, 24))], 1.0)

# buste entier agrandi de 26 % au-dessus du grain de pivot : il doit se lire depuis l'étal (couronne et came inchangées)
bpy.context.view_layer.update()
K = 1.26; PIV = V3((0, 0, 141))
def SP(v): return PIV+(V3(v)-PIV)*K
def IP(v): return PIV+(V3(v)-PIV)/K          # cible voulue dans le kiosque -> consigne du bras
SK = Matrix.Translation(PIV)@Matrix.Scale(K, 4)@Matrix.Translation(-PIV)
def _descend(o):
    for c in o.children: yield c; yield from _descend(c)
_sous = [o for o in _descend(B) if not o.name.startswith(('Couronne_buste', 'Moyeu_couronne', 'Came_clapets', 'Moyeu_came'))]+[Cz_] 
_W = {o: o.matrix_world.copy() for o in _sous}
for o in _sous:                               # parents avant enfants
    W = _W[o]
    if o.type == 'FONT': Wn = SK@W
    else:
        Wn = Matrix.Translation(SP(W.translation))@W.to_quaternion().to_matrix().to_4x4()
        if o.type in ('MESH', 'CURVE'):
            if o.data.users > 1: o.data = o.data.copy()
            o.data.transform(Wn.inverted()@SK@W)
    o.matrix_world = Wn; bpy.context.view_layer.update()
    if 'repos' in o: o['repos'] = [list(r) for r in o.matrix_local]
REST = {n: b['W'].copy() for n, b in BRAS.items()}
for b in BRAS.values():
    for c in 'SEW': b[c] = SP(b[c])
    b['l1'] *= K; b['l2'] *= K
main_d = SP(main_d)

# ================================================================ cycles
def R_(a): return Matrix.Rotation(RAD(a), 4, 'Z')
def pose_bras(nom, W1, a, E1=None):
    """pose un bras : cible du poignet W1 dans le repère du buste, buste tourné de a degrés"""
    b = BRAS[nom]; S, E, W = b['S'], b['E'], b['W']; E1 = cinematique2(S, W1, b['l1'], b['l2'], b['pli'])
    d = V3(W1)-E1; W1 = E1+d.normalized()*(W-E).length
    for p, q0, q1, r0, r1 in ((b['U'], S, S, E-S, E1-S), (b['C'], E, E1, W-E, W1-E1)):
        bpy.context.view_layer.update(); q = r0.rotation_difference(r1)
        p.matrix_world = R_(a)@Matrix.Translation(q1)@q.to_matrix().to_4x4()@Matrix.Translation(-q0)@anim_repos(p); bpy.context.view_layer.update()
    return E1, W1
from anim import _repos_monde as anim_repos
def cles(t, K):
    """interpolation douce entre clés [(t, valeur)] ; valeur : nombre ou triplet"""
    if t <= K[0][0]: return np.array(K[0][1], float)
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            u = (t-t0)/(t1-t0); u = u*u*(3-2*u); return np.array(v0, float)*(1-u)+np.array(v1, float)*u
    return np.array(K[-1][1], float)
def etat(a, poses={}, tete=(0, 0, 0), aig=0.):
    tourner(B, z=a); tourner(Pn, z=-a*4.0); bpy.context.view_layer.update()
    for n in BRAS: pose_bras(n, SP(poses.get(n, REST[n])), a); tourner(BRAS[n]['Po'])
    tourner(T, x=tete[0], y=tete[1], z=tete[2]); tourner(Ag, y=aig); bpy.context.view_layer.update()
def repos(t):
    etat(5*onde(t), {'recoit_g': REST['recoit_g']+V3((0, 0, 2.2*onde(t, 1, .2))), 'recoit_d': REST['recoit_d']+V3((0, 0, 1.8*onde(t, 1, .6))), 'compte': REST['compte']+V3((0, 0, 1.2*max(0, onde(t, 2))))},
         tete=(4+2*onde(t, 2), -7+2*onde(t), 11+9*onde(t, 1, .25)), aig=-28+3*onde(t, 3))
    tourner(E, z=150*onde(t, 5)); tourner(anc, z=9*math.copysign(min(1, abs(onde(t, 5, .25))*2), onde(t, 5, .25)))
    tourner(Fl, y=2*onde(t, 2))
    for V_ in VL: tourner(V_)
    for g in BIL: placer(g)
    for k in ouv: tourner(ouv[k])
    tourner(Wr); tourner_cart(0)
def tourner_cart(mode, pos=None, d=None):
    if pos is None: tourner(Cz); return
    q = V3(BRAS['renvoie']['dv']).rotation_difference(V3(d))
    Cz.matrix_world = Matrix.Translation(V3(pos))@q.to_matrix().to_4x4()@Matrix.Translation(-main_d)@anim_repos(Cz); bpy.context.view_layer.update()
def main_monde(a):
    bpy.context.view_layer.update(); p = BRAS['renvoie']['Po']; M_ = p.matrix_world@anim_repos(p).inverted()
    return M_@main_d, (M_.to_3x3()@BRAS['renvoie']['dv']).normalized()
AD = -112.5   # départ servi (az du coin 6), le buste se tourne de ce côté
def travail(t):
    a = float(cles(t, [(0, 0), (.14, 0), (.26, 67.5*0-22.5), (.34, -22.5), (.56, -22.5), (.68, AD), (.80, AD), (.95, 0), (1, 0)]))
    rv = V3(cles(t, [(0, REST['renvoie']), (.45, REST['renvoie']), (.58, (-34, -28, 196)), (.70, IP((-14, -52, 190))), (.76, IP((-5, -50, 192))), (.82, (-24, -36, 190)), (1, REST['renvoie'])]))
    rg = V3(cles(t, [(0, REST['recoit_g']), (.12, REST['recoit_g']), (.28, IP((-9, -57, 196))), (.36, IP((-9, -57, 196))), (.46, (-34, -34, 204)), (1, REST['recoit_g'])]))
    rd = V3(cles(t, [(0, REST['recoit_d']), (.08, (30, -44, 208)), (.16, (32, -40, 200)), (.3, IP((9, -57, 198))), (.36, IP((10, -55, 196))), (.5, REST['recoit_d']), (1, REST['recoit_d'])]))
    cp = V3(cles(t, [(0, REST['compte']), (.40, REST['compte']), (.44, (16, -40, 189)), (.47, (5, -41, 189)), (.50, (14, -39, 193)), (.53, (3, -40, 193)), (.56, (12, -38, 197)), (.60, REST['compte']), (1, REST['compte'])]))
    etat(a, {'renvoie': rv, 'recoit_g': rg, 'recoit_d': rd, 'compte': cp},
         tete=(float(cles(t, [(0, 0), (.3, 9), (.42, 16), (.56, 16), (.66, 0), (.76, 8), (1, 0)])), 0, float(cles(t, [(0, 0), (.1, 12), (.3, -6), (.5, 8), (.65, -14), (.8, 0), (1, 0)]))),
         aig=float(cles(t, [(0, -28), (.15, -28), (.22, 12), (.25, 6), (.45, 8), (.50, 22), (.53, 18), (.58, 40), (.62, 36), (.9, 36), (1, -28)])))
    tourner(E, z=150*onde(t, 7)); tourner(anc, z=9*math.copysign(min(1, abs(onde(t, 7, .25))*2), onde(t, 7, .25)))
    tourner(Fl, y=float(cles(t, [(0, 0), (.12, 0), (.18, 13), (.22, -5), (.26, 3), (.32, 0), (1, 0)])))
    for k in ouv:
        o = 0.
        if k == 5: o = float(cles(t, [(0, 0), (.69, 0), (.73, 1), (.79, 1), (.82, 0), (.85, .12), (.87, 0), (1, 0)]))
        if k == 7: o = float(cles(t, [(0, 0), (.24, 0), (.29, 1), (.36, 1), (.39, 0), (1, 0)]))
        tourner(ouv[k]) if not o else None
        if o:
            ax = TAN(COINS[k]); ouv[k].matrix_local = Matrix([list(r) for r in ouv[k]['repos']]); W0 = ouv[k].matrix_local.copy(); c = W0.translation
            ouv[k].matrix_local = Matrix.Translation(c)@Matrix.Rotation(RAD(-68*o), 4, ax)@Matrix.Translation(-c)@W0
    for i, g in enumerate(BIL):
        dx = float(cles(t, [(0, 0), (.43+i*.04, 0), (.455+i*.04, 1), (.92, 1), (.98, 0), (1, 0)]))
        v = Fb.to_3x3()@V3((2.6*K*dx*(1 if i % 2 else -1), 0, 0)); placer_b(g, a, v)
    for i, V_ in enumerate(VL): tourner(V_)
    u = float(cles(t, [(0, 0), (.68, 0), (.96, 1), (1, 1)])); tourner(Wr, z=-1440*u)
    # la cartouche : en main, puis poussée dans la bouche, avalée par le tube ; la suivante sort du panier hors champ
    bpy.context.view_layer.update(); pm, dm = main_monde(a)
    bouche = P(AD, 70, 192)
    if t < .755: tourner_cart(0, pm, dm) if t > .001 else tourner_cart(0)
    elif t < .80:
        u2 = (t-.755)/.045; p0 = P(AD, 60, 192); tourner_cart(1, p0.lerp(P(AD, 84, 192), u2*u2), DIR(AD))
    elif t < .90: tourner_cart(1, P(AD, 90, 193), DIR(AD))
    elif t < .999: tourner_cart(0, pm, dm)
    else: tourner_cart(0)
def placer_b(g, a, v):
    g.matrix_local = Matrix.Translation(g.parent.matrix_world.inverted().to_3x3()@(R_(a).to_3x3()@v))@Matrix([list(r) for r in g['repos']])
def refus(t):
    a = 0.
    cp = REST['compte']
    rd = V3(cles(t, [(0, REST['recoit_d']), (.2, (27, -44, 196)), (.4, (30, -40, 214)), (.62, (27, -46, 188)), (.72, (22, -52, 185)), (1, REST['recoit_d'])]))
    rg = V3(cles(t, [(0, REST['recoit_g']), (.3, REST['recoit_g']), (.45, (-30, -40, 232)), (.8, (-30, -40, 232)), (1, REST['recoit_g'])]))
    etat(a, {'recoit_d': rd, 'recoit_g': rg},
         tete=(float(cles(t, [(0, 0), (.2, 12), (.4, -4), (1, 0)])), 0, float(cles(t, [(0, 0), (.42, 0), (.5, 17), (.58, -17), (.66, 14), (.74, -8), (.82, 0), (1, 0)]))),
         aig=float(cles(t, [(0, -28), (.14, 20), (.22, 6), (.34, -60), (.82, -60), (1, -28)])))
    tourner(E, z=150*onde(t, 5)); tourner(anc, z=9*math.copysign(min(1, abs(onde(t, 5, .25))*2), onde(t, 5, .25)))
    tourner(Fl, y=float(cles(t, [(0, 0), (.14, 0), (.2, 17), (.27, 5), (.34, 11), (.5, 9), (.6, 0), (1, 0)])))
    # le jeton part à la balance, pèse faux, revient claquer sur la tablette
    p0 = Fa(0)@V3((8, -22, 143.6))
    off = cles(t, [(0, (0, 0, 0)), (.08, (0, 14, 3)), (.18, (16, 36, 20)), (.34, (16, 36, 17)), (.55, (6, 20, 24)), (.68, (0, 6, 6)), (.76, (0, -4, 0)), (.80, (0, -5, 2.5)), (.84, (0, -5.5, 0)), (.94, (0, 0, 0)), (1, (0, 0, 0))])
    Jt.matrix_local = Matrix.Translation(V3(tuple(off)))@Matrix([list(r) for r in Jt['repos']])
    for V_ in VL: tourner(V_)
    for g in BIL: placer(g)
    for k in ouv: tourner(ouv[k])
    tourner(Wr); tourner_cart(0)
def parle(t):
    repos(t)
    for i, V_ in enumerate(VL): tourner(V_, x=42*abs(onde(t, 5, i*.13))*(.25+.75*abs(onde(t, 1))))
    tourner(T, x=4*onde(t, 2), z=8*onde(t)); tourner(Ag, y=-28+40*abs(onde(t, 3))*max(0, onde(t, 1)))
def peur(t):
    u = float(cles(t, [(0, 0), (.18, 1), (.8, 1), (1, 0)]))
    K = {'recoit_g': (-12, -24, 220), 'recoit_d': (12, -24, 225), 'compte': (8, -26, 208), 'renvoie': (-10, -28, 204)}
    etat(3*onde(t, 9)*u, {n: REST[n].lerp(V3(v), u) for n, v in K.items()}, tete=(12*u, 0, 24*u*onde(t, 2)), aig=-28+(-107)*u)
    tourner(E, z=150*onde(t, 5)); tourner(anc, z=9*math.copysign(min(1, abs(onde(t, 5, .25))*2), onde(t, 5, .25)))
    tourner(Fl)
    for V_ in VL: tourner(V_)
    for g in BIL: placer(g)
    for k in ouv: tourner(ouv[k])
    tourner(Wr); tourner_cart(0)
def jt0(f):
    def g(t):
        Jt.matrix_local = Matrix([list(r) for r in Jt['repos']]); f(t)
    return g
def cz_suit(f):
    def g(t):
        jt0(f)(t)
        pm, dm = main_monde(0); tourner_cart(0, pm, dm)
    return g
cycle('repos', 4.0, cz_suit(repos)); cycle('travail', 6.0, jt0(travail)); cycle('refus', 3.2, refus)
cycle('parle', 2.6, cz_suit(parle)); cycle('peur', 3.0, cz_suit(peur))

# ================================================================ collisions
anneau_c = [boite_col((0, 0, 70), (260, 110, 140)), boite_col((0, 0, 70), (110, 260, 140))]
boite_col((0, 0, 230), (200, 200, 190))
exporter(tolerer=('Ampoule', 'Filament', 'Graduation'), fiche=dict(titre='Caissière aux tubes', nom_propre='Eudoxie', matricule='CAISSE VI-0273', metier='caissière scellée de la Halle au Seau', fiche='docs/bestiaire/fixes/caissiere-aux-tubes.md',
              resume='Un kiosque à huit pans où un buste sans jambes pèse, compte au boulier et renvoie la monnaie par huit tubes.'), taille=(0, 0, 560))
