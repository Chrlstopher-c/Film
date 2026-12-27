# Guichetier à tiroirs (POL-ADM-02), Fixe K-B09 encastré dans la façade de l'agence. 150 x 70 x 290, saillie 25 (plan de façade y = -45).
# Silhouette : armoire de fonte à fronton, mur de dix-huit tiroirs sous une niche où deux bras courts pendent d'une crémaillère.
# Masses : tiroirs lourds en bas, niche creuse et claire au milieu, tête étroite (volet à trois lames) en haut.
# Asymétrie : à gauche tube de 60, pochoirs sur broche, barillet ; à droite presse à plomber, timbre, train d'engrenages, vanne rouge.
# Énergie : 110 V sur barres de cuivre et galets, moteur et train, huile aux vérins, Capillaire en pied (vanne d'isolement, purge).
# Geste : prend le pochoir, frappe, plombe, envoie la cartouche ; le tiroir claque quand il refuse.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from anim import _repos_monde
import random; rnd = random.Random(62)
demarrer('guichetier_a_tiroirs', 'creature', tol=.2)
# budget de 55 000 : visserie à quatre pans, dents à deux points de flanc, gaines à six pans, gravures en courbes simples
import meca as M_, base as B_, anim as A_
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    # tête bombée à six pans
    F_ = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    V = [F_@V3((r*1.2*math.cos(t), r*1.2*math.sin(t), -r*.5)) for t in np.arange(6)*math.pi/3]+[F_@V3((0, 0, r*.8))]
    maillage('Vis', [tuple(q) for q in V], [(j, (j+1) % 6, 6) for j in range(6)], mat, lisse=50.)
M_.vis = vis
_dev0 = M_._developpante
M_._developpante = lambda m, z, pa=14.5, trou=0., bras=0, moyeu=0., jante=0., k=None: _dev0(m, z, pa, trou, bras, moyeu, jante, 2)
def flexible(pts, r=.38, mat='fer_noir'):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); k = max(6, int(L/(r*4.2))); P = lissage(pts, k*2+1)
    tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=5)
    collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r)
_barre0 = barre
def barre(nom, a, b, r, mat, bv=.04, n=None): return _barre0(nom, a, b, r, mat, bv if r >= 1.8 else 0, n)
B_.barre = M_.barre = barre
_texte0 = texte
def texte(txt, Mx, h, mat='encre'):
    o = _texte0(txt, Mx, h, mat, .03); o.data.resolution_u = 1; return o
M_.texte = texte
_plaque0 = plaque
def plaque(nom, contours, ep, Mx, mat, biseau=.05): return _plaque0(nom, contours, ep, Mx, mat, 0 if biseau <= .16 else biseau)
M_.plaque = plaque
_boite0 = boite
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if max(dims) > 12 and min(dims) >= 2: return _boite0(nom, centre, dims, mat, biseau, Mx, sans)
    c, h = V3(centre), V3(dims)*.5
    V = [(c.x+sx*h.x, c.y+sy*h.y, c.z+sz*h.z) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    o = maillage(nom, V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def rivets_ligne(a, b, n, pas, r, mat='bronze'):
    a, b = V3(a), V3(b); n = V3(n).normalized(); k = max(2, int(round((b-a).length/pas))+1); u = n.orthogonal().normalized(); w = n.cross(u); V = []; Fc = []
    for i in range(k):
        c = a.lerp(b, i/(k-1)); o = len(V); V += [tuple(c+(u*math.cos(t)+w*math.sin(t))*r-n*r*.3) for t in np.arange(5)*1.2566]+[tuple(c+n*r*.65)]
        Fc += [(o+j, o+(j+1) % 5, o+5) for j in range(5)]
    maillage('Rivets', V, Fc, mat, lisse=75.)
def ressort(p, q, rayon, r, n, mat='acier'):
    p, q = V3(p), V3(q); Fr = repere(p, q-p); L = (q-p).length; k = int(n*8)
    tuyau('Ressort', [Fr@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*math.pi*n))) for t in np.linspace(0, 2*math.pi*n, k)], r, mat, lisse=False, n=4)

FO, FN, LA, LM, VE, AC, AP, CU, BZ, RO = 'fonte', 'fer_noir', 'laiton', 'laiton_mat', 'peinture_verte', 'acier', 'acier_poli', 'cuivre', 'bronze', 'tole_rouillee'
FV = -UY
def F(x, y, z): return base3((x, y, z), UX, -UY)          # repère de face : local x = X, y = Z, z = vers la rue
def v(p, r=.8, mat=AC, n=FV): vis(p, n, r, mat, rondelle=False)
def tete_riv(a, b, pas, r=.75, mat=BZ, n=FV): rivets_ligne(a, b, n, pas, r, mat)
def cyl(nom, a, b, r, mat, n=10): return barre(nom, a, b, r, mat, min(.25, r*.15), n)
def pl(nom, pts, ep, y, mat, trous=(), bis=.3):
    """tôle de face : contour en (x, z) monde, à la profondeur y"""
    return plaque(nom, [list(pts)]+[list(t) for t in trous], ep, F(0, y, 0), mat, bis)
def R4(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]

# ================================================================ caisson scellé dans la brique (y 0 à -45)
boite('Fond_caisson', (0, -1.2, 134), (134, 2.4, 268), FO, .5)
for x in (-66.5, 66.5): boite('Flanc_caisson', (x, -22, 134), (3, 43, 268), FO, .6)
boite('Sole', (0, -23, 2), (134, 46, 4), FO, .6); boite('Plafond_caisson', (0, -23, 266), (134, 46, 4), FO, .6)
boite('Plancher_niche', (0, -28, 129), (131, 40, 3), FO, .5); boite('Ciel_niche', (0, -28, 216.5), (131, 40, 3), FO, .5)
for z in (50, 110, 170, 230): boite('Nervure_fond', (0, .2, z), (132, 1.6, 4), FN, .4)
for x in (-34, 34): boite('Nervure_fond_v', (x, .1, 134), (4, 1.6, 264), FN, .4)
# tiges de scellement à bout fendu
for x in (-72, 72):
    for z in (24, 104, 186, 252):
        cyl('Tige_scel', (x, -45, z), (x, -3, z), 1.5, FN, 8); boite('Queue_carpe', (x, -3, z), (2.4, 5, 7), FN, .6); boite('Patte_scel', (x*.95, -43, z), (8, 3, 5), FN, .5)
# encadrement de fonte sur le nu de la façade
contour_ = [(-75, .9), (75, .9), (75, 262), (69, 268), (44, 268), (38, 281), (20, 288), (0, 290), (-20, 288), (-38, 281), (-44, 268), (-69, 268), (-75, 262)]
pl('Encadrement', contour_, 4.0, -45, FO, [R4(-65, 65, 6, 127), R4(-65, 65, 133.5, 214), R4(-65, 65, 219, 263)], .9)
tuyau('Jonc_encadrement', [V3((x*.975, -47.5, z-1.8 if z > 10 else z+2.2)) for x, z in contour_[1:]+contour_[:1]], 1.1, LM, lisse=False, n=6)
for s in (-1, 1):
    for z in np.arange(16, 262, 27.0): v((s*69.6, -47, z), 1.25, AC if rnd.random() > .2 else BZ)

# ================================================================ pied : ouïes, Capillaire, vanne d'isolement
boite('Socle', (0, -50, 9.5), (132, 8, 19), FO, 1.0); boite('Plinthe', (0, -53, 2.2), (138, 9, 4.4), FN, .8)
for i in range(9): boite('Ouie', (-58+i*5.6, -54.2, 11), (2.4, 1.0, 11), 'trou', .2); boite('Levre_ouie', (-56.4+i*5.6, -54.6, 11.4), (1.4, 1.6, 11.4), FN, .4)
# conduite de chaleur, sortie de façade à droite
conduite([(64, -46, 10.5), (64, -60, 10.5), (16, -60, 10.5), (6, -52, 10.5)], 2.3, CU, coude=4)
bride((59, -60, 10.5), UX, 2.3, FO, 6); bride((22, -60, 10.5), UX, 2.3, FO, 6)
VN = pivot('vanne', (44, -68, 10.5), None, FV)
tour('Corps_vanne', arrondir([(3.2, -5), (3.2, -4), (2.6, -3.6), (4.2, -1.6), (4.2, 1.6), (2.6, 3.6), (3.2, 4), (3.2, 5)], .5), repere((44, -60, 10.5), UX), LM, 16)
tour('Chapeau_vanne', [(2.6, 2), (2.6, 4), (1.5, 4.6), (.9, 6.5), (0, 6.5)], repere((44, -60, 10.5), FV), LM, 10)
cyl('Tige_vanne', (44, -62, 10.5), (44, -69, 10.5), .7, AP, 6)
with pris(VN):
    volant((44, -68.4, 10.5), FV, 6.4, 'peinture_rouge', 5)
    tour('Noix_volant', [(0, -1), (1.6, -1), (1.6, 1.2), (0, 1.4)], repere((44, -68.4, 10.5), FV), LA, 6)
