# Lierre de tuyaux, module vertical (BES-FLO-LIER) : départ et fin de faisceau.
# Chemin de la vapeur : plaque de caniveau -> tube montant -> nœud à brides (cinq volants) -> trois départs vers les brides latérales
# (z = 290, 320, 350), deux départs dans le mur. Condensat : bas du nœud -> purgeur à flotteur -> bec entartré -> seau.
# Repère : mur au plan y = 0, rue vers -Y. Raccord avec lierre_courant : faces de brides en x = +-60, axe des tubes en y = -11, disque de rayon 5,2.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('lierre_montant', 'structure')
pi, cos, sin = math.pi, math.cos, math.sin
g = np.random.default_rng(41)
YT, XB, RT, RF = -11., 60., 2.1, 5.2            # axe des tubes, face des brides, rayon du tube, rayon des brides

def u(o, suie=.35, huile=0.):
    o['suie'] = suie; o['huile'] = huile; return o
def bloc(nom, c, d, mat, b=.3, Mx=None):         # pavé : chanfreiné s'il est grand, douze triangles sinon
    if min(d) > 1.5 and max(d) > 8: return boite(nom, c, d, mat, b, Mx)
    V = [(x*d[0]/2, y*d[1]/2, z*d[2]/2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30); T = Matrix.Translation(V3(c)); o.matrix_world = Mx@T if Mx is not None else T; return o
def v(p, n, r=.55, mat='acier'):                 # vis à tête carrée comptée
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return u(tour('Vis', [(r*1.3, -r*.5), (r*1.3, r*.7), (0, r*.95)], F, mat, 4))
def tube(pts, r, mat, coude=8., nom='Tube', suie=.35):
    o = tuyau(nom, coudes(pts, coude) if len(pts) > 2 else pts, r, mat, lisse=False, n=8); return u(o, suie)
def manchon(p, d, r, L, mat, n=8, ri=1.9):       # bague autour d'un tube de rayon >= ri, centrée en p
    ri = min(ri, r*.8); pr = [(ri, -L/2), (r, 0), (ri, L/2)] if L < 2.3 else [(ri, -L/2), (r, -L/2+.25), (r, L/2-.25), (ri, L/2)] if L > 7 else [(ri, -L/2), (r, -L*.25), (r, L/2)]
    return tour('Manchon', pr, repere(p, d), mat, n)
def grave(t, M_, h, mat):                        # lettres plates : quelques triangles par signe
    o = texte(t, M_, h, mat, 0.); o.data.resolution_u = 1; return o
def disque(p, d, r, L, mat, n=10, ri=1.9):       # bride plate, faces franches pour les vis
    return tour('Disque', [(ri, -L/2), (r, -L/2), (r, L/2), (ri, L/2)], repere(p, d), mat, n)
def bride_bout(s, z, mat):                       # bride de raccord : face pleine exactement en x = s*60
    F = repere((s*XB, YT, z), (-s, 0, 0))
    u(tour('Bride_bout', [(0, 0), (RF-.35, 0), (RF, .35), (RF, 1.7), (3.1, 1.9), (2.6, 3.4), (2., 3.6)], F, mat, 10), .45)
    for k in range(4):
        a = pi/4+k*pi/2; v(F@V3((3.95*cos(a), 3.95*sin(a), 1.85)), (-s, 0, 0), .55)
def prise(p, d, rouge=False, r=RT):              # collier de prise : deux demi-coques et leurs deux vis
    p, d = V3(p), V3(d).normalized(); u(manchon(p, d, r+1.0, 4.6, 'laiton'), .2)
    n = V3((0, -1, 0)); n = (n-d*n.dot(d)).normalized(); c = d.cross(n)
    for s in (1, -1):
        q = p+c*s*(r+1.3); bloc('Oreille', (0, 0, 0), (1.8, 1.5, 3.6), 'acier', .2, base3(q, c, d)); v(q+n*.75, n, .55, 'peinture_rouge' if rouge else 'acier')
def rosette(p, mat='fonte'):                     # traversée du mur : platine et fourreau
    F = repere((p[0], 0, p[2]), (0, -1, 0)); tour('Rosette', [(6.2, 0), (6.2, 1.1), (5., 1.5), (3.4, 1.6), (3.2, 4.), (1.9, 4.2)], F, mat, 10)
    for k in range(3): a = .5+k*2.1; v(F@V3((4.7*cos(a), 4.7*sin(a), 1.4)), (0, -1, 0), .55)
def grumeaux(centre, n, etale, r, mat='porcelaine'):   # tartre ou givre : petites croûtes irrégulières
    c = V3(centre)
    for _ in range(n):
        p = c+V3((g.uniform(-1, 1)*etale[0], g.uniform(-1, 1)*etale[1], g.uniform(-1, 1)*etale[2])); q = r*g.uniform(.6, 1.35)
        u(tour('Croute', [(0, -q*.6), (q, -q*.15), (q*.7, q*.55), (0, q*.8)], repere(p, (g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(-.3, 1))), mat, 4), .15)

# ================= 1. plaque de caniveau et tube montant
for x in (-21.5, 21.5): u(bloc('Cadre', (x, -19, .8), (3, 34, 1.6), 'fonte'), .5)
for y in (-35, -3): u(bloc('Cadre', (0, y, .8), (46, 2.6, 1.6), 'fonte'), .5)
for x in np.arange(-17, 18, 4.25):
    u(bloc('Barreau', (x, -19, .7), (1.7, 31, 1.), 'fer_noir', .25), .6)
u(bloc('Fond', (0, -19, .15), (42, 31, .3), 'trou', .05), .5)
for x in (-21.5, 21.5):
    for y in (-35, -3): v((x, y, 1.6), UZ, .7)
u(tour('Fourreau', [(4.4, 0), (4.4, 1.6), (3.3, 2.2), (3.0, 7.5), (2.3, 8)], repere((-6, -13, .4), UZ), 'fonte', 12), .5)
tube([(-6, -13, 1), (-6, -13, 118)], 2.6, 'tole_rouillee', nom='Montant')
# robinet d'arrêt du départ, carré à clé (sans volant : réservé au Vannier), et manchon rapiécé
u(manchon((-6, -13, 62), UZ, 4.4, 9, 'bronze', ri=2.4), .3); u(barre('Carre', (-6, -16.5, 62), (-6, -20.5, 62), 1.25, 'laiton', .2, 4), .2)
for z in (57.2, 66.8): u(manchon((-6, -13, z), UZ, 4.0, 1.6, 'laiton_mat', ri=2.4), .3)
u(manchon((-6, -13, 36), UZ, 3.5, 13, 'toile', ri=2.4), .7)
for z in (31, 34.5, 40.5): u(manchon((-6, -13, z), UZ, 3.8, .8, 'fer_noir', ri=2.4), .4)
u(manchon((-6, -13, 92), UZ, 3.4, 3.2, 'laiton_mat', ri=2.4), .2)
# bride du montant sous le nœud
for z, m in ((106.2, 'fonte'), (108.0, 'fonte')): u(disque((-6, -13, z), UZ, 5.0, 1.8, m, 12, ri=2.4), .4)
for k in range(4): a = pi/4+k*pi/2; v((-6+3.9*cos(a), -13+3.9*sin(a), 109), UZ, .6); v((-6+3.9*cos(a), -13+3.9*sin(a), 105.2), -UZ, .6)

# ================= 2. le nœud à brides (fonte 40 x 30 x 18, centre à 130)
CN = V3((0, -14, 130))
def cont(w, h, c): return [(w/2, h/2-c), (w/2-c, h/2), (-w/2+c, h/2), (-w/2, h/2-c), (-w/2, -h/2+c), (-w/2+c, -h/2), (w/2-c, -h/2), (w/2, -h/2+c)]
FN = base3(CN, UX, -UY)                              # X = droite, Y = haut, Z = vers la rue
u(plaque('Noeud', [cont(40, 30, 4.5)], 17, FN, 'fonte', .6), .45)
for z, ep in ((8.2, 1.8), (-7.9, 1.4)):
    u(plaque('Joint_noeud', [cont(41.5 if z > 0 else 40.8, 31.5 if z > 0 else 30.8, 4.9), cont(36, 26, 3.5)], ep, FN@Matrix.Translation((0, 0, z)), 'fer_noir', .3), .45)
for x, y in ((-17.5, -12.5), (17.5, -12.5), (-17.5, 12.5), (17.5, 12.5), (-18.8, 0), (18.8, 0)):
    v(FN@V3((x, y, 9.1)), -UY, .7)
u(bloc('Ardoise', (0, -22.8, 129.6), (36, 1.0, 5.2), 'peinture_noire', .2), .35)
grave('NŒUD 5 . 4-0117', base3((0, -21.6, 145.2), UX, -UY), 2.0, 'laiton_mat')
# deux tiges de suspension, scellées au mur
for s, z1 in ((-1, 186), (1, 176)):
    u(tour('Oeil', [(1.6, 0), (1.6, 2.2), (0, 2.4)], repere((s*15, -13, 144.2), UZ), 'acier', 8), .3)
    u(barre('Tige', (s*15, -13, 145), (s*23, -1.2, z1), .65, 'acier', .1, 6), .4); u(bloc('Platine', (s*23, -.7, z1), (5.5, 1.4, 7.5), 'fonte', .3), .5); v((s*23, -1.6, z1+2.2), -UY, .7); v((s*23, -1.6, z1-2.2), -UY, .7)
    v((s*20.6, -4.8, z1-9.6), (s*.6, -.3, .7), .9, 'acier')

# ================= 3. les cinq volants
def volant5(p, mat='laiton', bras=4):
    n = V3((0, -1, 0)); F = repere(p, n)
    u(tuyau('Jante', [F@V3((5.0*cos(a), 5.0*sin(a), 0)) for a in np.linspace(0, 2*pi, 13)], .62, mat, lisse=False, n=5, bouts=False), .1)
    for k in range(bras):
        a = .6+2*pi*k/bras; u(barre('Rayon', F@V3((.8*cos(a), .8*sin(a), 0)), F@V3((4.8*cos(a), 4.8*sin(a), 0)), .4, mat, .05, 4), .15)
    u(tour('Moyeu', [(0, -.8), (1.35, -.8), (1.35, .6), (.7, 1.0), (0, 1.1)], F, mat, 8), .1); v(F@V3((0, 0, 1.1)), n, .5)
def chapeau(x, z):
    u(tour('Chapeau', [(4.2, 0), (4.2, 1.4), (2.7, 1.8), (2.2, 3.6), (2.9, 3.8), (2.9, 5.0), (0, 5.4)], repere((x, -22.4, z), -UY), 'fonte', 10), .4)
    u(barre('Tige_vanne', (x, -27, z), (x, -30.4, z), .55, 'acier_poli', .05, 6), .1)
PV = [(-13, 137.5), (0, 137.5), (13, 137.5), (-7, 122), (8, 122)]
piv = []
for i, (x, z) in enumerate(PV):
    chapeau(x, z); P = pivot(f'volant_{i+1}', (x, -30.4, z), axe=-UY); piv.append(P)
    with pris(P):
        if i != 3: volant5((x, -30.4, z), 'laiton' if i != 4 else 'laiton_mat', 4 if i != 4 else 3)
        else:                                       # volant disparu : une clé à carré reste à demeure
            u(tour('Douille', [(0, -2.2), (1.6, -2.2), (1.6, 2.4), (1.0, 2.8), (0, 2.8)], repere((x, -30.4, z), -UY), 'acier', 6), .2)
            a = V3((x-5.5, -32.6, z-3.2)); b = V3((x+9.5, -32.6, z+5.5))
            u(barre('Cle', a, b, .85, 'acier', .2, 7), .2); u(manchon(a.lerp(b, .93), b-a, 1.5, 5, 'toile', ri=.7), .6); u(tour('Boule', [(0, -1.3), (1.3, 0), (0, 1.3)], repere(a, b-a), 'acier_poli', 8), .1)
# plombs coupés : fil sectionné qui pend d'un chapeau, pastille de plomb
for x, z, dx in ((-13, 137.5, -2.6), (13, 137.5, 2.8), (-7, 122, -3.4)):
    u(tuyau('Fil_plomb', [(x+dx*.5, -26.4, z-1.9), (x+dx, -27.6, z-6), (x+dx*1.25, -27.2, z-9.4)], .16, 'fer_blanc', lisse=False, n=4), .2)
    u(tour('Plomb', [(0, -.55), (1.35, -.35), (1.35, .35), (0, .55)], repere((x+dx*1.25, -27.2, z-10.4), -UY), 'zinc', 8), .4)
    u(tuyau('Brin', [(x+dx*1.25, -27.2, z-11), (x+dx*1.4, -28.0, z-13.4)], .15, 'fer_blanc', lisse=False, n=4), .2)
# numéros de clients à la craie de métal, anciens rayés
def craie(t, p, h, raye=False, rot=0.):
    M_ = base3(p, (cos(rot), 0, sin(rot)), -UY); grave(t, M_, h, 'email_blanc')
    if raye: bloc('Rature', (0, 0, .08), (len(t)*h*.62, h*.11, .05), 'email_blanc', .01, M_)
craie('2231', (-12.6, -23.34, 129.6), 3.4, rot=-.05); craie('0417', (-.6, -23.34, 129.4), 3.5, rot=.04); craie('118', (10.6, -23.34, 129.8), 3.2, True)
craie('902', (15.8, -23.34, 129.2), 2.6, rot=-.08); craie('77', (-16.5, -22.58, 118.4), 2.6, True, .1)

# ================= 4. les cinq départs
for x, h in ((-14, 0), (-7, 1), (0, 2), (7, 3), (14, 4)):
    u(manchon((x, -13, 146.6), UZ, 3.9, 2.6, 'bronze'), .3); u(manchon((x, -13, 149.4), UZ, 3.1, 3.4, 'laiton', 8), .15)
# A : gauche, vers la bride de 290
tube([(-14, -13, 145), (-14, -13, 166), (-31, -13, 180), (-31, -13, 280), (-31, YT, 287)], RT, 'tole_rouillee', 8, 'Depart_A', .45)
prise((-31, YT, 290), UX, True)
u(manchon((-31, -13, 226), UZ, 3.3, 16, 'toile'), .65); [u(manchon((-31, -13, z), UZ, 3.55, .8, 'fer_noir'), .4) for z in (220, 231.5)]
# B : vers 320, passe devant le tube de 290
tube([(-7, -13, 145), (-7, -13, 192), (-17, -19.5, 208), (-17, -19.5, 320), (-17, YT, 320)], RT, 'cuivre', 7, 'Depart_B', .3)
prise((-17, YT, 320), UX)
for z0, L_, m, r in ((228, 19, 'toile', 4.3), (247, 8, 'tole', 4.6), (255, 17, 'laine_laitier', 4.0)):
    u(tour('Gaine', [(2., 0), (r*.88, .2), (r, 1.4), (r, L_-1.4), (r*.88, L_-.2), (2., L_)], repere((-17, -19.5, z0), UZ), m, 8), .6)
for z in (230, 238, 246.5, 255, 270): u(manchon((-17, -19.5, z), UZ, 4.75, .9, 'fer_noir'), .4)
# C : le plus récent, acier clair, jusqu'au contournement de 350
tube([(0, -13, 145), (0, -13, 174), (6, -22.5, 196), (6, -22.5, 338), (6, -20, 350)], RT, 'acier_poli', 9, 'Depart_C', .12)
prise((6, -20, 350), UX, True)
for z in (258,): 
    u(manchon((6, -22.5, z), UZ, 3.4, 2.4, 'fonte'), .3); [v((6, -26, z+d), -UY, .5) for d in (0,)]
# D : grande lyre à droite, puis dans le mur
tube([(7, -13, 145), (7, -13, 184), (23, -12, 186), (23, -12, 262), (47, -12, 262), (47, -12, 214), (47, -1, 214)], RT, 'tole_rouillee', 9, 'Depart_D', .4)
rosette((47, 0, 214))
u(manchon((35, -12, 262), UX, 3.6, 13, 'laine_laitier'), .5); [u(manchon((x, -12, 262), UX, 3.85, .8, 'fer_noir'), .4) for x in (30, 35.5, 40)]
for p, d in (((23, -12, 222), UZ), ((47, -12, 236), UZ)):
    u(disque(p, d, 4.3, 1.5, 'fonte'), .4); u(disque(V3(p)+d*1.6, d, 4.3, 1.5, 'fonte'), .4); [v(V3(p)+V3((s*3, -2.4, 2.6)), UZ, .55) for s in (-1, 1)]
# E : redescend à droite du nœud et perce le mur sous la hanche
tube([(14, -13, 145), (14, -13, 160), (31, -13, 160), (31, -13, 80), (31, -1, 80)], RT, 'cuivre', 8, 'Depart_E', .45)
rosette((31, 0, 80), 'fonte')
u(manchon((31, -13, 112), UZ, 3.2, 9, 'bronze'), .3); u(barre('Carre_E', (31, -15.5, 112), (31, -19, 112), 1.0, 'laiton', .2, 4), .2)
u(manchon((31, -13, 141), UZ, 3.4, 2.2, 'laiton_mat'), .3)

# ================= 5. les trois tubes latéraux : trois âges, brides identiques à chaque bout
for s in (-1, 1):
    for z, m in ((290, 'fonte'), (320, 'fonte'), (350, 'fonte')): bride_bout(s, z, m)
# 290 : le plus ancien, brun, nu, avec un collier d'obturation ligaturé
tube([(-58, YT, 290), (58, YT, 290)], RT, 'tole_rouillee', nom='Ancien', suie=.7)
u(manchon((14, YT, 290), UX, 3.3, 8, 'toile'), .8); [u(manchon((x, YT, 290), UX, 3.6, .55, 'fer_blanc'), .3) for x in (11.5, 13, 16.5)]
u(tuyau('Ligature', [(16.5, -14.4, 290), (18, -15.2, 287), (17.2, -15, 283.5)], .22, 'fer_blanc', lisse=False, n=4), .2)
# 320 : calorifugé de laine de laitier, rapiécé
for x0, x1, m, r in ((-52, -28, 'toile', 4.5), (-28, -8, 'laine_laitier', 4.1), (-8, 21, 'toile', 4.6), (21, 29, 'tole', 4.9), (29, 49, 'toile', 4.4)):
    u(tour('Calorifuge', [(2., 0), (r*.86, .1), (r, 1.2), (r*.95, (x1-x0)*.5), (r, x1-x0-1.2), (r*.86, x1-x0-.1), (2., x1-x0)], repere((x0, YT, 320), UX), m, 8), .6)
for x in (-45, -36, -28, -18, -1, 13, 22.5, 27.5, 39, 47):
    u(manchon((x, YT, 320), UX, 4.95, .9, 'fer_noir'), .4)
tube([(-58, YT, 320), (58, YT, 320)], RT, 'tole_rouillee')
# 350 : contournement d'acier clair à deux coudes de rayon 10, par-dessus tout ; l'ancien tronçon reste derrière, percé
tube([(-58, YT, 350), (-44, YT, 350), (-34, -20, 350), (34, -20, 350), (44, YT, 350), (58, YT, 350)], RT, 'acier_poli', 10, 'Contournement', .12)
tube([(-40, YT, 350), (-40, -5.2, 345), (20, -5.2, 345), (40, YT, 350)], RT*.95, 'tole_rouillee', 6, 'Troncon_mort', .75)
for x in (-45.5, 45.5):
    prise((x, YT, 350), UX, x > 0)
# bras mort dressé au-dessus de tout, à gauche, bouchon vissé et givre
prise((-48, YT, 290), UX)
BM = pivot('bras_mort', (-48, -16, 295))
with pris(BM):
    tube([(-48, YT, 290), (-48, -19.5, 297), (-48, -19.5, 383)], RT, 'tole_rouillee', 6, 'Bras_mort', .5)
    u(manchon((-48, -19.5, 383.2), UZ, 3.3, 3, 'fonte'), .3); u(tour('Bouchon', [(0, 0), (3.6, 0), (3.6, 3.2), (1.6, 3.8), (1.5, 5.3), (0, 5.4)], repere((-48, -19.5, 383.8), UZ), 'bronze', 6), .2)
    grumeaux((-48, -21.4, 372), 7, (.8, .15, 9), 1.0, 'email_blanc'); grumeaux((-48, -19.5, 387.5), 4, (2.2, 1.8, .1), .9, 'email_blanc')
    u(tour('Givre', [(0, -5), (.35, -2.5), (.8, 0), (0, .2)], repere((-46, -21, 383), UZ), 'email_blanc', 5), .1)

# ================= 6. suspentes, toutes différentes
# chaîne à droite, sur le contournement
u(bloc('Scellement', (52, -.8, 387), (7, 1.6, 6), 'fonte'), .4); v((54, -1.8, 387), -UY, .7)
u(tuyau('Piton', [(52, -1, 386), (52, -5, 385), (52, -5.6, 382.5)], .55, 'fer_noir', lisse=False, n=5), .4)
pts = [V3((52, -5.6, 382.5)).lerp(V3((51, YT, 353)), t) for t in np.linspace(0, 1, 10)]
for i, (a, b) in enumerate(zip(pts, pts[1:])):
    d = (b-a).normalized(); c = a.lerp(b, .5); e = UX if i % 2 else UX.cross(d).normalized(); e = (e-d*e.dot(d)).normalized(); L = (b-a).length*.66
    u(tuyau('Maillon', [c+d*L*cos(t)+e*1.15*sin(t) for t in np.linspace(0, 2*pi, 6)], .48, 'fer_noir', lisse=False, n=4, bouts=False), .35)
u(manchon((51, YT, 350), UX, 3.3, 2.2, 'fer_noir'), .3)
# bielle dépareillée récupérée, vers 320
u(bloc('Scellement', (-54, -.7, 340), (6, 1.4, 8), 'tole_rouillee'), .5); v((-54, -1.7, 342), -UY, .7)
BF = base3((-54, -2.4, 340), V3((8, -7.6, -18)), V3((0, -1, .4)))
L = V3((8, -7.6, -18)).length
u(plaque('Bielle_recup', [capsule(L, 3.2, 2.5), cercle(0, 0, 1.3, 8), cercle(L, 0, 1.0, 8)], 1.3, BF, 'acier', .25), .5, .6)
u(manchon((-45.6, YT, 320), UX, 5.3, 2.0, 'fer_noir'), .3); v((-54, -3.2, 340), -UY, .9)
# feuillard cloué sous 290 à droite
F_ = [(38, -.6, 301), (38, -6, 296), (38, -13.6, 292.6), (38, -13.8, 288), (38, -9, 286.4), (38, -.6, 284)]
u(balayage('Feuillard', coudes(F_, 1.6), rectangle(3.2, .5), 'fer_blanc', haut=UX), .45)
for z in (301, 284): v((38, -1.2, z), -UY, .7)
# tige filetée et étrier sous 290 à gauche
u(barre('Tige_filetee', (-20, -1, 274), (-22.5, YT, 287.6), .6, 'acier', .1, 6), .5); u(bloc('Cheville', (-20, -.8, 274), (4, 1.6, 4), 'fonte'), .5)
for t in (.2, .3, .72, .8): u(manchon(V3((-20, -1, 274)).lerp(V3((-22.5, YT, 287.6)), t), (-2.5, -10, 13.6), 1.15, .8, 'laiton_mat', 6, ri=.5), .3)
u(manchon((-22.5, YT, 290), UX, 3.0, 1.8, 'fer_noir'), .3)
# pied de marche : sabot sur platine inclinée, traces en échelons, sous la lyre
u(bloc('Platine_marche', (23, -5, 197.6), (7, 10, 1.), 'acier', .2), .5); u(bloc('Sabot', (23, -10.2, 200.5), (6, 5, 5), 'fonte', .6), .4)
u(barre('Jambe', (23, -1, 190), (23, -7, 197.4), .8, 'fer_noir', .1, 6), .4); u(bloc('Cheville', (23, -.7, 190), (4.5, 1.4, 4.5), 'fonte'), .5)
for y in (-3.4, -5.8): bloc('Trace', (23, y, 198.15), (6, .35, .12), 'acier_poli', .02)

# ================= 7. purgeur à flotteur, bec entartré, seau
tube([(11, -14, 116), (11, -14, 99)], 1.6, 'cuivre')
u(manchon((11, -14, 113), UZ, 2.9, 2.4, 'laiton', ri=1.4), .2)
u(tour('Purgeur', [(0, 0), (4.6, .2), (6.4, 2.), (6.4, 4.), (7.4, 4.4), (7.4, 6.), (6.0, 6.3), (6.0, 17), (7.6, 17.4), (7.6, 19.4), (5., 20.4), (2.4, 23), (0, 23)], repere((11, -14, 76), UZ), 'fonte', 12), .4)
for k in range(3): a = -pi/2+(k-1)*1.3; v((11+6.7*cos(a), -14+6.7*sin(a), 95.5), UZ, .6); 
grave('PURGE 4', base3((11, -20.05, 80.6), UX, -UY), 1.6, 'laiton_mat')
# hublot : tube de niveau où monte et descend le flotteur
for z in (83.4, 92.6): u(barre('Prise_niveau', (11, -19.5, z), (11, -23, z), .9, 'laiton', .1, 6), .2)
for dx in (-1.5, 1.5): u(barre('Garde', (11+dx, -23, 82.6), (11+dx, -23, 93.4), .28, 'laiton', .05, 5), .2)
u(tour('Niveau', [(1.05, 0), (1.05, 9.2)], repere((11, -23, 83.4), UZ), 'verre', 8), .1)
for z in (82.8, 93.2): u(bloc('Embout', (11, -23, z), (3.8, 2.4, 1.3), 'laiton', .25), .2)
u(barre('Guide', (11, -23, 82.8), (11, -23, 93.2), .22, 'acier', .02, 4), .2)
FL = pivot('flotteur', (11, -23, 87))
with pris(FL): u(tour('Flotteur', [(0, -1.3), (.75, -.8), (.75, .8), (0, 1.3)], repere((11, -23, 87), UZ), 'peinture_rouge', 8), .1)
# bec de purge coudé au-dessus du seau, robinet d'épreuve
tube([(11, -14, 77), (11, -14, 64), (11, -23, 58), (11, -23, 46)], 1.2, 'cuivre', 4, 'Bec')
u(manchon((11, -14, 71), UZ, 2.5, 3.6, 'laiton', ri=1.1), .2); u(barre('Manette', (11.8, -14, 71), (18.5, -16.5, 72.5), .55, 'laiton', .1, 6), .1)
grumeaux((11, -23, 46.6), 6, (1.3, 1.3, 1.2), .75); grumeaux((11, -19.2, 77.6), 4, (2.6, .3, .6), 1.0)
u(tour('Stalactite', [(0, -3.6), (.35, -1.6), (.7, 0), (0, .2)], repere((10.3, -23.6, 46), UZ), 'porcelaine', 5), .1)
# seau de fer-blanc cabossé, posé sur la grille, anse retombée
SX, SY = 11., -23.
def bosse_(a, k): return .28*np.sin(3*a+k)*((k == 2) | (k == 3))
u(tour('Seau', [(0, 0), (8.0, .1), (8.4, 1.2), (8.9, 2.), (9.6, 12), (10.4, 24), (11., 24.6), (10.9, 25.6), (10.1, 25.4), (9.2, 12), (8.2, 2.6), (0, 2.4)], repere((SX, SY, 1.1), UZ), 'fer_blanc', 12, mod=bosse_), .55)
for z, r in ((8.4, 9.35), (19.5, 10.1)): u(tour('Cerclage', [(r-.2, -.5), (r+.35, 0), (r-.1, .5)], repere((SX, SY, 1.1+z), UZ), 'tole_rouillee', 14), .5)
u(tour('Eau', [(10.0, 0), (0, 0)], repere((SX, SY, 18.5), UZ), 'verre', 14), .3)
for s in (-1, 1): u(bloc('Oreille_seau', (SX+s*10.6, SY, 24.4), (1.2, 3.2, 3.6), 'tole_rouillee', .25), .5)
u(tuyau('Anse', [(SX-11.2, SY, 24.8), (SX-9.6, SY-7, 22.4), (SX, SY-11.6, 21), (SX+9.6, SY-7, 22.4), (SX+11.2, SY, 24.8)], .4, 'acier', lisse=False, n=4), .4)

# ================= 8. manomètre, panneau, ardoise de tôle des abonnés
tube([(-19, -17, 140), (-26, -18, 143), (-26, -19, 151)], .85, 'cuivre', 2.5, 'Prise_mano')
cadran(repere((-26, -20.4, 156), -UY), 5.4, 10, 5.5, 4.0, 20, animer=(.05, 7.))
u(manchon((-26, -19, 150.4), UZ, 1.7, 2.2, 'laiton', 6), .2); u(barre('Dos_mano', (-26, -18.4, 151), (-26, -20.6, 154), 1.3, 'laiton', .2, 8), .2)
# plaque de propriété sur sa traverse vissée au nœud
u(barre('Traverse', (-20, -8, 118), (-36, -1.4, 116), .9, 'fer_noir', .1, 6), .5)
u(bloc('Dosseret', (-41, -.7, 116), (37, 1.4, 23), 'tole_rouillee', .4), .55)
for x in (-57.5, -24.5):
    for z in (106.5, 125.5): v((x, -1.6, z), -UY, .65)
panneau('prop_capillaire', (-41, -1.6, 116), (0, -1, 0), 34)
# liste des abonnés, tôle peinte accrochée à deux fils sous la plaque
u(bloc('Liste', (-40, -1.9, 89), (21, .8, 22), 'peinture_noire', .2), .4)
for x in (-47, -33): u(tuyau('Fil_liste', [(x, -1.9, 99.6), (x, -1.3, 105.5)], .2, 'fer_blanc', lisse=False, n=4), .2)
for t, z, r in (('2231  IIII', 96.4, False), ('118  II', 91.6, True), ('0417  IIIIII', 86.8, False), ('902  I', 82, False)):
    craie(t, (-40, -2.34, z), 3.4, r, .03*(z % 3-1))
u(bloc('Laitier_craie', (-48.5, -2.6, 76.8), (5, 1.2, 1.2), 'zinc', .3), .2); u(bloc('Gond', (-48.5, -1.8, 76.3), (6, 2.6, .5), 'fer_noir', .1), .4); u(bloc('Gond_dos', (-48.5, -.8, 78), (1.5, 1.6, 4), 'fer_noir', .1), .4)

# ================= collisions, cycles, émetteurs, ancres
boite_col((0, -18, 100), (68, 36, 200))
boite_col((-41, -2, 100), (37, 4, 56))
def lisse_c(x): x = min(max(x, 0.), 1.); return x*x*(3-2*x)
def repos(t):
    placer(FL, dz=1.6*onde(t, 2)+.5*onde(t, 7)); tourner(BM, y=0.)
def travail(t):
    a = 900*(lisse_c(t/.4) if t < .55 else 1-lisse_c((t-.55)/.4))
    tourner(piv[1], z=a); placer(FL, dz=-2.4*lisse_c(t/.4)*(1-lisse_c((t-.6)/.35))+.8*onde(t, 5))
def peur(t):
    env = math.exp(-((t*4) % 1.)*4.5)
    tourner(BM, x=.55*env*sin(2*pi*t*24), y=.7*env*sin(2*pi*t*20))
    placer(FL, dz=3.2*env*abs(sin(2*pi*t*12)))
    for i, P in enumerate(piv): tourner(P, z=5*env*sin(2*pi*(t*(16+2*i))))
def froid(t):
    placer(FL, dz=-2.6+.25*onde(t)); tourner(BM, y=.08*onde(t))
cycle('repos', 4., repos); cycle('travail', 6., travail); cycle('peur', 2., peur); cycle('froid', 6., froid)

vapeur((11, -23, 42), (0, 0, -1), .5, .012, .2, 'goutte', 1.2)
vapeur((45.5, -14, 353), (.3, -1, .5), .35, .05, .5, 'vapeur', .7)
vapeur((14, -15, 290), (0, -1, -.2), .25, .02, .2, 'goutte', .4)
vapeur((47, -13, 238), (.4, -1, .6), .2, .04, .35, 'vapeur', .35)
ancre('interaction', (0, -33, 130), (0, -1, 0), action='tourner_volant')
for p in ((-45.5, -13, 346.5), (35, -13, 258), (14, -13, 285)): ancre('accroche', p, (0, -1, 0), sorte='mousse')

exporter(dict(titre='Lierre de tuyaux, montant', resume='Départ de faisceau : un tube sorti du caniveau, un nœud à cinq volants, des réparations empilées jusqu à trois mètres cinquante.',
              espece='BES-FLO-LIER', fiche='docs/bestiaire/flore-mecanique/lierre-de-tuyaux.md', raccord=dict(x=60, y=-11, z=[290, 320, 350], rayon_bride=5.2)),
         taille=(120, 37, 390), tolerer=('Texte', 'Rature', 'Graduation'))   # peinture et craie : posées à même la tôle
