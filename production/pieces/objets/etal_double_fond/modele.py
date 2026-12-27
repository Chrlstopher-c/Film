"""Étal à double fond de Mahaut. Clés et boulons dessus, le reste dessous.
Énergie : le bras (goupille tirée, plateau poussé) ; la mèche à huile de la lampe sourde.
Transformation : la goupille fait basculer une équerre dans le pied, qui descend la tringle et retire le pêne du plateau.
Mouvement : le plateau glisse de 40 sur deux cornières cachées ; le volet tourne devant la lentille.
Chaleur perdue : le chapeau ventilé de la lampe. Entretien : graisseurs des coulisses et de l'équerre, bouchon d'huile."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('etal_double_fond', 'objet')
V = lambda *a: V3(a)
_barre = barre; barre = lambda n, a, b, r, m, bv=0, k=6: _barre(n, a, b, r, m, 0, 4 if r < .8 else 5 if r < 1.1 else 6)
_tour = tour; tour = lambda n, pr, Mx, m, k=8: _tour(n, pr, Mx, m, min(k, 10 if n in ('Corps_lampe', 'Lunette') else 8 if pr and max(q[0] for q in pr) > 3 else 5))
def vis(p, n, r=.3, mat='acier'): tour('Vis', [(r*1.2, -.15), (r*1.15, r*.9), (0, r*1.15)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4)
def extrude(n, pts, ep, Mx, m):
    k = len(pts); Vv = [(x, y, z) for z in (-ep/2, ep/2) for x, y in pts]
    Fc = [list(range(k))[::-1], list(range(k, 2*k))] + [[i, (i+1) % k, k+(i+1) % k, k+i] for i in range(k)]
    maillage(n, [Mx@V3(v) for v in Vv], Fc, m, lisse=30)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.6, -.3), (r*.6, r), (r*1.1, r*1.3), (r*.9, r*2.3), (0, r*2.7)], repere(p, n), 'laiton', 6)

def pave(n, x0, x1, y0, y1, z0, z1, m, b=.25, sans=''):
    if n not in ('Semelle', 'Semelle_2', 'Tete_pied', 'Fut_flanc', 'Usure_main', 'Bossage', 'Jambe_genou', 'Montant'):
        x0, x1, y0, y1, z0, z1 = (float(q) for q in (x0, x1, y0, y1, z0, z1))
        maillage(n, [V(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))],
                 [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], m, lisse=20)
        return
    return boite(n, ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (x1-x0, y1-y0, z1-z0), m, b, sans=sans)
def tete(p, n, r=.55, m='bronze'):
    tour('Rivet', [(r*1.15, -.1), (0, r*.75)], repere(p, n), m, 5)
def rang(a, b, n, k, r=.55, m='bronze'):
    a, b = V3(a), V3(b)
    for i in range(k): tete(a.lerp(b, (i+.5)/k), n, r, m)

# ------------------------------------------------ pied central : semelle, fût creux ajouré, tête
pave('Semelle', -23, 23, -15, 17, 0, 2.6, 'fonte', .8)
pave('Semelle_2', -14, 14, -10, 11, 2.3, 4.4, 'fonte', .7)
for x in (-19, 19):
    for y in (-11, 13): vis((x, y, 2.6), UZ, .9, 'acier')
# fût : dos, flancs, face à lumière
pave('Fut_dos', -7, 7, 4.4, 6.4, 3.5, 74, 'fonte', .4)
for s in (1, -1): pave('Fut_flanc', s*5.6-1.2, s*5.6+1.2, -5.6, 5, 3.5, 74, 'fonte', .5)
plaque('Fut_face', [[(-6.6, 3.5), (6.6, 3.5), (6.6, 74), (-6.6, 74)], [(-3.2, 13), (3.2, 13), (3.2, 60), (0, 64), (-3.2, 60)]],
       1.4, Matrix(((1,0,0,0),(0,0,-1,-5.2),(0,1,0,0),(0,0,0,1))), 'fonte', .25)
for z in (8, 68):
    vis((5 if z > 30 else -5, -5.9, z), -UY, .5, 'acier')
pave('Nervure', -8, 8, -6.6, 7.2, 67.8, 70.2, 'fonte', 0)
pave('Tete_pied', -22, 22, -18, 18, 72.6, 75.8, 'fonte', .5)
for s in (1, -1):
    plaque('Gousset', [[(0, 0), (13, 13), (0, 13)]], 1.6, Matrix(((s,0,0,s*6.4),(0,0,1,0),(0,1,0,60),(0,0,0,1))), 'fonte', .2)
    vis((s*19, -14, 72.6), -UZ, .7)

# ------------------------------------------------ verrou : goupille, équerre, tringle, pêne
G = pivot('goupille', (0, -11, 6.4))
with pris(G):
    barre('Goupille', (0, -3, 6.4), (0, -19.5, 6.4), 1.25, 'acier', .2, 8)
    tour('Tete_goupille', [(1.25, -.5), (2.7, 0), (2.9, 1.2), (2.2, 2.2), (0, 2.5)], repere((0, -18.6, 6.4), -UY), 'acier_poli', 10)
tour('Douille', [(2.6, 0), (2.8, .6), (2.8, 3.4), (1.5, 3.8)], repere((0, -8.4, 6.4), -UY), 'bronze', 8)
pave('Bossage', -4, 4, -10.2, -5, 3.8, 9.4, 'fonte', .8)
E = pivot('equerre', (0, -1.5, 10.5), None, (1, 0, 0))
with pris(E):
    barre('Equerre_b', (0, -1.5, 10.5), (0, -3, 6.8), .9, 'laiton_mat', .1, 6)
    barre('Equerre_h', (0, -1.5, 10.5), (0, 2.6, 12.5), .9, 'laiton_mat', .1, 6)
barre('Axe_equerre', (-5.2, -1.5, 10.5), (5.2, -1.5, 10.5), .7, 'acier', .1, 6)
graisseur((6.8, -1.5, 10.5), UX, .5)
T = pivot('tringle', (0, -1.5, 40))
with pris(T):
    barre('Tringle', (0, -2, 11), (0, -2, 76), .8, 'acier', .1, 6)
    pave('Traverse', -2.8, 2.8, -3, -1, 53, 55, 'laiton_mat', .3)
    pave('Pene', -2.2, 2.2, -3.6, .2, 76, 88, 'acier', .3)
tuyau('Ressort', [(1.9*math.cos(t*.9), -2+1.9*math.sin(t*.9), 55+t*.26) for t in range(0, 36, 3)], .3, 'acier', lisse=False, n=3, bouts=False)
pave('Appui_ressort', -5, 5, -4, 1, 66, 67.8, 'fonte', .2)

# ------------------------------------------------ béquilles, dépareillées
def bequille(h, p, m, r):
    h, p = V3(h), V3(p); d = (p-h).normalized()
    barre('Bequille', h, p+V(0, 0, 1.5), r, m, .3, 8)
    pave('Patin', p.x-4, p.x+4, p.y-3, p.y+3, 0, 1.8, 'fonte', .5)
    barre('Rotule', p+V(-2.2, 0, 2.4), p+V(2.2, 0, 2.4), 1.2, 'acier', .2, 6)
    pave('Chape_h', h.x-3, h.x+3, h.y-3, h.y+3, 72.5, 76.2, 'fonte', .5)
    barre('Axe_h', h+V(-4, 0, -2), h+V(4, 0, -2), .9, 'acier', .1, 6)
    return lambda t: h.lerp(p, t)
g = bequille((-55, -14, 75), (-64, -24, 0), 'fer_noir', 2.1)
d = bequille((55, 13, 75), (65, 23, 0), 'tole_rouillee', 1.7)
tour('Manchon', [(1.5, -6), (2.7, -5), (2.7, 5), (1.5, 6)], repere(d(.55), d(.6)-d(.5)), 'laiton_mat', 8)
vis(d(.55)+V(0, -2.5, 0), -UY, .6)

# ------------------------------------------------ caisson du double fond : x -68..68, profondeur utile 11
pave('Fond', -68, 68, -28, 24.4, 75.6, 76.8, 'tole', .3)
pave('Paroi_av', -68, 68, -28, -26.6, 76.4, 87.2, 'tole', .3)
pave('Paroi_ar', -68, 68, 23, 24.4, 76.4, 87.2, 'tole', .3)
for s in (1, -1): pave('Paroi_cote', s*67.3-.7, s*67.3+.7, -27, 23.4, 76.4, 87, 'tole', .25)
pave('Rustine', 20, 45, -28.7, -27.6, 77.5, 85.5, 'tole_rouillee', .3)
for x in (21.5, 43.5):
    vis((x, -28.7, 79 if x < 30 else 84), -UY, .65, 'laiton')
rang((-62, -28, 78.5), (-6, -28, 78.5), -UY, 2)
rang((48, -28, 78.5), (66, -28, 78.5), -UY, 3)
for x in (-67.3, -23, 67.3): pave('Couvre_joint', x-1.4, x+1.4, -28.6, -27.6, 76, 87, 'fer_noir', .2)
plaque_id((-12, -27.9, 81.4), -UY, [('PATENTE 7', 1.9)], 15, 4.0)
# cornières-coulisses cachées sous le plateau, lèvre avant qui dépasse
for y0, y1 in ((-31, -26.4), (19.6, 24)):
    pave('Rail', -68.6, 68.6, y0, y1, 86.6, 87.8, 'acier', .2)
for x in (64,): graisseur((x, -29.6, 86.6), -UY, .5)
# aile avant du rail, rabattue sur la paroi : la rayure en arc d'un rivet de plateau trop long
pave('Rail_aile', -68.6, 68.6, -29, -27.8, 83.8, 87, 'acier', 0)
tuyau('Rayure', [(-40+17*math.cos(a), -29.05, 72.6+13.8*math.sin(a)) for a in np.linspace(.95, 2.2, 9)], .22, 'acier_poli', lisse=False, n=3, bouts=False)

# quatre logements feutrés de toile d'amiante
def feutre(x0, x1, y0, y1): pave('Feutre', x0, x1, y0, y1, 76.6, 77.8, 'laine_laitier', .4, '-z')
feutre(-66, -47.6, -26, 22.4); feutre(-45.6, -28.6, -26, -5.6); feutre(-45.6, -28.6, -3.8, 8.6); feutre(-45.6, -28.6, 10.4, 22.4)
pave('Cloison_1', -47.4, -45.8, -26.8, 23.2, 76.6, 86, 'laine_laitier', .4)
pave('Cloison_2', -28.4, -26.8, -26.8, 23.2, 76.6, 86, 'laine_laitier', .4)
for y in (-4.7, 9.5): pave('Cloison_3', -46, -28.2, y-.8, y+.8, 76.6, 85, 'laine_laitier', .4)
# le genou au matricule limé
for s in (1, -1):
    plaque('Joue_genou', [capsule(15, 4.2, 3.2)], 1.2, Matrix(((0,-1,0,-57),(1,0,0,-15),(0,0,1,81.3+s*3),(0,0,0,1))), 'laiton_mat', .25)
barre('Axe_genou', (-57, -15, 77.8), (-57, -15, 86.4), 1.6, 'acier', .3, 8)
barre('Axe_genou2', (-57, 0, 77.8), (-57, 0, 86), 1.1, 'acier', .3, 8)
pave('Jambe_genou', -59.4, -54.6, -2, 17, 79.6, 83.4, 'acier', .9)
pave('Lime', -58.6, -55.4, 7, 12, 83.2, 83.75, 'acier_poli', .15)
# le spiral
tuyau('Spiral', [(-37+(1+5.6*t)*math.cos(t*19), -16+(1+5.6*t)*math.sin(t*19), 78.5) for t in np.linspace(0, 1, 22)], .42, 'laiton', lisse=False, n=3, bouts=False)
barre('Virole', (-37, -16, 77.6), (-37, -16, 79.4), 1.1, 'acier_poli')
# deux accumulateurs, l'un recerclé
for y, m in ((2.4, 'cuivre'), (16.4, 'bronze')):
    tour('Accu', [(0, -7), (3.9, -7), (4.4, -6.2), (4.4, 6.2), (3.9, 7), (0, 7)], repere((-37.4, y, 81.8), UX), m, 10)
    for x in (-33.5,): tour('Cercle', [(4.5, -.7), (4.8, 0), (4.5, .7)], repere((x, y, 82), UX), 'fer_noir', 10)
    barre('Borne', (-30.6, y, 82), (-28.8, y, 82), 1.1, 'laiton', .2, 6)

def boulon(p, ax, m='acier', k=1.0):
    F = repere(p, ax); h = [(1.85*k*math.cos(i*math.pi/3), 1.85*k*math.sin(i*math.pi/3)) for i in range(6)]
    t = [(.9*k*math.cos(i*2*math.pi/3), .9*k*math.sin(i*2*math.pi/3)) for i in range(3)]
    Vv = [(x, y, z) for z in (0, 1.4*k) for x, y in h] + [(x, y, z) for z in (-3.6*k, .1) for x, y in t]
    Fc = [[i, (i+1) % 6, 6+(i+1) % 6, 6+i] for i in range(6)] + [[6, 7, 8, 9, 10, 11]]
    Fc += [[12+i, 12+(i+1) % 3, 15+(i+1) % 3, 15+i] for i in range(3)] + [[14, 13, 12]]
    maillage('Boulon', [F@V3(v) for v in Vv], Fc, m, lisse=20)

# ------------------------------------------------ plateau coulissant (nœud), tout ce qu'il porte suit
P = pivot('plateau', (0, -3, 89))
with pris(P):
    pave('Plateau', -70, 70, -30, 23.6, 88.3, 90, 'tole', .35)
    for y in (-29.2, 19.8): pave('Patin_coulisse', -66, 66, y, y+1.6, 86.9, 88.5, 'bronze', .2)
    pave('Gache', -3.5, 3.5, -5, 1.6, 85.4, 88.5, 'fonte', .3)
    pave('Levre_av', -70, 70, -30.4, -29, 87.9, 90.5, 'fer_noir', .3)
    for s in (1, -1): pave('Levre_cote', s*69.4-.8, s*69.4+.8, -29.4, 23.6, 89.6, 91.6, 'fer_noir', .3)
    pave('Levre_ar', -69, 69, 22, 23.6, 89.6, 92.4, 'fer_noir', .3)
    pave('Usure_main', -24, 17, -30.55, -28, 89.55, 90.6, 'acier_poli', .35)
    rang((-68, -26.8, 90), (-26, -26.8, 90), UZ, 2); rang((19, -26.8, 90), (68, -26.8, 90), UZ, 3)
    rang((-66.5, -22, 90), (-66.5, 18, 90), UZ, 2); rang((66.5, -22, 90), (66.5, 18, 90), UZ, 2)
    rang((-68, -30.4, 89), (68, -30.4, 89), -UY, 6, .55)
    pave('Piece_rapportee', 27, 52, -6, 17, 89.8, 90.5, 'tole_rouillee', .2)
    for x in (29, 50):
        vis((x, -4 if x < 40 else 15, 90.5), UZ, .7, 'laiton')
    # pots de graisse
    def pot(x, y, r, h, m, ouvert=False):
        tour('Pot', [(0, 0), (r*.92, 0), (r, .6), (r, h), (r*1.09, h+.3), (r*1.09, h+1), (r*.9, h+1)] + ([(r*.86, h-1.4), (0, h-1)] if ouvert else [(r*.5, h+1.7), (0, h+1.9)]), repere((x, y, 89.9), UZ), m, 8)
        tour('Etiquette', [(r*.96, h*.3), (r*1.03, h*.32), (r*1.03, h*.66), (r*.96, h*.68)], repere((x, y, 89.9), UZ), 'peinture_creme' if m != 'cuivre' else 'fer_noir', 8)
        if ouvert: tour('Graisse', [(r*.86, 0), (r*.5, .9), (0, .5)], repere((x, y, 89.9+h-1.5), UZ), 'bitume', 8)
        else: tour('Bouton', [(.9, 0), (.7, 1), (1.3, 1.6), (0, 2.2)], repere((x, y, 89.9+h+1.6), UZ), 'laiton', 8)
    pot(46, 5, 7.5, 12, 'fer_blanc'); pot(59, -12, 5.6, 9, 'peinture_verte'); pot(31, 10, 5, 8, 'cuivre', True)
    barre('Spatule', (30, 9, 96), (21, -2, 104), .55, 'acier_poli', .1, 5)
    pave('Couvercle_pose', 24, 33, -20, -12, 89.9, 91, 'fer_blanc', .5)
    # écuelle de boulons en vrac
    tour('Ecuelle', [(0, 0), (9.5, 0), (11.5, 3.2), (10.7, 3.4), (9, 1), (0, 1)], repere((-47, -9, 89.9), UZ), 'fer_noir', 14)
    for i, (x, y, a) in enumerate(((-50, -12, 0), (-44, -7, 2.1), (-49, -4, 4), (-43, -13, 5.3), (-47, -9, 1.2))):
        boulon((x, y, 91.9+(i == 4)*1.4), (math.cos(a), math.sin(a), .15), 'laiton_mat' if i % 3 == 0 else 'acier')
    # chapelet vendu à moitié, couché sur le plateau
    fil = [(-24, -18, 91.7), (-10, -21, 91.7), (4, -16, 91.7), (15, -18, 91.7)]
    tuyau('Fil_pose', fil, .28, 'fer_noir', lisse=False, n=3, bouts=False)
    for i, p in enumerate(lissage([V3(q) for q in fil], 6)[1:-1]): boulon((p.x, p.y, 91.2), (.3*(-1)**i, 1, 0), 'acier', .95)

# ------------------------------------------------ montants et potences
for x, z0, m in ((-66.5, 40, 'fer_noir'), (66.5, 76.5, 'fer_noir')):
    pave('Montant', x-2, x+2, 24, 28, z0, 206, m, .5)
    tour('Pommeau', [(2.2, 0), (2.9, .8), (1.3, 1.8), (2.3, 3.2), (0, 4.4)], repere((x, 26, 205.6), UZ), 'bronze', 8)
    vis((x, 28, 82), UY, 1.0, 'acier')
    pave('Etrier', x-4, x+4, 22.8, 25, 77.5, 86.5, 'fonte', .4)
    plaque('Equerre_m', [[(0, 0), (-math.copysign(17, x), 0), (0, -17)], [(-math.copysign(3, x), -3), (-math.copysign(10, x), -3), (-math.copysign(3, x), -10)]],
           1.2, Matrix(((1,0,0,x-math.copysign(1.5, x)),(0,0,1,26),(0,1,0,199),(0,0,0,1))), 'fer_noir', .2)
barre('Traverse_haute', (-69, 26, 200.5), (69, 26, 200.5), 1.6, 'fer_noir', .3, 8)
barre('Traverse_cles', (-68, 26, 143), (68, 26, 143), 1.15, 'laiton_mat', .2, 8)
for x in (-66.5,):
    for z in (200.5, 143): tour('Collier_t', [(2.2, -2.6), (2.8, -2), (2.8, 2), (2.2, 2.6)], repere((x, 26, z), UX), 'fonte', 8)

def crochet(x, z, r=1.6, m='acier', y=26):
    tuyau('Crochet', [(x, y+1.4, z-.3), (x, y, z+1.8), (x, y-r-1.2, z-2), (x, y-r-3.2, z-1)], .42, m, lisse=False, n=3, bouts=False)

# chapelets de dix boulons, pendus à la traverse haute
for k, (x, z, m) in enumerate(((-52, 196, 'acier'), (-37, 194, 'laiton_mat'), (24, 196.5, 'acier'), (39, 194.5, 'bronze'), (54, 196, 'acier'))):
    crochet(x, 200.5, m='fer_noir')
    y = 22.7; barre('Fil', (x, y, 199.4), (x+(k % 3-1)*1.2, y, z-44), .26, 'fer_noir', .02, 4)
    for i in range(10):
        a = i*2.4+k; zz = z-3-i*4.3; xx = x+(k % 3-1)*1.2*(199.4-zz)/(243.4-z)
        boulon((xx+math.cos(a)*1.4, y+math.sin(a)*.9, zz), (math.cos(a), math.sin(a)*.6, .55*(-1)**i), m, 1.05)
    pass

# clés de 9 pendues par taille, la plus longue à gauche ; un crochet vide
def cle(x, z, L, m):
    w = L*.07+.45; R1 = L*.12+.9; R2 = R1*.82
    def machoire(R, zc, s):    # fourche ouverte : deux becs autour du 9
        return [(s*px*R, zc+s*pz*R) for px, pz in ((-.42, -.8), (-1, -.25), (-.9, .55), (-.42, 1), (-.36, .1), (.36, .1), (.42, 1), (.9, .55), (1, -.25), (.42, -.8))]
    h = machoire(R1, 0, 1); bb = machoire(R2, -L, -1)
    extrude('Cle9', [h[0]] + [(-w/2, -L+R2*.8)] + bb[1:-1] + [(w/2, -L+R2*.8), (h[-1][0], h[-1][1])] + h[::-1][1:-1], .7, Matrix(((1,0,0,x),(0,0,-1,22.6),(0,1,0,z),(0,0,0,1))), m)
x = -55.0
for i, L in enumerate((21, 19, 17.5, 16, None, 13, 11.5, 10, 8.5)):
    crochet(x, 143.2, 1.0, y=26)
    if L: cle(x, 141.4-(L*.12+.9)*.1, L, ('acier', 'acier', 'acier_poli', 'acier', '', 'acier_poli', 'acier', 'bronze', 'acier')[i])
    x += 9.3-i*.35
for i, x in enumerate((36, 52)):
    crochet(x, 143.2, .9)
    cle(x, 141.4-((15-i*1.6)*.12+.9)*.1, 15-i*1.6, 'fer_blanc' if i % 2 else 'acier')
pave('Plaquette', -66.4, -59, 23.4, 24.6, 148, 153, 'email_blanc', .2)
texte('9', Matrix(((1,0,0,-62),(0,0,-1,23.41),(0,1,0,150.4),(0,0,0,1))), 3.6, 'encre')

# ------------------------------------------------ tringle de prix, montant gauche
XT = -71.3
for z in (119, 45):
    tuyau('Crochet_prix', [(-67.5, 26, z-2), (XT-.4, 23.6, z-1.6), (XT, 23.6, z+1.6)], .6, 'fer_noir', lisse=False, n=4)
    vis((-66.5, 24, z-2), -UY, .9)
tuyau('Tringle_prix', [(XT, 24.6, 40), (XT, 24.6, 119), (XT, 24.6, 121), (XT+1.2, 24.6, 122.4), (XT+2.6, 24.6, 121)], .8, 'fer_noir', lisse=False, n=6)
for z, h in ((101, 13), (58, 11)): tour('Zone_frappee', [(.82, -h/2), (.95, -h/4), (.95, h/4), (.82, h/2)], repere((XT, 24.6, z), UZ), 'acier_poli', 8)
tuyau('Lacet', [(-67.8, 24, 113), (-70, 20.5, 103), (-69.8, 19.4, 93.5)], .3, 'fer_noir', lisse=False, n=3)
vis((-66.5, 24, 113), -UY, .7)
tour('Bouchon', [(0, -5), (1.4, -5), (2.6, -3.4), (2.6, -.6), (1.5, .4), (1.5, 1.6), (.5, 2.2)], repere((-69.8, 19.4, 92), UZ), 'bronze', 10)

# ------------------------------------------------ lampe sourde sur son col de cygne, volet (nœud)
C = V(48, 0, 171)
tuyau('Potence_lampe', [(66, 25, 184), (64, 16, 190), (55, 4, 188), (48, 0.6, 182)], .9, 'fer_noir', lisse=False, n=5)
pave('Patte_lampe', 63.5, 69.5, 23, 24.4, 179, 189, 'fonte', .3)
for z in (181, 187): vis((66.5, 23, z), -UY, .7)
tour('Anse', [(.6, 0), (2.2, 1), (.6, 2.2)], repere((48, 0, 180.2), UZ), 'bronze', 8)
AX = V(-.55, -.3, -.78).normalized(); M = repere(C, AX)
tour('Corps_lampe', [(0, -7), (5, -7), (6, -5.8), (6, 4.6), (6.8, 5.2), (6.8, 6.6), (5.2, 6.8)], M, 'fer_noir', 14)
tour('Lunette', [(5.3, 6.4), (6.1, 7.6), (4.9, 7.9), (4.4, 7)], M, 'laiton', 14)
tour('Lentille', [(4.5, 6.8), (3, 8.3), (0, 8.9)], M, 'lampe', 12)
tour('Reservoir', [(0, -10.6), (4.4, -10.4), (5.4, -9), (5, -6.8)], M, 'cuivre', 12)
tour('Cheminee_l', [(2.1, 0), (2.1, 3), (3.4, 3.4), (3.6, 4.2), (0, 6)], repere(C+V(.5, .2, 3.8), UZ), 'fer_noir', 10)
tour('Bouchon_huile', [(1.3, 0), (1.3, 1.4), (0, 1.7)], repere(M@V(0, -4.6, -9), M.to_3x3()@V(0, -1, -.5)), 'laiton', 6)
barre('Molette', M@V(4.6, 0, -8.6), M@V(7.6, 0, -8.6), .45, 'laiton', .1, 5)
tour('Bouton_meche', [(1.1, 0), (1.1, .9), (0, 1)], repere(M@V(6.6, 0, -8.6), M.to_3x3()@UX), 'laiton', 8)
u, v = M.to_3x3()@UX, M.to_3x3()@UY
H = M@V(-6.2, 0, 9.4)                       # charnière au bord de la lunette
W = pivot('volet', H, None, tuple(AX))
with pris(W):
    o = H + (u*math.cos(math.radians(125)) + v*math.sin(math.radians(125)))*6.2      # ouvert : rangé de côté
    tour('Volet', [(0, -.35), (5.6, 0), (5.4, .35), (0, .6)], repere(o, AX), 'laiton_mat', 10)
    barre('Bras_volet', H, o, .5, 'laiton_mat')
    barre('Doigtier', o, o+(o-H).normalized()*6.8, .7, 'acier_poli')
    tour('Pivot_volet', [(1.2, -.4), (1.2, .5), (0, .9)], repere(H, AX), 'acier', 6)
tuyau('Pont_volet', [M@V(-5.8, 0, 5.5), H], .5, 'fer_noir', lisse=False, n=4)
lampe(M@V(0, 0, 11), 55, (1.0, .62, .26), 5.0, tuple(AX), 100, groupe='atelier')

# ------------------------------------------------ jeu
ancre('poste', (-10, 52, 0), (0, -1, 0), metier='receleur', regard='porte')
ancre('interaction', (0, -31, 90), (0, -1, 0), action='marche_noir')
ancre('interaction', (XT, 22, 80), (0, -1, 0), action='negocier')
ancre('main', (0, -20, 6.4), (0, -1, 0), parent=G, cote='droite')
boite_col((0, -3, 83), (140, 56, 15)); boite_col((0, 1, 38), (30, 26, 76))

lis = lambda a, b, t: lisse01(a, b, t)
def pose(t):
    s = float(lis(0, .22, t)); g_ = float(lis(.28, 1, t))
    placer(G, dy=-3.6*s); tourner(E, x=-24*s); placer(T, dz=-4.2*s); placer(P, dx=40*g_)
cycle('ouvre', 2.2, pose, boucle=False)
cycle('ferme', 2.0, lambda t: pose(1-t), boucle=False)
def volet(t):
    q = float(lis(0, 1, t))
    tourner(W, z=-125*float(lis(0, 1, t)))
cycle('volet', .5, volet, boucle=False)
exporter(dict(titre="Étal à double fond", resume="Clés et boulons dessus ; une goupille au pied, et le plateau découvre quatre logements.",
              fiche='docs/societe/economie/marche-noir.md', metier='receleur'), taille=(146, 60, 210))