cadran(repere((31, -61.5, 15), FV), 4.0, 8, 6, 4.0, 16, animer=(.03, 3.0)); cyl('Col_mano', (31, -60, 10.5), (31, -61.5, 11.5), 1.0, LA, 6)
conduite([(17, -60, 10.5), (17, -62, 5), (17, -62, 1.4)], .8, CU, coude=1.5); tour('Purgeur', [(0, 0), (1.8, 0), (1.8, 2), (.9, 3)], repere((17, -62, 0), UZ), LA, 8)
boite('Plot_purge', (17, -59, .8), (6, 8, 1.6), FN, .3)
vapeur((17, -64, 3), (0, -1, .15), .35, .08, .8, rythme=.14); vapeur((64, -55, 14), (.2, -.6, 1), .1, .03, .3, 'goutte', .4)
ancre('prise_vapeur', (55, -66, 10.5), FV)
plaque_id((-4, -54.1, 11), FV, [('FIXE P-0562', 2.6), ('A LA FONDERIE', 2.0)], 24, 11)

# ================================================================ dix-huit tiroirs à ressort, trois colonnes
Z0, HR = 20.0, 18.0
for x in (-63.5, -21, 21, 63.5): boite('Montant_tiroirs', (x, -48, 74), (4.6, 12.5, 112), FO, .8)
for k in range(7): boite('Traverse_tiroirs', (0, -49.5, Z0+k*HR), (131, 9.6, 2.6), FO, .3)
boite('Fond_tiroirs', (0, -15, 74), (130, 2, 108), 'trou', .2)
for x in (-64, -21, 21, 64):
    for k in range(7): v((x, -54.4, Z0+k*HR), 1.0, AC)
CX = (-42.2, 0, 42.2)
ANIM = {(1, 4): 'refus', (0, 3): 'classe'}            # colonne, rang (0 = bas)
TIR = {}; SPR = {}
def tiroir(c, r, out=0.):
    x, z = CX[c], Z0+HR*r+HR/2; bas = r == 0; y = -55.0-out
    mf = RO if bas else (VE if (c, r) not in ((2, 2),) else 'tole')   # un tiroir refait en tôle nue
    boite('Facade_tiroir', (x, y, z), (37.0, 2.6, 16.6), mf, .7)
    pl('Moulure_tiroir', R4(x-17.4, x+17.4, z-6.8, z+6.8), .9, y-1.5, BZ if bas else LM, [R4(x-15.6, x+15.6, z-5.2, z+5.2)], .25)
    mh = BZ if bas else (AP if r in (2, 3) else (LA if r != 5 else LM))
    hz = z-2.6
    tuyau('Poignee', [V3(q) for q in ((x-7, y-1.3, hz), (x-7, y-4.4, hz), (x-5.8, y-5.6, hz), (x+5.8, y-5.6, hz), (x+7, y-4.4, hz), (x+7, y-1.3, hz))], 1.15, mh, lisse=False, n=6)
    for s in (-1, 1): tour('Rosace', [(2.1, 0), (1.7, .9), (0, 1)], repere((x+s*7, y-1.2, hz), FV), mh, 6)
    # porte-étiquette et numéro
    num = c*6+(5-r)+1
    boite('Etiquette', (x, y-1.6, z+2.6), (13, .7, 5.0), 'email_blanc' if not bas else 'fer_blanc', .15)
    boite('Glissiere_etiq', (x, y-1.9, z-.2), (14.6, 1.0, .9), LM, 0)
    texte(f'{num:02d}', F(x, y-1.96, z+2.6), 3.6)
    for s in (-1, 1): v((x+s*16.2, y-1.8, z+s*5.9), .45, BZ if bas else LM)
    if bas:     # jamais demandés : coulures de vert-de-gris sous les rosaces
        for s in (-1, 1): boite('Coulure', (x+s*7+rnd.uniform(-.5, .5), y-1.35, z-5.6), (1.1, .3, rnd.uniform(3, 5)), CU, .1)
def caisse(c, r, out):
    """corps d'un tiroir qui sort : flancs, fond, pochoirs classés sur chant"""
    x, z = CX[c], Z0+HR*r+HR/2; y = -55.0-out
    for s in (-1, 1): boite('Flanc_tiroir', (x+s*17.2, y+17, z-1.2), (1.0, 33, 11), 'fer_blanc', .2)
    boite('Fond_tiroir', (x, y+17, z-6.6), (35, 33, 1.0), 'tole', .2); boite('Arriere_tiroir', (x, y+33, z-1.2), (35, 1.2, 11), 'tole', .2)
    for i in range(9):
        yy = y+4+i*3.1
        h = rnd.uniform(8.4, 10.6); boite('Plaque_classee', (x+rnd.uniform(-1.5, 1.5), yy, z-6.3+h/2), (30, .45, h), 'fer_blanc' if i % 4 else CU, .08)
for c in range(3):
    for r in range(6):
        if (c, r) in ANIM:
            p = pivot('tiroir_'+ANIM[(c, r)], (CX[c], -55, Z0+HR*r+HR/2)); TIR[ANIM[(c, r)]] = p
            with pris(p): tiroir(c, r); caisse(c, r, 0.)
            z = Z0+HR*r+HR/2; s = pivot('ressort_'+ANIM[(c, r)], (CX[c], -17, z)); SPR[ANIM[(c, r)]] = s
            with pris(s): ressort((CX[c], -17, z), (CX[c], -21.5, z), 3.6, .45, 3, AP)
        elif (c, r) == (2, 4):          # resté entrouvert : came fatiguée, ressort visible
            tiroir(c, r, 8.5); caisse(c, r, 8.5); z = Z0+HR*r+HR/2; ressort((CX[c]+18.8, -52, z-1), (CX[c]+18.8, -62, z-1), 1.3, .3, 6, AP)
            cyl('Ergot_ressort', (CX[c]+17, -62.5, z-1), (CX[c]+19.6, -62.5, z-1), .6, AC, 6); cyl('Ergot_ressort2', (CX[c]+18.8, -52, z-1), (CX[c]+21, -52, z-1), .6, AC, 6)
        else: tiroir(c, r)
# greffe : équerre rapportée sur le montant gauche, vis dépareillées
boite('Greffe_montant', (-63.5, -54.6, 66), (6.4, 1.4, 24), CU, .4)
for z, m in ((57, AC), (65, BZ), (76, LM)): v((-63.5, -56, z), 1.1, m)

# ================================================================ tablette du guichet (dessus à z = 133)
boite('Tablette', (0, -57.5, 130.6), (140, 27, 3.6), FO, .9)
boite('Dessus_zinc', (0, -57.5, 132.6), (134, 24, 1.0), 'zinc', .25)
cyl('Nez_tablette', (-70, -70.4, 130.8), (70, -70.4, 130.8), 2.0, LA, 10)
for s in (-1, 1): tour('Embout_nez', [(2.4, -1.4), (2.6, 1), (1.2, 2.4), (0, 2.6)], repere((s*70, -70.4, 130.8), (s, 0, 0)), LA, 10)
for x in (-63.5, -21, 21, 63.5):
    plaque('Console', [[(0, 0), (16, 0), (16, -2.5), (10, -4), (3.5, -8), (2.5, -13), (0, -13)], cercle(4.4, -4.2, 2.0), cercle(10, -2.2, 1.0)], 2.4, base3((x, -53.6, 129.2), FV, FV.cross(UZ)), LM, .4)
for x in np.linspace(-62, 62, 11): vis((x, -67.5, 133), UZ, .7, AC, rondelle=False)
# zone polie par les coudes des solliciteurs
boite('Poli', (-4, -68, 133.1), (34, 4.5, .2), AP, .05)

# ================================================================ niche : fond de tôle, casiers de cartouches, lampe
boite('Fond_niche', (0, -29, 173.5), (130, 2, 84), VE, .4)
for x in (-44, 0, 44):
    boite('Couvre_joint', (x, -30.4, 173.5), (5, 1.0, 82), FN, .3); tete_riv((x, -31, 138), (x, -31, 212), 9.0, .85)
