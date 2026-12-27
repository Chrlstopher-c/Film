"""Étal du marché à l'huile (VIL-RUE-MAR-01 et 02) : bac de cuivre au bain-marie, douze trous, burettes à trait.
Énergie : la vapeur du Capillaire (4 bar), prise à vis derrière le poteau gauche. Transformation : condensation sous le bac.
Mouvement : volet relevé sur deux compas (l'auvent), fléau sur couteau. Chaleur perdue : le bain tiédit les burettes,
le condensat goutte dans un pot. Entretien : purge à la relève, rivet et amiante sur le bac, tige graduée pour vérifier les fonds.
Sous le comptoir, derrière : un bidon sans plomb."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('etal_huile', 'objet')

XG, XD = -105., 46.          # axes des poteaux
YA, YP = -32., 33.           # face avant et arrière du bâti
ZT = 90.                     # dessus du bâti

def pave(nom, centre, dims, mat, Mx=None):
    """pavé à 12 triangles"""
    c, h = np.array(centre, float), np.array(dims, float)/2
    V = [tuple(c+h*(x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def fer(nom, a, b, c=4.5, mat='fer_noir'):
    """fer carré de a à b"""
    a, b = V3(a), V3(b); d = b-a; return pave(nom, (0, 0, 0), (c, c, d.length), mat, repere((a+b)/2, d))
def rond(nom, a, b, r, mat, n=5):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, n)
def clous(pts, n, r=.9, mat='bronze'):
    for p in pts:
        F = repere(p, n); q = r*1.15
        maillage('Rivet', [tuple(F@V3(v)) for v in ((q, 0, -.1), (0, q, -.1), (-q, 0, -.1), (0, -q, -.1), (0, 0, r*.65))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat, lisse=75.)
def vanne(c, n, r):
    """corps de vanne, tige et volant rouge à deux rayons"""
    c, n = V3(c), V3(n).normalized()
    tour('Corps_vanne', [(0, -r*2), (r*1.5, -r*1.4), (r*1.9, 0), (r*1.5, r*1.4), (0, r*2)], repere(c, UZ), 'laiton', 8)
    e = c+n*r*4.2; rond('Tige_vanne', c, e, r*.45, 'acier')
    F = repere(e, n); R = r*2.7
    tour('Volant', [(R-.6, -.6), (R+.6, 0), (R-.6, .6), (R-1.2, 0), (R-.6, -.6)], F, 'peinture_rouge', 10)
    for k in (0, 1):
        d = F.to_3x3()@V3((math.cos(k*1.571+.4), math.sin(k*1.571+.4), 0))
        fer('Rayon', e-d*(R-.8), e+d*(R-.8), .8, 'peinture_rouge')

# ------------------------------------------------------------ bâti
for x in (XG, XD):
    for y in (YA+2.5, YP):
        z0 = 6. if (x == XD and y < 0) else 0.
        fer('Pied', (x, y, z0), (x, y, ZT-1), 5)
        if not z0: pave('Semelle', (x, y, .8), (9, 9, 1.6), 'fonte')
# un pied trop court : deux briques de cale, posées de travers
pave('Cale', (XD, YA+2.5, 1.7), (15, 8, 3.4), 'brique')
pave('Cale2', (XD+1, YA+2, 4.7), (11, 9, 2.8), 'refractaire')
for y in (YA+2.5, YP):
    fer('Lisse_haute', (XG, y, ZT-3), (XD, y, ZT-3), 5)
    fer('Lisse_basse', (XG, y, 20), (XD, y, 20), 3.5)
for x in (XG, XD):
    fer('Traverse', (x, YA+2, ZT-3), (x, YP, ZT-3), 5); fer('Traverse_b', (x, YA+2, 20), (x, YP, 20), 3.5)
# façade peinte, deux tôles à couvre-joint, et la pièce rapportée
pave('Facade', ((XG+XD)/2, YA-.3, 56), (XD-XG, 1.0, 68), 'peinture_verte')
pave('Couvre_joint', (-12, YA-1.0, 56), (5, .8, 67), 'fer_noir')
for z in (87, 25): pave('Cerniere', ((XG+XD)/2, YA-1.0, z), (XD-XG+4, .9, 4.5), 'fer_noir')
clous([(x, YA-1.3, z) for z in (87, 25) for x in np.arange(XG+3, XD, 13.5)], -UY)
clous([(-12, YA-1.3, z) for z in (37, 49, 61, 74)], -UY)
P = repere((18, YA-1.0, 43), -UY, .09)
plaque('Rapiece', [[(-15, -11), (14, -12), (16, 10), (-13, 12)]], .7, P, 'tole_rouillee', 0)
for u, v, r, t in ((-12, -8.5, 1.1, 'carree'), (11.5, -9.5, .8, 'fendue'), (13, 7.5, 1.3, 'carree'), (-10.5, 9, .7, 'fendue')):
    vis(P@V3((u, v, .35)), -UY, r, tete=t, rondelle=False)
# flancs : une écharpe en croix, on voit dessous
for x in (XG, XD):
    fer('Echarpe', (x, YA+3, 22), (x, YP, ZT-6), 2.4); fer('Echarpe2', (x, YA+3, ZT-6), (x, YP, 22), 2.4)
pave('Tablette', ((XG+XD)/2, 0, 22.2), (XD-XG, YP-YA-4, 1.2), 'tole')

# ------------------------------------------------------------ bac à bain-marie et son couvercle
BX0, BX1, BY0, BY1 = -103., -4., -27., 13.
boite('Plateau', ((XG+XD)/2, .5, ZT+.2), (XD-XG+8, YP-YA+5, 2), 'tole', .5)
for p, d in (((( BX0+BX1)/2, BY0, 97), (BX1-BX0, 1.2, 14)), (((BX0+BX1)/2, BY1, 97), (BX1-BX0, 1.2, 14)),
             ((BX0, (BY0+BY1)/2, 97), (1.2, BY1-BY0, 14)), ((BX1, (BY0+BY1)/2, 97), (1.2, BY1-BY0, 14))):
    pave('Bac', p, d, 'cuivre')
clous([(x, BY0-.7, z) for z in (93.5, 101.5) for x in np.arange(BX0+3, BX1-1, 11.7)], -UY, .75)
trous = [(BX0+11+15.4*i, y) for i in range(6) for y in (-18., 3.)]
plaque('Couvercle', [rectangle(BX1-BX0+3, BY1-BY0+3, 1.5, (BX0+BX1)/2, (BY0+BY1)/2)]+[cercle(x, y, 3.3, 6) for x, y in trous],
       1.0, Matrix.Translation((0, 0, 104.3)), 'cuivre', 0)
pave('Eau', ((BX0+BX1)/2, (BY0+BY1)/2, 98), (BX1-BX0-1, BY1-BY0-1, .6), 'trou')
pave('Fond_bac', ((BX0+BX1)/2, (BY0+BY1)/2, 91.5), (BX1-BX0, BY1-BY0, 1.2), 'cuivre')
# la réparation : bac percé, rivets et garniture
pave('Garniture', (-30, BY0-.9, 96.5), (13, .8, 8), 'toile')
pave('Rustine', (-30.4, BY0-1.4, 96.8), (9.5, .7, 5.6), 'laiton_mat')
clous([(-30.4+sx*3.6, BY0-1.8, 96.8+sz*1.8) for sx in (-1, 1) for sz in (-1, 1)], -UY, .6, 'acier')

def burette(p, niveau=1., n=5):
    """verre épais cerclé de laiton, col à bec. p = fond"""
    F = repere(p, UZ); z = 2+10*niveau
    tour('Huile', [(0, 0), (2.5, 0), (2.5, z), (0, z)], F, 'verre_ambre', n)
    tour('Verre', [(2.2, z-1), (2.7, z-.3), (2.5, 12), (.9, 14.6), (1.35, 17.2), (0, 17.2)], F, 'verre', n)
    tour('Cercle', [(2.2, 9.6), (3.0, 10.2), (2.2, 10.8)], F, 'laiton', n)
for i, (x, y) in enumerate(trous):
    # cercle brun laissé sous chaque col
    tour('Cerne', [(4.8, 104.5), (3.4, 105.1)], repere((x, y, 0), UZ), 'bitume', 6)
    if i not in (2, 4, 7, 10): burette((x, y, 97.5), (1, .8, 1, .9, 1, 1, .7, 1, 1, .5, 1, .85)[i])

# ------------------------------------------------------------ dessus droit : mesure, entonnoir, tige
def entonnoir(F, R, mat, n=7):
    tour('Entonnoir', [(R*.14, 0), (R*.17, R*.7), (R, R*1.55), (R*1.06, R*1.68), (R*.9, R*1.55), (R*.1, R*.75)], F, mat, n)
tour('Mesure', [(0, 0), (8, 0), (8.4, 1), (8, 2), (8, 19), (8.6, 20), (7.3, 20), (7.3, 14), (0, 14)], repere((12, -14, ZT+1), UZ), 'fer_blanc', 9)
entonnoir(repere((12, -14, ZT+8), (.05, -.03, 1)), 9, 'cuivre', 9)
tuyau('Anse', [(19.5, -14, ZT+18), (25, -14, ZT+16), (25.5, -14, ZT+9), (19.5, -14, ZT+5)], .8, 'fer_blanc', lisse=False, n=4)
for x, y, h in ((31, -20, 1.), (38, -12, .7), (30, -5, .35)): burette((x, y, ZT+1), h)
rond('Tige', (-1, -28, ZT+1.6), (38, -26, ZT+1.6), .55, 'acier_poli')
tour('Poignee_tige', [(0, 0), (1.3, 0), (1.3, 5), (0, 5)], repere((-4, -28.2, ZT+2.3), (1, .05, 0)), 'laiton', 6)
for x in (9, 17, 25): rond('Trait', (x, -27.5, ZT+1.6), (x+.5, -27.5, ZT+1.6), .8, 'encre')

# ------------------------------------------------------------ poteaux, étagère des fioles, poutre
for x in (XG, XD):
    fer('Poteau', (x, YP, ZT-2), (x, YP, 224), 5)
    pave('Manchon', (x, YP, ZT+4), (7.5, 7.5, 9), 'fonte'); clous([(x, YP-3.8, ZT+4)], -UY, 1.1)
    pave('Chape', (x, YP, 222), (8, 8, 7), 'fonte')
fer('Poutre', (XG-8, YP, 225), (XD+8, YP, 225), 4.5)
pave('Etagere', ((XG+XD)/2, 27, 135), (XD-XG, 15, 1.4), 'tole')
fer('Rebord', (XG, 20, 138.5), (XD, 20, 138.5), 1.2, 'laiton')
for x in (XG+1, -30, XD-1):
    rond('Montant_rebord', (x, 20, 135), (x, 20, 138.5), .7, 'laiton')
    if x != -30:
        fer('Console_et', (x, YP, 122), (x, 21, 134.5), 2)
def fiole(x, r, h, plein, mat='verre_ambre', y=27.5):
    F = repere((x, y, 135.4), UZ)
    tour('Fiole', [(0, 0), (r, 0), (r, h*plein)], F, mat, 6)
    tour('Fiole_h', [(r-.5, h*plein-1.2), (r+.25, h*plein-.3), (r, h*.7), (r*.34, h*.86), (r*.34, h)], F, 'verre', 6)
    tour('Bouchon', [(r*.28, h-1), (r*.46, h+.4), (r*.46, h+1.8), (0, h+1.8)], F, 'porcelaine', 5)
for x, r, h, q in ((-95, 7.5, 30, .62), (-78, 6, 22, .7), (-64, 4.2, 26, .4), (-52, 4.2, 19, .68), (5, 5.5, 34, .55), (19, 4, 18, .7), (31, 6.8, 25, .3)):
    fiole(x, r, h, q)
# la bonbonne cerclée de fer, au milieu
tour('Bonbonne', [(0, 0), (8, 0), (11.5, 5), (11.5, 16)], repere((-27, 28, 135.6), UZ), 'verre_ambre', 9)
tour('Bonbonne_h', [(11.0, 15.0), (11.7, 15.8), (10, 24), (3, 29), (3, 33)], repere((-27, 28, 135.6), UZ), 'verre', 9)
for z, r in ((5.5, 12.1), (15.5, 12.1)):
    tour('Cerclage', [(r-.7, z-1), (r, z), (r-.7, z+1)], repere((-27, 28, 135.6), UZ), 'fer_noir', 9)
tour('Bouchon_b', [(2.6, 32), (3.9, 33.6), (3.8, 36), (0, 36)], repere((-27, 28, 135.6), UZ), 'laiton', 6)

# ------------------------------------------------------------ auvent : le volet relevé
def yz(t): return 64-t*140, 236-t*27     # de la charnière (t = 0) à la rive (t = 1)
def onde_tole(nom, x0, x1, t0, t1, mat, dz=0.):
    n = max(2, int((x1-x0)/6.5)); X = np.linspace(x0, x1, n+1); V = []
    for t in (t0, t1):
        y, z = yz(t)
        V += [(x, y, z+dz+(1.5 if i % 2 else -.2)) for i, x in enumerate(X)]
    F = [(i, i+n+1, i+n+2, i+1) for i in range(n)]
    V += [(x, y, z-.5) for x, y, z in V]; m = 2*(n+1)
    F += [tuple(k+m for k in f[::-1]) for f in F]
    maillage(nom, V, F, mat, lisse=20.)
onde_tole('Tole_g', -118, -59, 0, 1, 'tole_rouillee')
onde_tole('Tole_m', -61, 2, 0, .985, 'zinc', .9)
onde_tole('Tole_d', 0, 60, 0, 1.0, 'tole_rouillee', .1)
onde_tole('Tole_rapiece', 10, 40, .55, 1.02, 'peinture_verte', 1.0)
for t, c in ((.03, 3.2), (.5, 2.4), (.99, 3.4)):
    y, z = yz(t); fer('Panne', (-119, y, z-1.6), (61, y, z-1.6), c)
for x in (-117, -59, 2, 59):
    fer('Chevron', (x, yz(0)[0], yz(0)[1]-2.2), (x, yz(1)[0], yz(1)[1]-2.2), 2.6)
for x in np.arange(-108, 56, 16.8):
    y, z = yz(.97); clous([(x, y, z-.3)], UZ, 1.7, 'acier')
for x in (XG, XD):
    tour('Charniere', [(0, 0), (2.4, 0), (2.4, 12), (0, 12)], repere((x-6, YP+1, 228), UX), 'fer_noir', 6)
    fer('Patte', (x, YP, 224), (x, YP+1, 228), 3)
    # compas : deux bras et un axe, bloqués ouverts
    A, K, B = V3((x, YP-2, 183)), V3((x, 3, 196)), V3((x, -30, yz(.73)[1]-3))
    fer('Compas_bas', A, K, 2.4); fer('Compas_haut', K, B, 2.4)
    for p in (A, K, B): fer('Axe', p-UX*2.4, p+UX*2.4, 2.2, 'laiton')
    pave('Embase_compas', A+V3((0, 1.5, 0)), (6, 2.5, 7), 'fonte')
# poignée du volet, polie par la main
y, z = yz(.99)
tuyau('Poignee', [(-42, y, z-2), (-41, y-4, z-7), (-25, y-4, z-7), (-24, y, z-2)], 1.0, 'acier_poli', lisse=False, n=5)
# tringle sous l'auvent : burettes pendues par le col, un crochet vide
yt = -36.; zt = 172.
rond('Tringle', (-117, yt, zt), (60, yt, zt), .9, 'laiton')
for x in (-116, 1, 59):
    t = (64-yt)/140; rond('Suspente', (x, yt, zt), (x, yt, yz(t)[1]-2), .7, 'fer_noir')
for i, x in enumerate((-101, -91, -81, -71, -61, -51)):
    l = 4.5+(i % 3)*.8
    tuyau('Crochet', [(x, yt, zt+.8), (x, yt-1.4, zt), (x, yt, zt-l)], .35, 'acier', lisse=False, n=4)
    if i not in (1, 4):
        tour('Collet', [(.7, -1.1), (1.9, .2)], repere((x, yt, zt-l), UZ), 'fer_noir', 5)
        burette((x, yt, zt-l-16.8), (0, 0, .15, 0, 0, 0)[i])

# ------------------------------------------------------------ lampe
rond('Fil', (-25, -24, yz((64+24)/140)[1]-1), (-25, -24, 184), .8, 'fer_noir', 4)
tuyau('Cable', [(-25, -24, 214), (-10, 0, 217), (20, 22, 214), (XD-2, YP-2, 205)], .6, 'bitume', lisse=False, n=3)
tour('Isolateur', [(0, -2), (2, -2), (2.6, 0), (2, 2), (0, 2)], repere((XD, YP-3, 205), -UY), 'porcelaine', 6)
tour('Abat', [(1.6, 7), (3, 6), (11, 0), (11.6, -.6), (10, -.3), (2, 4.6)], repere((-25, -24, 180), UZ), 'peinture_verte', 10)
tour('Culot', [(0, -2), (2.6, -2), (2.6, 2.4), (0, 2.4)], repere((-25, -24, 184), UZ), 'laiton', 7)
tour('Filament', [(.2, -1), (1.2, .4), (.2, 2)], repere((-25, -24, 178), UZ), 'lampe', 4)
tour('Ampoule', [(1.6, 6.8), (3.2, 4), (3.2, 1.5), (1.8, -1), (0, -1.8)], repere((-25, -24, 175.6), UZ), 'verre_ambre', 7)
rond('Tige_fil', (-25, -24, 179), (-25, -24, 183), .4, 'fer_noir', 3)
lampe((-25, -24, 177), 80., (1.0, 0.62, 0.26), 9.0)
for a in np.arange(4)*math.pi/2+.5:
    c, sn = math.cos(a), math.sin(a)
    tuyau('Cage', [(-25+r*c, -24+r*sn, z) for r, z in ((2.6, 183.6), (4.4, 179), (3.6, 175), (0, 173.6))], .28, 'fer_noir', lisse=False, n=3)

# ------------------------------------------------------------ prise au Capillaire, vanne, purge
xc, yc = XG-9, YP+9
tuyau('Capillaire', coudes([(xc, yc, 0), (xc, yc, 97), (BX0+1, BY1-4, 97)], 6), 2.2, 'cuivre', lisse=False, n=6)
tour('Pied_prise', [(6, 0), (6, 1.5), (3, 3), (3, 7), (0, 7)], repere((xc, yc, 0), UZ), 'fonte', 8)
tour('Bride', [(2, 11), (4.6, 11.4), (4.6, 14), (2, 14.4)], repere((xc, yc, 0), UZ), 'fonte', 8)
vanne((xc, yc, 60), (-1, -.3, 0), 2.2)
for z in (38, 80): tour('Collier', [(2.1, -1.2), (3, 0), (2.1, 1.2)], repere((xc, yc, z), UZ), 'laiton', 7); fer('Patte_c', (xc, yc, z), (XG, YP, z), 1.6)
# plomb de la Fonderie sur la vanne
tuyau('Fil_plomb', [(xc-1, yc, 63), (xc-5, yc-4, 57), (xc-6, yc-5, 52)], .2, 'acier', n=4)
tour('Plomb', [(0, -.6), (1.7, -.6), (1.7, .6), (0, .6)], repere((xc-6, yc-5, 51), -UY), 'zinc', 6)
# purge sous le bac, à l'autre bout, et le pot qui recueille
tuyau('Purge', coudes([(BX1-6, 2, 92), (BX1-6, 2, 70), (BX1-6, YA+10, 62), (BX1-6, YA+10, 44)], 4), 1.3, 'cuivre', lisse=False, n=4)
vanne((BX1-6, 2, 78), -UY, 1.3)
tour('Pot', [(0, 0), (8, 0), (9, 14), (9.6, 15), (8, 15), (7.6, 7), (0, 7)], repere((BX1-6, YA+10, 22.5), UZ), 'tole', 9)
vapeur((BX1-6, YA+10, 43), -UZ, debit=.3, taille=.03, vitesse=.6, genre='goutte', rythme=.5)
vapeur((BX0+20, -8, 107), UZ, debit=.25, taille=.12, vitesse=.25)
# manomètre du bain
rond('Col_mano', (-93, BY0, 99), (-93, BY0-4, 99), 1.0, 'laiton')
M = repere((-93, BY0-5.5, 99), -UY)
tour('Boitier', [(0, -2), (5.6, -2), (6.2, 1), (5.2, 1.6), (4.9, .6)], M, 'laiton', 12)
tour('Cadran_email', [(5, .8), (0, .8)], M, 'email_blanc', 12)
for k in range(7):
    a = math.radians(225-45*k); c, sn = math.cos(a), math.sin(a)
    fer('Graduation', (-93+3.3*c, BY0-6.45, 99+3.3*sn), (-93+4.5*c, BY0-6.45, 99+4.5*sn), .35, 'encre_rouge' if k > 4 else 'encre')
aig = pivot('aiguille', (-93, BY0-6.8, 99))
with pris(aig):
    maillage('Aiguille_mano', [(-93.3, BY0-6.8, 98.6), (-92.7, BY0-6.8, 99.4), (-90.6, BY0-6.8, 101.9)], [(0, 1, 2)], 'encre')
    rond('Pivot_mano', (-93, BY0-6.2, 99), (-93, BY0-7.2, 99), .8, 'laiton')

# ------------------------------------------------------------ le bidon sans plomb, derrière
F = repere((-70, YP-12, 22.6), UZ)
tour('Bidon', [(0, 0), (13, 0), (13.5, 2), (13.5, 40), (11, 45), (4, 48), (4, 52), (0, 52)], F, 'tole_rouillee', 10)
for z in (12, 30): tour('Jonc', [(13.4, z-1), (14.3, z), (13.4, z+1)], F, 'tole', 10)
tour('Bouchon_bidon', [(3.4, 50.8), (4.8, 52.4), (4.8, 54.4), (0, 54.4)], F, 'laiton_mat', 8)
# entonnoirs de rechange pendus au flanc gauche
rond('Barre_ent', (XG-21, YA+6, 82), (XG, YA+6, 82), .9, 'fer_noir')
fer('Jambe_ent', (XG-18, YA+6, 82), (XG, YA+6, 68), 1.4)
for x, R, mat in ((XG-17, 7.5, 'fer_blanc'), (XG-6.5, 4.8, 'cuivre')):
    y = YA+6
    tuyau('Croc', [(x, y, 82.8), (x, y-1.3, 82), (x, y-R, 79.5)], .4, 'acier', lisse=False, n=4)
    entonnoir(repere((x, y-R, 80-R*1.66), UZ), R, mat)

# ------------------------------------------------------------ plaques
panneau_c = (-55, YA-1.6, 58)
pave('Email_consigne', (-55, YA-1.0, 58), (43, .9, 29), 'email_blanc')
for sx in (-1, 1):
    for sz in (-1, 1): vis((-55+sx*19.5, YA-1.5, 58+sz*12.5), -UY, .8, tete='fendue', rondelle=False)
panneau('menu_consigne_burette', panneau_c, -UY, 40)
pave('Plaque_num', (29, YA-1.2, 73), (19, .8, 7), 'laiton_mat')
texte('4-17', base3((29, YA-1.6, 73), UX, -UY), 4.2)
for sx in (-1, 1): clous([(29+sx*8, YA-1.6, 73)], -UY, .6, 'acier')

# ------------------------------------------------------------ fléau du seau, à la vue de l'allée
FX, FY, FZ, L = 86., -8., 168., 35.
fer('Potence', (XD, YP, 200), (FX, YP, 200), 4)
fer('Potence_av', (FX, YP+2, 200), (FX, FY-2, 200), 3.5)
fer('Contrefiche', (XD, YP, 174), (FX-8, YP, 199), 2.6)
pave('Platine_pot', (XD, YP, 200), (7, 7, 10), 'fonte')
clous([(XD, YP-3.6, 197), (XD, YP-3.6, 203)], -UY, 1.1)
for y in (FY-2.6, FY+2.6):
    pave('Chasse', (FX, y, 182), (3.4, 1.0, 35), 'fer_noir')
rond('Couteau', (FX, FY-3.4, FZ), (FX, FY+3.4, FZ), 1.1, 'acier_poli')
# secteur gravé : l'aiguille doit mourir au milieu
plaque('Secteur', [[(-9, 24), (-6, 29.5), (0, 31), (6, 29.5), (9, 24), (3.4, 25.5), (0, 26), (-3.4, 25.5)]], .5,
       base3((FX, FY-3.15, FZ), UX, -UY), 'laiton_mat', .1)
for u, v in ((-5.5, 27.2), (-2.8, 28.2), (0, 28.6), (2.8, 28.2), (5.5, 27.2)):
    rond('Grad', (FX+u, FY-3.45, FZ+v-1), (FX+u*1.04, FY-3.45, FZ+v+1.2), .3, 'encre', 4)
fleau = pivot('fleau', (FX, FY, FZ))
with pris(fleau):
    tour('Moyeu', [(0, -2), (3.4, -2), (3.4, 2), (0, 2)], repere((FX, FY, FZ), UY), 'laiton', 8)
    for s in (-1, 1):
        fer('Fleau', (FX, FY, FZ), (FX+s*L, FY, FZ-.5), 2.4, 'acier')
        fer('Nervure', (FX, FY, FZ-5), (FX+s*L*.6, FY, FZ-1), 1.2, 'acier')
        rond('Bout', (FX+s*L, FY-2, FZ-.5), (FX+s*L, FY+2, FZ-.5), 1.5, 'laiton')
    fer('Jambette', (FX, FY, FZ-5.5), (FX, FY, FZ), 1.6, 'acier')
    maillage('Aiguille', [(FX-.9, FY-2.2, FZ), (FX+.9, FY-2.2, FZ), (FX, FY-2.2, FZ+28)], [(0, 1, 2)], 'encre_rouge')
    rond('Axe_aig', (FX, FY-2.6, FZ), (FX, FY-1.6, FZ), 1.2, 'laiton')
plateaux = []
for s, nom in ((-1, 'plateau_g'), (1, 'plateau_d')):
    p = pivot(nom, (FX+s*L, FY, FZ-.5), fleau); plateaux.append(p)
    with pris(p):
        x = FX+s*L; zp = 117. if s < 0 else 120.
        tour('Anneau', [(1.7, -1), (2.5, 0), (1.7, 1)], repere((x, FY, FZ-1.5), UY), 'fer_noir', 6)
        for a in (90, 210, 330):
            c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
            rond('Chaine', (x, FY, FZ-2), (x+13.5*c, FY+13.5*sn, zp+2), .45, 'fer_noir', 3)
        # le plateau de vente, à droite, est creusé par les chocs
        prof = [(0, -.4 if s < 0 else -2.6), (10, -.2 if s < 0 else -1.4), (14, .8), (15, 2.8), (13.8, 2.6), (10, .8 if s < 0 else -.6), (0, .6 if s < 0 else -1.6)]
        tour('Plateau_bal', prof, repere((x, FY, zp), UZ), 'tole' if s < 0 else 'fer_blanc', 10)
        if s < 0:
            tour('Poids_p', [(0, 0), (4.6, 0), (5.2, 6.5), (2, 7.5), (1.4, 9), (2.3, 10.5), (0, 11.3)], repere((x-2, FY, zp+.5), UZ), 'fonte', 6)

def pose(t, a):
    q = a*onde(t); tourner(fleau, y=q)
    for p in plateaux: tourner(p, y=-q)
cycle('repos', 5, lambda t: pose(t, 1.2))
cycle('travail', 2.4, lambda t: pose(t, 8*(1-t)*math.sin(t*math.pi*3)))

# console aux poids, boulonnée au flanc droit
pave('Console_poids', (XD+17, -6, 56), (32, 30, 2), 'tole')
for y in (-19, 7):
    fer('Bras_p', (XD, y, 54), (XD+32, y, 54), 2.4); fer('Jambe_p', (XD, y, 26), (XD+26, y, 53), 2.4)
fer('Longeron_p', (XD, -30, 54), (XD, 30, 54), 3)
def poids(x, y, k):
    tour('Poids', [(0, 0), (4.6*k, 0), (5.2*k, 6.5*k), (2*k, 7.5*k), (1.4*k, 9*k), (2.3*k, 10.5*k), (0, 11.3*k)], repere((x, y, 56.8), UZ), 'fonte', 6)
    tour('Plomb_p', [(1.7*k, 0), (0, .5*k)], repere((x, y, 56.8+10.7*k), UZ), 'zinc', 5)
poids(XD+9, -11, 1.45); poids(XD+23, -13, 1.0); poids(XD+26, 1, .72); poids(XD+12, 4, 1.45)

# ------------------------------------------------------------ jeu
ancre('poste', (-25, 68, 0), (0, -1, 0), metier='marchand')
ancre('interaction', (-20, YA-6, 100), (0, -1, 0), action='acheter_burette')
for i in range(3): ancre('file', (-20-i*6, -100-i*65, 0), (0, 1, 0), rang=i)
ancre('accroche', (XD+8, YP, 225), (0, -1, 0), sorte='lanterne')
boite_col((-30, .5, 53), (160, 72, 106)); boite_col((XG, YP, 165), (8, 8, 120)); boite_col((XD, YP, 165), (8, 8, 120))
#DIAG
import controle, re
_c=open(controle.__file__).read().replace('r[:7]','r')
exec(compile(_c,'c','exec'),controle.__dict__)

#FIN
exporter(dict(titre="Étal du marché à l'huile", resume="Bac de cuivre au bain-marie sur le Capillaire, burettes à trait, fléau à la vue de l'allée.",
              fiche='docs/ville/vie-de-rue/marches-huile-et-charbon.md', metier='marchand'), taille=(260, 140, 240))