tete_riv((-62, -30.2, 137), (62, -30.2, 137), 8.0); tete_riv((-62, -30.2, 212), (62, -30.2, 212), 8.0)
# tôle rapportée et barème du rebut : plaque percée de 24 motifs (POL-ADM-04)
pl('Piece_rapportee', R4(8, 38, 141, 166), 1.0, -30.4, RO, (), .3)
for x, z in ((10, 143), (36, 143), (10, 164), (36, 164), (23, 164)): v((x, -31.6, z), .9, BZ if x == 23 else AC)
pl('Grille_rebut', R4(-34, -14, 147, 162), .6, -30.8, 'fer_blanc', [cercle(-31+i*2.8, 150+j*3.4, .7, 6) for i in range(6) for j in range(4)], .1)
boite('Fond_grille', (-24, -30.2, 154.5), (19, .6, 14), 'trou', .1); texte('REBUT', F(-24, -29.99, 164.5), 3.0, LM)
for x in (-32, -16): v((x, -31.5, 148.2), .5); v((x, -31.5, 160.8), .5)
# barres de cuivre à 110 V sur porcelaine
for z in (206.5, 212):
    cyl('Barre_cuivre', (-64, -38, z), (64, -38, z), 1.1, CU, 8)
    for x in (-61, -2, 61): tour('Isolateur', [(0, 0), (2.2, 0), (2.2, 2), (1.2, 3), (2.0, 4.4), (1.4, 8), (0, 8.4)], repere((x, -29.5, z), FV), 'porcelaine', 10)

# ================================================================ crémaillère et rail
M_C, ZR, YR = .8, 186.0, -51.0
cremaillere('Cremaillere', M_C, 48, 3.0, 3.6, F(0, YR, ZR), AC)
boite('Rail', (0, YR, 180.6), (130, 6.4, 5.2), FO, .8); boite('Lisse_rail', (0, -54.6, 179.2), (130, 1.2, 2.4), AP, .3)
for s in (-1, 1):
    boite('Chevalet_rail', (s*63.6, -46, 181), (4, 17, 13), FO, 1.0)
    for z in (177, 186): v((s*63.6, -54.8, z), 1.2, AC)
    cyl('Butee', (s*61.6, YR, 186), (s*57.5, YR, 186), 2.4, BZ, 10)
RP = M_C*18/2

# ---------------- chariots, bras courts
L1 = L2 = 21.0; DIR0 = V3((0, -.12, -1)).normalized(); TIP = 8.0
BR = {}
def main_pince(W, s, mat):
    d = DIR0
    tour('Poignet', arrondir([(0, -2.8), (3.8, -2.4), (4.6, 0), (4.6, 2.0), (0, 3.0)], .5), repere(W, d), mat, 12)
    tour('Bague_poignet', [(4.5, -.9), (5.2, 0), (4.5, .9)], repere(W+d*.6, d), FN, 12)
    lat = V3((1, 0, 0)); up = d.cross(lat).normalized()
    couronne_vis(repere(W+d*2.6, d), 3.2, 3, .55)
    for k, an in enumerate((1.57, 3.67, 5.76)):
        r = lat*math.cos(an)+up*math.sin(an); p0 = W+d*2+r*3.3; p1 = W+d*5.0+r*6.6; p2 = W+d*(TIP+1.0)+r*3.3
        cyl('Phalange', p0, p1, 1.55, FN, 6); cyl('Phalange2', p1, p2, 1.2, AP, 6)
        tour('Noeud', [(0, -1.8), (2.0, -.8), (2.0, .8), (0, 1.8)], repere(p1, lat if k == 0 else d.cross(r)), LA, 8)
        tour('Bout', [(1.2, -1.2), (1.6, .6), (0, 1.8)], repere(p2, p2-p1), BZ, 6)
def chariot(nom, s, xc):
    """s = -1 gauche, +1 droite"""
    ch = pivot('chariot_'+nom, (xc, YR, ZR))
    with pris(ch):
        zc = ZR+RP
        pl('Joue_chariot', [(xc-9, 172), (xc+9, 172), (xc+9, 184), (xc+6, 190), (xc+7.4, 203), (xc+5, 212), (xc+2, 212), (xc+2, 209), (xc-2, 209), (xc-2, 212), (xc-5, 212), (xc-7.4, 203), (xc-6, 190), (xc-9, 184)], 1.4, -57.2, FO if s < 0 else LM,
           [cercle(xc, zc, 4.0), cercle(xc, zc+12, 4.4), cercle(xc-5.4, 176.5, 1.2), cercle(xc+5.4, 176.5, 1.2)], .35)
        pl('Joue_arriere', [(xc-9, 172), (xc+9, 172), (xc+9, 190), (xc+5, 212), (xc-5, 212), (xc-9, 190)], 1.2, -46.6, FO)
        for x, z in ((-7.5, 186), (7.5, 186), (-5, 209), (5, 209)): v((xc+x, -58.2, z), .9, AC)
        for x in (-5.4, 5.4):
            tour('Galet', arrondir([(0, -3), (2.9, -3), (3.4, -2), (3.4, 2), (2.9, 3), (0, 3)], .4), repere((xc+x, YR, 174.8), UY), BZ, 14)
            cyl('Axe_galet', (xc+x, -58.6, 174.8), (xc+x, -46, 174.8), .9, AP, 8)
        boite('Entretoise_basse', (xc, -51.8, 171), (16, 11, 2.6), FO, .5)
        # moteur à collecteur derrière la roue menante, frotteurs sur les barres
        zm = zc+12.0
        tour('Moteur', arrondir([(0, 0), (4.6, 0), (5.0, 1), (5.0, 2.2), (4.2, 2.6), (4.2, 3.4), (5.0, 3.8), (5.0, 7), (3.0, 8), (0, 8)], .3), repere((xc, -46.6, zm), UY), FN, 14)
        cyl('Arbre_moteur', (xc, -57.6, zm), (xc, -45, zm), 1.0, AP, 8); cyl('Arbre_pignon', (xc, -59, zc), (xc, -46, zc), 1.4, AP, 8)
        boite('Porte_frotteur', (xc+s*4, -41, 209), (2.4, 9, 9), 'porcelaine', .5)
        for z in (206.5, 212): boite('Frotteur', (xc+s*4, -38.2, z), (3.2, 3.6, 2.6), 'charbon', .4)
        flexible([(xc+s*4, -42, 205), (xc+s*9, -45, 200), (xc+s*6, -45.5, 191)], .7, FN)
        graisseur((xc-s*6.3, -57.7, 195), FV, .8)
        # chape d'épaule
        S = V3((xc, -61, 169))
        boite('Chape_epaule', (xc, -58, 172), (8, 6, 7), LM, 1.0)
    pg = pivot('roue_'+nom, (xc, YR, zc), ch, FV); Mx = F(xc, YR, zc)@Matrix.Rotation(math.radians(10), 4, 'Z')
    with pris(pg):
        roue('Pignon_cremaillere_'+nom, M_C, 18, 3.0, Mx, LA, trou=1.4, bras=5); tour('Moyeu_p', [(2.4, -2.4), (2.4, 2.6), (0, 3.0)], repere((xc, YR, zc), FV), AC, 8)
    C2, p2 = engrener(F(xc, YR, zc), M_C, 18, 12, math.radians(90), math.radians(10))
    mn = pivot('menante_'+nom, C2.translation, ch, FV)
    with pris(mn):
        roue('Roue_menante_'+nom, M_C, 12, 2.6, C2@Matrix.Rotation(p2, 4, 'Z'), AC, trou=1.0); tour('Ecrou_m', [(1.8, 1.2), (1.8, 2.4), (0, 2.6)], repere(C2.translation, FV), LA, 6)
    W = V3((xc-s*4, -63, 148.5)); E = cinematique2(S, W, L1, L2, (s, -.1, .15))
    U = pivot(nom+'_epaule', S, ch); C = pivot(nom+'_coude', E, U); P = pivot(nom+'_poignet', W, C)
    dA = (E-S).normalized(); dB = (W-E).normalized(); ax = V3((0, 1, 0))
    with pris(U):
        tourillon(S, ax, 4.4, 7.4, LM, 6)
        for q in (-2.6, 2.6): longeron(S, E, ax, 3.6, 3.0, 1.0, q, LA if q < 0 else LM, 2)
        tour('Moteur_epaule', arrondir([(0, -3.6), (2.2, -3.6), (2.7, -2.6), (2.7, 2.6), (2.2, 3.6), (0, 3.6)], .4), repere(S.lerp(E, .5), dA), FN, 12)
        for q in (-1.4, 1.4): torique_ = tour('Frette', [(2.7, -.4), (3.1, 0), (2.7, .4)], repere(S.lerp(E, .5)+dA*q, dA), CU, 12)
    with pris(C):
        tourillon(E, ax, 3.6, 7.4, LA, 6)
        cyl('Avant_bras', E, W-dB*1.5, 1.7, AC, 12); tour('Gaine_bras', arrondir([(1.7, -4), (2.6, -3.4), (2.6, 3.4), (1.7, 4)], .4), repere(E.lerp(W, .55), dB), LM if s < 0 else CU, 14)
        cyl('Tendon', E+V3((0, -3.2, 0)), W+V3((0, -2.2, 1)), .35, AP, 5)
        for q in (.0, .92): boite('Guide_tendon', E.lerp(W, q)+V3((0, -2.2, 0)), (1.4, 3.0, 1.4), BZ, .3)
    out = verin(S+V3((s*3.6, 3.6, 3)), E.lerp(W, .38)+V3((s*.6, 3.6, 0)), 3.4, 1.4, .4, FN, False, pivots=(ch, C))
    with pris(U): flexible([S+V3((-s*3, 1.5, 4)), S.lerp(E, .5)+V3((0, -4.6, 3.5)), E+V3((s*1, -4, 1))], .6, FN)
    with pris(C): boite('Patte_verin', E.lerp(W, .38)+V3((s*.3, 2.1, 0)), (2.6, 3.4, 2.6), AC, .5); flexible([E+V3((s*1, -4, 1)), E.lerp(W, .5)+V3((s*3.4, -2.2, 0)), W+V3((s*2.4, -.5, 1.5))], .45, FN)
    with pris(ch): boite('Patte_fond_verin', S+V3((s*3.6, 3.2, 3.6)), (2.6, 4.6, 2.6), AC, .5); boite('Lien_patte', (xc+s*4, -55.8, 173.5), (5, 2.6, 4), FO, .5)
    with pris(P): main_pince(W, s, LA if s < 0 else LM); ancre('main', W+DIR0*TIP, FV, cote='gauche' if s < 0 else 'droite')
    BR[nom] = dict(ch=ch, pg=pg, mn=mn, U=U, C=C, P=P, S=S, E=E, W=W, xc=xc, s=s)
STEP = math.pi*M_C
chariot('gauche', -1, -12*STEP); chariot('droite', 1, 12*STEP)

# ================================================================ à gauche : pochoirs sur broche, cartouche, bouche de tube
def pochoir(x, y, z, a, mat='fer_blanc', trous=True):
    Mx = Matrix.Translation((x, y, z))@Matrix.Rotation(a, 4, 'Z')
    T = [rectangle(2.6, 2.6, 0, i*4.2, j*3.6) for i in (-2, -1, 0, 1) for j in (-1, 0, 1) if (i+j) % 5] if trous else []
    plaque('Pochoir', [rectangle(21, 14)]+T+[cercle(8.4, 4.6, 1.0, 8)], .42, Mx, mat, .06)
BX, BY = -41.0, -58.0; PZ = 133.4
tour('Pied_broche', arrondir([(0, 0), (4.4, 0), (4.4, 1.2), (2, 2), (0, 2)], .4), repere((BX+8.4, BY+4.6, 132.8), UZ), LA, 16)
cyl('Broche', (BX+8.4, BY+4.6, 133), (BX+8.4, BY+4.6, 156), .7, AP, 8); tour('Pointe_broche', [(.7, 0), (0, 3)], repere((BX+8.4, BY+4.6, 155.7), UZ), AP, 8)
for i in range(13): pochoir(BX+rnd.uniform(-.3, .3), BY+rnd.uniform(-.3, .3), PZ+i*.75, rnd.uniform(-.035, .035), 'fer_blanc' if i % 5 != 3 else 'zinc', i > 11)
for i in range(13): tour('Cale_pochoir', [(.9, 0), (1.4, .35), (.9, .7)], repere((BX+8.4, BY+4.6, PZ+i*.75-.35), UZ), BZ, 6)
PT = V3((BX, BY, PZ+13*.75+.2))
Pch = pivot('pochoir', PT)
with pris(Pch): pochoir(PT.x, PT.y, PT.z, 0.)
# feuille de cuivre vierge au milieu, butées
boite('Feuille_cuivre', (0, -59, 133.35), (22, 15, .5), CU, .1)
for x, y in ((-11.6, -63), (-11.6, -55), (11.6, -63), (-4, -50.9)): boite('Butee_feuille', (x, y, 134), (1.4, 3, 2), BZ, .3) if y != -50.9 else boite('Butee_feuille', (x, y, 134), (3, 1.4, 2), BZ, .3)
# empreinte du matricule : dort dans le zinc, affleure sur la feuille à la frappe
Emp = pivot('empreinte', (0, -59, 132.4))
with pris(Emp):
    texte('5620', base3((0, -59.6, 132.4), UX, UZ), 5.6, 'encre')
    for y_ in (-64.6, -55.0): boite('Texte_filet', (0, y_, 132.4), (15, .7, .06), 'encre_rouge', 0)
# cartouche Ø 5,6 x 20 sur son berceau, goulotte qui l'alimente
CC = V3((-20, -64.5, 137.2))
for dx in (-6, 6): plaque('Berceau', [[(-4, 0), (4, 0), (4, 4), (3, 4), (1.6, 2), (0, 1.4), (-1.6, 2), (-3, 4), (-4, 4)]], 1.4, base3((CC.x+dx, CC.y, 132.8), UY, UX), BZ, .2)
def cartouche(c, d):
    Mx = repere(c, d)
    tour('Cartouche', arrondir([(0, -10), (2.2, -10), (2.8, -8.6), (2.8, 8.6), (2.2, 10), (0, 10)], .4), Mx, LA, 14)
    for q in (-7.4, 7.4): tour('Bourrelet', [(2.8, q-1.2), (3.2, q), (2.8, q+1.2)], Mx, 'toile', 14)
    tour('Cerclage_rouge', [(2.72, -1), (2.95, 0), (2.72, 1)], Mx, 'peinture_rouge', 14); tour('Baionnette', [(1.4, 10), (1.4, 11), (0, 11.2)], Mx, AC, 8)
Car = pivot('cartouche', CC)
with pris(Car): cartouche(CC, (-1, 0, 0))
tuyau('Goulotte', [V3((-26, -30, 160)), V3((-27, -40, 156)), V3((-28, -48, 146)), V3((-30, -53, 142))], 3.6, 'tole', n=10)
for p, d in (((-26.4, -34, 158.5), (-.1, -1, -.4)), ((-29.4, -52, 142.8), (-.2, -.7, -.5))): tour('Collet_goulotte', [(3.5, -1), (4.6, 0), (3.5, 1)], repere(p, d), LM, 14)
# bouche du tube de 60 et montée dans le mur
MB = V3((-52, -59, 164)); DM = V3((-.72, .35, .6)).normalized()
tour('Bouche', arrondir([(3.3, -.5), (4.2, -1.8), (6.0, -1.6), (5.6, .6), (4.2, 1.4), (4.2, 8), (3.3, 8.6)], .4), repere(MB, DM), LA, 18)
tour('Gorge', [(3.3, -.3), (3.0, 4), (0, 4.2)], repere(MB, DM), 'trou', 14); couronne_vis(repere(MB+DM*1.0, -DM), 4.9, 5, .55)
T1 = MB+DM*7
tuyau('Tube_60', [T1, V3((-63, -54, 176)), V3((-68, -52.5, 190)), V3((-68, -52.5, 204))], 3.2, LM, n=12)
tuyau('Tube_montant', coudes([(-68, -52.5, 204), (-68, -52.5, 281), (-68, -46, 283), (-60, -30, 283), (-60, -1, 283)], 7), 3.2, LM, lisse=False, n=12)
for z in (206, 240, 268):
    tour('Collier_tube', arrondir([(3.2, -1.4), (4.6, -1.4), (4.6, 1.4), (3.2, 1.4)], .3), repere((-68, -52.5, z), UZ), FO, 14); boite('Patte_tube', (-68, -49, z), (3, 5, 2.4), FO, .4)
    v((-68, -57.3, z), .7)
tour('Manchon_refait', arrondir([(3.2, -5), (4.0, -4.4), (4.0, 4.4), (3.2, 5)], .4), repere((-68, -52.5, 222), UZ), CU, 14)
boite('Support_bouche', (-59, -51, 165), (13, 10, 5), FO, 1.0); boite('Potence_bouche', (-63, -46, 165), (6, 6, 9), FO, 1.0)
hg = MB+DM*-1.2+V3((-DM.x*0, 0, 0)); up = V3((0, 0, 1)); up = (up-DM*up.dot(DM)).normalized(); side = DM.cross(up).normalized()
HG = MB-DM*2.2+up*5.6
cyl('Charniere_clapet', HG-side*4, HG+side*4, .8, AP, 8)
for s in (-1, 1): cyl('Joue_clapet', MB+up*4.8+side*s*3.4, HG+side*s*3.4, .7, FO, 6)
Cla = pivot('clapet', HG, None, side)
with pris(Cla):
    tour('Clapet', arrondir([(0, 0), (5.0, 0), (5.0, .9), (2, 1.6), (0, 1.8)], .3), repere(MB-DM*2.7, -DM), BZ, 16)
    cyl('Patte_clapet', HG, MB-DM*3.2, .8, BZ, 6)
vapeur(tuple(MB-DM*4), tuple(-DM), .25, .05, .7, rythme=.08)

# ================================================================ à droite : timbre à quatre molettes, presse à plomber
TB = V3((24, -62, 133))
boite('Berceau_timbre', (TB.x, TB.y, 133.6), (15, 10, 1.6), BZ, .4)
for s in (-1, 1): boite('Ergot_timbre', (TB.x+s*7, TB.y, 135), (1.2, 8, 3), BZ, .3)
Tim = pivot('timbre', TB+V3((0, 0, 3)))
with pris(Tim):
    boite('Semelle_timbre', (TB.x, TB.y, 135.4), (11, 7, 2.0), AC, .3)
    for i in range(4):
        x = TB.x-3.9+i*2.6
        tour('Molette', arrondir([(0, -1.0), (3.2, -1.0), (3.6, -.5), (3.6, .5), (3.2, 1.0), (0, 1.0)], .2), repere((x, TB.y, 139.4), UX), LA if i % 2 else LM, 16)
        texte('0417'[i] if False else '5620'[i], base3((x, TB.y-3.54, 139.4), UX, FV), 2.0)
    cyl('Axe_molettes', (TB.x-7, TB.y, 139.4), (TB.x+7, TB.y, 139.4), .8, AP, 8)
    for s in (-1, 1): boite('Chape_timbre', (TB.x+s*5.8, TB.y, 139.4), (1.0, 3, 9), FO, .3)
    boite('Pontet_timbre', (TB.x, TB.y, 144.2), (13, 3.4, 1.6), FO, .4)
    tour('Manche_timbre', arrondir([(0, 0), (1.6, 0), (1.2, 2), (1.2, 4), (2.8, 5.4), (3.0, 6.8), (2.0, 8), (0, 8.2)], .5), repere((TB.x, TB.y, 144.6), UZ), AP, 14)
# presse : bâti en col de cygne, enclume, levier
PX = 50.0
boite('Semelle_presse', (PX, -54, 134.2), (17, 20, 3), FO, .8)
for x, y in ((-6.5, -62), (6.5, -62), (-6.5, -46.5), (6.5, -46.5)): vis((PX+x, y, 135.7), UZ, 1.0, AC, rondelle=False)
for s in (-1, 1):
    plaque('Col_presse', [[(-6, 135), (10, 135), (10, 160), (4, 165), (-12, 165), (-14, 160), (-6, 157), (0, 153), (1.5, 146), (0, 140), (-6, 139)], cercle(5.5, 150, 2.2), cercle(5.5, 141, 1.4)], 1.6, base3((PX+s*3.6, -51, 0), UY, UX), 'peinture_noire', .4)
tour('Enclume', arrondir([(0, 0), (4, 0), (4, 2), (2.4, 3), (2.4, 5.4), (0, 5.4)], .4), repere((PX, -60, 135.6), UZ), AC, 14)
Plo = pivot('plomb', (PX, -60, 140.9))
with pris(Plo): tour('Plomb', arrondir([(0, 0), (2.3, 0), (2.5, 1.2), (1.6, 2.3), (0, 2.4)], .3), repere((PX, -60, 140.9), UZ), 'zinc', 12)
tour('Guide_coulisseau', [(2.0, -3), (3.6, -2.6), (3.6, 2.6), (2.0, 3)], repere((PX, -60, 160), UZ), BZ, 14); boite('Bras_guide', (PX, -57, 160), (7.2, 8, 4), FO, .8)
cyl('Axe_levier', (PX-6, -48, 166), (PX+6, -48, 166), 1.2, AP, 10)
for s in (-1, 1): boite('Chape_levier', (PX+s*3.6, -48, 165), (1.6, 5, 5), FO, .6)
Lv = pivot('levier', (PX, -48, 166), None, UX)
with pris(Lv):
    for s in (-1.6, 1.6): longeron((PX, -48, 166), (PX, -62.5, 171), UX, 2.4, 1.8, .8, s, AC, 2)
    cyl('Poignee_levier', (PX-5, -62.5, 171), (PX+5, -62.5, 171), 1.5, AP, 10)
    for s in (-1, 1): tour('Pomme', [(0, -1.6), (2.2, -.6), (2.2, .8), (0, 1.8)], repere((PX+s*5.6, -62.5, 171), (s, 0, 0)), 'peinture_noire', 10)
Cou = pivot('coulisseau', (PX, -60, 157))
with pris(Cou):
    cyl('Coulisseau', (PX, -60, 147), (PX, -60, 167.5), 1.9, AP, 12); tour('Poincon', arrondir([(0, 0), (2.2, 0), (2.6, 1.4), (1.9, 2.6)], .3), repere((PX, -60, 145), UZ), AC, 14)
ressort((PX, -60, 149), (PX, -60, 157), 2.6, .4, 5, FN)
# seau à plombs neufs
tour('Godet', [(0, 0), (3.6, 0), (4.6, 6), (4.0, 6), (3.2, 1), (0, 1)], repere((63, -62, 133), UZ), 'fer_blanc', 14)
for i in range(7): tour('Plomb_neuf', [(0, 0), (1.3, 0), (1.3, .8), (0, 1.1)], repere((63+rnd.uniform(-2, 2), -62+rnd.uniform(-2, 2), 133.9+i*.55), (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 1)), 'zinc', 8)

# ================================================================ tête : volet à trois lames dans une châsse à abat-jour
T = pivot('tete', (0, -48, 219), None, None)
with pris(T):
    boite('Fond_tete', (0, -46.5, 242), (44, 2, 40), 'trou', .3)
    for s in (-1, 1):
        plaque('Joue_tete', [[(-9, 221), (7, 221), (9, 260), (5, 264), (-6, 262), (-9, 255)], cercle(2, 227, 1.4), cercle(2, 252, 1.4)], 3.0, base3((s*22, -53, 0), UY, UX), 'peinture_noire', .6)
        cyl('Liseret_joue', (s*22, -62.4, 222), (s*22, -62.4, 255), 1.2, LA, 8)
        for z in (228.5, 240, 251.5): tour('Palier_lame', [(2.0, 0), (2.2, 1.2), (1.2, 2.0), (0, 2.2)], repere((s*23.4, -56.5, z), (s, 0, 0)), AC, 10)
        for z in (224, 258): v((s*22, -62.4, z), 1.1, AC)
    boite('Menton', (0, -55, 221.5), (46, 15, 4), LA, 1.2)
    boite('Ciel_tete', (0, -54, 259.5), (46, 14, 3), 'peinture_noire', 1.0)
    # visière cintrée, rivetée, un pan refait en cuivre
    Sou = pivot('sourcil', (0, -47, 264), T, None)
    with pris(Sou):
        arc = [(-27, 259), (-20, 265), (-8, 268.5), (8, 268.5), (20, 265), (27, 259)]
        for i, (a, b) in enumerate(zip(arc, arc[1:])):
            d = V3((b[0]-a[0], 0, b[1]-a[1])); Mx = base3(((a[0]+b[0])/2, -56, (a[1]+b[1])/2), d, FV.cross(d) if False else d.cross(FV))
            boite('Visiere', (0, 0, 0), (d.length+1, 20 if i == 2 else 19, 2.0), CU if i == 3 else LM, .5, Mx)
        tete_riv((-19, -65.4, 265.5), (19, -65.4, 265.5), 6.3, .8, AC)
    cyl('Cou', (0, -50, 214), (0, -50, 221), 5.0, AC, 14)
    for z in (215.5, 217.8): tour('Bague_cou', [(5, -.7), (6.4, 0), (5, .7)], repere((0, -50, z), UZ), BZ, 16)
    boite('Lueur_tete', (0, -47.7, 240), (40, .8, 34), 'verre_ambre', .2)
    for z in (234.3, 246): boite('Braise_tete', (0, -48.4, z), (37, .8, 3.0), 'lampe', .2)
    tour('Ampoule_tete', [(0, -3), (2.6, -2), (3.0, 1), (1.6, 4), (0, 4.6)], repere((0, -50.5, 252), -UZ), 'lampe', 10)
    cyl('Tige_ampoule', (0, -47, 253), (0, -50.5, 253), .7, FN, 6)
    LAMES = []
    for i, z in enumerate((228.5, 240, 251.5)):
        L = pivot(f'lame_{i}', (0, -56.5, z), T, None); LAMES.append(L)
        with pris(L):
            boite('Lame', (0, -56.5, z), (41, 1.3, 8.0), LA if i != 1 else LM, .4)
            cyl('Lame_nez', (-20.5, -57.4, z-3.8), (20.5, -57.4, z-3.8), 1.15, AP, 8)
            cyl('Axe_lame', (-23, -56.5, z), (23, -56.5, z), .9, AP, 8)
            for x in (-17, 17): v((x, -57.4, z+2), .8, AC if i != 2 else BZ)
            if i == 0: boite('Rustine', (11, -57.4, z+.6), (10, .6, 6), CU, .2); v((7.5, -57.8, z+2.5), .5); v((14.5, -57.8, z-1), .5)
    # bielle qui couple les trois lames
    cyl('Bielle_lames', (-18.5, -55.4, 226), (-18.5, -55.4, 254), .7, AC, 6)
    lampe((0, -53, 240), 25, (1.0, .6, .24), 2.5, groupe='atelier')
    ancre('regard', (0, -64, 240), FV)
    # potence de la loupe : monocle devant le volet
    tuyau('Col_loupe', [V3((23, -57, 256)), V3((27, -62, 265)), V3((23, -69, 268.5)), V3((18, -71, 267))], 1.2, AP, n=8)
    Lp = pivot('loupe', (18, -71, 267), T, None)
    with pris(Lp):
        for i in range(3):
            z = 265.4-i*2.7
            tuyau('Maillon', [V3((18+(1.0 if i % 2 == 0 else 0)*math.cos(t), -71+(1.0 if i % 2 else 0)*math.cos(t), z+1.8*math.sin(t))) for t in np.linspace(0, 6.283, 9)], .4, AC, lisse=False, n=4, bouts=False)
        Lc = V3((18, -71, 247))
        cyl('Oeillet', Lc+V3((0, 0, 9.5)), Lc+V3((0, 0, 13.6)), 1.3, LA, 8)
        tour('Cerclage_loupe', arrondir([(9.0, -1.6), (11.6, -1.6), (11.6, 1.6), (9.0, 1.6), (9.0, -1.6)], .5), repere(Lc, FV), LA, 26)
        tour('Jonc_loupe', [(11.4, -.9), (12.3, 0), (11.4, .9)], repere(Lc, FV), FN, 26)
        tour('Lentille', [(9.2, -.3), (6, .9), (0, 1.5)], repere(Lc, FV), 'verre', 22)
        tour('Iris', [(3.8, .7), (3.0, 2.1), (2.0, 1.4)], repere(Lc, FV), FN, 14); tour('Pupille', [(2.1, 1.1), (1.4, 2.2), (0, 2.5)], repere(Lc, FV), 'lampe', 12)
        cyl('Queue_loupe', Lc+V3((0, 0, -11)), Lc+V3((0, 0, -15)), 1.3, AP, 8); tour('Bouton_loupe', [(0, 0), (1.8, .6), (1.4, 2), (0, 2.4)], repere(Lc+V3((0, 0, -16.5)), UZ), LM, 8)
        couronne_vis(repere(Lc, FV), 10.3, 4, .55, 1.6)

# ================================================================ en haut à droite : moteur, train du remontoir
pl('Platine_train', R4(27, 64, 219.5, 262), 1.6, -45.6, FN, [cercle(56, 254, 3.0)], .3)
A0 = F(36.5, -52, 231)
axes, w = train('Remontoir', A0, [(.4, 14, 56, math.radians(8)), (.4, 12, 48, math.radians(108))], .9, (LA, LM, LA), ep=2.0)
for A in axes:
    p = A.translation; tour('Palier_train', [(2.4, 0), (2.4, 1.6), (1.4, 2.6), (1.4, 5.2), (0, 5.2)], repere((p.x, -46.2, p.z), FV), BZ, 10)
for k, A in enumerate(axes):
    tour('Moyeu_train', [(0, -1.4), (1.7, -1.4), (1.7, 3.6 if k else 1.6), (0, 3.6 if k else 1.6)], A, AC, 10)
pl('Coq_train', [(31, 225), (34, 224), (58, 240), (57, 242.6), (33, 230)], .9, -58.6, BZ, [cercle(38, 228.5, 1.2)], .25)
for x, z in ((31, 225), (57.5, 241)): cyl('Pilier_coq', (x, -46, z), (x, -58.6, z), 1.0, AP, 8); v((x, -59.3, z), 1.0, LM)
tour('Moteur_remontoir', arrondir([(0, 0), (5, 0), (5.6, 1), (5.6, 8), (4, 10), (0, 10)], .5), repere((59, -46, 227), FV), FN, 16)
for q in (3, 5, 7): tour('Ailette', [(5.6, -.4), (6.6, 0), (5.6, .4)], repere((59, -46-q, 227), FV), FN, 16)
flexible([(59, -55, 227), (63, -57, 222), (63, -48, 217), (60, -40, 213)], .8, FN)
cadran(repere((56, -46.2, 254), FV), 5.4, 40, 30, 22, 20, animer=(.02, 2.0))
# compteur de la file : renvoi d'angle sur la platine, grand rouage qui dépasse du fronton
axc, _w = train('Compteur_file', F(33, -52.4, 268), [(.8, 12, 36, math.radians(24))], .12, (LA, LA, LA), ep=2.8)
G_ = axc[1].translation
for p in (axc[0].translation, G_):
    cyl('Arbre_compteur', (p.x, -57, p.z), (p.x, -44, p.z), 1.3, AP, 8)
    tour('Palier_compteur', [(3.0, 0), (3.0, 1.6), (1.8, 2.6), (1.8, 5.0), (0, 5.0)], repere((p.x, -45, p.z), FV), BZ, 10)
    tour('Ecrou_compteur', [(2.6, 0), (2.6, 1.4), (1.0, 2.4), (0, 2.4)], repere((p.x, -54.4, p.z), FV), FN, 6)
pl('Col_compteur', [(29, 262), (38, 262), (G_.x+5, G_.z-2), (G_.x+2, G_.z+4), (G_.x-5, G_.z+2), (30, 273)], 2.0, -44.6, FN, [cercle(40, 270, 2.2)], .3)
boite('Renvoi_angle', (33, -46.5, 265), (8, 6, 12), FO, 1.2); cyl('Arbre_renvoi', (33, -46.5, 250), (33, -46.5, 262), 1.2, AP, 8)
# en haut à gauche : barillet de 30 h, carré de 9, cliquet
BL = V3((-44, -46, 240))
pl('Platine_barillet', R4(-62, -27, 219.5, 262), 1.6, -45.6, FN, [cercle(-57, 256, 2)], .3)
tour('Barillet', arrondir([(0, 0), (14, 0), (14, 7), (13, 8), (9, 8), (8.4, 9), (0, 9)], .7), repere(BL, FV), LM, 30)
couronne_vis(repere(BL, FV), 11.4, 7, .8, 8.2)
for i in range(3): tuyau('Cercle_barillet', [V3((BL.x+(5.2+i*1.3)*math.cos(t), -55.1, BL.z+(5.2+i*1.3)*math.sin(t))) for t in np.linspace(0, 6.283, 25)], .35, AP, lisse=False, n=4, bouts=False)
boite('Carre_cle', (BL.x, -57.5, BL.z), (2.6, 5, 2.6), AC, .3)
pl('Cliquet', [(-58, 251), (-55, 253), (-49.5, 249), (-51, 247)], 1.4, -54.3, AC, (), .2); v((-56.6, -55.4, 251), 1.0, BZ)
ressort((-57, -55, 244), (-55, -55, 251), 1.1, .25, 5, FN)
plaque_id((-44, -47, 223.5), FV, [('CARRE 9  40 T', 2.4)], 27, 6.4)
ancre('interaction', (-44, -66, 240), FV, action='remonter_au_carre_9')
# coffret 110 V sur le flanc gauche
boite('Coffret', (-30.5, -49, 256), (9, 8, 12), 'peinture_noire', 1.0); plaque_id((-30.5, -52.96, 256), FV, [('110 V', 2.4)], 7.4, 4.6)
flexible([(-30.5, -50, 250), (-33, -49, 232), (-28.5, -47, 219), (-26, -40, 213)], .8, FN)
ancre('prise_courant', (-30.5, -56, 256), FV)

# ================================================================ rideau de fermeture (huit lames enroulées sous le menton)
boite('Tambour_rideau', (0, -61.5, 215.5), (132, 9, 9.6), 'peinture_noire', 2.2)
for s in (-1, 1):
    boite('Flasque_tambour', (s*66, -55, 215.5), (3, 22, 10), FO, .8); v((s*66, -66.4, 215.5), 1.4, AC)
    boite('Coulisse', (s*65.6, -65.6, 175), (2.6, 3.2, 74), LM, .5)
    for z in (140, 210): boite('Patte_coulisse', (s*65.6, -55.5, z), (2.4, 18, 2.2), FO, .4)
tete_riv((-60, -66.1, 215.5), (60, -66.1, 215.5), 10.0, .8, BZ)
RID = []
for i in range(8):
    p = pivot(f'rideau_{i}', (0, -65.5, 215.5)); RID.append(p)
    with pris(p):
        boite('Lame_rideau', (0, -65.4+(i % 2)*.3, 215.5), (129, 1.0, 8.4), VE if i else LM, .2)
        cyl('Agrafe', (-64, -65.6, 211.6), (64, -65.6, 211.6), .7, AC, 6)
        if i == 0:
            for x in (-18, 18): tour('Bouton_rideau', [(1.4, 0), (1.8, 1.4), (0, 2)], repere((x, -65.8, 215.5), FV), LA, 10)
        if i == 3:
            boite('Email_ferme', (0, -65.75, 215.5), (58, .4, 7.6), 'email_blanc', .1); texte('GUICHET FERME', F(0, -65.95, 215.5), 5.6, 'encre')

# ================================================================ fronton
pl('Panneau_fond', [(-37, 266), (37, 266), (33, 279), (18, 285.5), (0, 287.5), (-18, 285.5), (-33, 279)], 2.0, -48.4, 'peinture_noire', (), .4)
panneau('ens_reclamations', (0, -49.8, 276), FV, 52)
for x, z in ((-33, 269), (33, 269), (0, 285.5)): v((x, -49.6, z), 1.0, LA)
tour('Epi', arrondir([(0, 0), (4, 0), (4, 2), (1.6, 4), (3, 8), (1.4, 12), (.5, 18), (0, 18.5)], .5), repere((-55, -47, 267), UZ), LM, 12)
cyl('Mitre', (30, -30, 268), (30, -30, 282), 4.0, 'tole', 12); tour('Chapeau_mitre', [(0, 4), (7, 1), (7, 0), (0, 0)], repere((30, -30, 282), UZ), 'zinc', 14)
vapeur((30, -34, 286), (0, -.4, 1), .2, .12, .5, 'chaleur')
lampe((0, -68, 208), 45, (1.0, .64, .28), 4.0, d=(0, .35, -1), angle=130, groupe='rue')
tour('Abat_niche', [(1, 3.4), (5.4, 0), (4.4, -.2), (0, 2)], repere((-14, -63, 208.5), UZ), LM, 16); tour('Verre_niche', [(2.6, 1), (1.8, -1.6), (0, -2.2)], repere((-14, -63, 208.5), UZ), 'lampe', 10); cyl('Tige_niche', (-14, -63, 211), (-14, -61.5, 212.5), .8, LA, 6)

# ================================================================ ancres du jeu
ancre('interaction', (-41, -82, 140), FV, action='pochoir')
for i in range(6): ancre('file', (0, -110-i*70, 0), (0, 1, 0), rang=i)

# ================================================================ cycles
def cles(t, K):
    if t <= K[0][0]: return np.array(K[0][1], float)
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            u = (t-t0)/(t1-t0); u = u*u*(3-2*u); return np.array(v0, float)*(1-u)+np.array(v1, float)*u
    return np.array(K[-1][1], float)
def c1(t, K): return float(cles(t, K))
def pose_bras(n, tip=None, xc=None):
    """amène le bout de la pince en tip ; le chariot roule sur la crémaillère, roues entraînées"""
    b = BR[n]; s = b['s']
    if tip is None: tip = b['W']+DIR0*TIP
    W1 = V3(tip)-DIR0*TIP
    if xc is None: xc = max(9, min(54, s*(W1.x+s*5)))*s
    dx = xc-b['xc']
    placer(b['ch'], dx=dx); th = math.degrees(dx/RP); tourner(b['pg'], z=-th); tourner(b['mn'], z=th*18/12); bpy.context.view_layer.update()
    S1 = b['S']+V3((dx, 0, 0)); E1 = cinematique2(S1, W1, L1, L2, (s, -.1, .15)); d = W1-E1; W1b = E1+d.normalized()*(b['W']-b['E']).length
    orienter(b['U'], b['S'], b['E'], S1, E1); orienter(b['C'], b['E'], b['W'], E1, W1b); orienter(b['P'], b['W'], b['W']+DIR0, W1b, W1b+DIR0)
    bpy.context.view_layer.update(); return W1b+DIR0*TIP
def porte(p, p0, p1, d0=None, d1=None):
    """déplace l'objet du pivot p : le point p0 va en p1, la direction d0 devient d1"""
    bpy.context.view_layer.update(); W0 = _repos_monde(p); q = V3(d0).rotation_difference(V3(d1)) if d0 is not None else Matrix.Identity(3).to_quaternion()
    p.matrix_world = Matrix.Translation(V3(p1))@q.to_matrix().to_4x4()@Matrix.Translation(-V3(p0))@W0; bpy.context.view_layer.update()
def clapet(a): tourner(Cla, z=a)
def tiroir_pose(nom, out):
    placer(TIR[nom], dy=-out); s = SPR[nom]; s.matrix_local = Matrix([list(r) for r in s['repos']])@Matrix.Diagonal((1, 1+out/4.5, 1, 1))
def rideau(u):
    for i, p in enumerate(RID): placer(p, dz=-min((8-i)*8.2, 65.6*u))
def lames(a, a2=None, a3=None):
    for L, q in zip(LAMES, (a, a if a2 is None else a2, a if a3 is None else a3)): tourner(L, x=q)
OUVERT = -36.
def ecrase(u):
    Plo.matrix_local = Matrix([list(r) for r in Plo['repos']])@Matrix.Diagonal((1+.45*u, 1+.45*u, 1-.64*u, 1))
def fond(t):
    lames(OUVERT); tiroir_pose('refus', 0); tiroir_pose('classe', 0); rideau(0); tourner(VN); clapet(0); tourner(Lv); placer(Cou); tourner(T)
    porte(Pch, PT, PT); porte(Tim, TB, TB); porte(Car, CC, CC); tourner(Lp); tourner(Sou); placer(Emp); ecrase(0)

def repos(t):
    fond(t)
    g = BR['gauche']['W']+DIR0*TIP; d = BR['droite']['W']+DIR0*TIP
    pose_bras('gauche', cles(t, [(0, g), (.12, (-41, -58, 154)), (.18, (-41, -58, 148)), (.24, (-41, -58, 154)), (.30, (-41, -58, 148)), (.36, (-40, -60, 156)), (.55, g), (1, g)])+np.array((0, 0, 1.2*onde(t, 2))))
    pose_bras('droite', cles(t, [(0, d), (.45, d), (.58, (25, -62, 152)), (.66, (27, -62, 152)), (.72, (22, -62, 152)), (.8, (26, -62, 152)), (.93, d), (1, d)])+np.array((0, 0, 1.0*onde(t, 2, .3))))
    tourner(T, z=8*onde(t), x=2*onde(t, 2)); tourner(Lp, y=7*onde(t, 1, .15))
    lames(OUVERT+3*onde(t, 3)+c1(t, [(0, 0), (.68, 0), (.71, 26), (.74, 0), (1, 0)]))
    tourner(Sou, x=c1(t, [(0, 0), (.66, 0), (.72, -7), (.86, -7), (.95, 0), (1, 0)]))
    tiroir_pose('classe', c1(t, [(0, 0), (.2, 0), (.34, 11), (.5, 11), (.6, 0), (.62, .8), (.65, 0), (1, 0)]))

def travail(t):
    fond(t)
    g0 = BR['gauche']['W']+DIR0*TIP; d0 = BR['droite']['W']+DIR0*TIP
    FEU = V3((0, -59, 134.1)); haut = V3((0, 0, 12)); bouche = MB-DM*13; dedans = MB+DM*9
    # main gauche : pochoir (0 - .20), attente, cartouche (.66 - .86), pochoir rangé (.88 - .97)
    G = [(0, g0), (.07, PT+haut), (.10, PT), (.13, PT+haut), (.18, FEU+haut), (.21, FEU+V3((0, 0, .6))), (.24, (-14, -62, 148)), (.60, (-16, -63, 148)), (.66, CC+haut*.8), (.69, CC+V3((0, 0, 2.5))), (.72, CC+haut),
         (.78, bouche+V3((8, -3, -4))), (.81, bouche), (.84, MB-DM*9), (.87, FEU+haut), (.89, FEU+V3((0, 0, .6))), (.92, FEU+haut), (.96, PT+haut*.6), (.975, PT), (.99, PT+haut), (1, g0)]
    tg = pose_bras('gauche', cles(t, G))
    if .10 <= t < .21: porte(Pch, PT, tg)
    elif .21 <= t < .89: porte(Pch, PT, FEU)
    elif .89 <= t < .975: porte(Pch, PT, tg)
    # cartouche
    if .69 <= t < .72: porte(Car, CC, tg-V3((0, 0, 2.5)))
    elif .72 <= t < .84:
        u = min(1, (t-.72)/.08); d = V3((-1, 0, 0)).lerp(DM, u*u*(3-2*u)).normalized(); porte(Car, CC, tg-V3((0, 0, 2.5*(1-u))), (-1, 0, 0), d)
    elif .84 <= t < .875:
        u = (t-.84)/.035; porte(Car, CC, (MB-DM*9).lerp(MB+DM*16, u*u), (-1, 0, 0), DM)
    elif .875 <= t < .93: porte(Car, CC, (-27, -38, 157), (-1, 0, 0), (0, -.8, -.6))          # cachée : la suivante descend la goulotte
    elif .93 <= t < .97:
        u = (t-.93)/.04; porte(Car, CC, cles(u, [(0, (-27, -38, 157)), (.6, (-29, -52, 143)), (1, CC)]), (-1, 0, 0), V3((0, -.8, -.6)).lerp(V3((-1, 0, 0)), min(1, u*1.3)).normalized())
    clapet(c1(t, [(0, 0), (.78, 0), (.81, -75), (.862, -75), (.88, 4), (.895, 0), (1, 0)]))
    # main droite : timbre (.20 - .46) puis presse (.48 - .64)
    saisie = TB+V3((0, 0, 17)); app = FEU+V3((0, 0, 14.4))
    D = [(0, d0), (.14, d0), (.22, saisie+haut*.6), (.25, saisie), (.28, saisie+haut), (.33, app+V3((2, 0, 14))), (.355, app), (.375, app+haut*.8), (.40, app+V3((-3, 0, 12))), (.415, app+V3((-3, 0, 0))), (.44, app+haut),
         (.47, saisie+haut), (.49, saisie), (.51, saisie+haut), (.55, (50, -64, 178)), (.58, (50, -62, 173)), (.605, (50, -61, 160)), (.63, (50, -61, 161)), (.66, (50, -64, 177)), (.74, d0), (1, d0)]
    td = pose_bras('droite', cles(t, D))
    if .25 <= t < .49: porte(Tim, saisie, td)
    lv = c1(t, [(0, 0), (.575, 0), (.605, 30), (.625, 30), (.66, 0), (1, 0)]); tourner(Lv, x=lv); placer(Cou, dz=-lv*.107)
    ecrase(c1(t, [(0, 0), (.59, 0), (.605, 1), (.89, 1), (.9, 0), (1, 0)]))
    placer(Emp, dz=c1(t, [(0, 0), (.352, 0), (.358, 2.2), (.885, 2.2), (.9, 1.26), (.975, 1.26), (.99, 0), (1, 0)]))
    tourner(Sou, x=c1(t, [(0, 0), (.3, 0), (.35, 5), (.46, 5), (.55, 0), (1, 0)]))
    tourner(T, z=c1(t, [(0, 0), (.08, -14), (.22, -2), (.30, 9), (.46, 2), (.58, 14), (.72, 0), (.80, -16), (.90, 0), (1, 0)]), x=c1(t, [(0, 0), (.2, 7), (.5, 7), (.62, 4), (.9, 0), (1, 0)]))
    tourner(Lp, y=c1(t, [(0, 0), (.355, 0), (.37, 6), (.39, -4), (.415, 5), (.45, -2), (.6, 4), (.66, -3), (.72, 0), (1, 0)]))
    lames(c1(t, [(0, OUVERT), (.33, OUVERT), (.355, -5), (.38, OUVERT), (.415, -5), (.44, OUVERT), (1, OUVERT)]))

def refuse(t):
    fond(t)
    g0 = BR['gauche']['W']+DIR0*TIP; d0 = BR['droite']['W']+DIR0*TIP
    pose_bras('gauche', cles(t, [(0, g0), (.25, (-34, -66, 160)), (.75, (-34, -66, 160)), (1, g0)]))
    pose_bras('droite', cles(t, [(0, d0), (.2, (20, -66, 162)), (.34, (14, -68, 166)), (.46, (34, -68, 166)), (.58, (16, -68, 165)), (.72, (32, -68, 166)), (1, d0)]))
    tiroir_pose('refus', c1(t, [(0, 0), (.1, 0), (.2, 22), (.25, 19), (.29, 20), (.52, 20), (.58, 0), (.63, 4), (.68, 0), (.71, 1), (.74, 0), (1, 0)]))
    lames(c1(t, [(0, OUVERT), (.12, -62), (.45, -62), (.55, 2), (.85, 2), (1, OUVERT)]))
    tourner(Sou, x=c1(t, [(0, 0), (.12, 0), (.2, 13), (.8, 13), (1, 0)]))
    tourner(T, z=c1(t, [(0, 0), (.3, 0), (.38, 16), (.48, -15), (.58, 12), (.68, -8), (.8, 0), (1, 0)]), x=c1(t, [(0, 0), (.55, 0), (.6, 8), (1, 0)]))
    tourner(Lp, y=c1(t, [(0, 0), (.56, 0), (.62, 12), (.72, -8), (.82, 4), (.9, 0), (1, 0)]))

def ferme(t):
    fond(t)
    u = c1(t, [(0, 0), (.12, 0), (.5, 1), (.55, .96), (.6, 1), (.9, 1), (.985, 0), (1, 0)])
    k = c1(t, [(0, 0), (.14, 1), (.84, 1), (1, 0)])
    for n in ('gauche', 'droite'):
        b = BR[n]; a = b['W']+DIR0*TIP; pose_bras(n, a.lerp(V3((b['s']*30, -55, 154)), k))
    rideau(u); lames(OUVERT*(1-c1(t, [(0, 0), (.1, 1), (.9, 1), (1, 0)]))); tourner(T, x=14*k)
    tourner(VN, z=c1(t, [(0, 0), (.2, 0), (.55, -270), (.85, -270), (1, 0)]))

def parle(t):
    repos(0)
    m = abs(onde(t, 5))*(.3+.7*abs(onde(t, 1, .1)))
    lames(OUVERT-34*m, OUVERT-30*abs(onde(t, 5, .12))*(.4+.6*abs(onde(t, 2))), OUVERT+24*m)
    tourner(T, x=3*onde(t, 2), z=10*onde(t)); tourner(Lp, y=5*onde(t, 2, .2))
    d = BR['droite']['W']+DIR0*TIP; pose_bras('droite', d+V3((3*onde(t, 1), -3*abs(onde(t, 2)), 8*abs(onde(t, 1)))))

cycle('repos', 6.0, repos); cycle('travail', 12.0, travail); cycle('refuse', 3.0, refuse, boucle=False); cycle('ferme', 8.0, ferme); cycle('parle', 3.0, parle)

exporter(dict(titre='Guichetier à tiroirs', matricule='FIXE P-0562', metier='guichet des demandes de la file', fiche='docs/politique/administration-et-formulaires.md',
              resume='Un Fixe sans jambes scellé dans la façade : il frappe le matricule, plombe, refuse, toujours dans cet ordre.'), taille=(150, 70, 290), tolerer=('Graduation', 'Aiguille', 'Pivot', 'Texte'))
