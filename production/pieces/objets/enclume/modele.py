"""Enclume de forge : table d'acier rechargée sur un corps forgé, posée sur un vieux cylindre à vapeur rempli de sable
qui lui sert de billot (le sable tue le son). Énergie : le bras qui frappe. Transformation : le métal chaud s'écrase sur
la table, se cintre sur la bigorne, se tranche sur le ressaut, se perce à l'oeil rond. Mouvement : le rebond de la masse,
que les Bras de forge règlent aussi pour se parler (deux creux polis au talon). Chaleur perdue : écaille et mâchefer au sol.
Entretien : brides à coins à resserrer, frette posée à chaud sur la fêlure de la bigorne, table rechargée à la soudure."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('enclume', 'objet', tol=.14)
import random
rnd = random.Random(417)

def loft(nom, sections, mat, bouts=True, lisse=35.):
    """sections : listes de points de même longueur, reliées entre voisines"""
    n = len(sections[0]); V = [V3(p) for s in sections for p in s]; F = []
    for i in range(len(sections)-1):
        for k in range(n):
            a = i*n+k; b = i*n+(k+1) % n; F.append([a, b, b+n, a+n])
    if bouts:
        F.append(list(range(n))[::-1]); F.append([(len(sections)-1)*n+k for k in range(n)])
    return maillage(nom, V, F, mat, lisse=lisse)
def boulon(p, n, r=.5, mat='acier', fendue=False):
    """tête carrée sans rondelle, ou fendue : une rayure noire en travers"""
    F_ = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    V = [F_@V3((x*r*k, y*r*k, z*r)) for k, z in ((1.3, -.3), (1.05, 1.1)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    maillage('Boulon', V, [[k, (k+1) % 4, 4+(k+1) % 4, 4+k] for k in range(4)]+[[4, 5, 6, 7]], mat, lisse=30.)
    if fendue:
        W = [F_@V3((x*r*.9, y*r*.2, r*z)) for z in (1.0, 1.15) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        maillage('Fente', W, [[4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]], 'trou')
def fil(nom, pts, r, mat, n=5): return tuyau(nom, [V3(p) for p in pts], r, mat, lisse=False, n=n)

# ------------------------------------------------------------- billot : cylindre de machine réformé, plein de sable
ZB = 58.
tour('Embase', arrondir([(0, 0), (16.8, 0), (16.8, 3.6), (14.6, 4.4), (13.8, 7), (0, 7)], .35), Matrix.Identity(4), 'fonte', 18)
tour('Fut', [(13.6, 6.5), (13.4, 30), (13.6, 51)], Matrix.Identity(4), 'fonte', 18)
for z in (17., 34.):
    tour('Nervure', [(13.2, z-1.3), (14.5, z-.7), (14.5, z+.7), (13.2, z+1.3)], Matrix.Identity(4), 'fonte', 18)
tour('Bride_haute', arrondir([(13.4, 50.5), (16.6, 52), (16.6, 57.6), (15, 58.2), (14.2, 58.2), (14.2, 55.6)], .3), Matrix.Identity(4), 'fonte', 18)
tour('Sable', [(14.3, 56.6), (9, 57.6), (0, 57.9)], Matrix.Identity(4), 'cendre', 20)
for k in range(8):
    a = k*math.tau/8+.39; boulon((15.4*math.cos(a), 15.4*math.sin(a), 3.9), UZ, .75)
for k in range(10):
    a = k*math.tau/10+.2
    boulon((16.5*math.cos(a), 16.5*math.sin(a), 54.6), (math.cos(a), math.sin(a), 0), .65, 'bronze' if k == 7 else 'acier')
# ancienne lumière d'admission, bouchée par une tape boulonnée ; la coulure de rouille dit où l'eau dormait
boite('Bossage', (-13.2, 0, 27), (3, 12, 13), 'fonte', .8)
boite('Tape', (-14.9, 0, 27), (.9, 10.4, 11.4), 'tole_rouillee', .2)
for y in (-3.9, 3.9):
    for z in (22.6, 31.4): boulon((-15.3, y, z), (-1, 0, 0), .75, 'acier', y > 0)
# plaque de location
boite('Socle_plaque', (0, -13.5, 25.3), (15, 1.2, 9.6), 'fonte', .4)
boite('Plaque', (0, -14.2, 25.3), (14, .3, 8.2), 'laiton_mat', .08)
for t, z, h in (('ENCLUME 118 KG', 27.7, 1.4), ('2 th LE POSTE', 25.3, 1.3), ('FÊLURE : 40 th', 22.9, 1.3)):
    texte(t, base3((0, -14.355, z), UX, -UY), h, 'encre', 0)
for x in (-6.2, 6.2): boulon((x, -14.35, 25.3), -UY, .35, 'fer_noir', True)

# ------------------------------------------------------------- enclume : pied, taille, table, bigorne
def plan(x0, x1, hy, z, c=1.2):
    return [(x0+c, -hy, z), (x1-c, -hy, z), (x1, -hy+c, z), (x1, hy-c, z), (x1-c, hy, z), (x0+c, hy, z), (x0, hy-c, z), (x0, -hy+c, z)]
loft('Corps', [plan(-15.5, 13.5, 9.6, 57.5), plan(-15.5, 13.5, 9.6, 60.6), plan(-13, 11, 7.6, 62.2), plan(-9.6, 8.6, 5.1, 65.5),
               plan(-9.2, 8.2, 4.5, 68.5), plan(-10.8, 9.6, 4.8, 71.2), plan(-16, 12.4, 5.8, 73.8), plan(-20, 13.4, 6.4, 75.8)], 'tole')
# pattes : le pied est échancré entre ses quatre griffes
for y in (-9.59, 9.59):
    maillage('Echancrure', [(-6.5, y, 57.6), (4.5, y, 57.6), (2.5, y, 59.3), (-4.5, y, 59.3)], [[0, 1, 2, 3] if y < 0 else [3, 2, 1, 0]], 'trou')
def coupe(x, hy, zb, zt, c=.8, ebr=0.):
    """section de la table ; ebr : arête avant ébréchée"""
    return [(x, -hy+c, zb), (x, hy-c, zb), (x, hy, zb+c), (x, hy, zt-c*.6), (x, hy-c*.6, zt), (x, -hy+c*.6+ebr, zt),
            (x, -hy+ebr*.4, zt-c*.6-ebr), (x, -hy, zb+c)]
ZT = 83.
loft('Table', [coupe(-31, 5.4, 78.4, ZT-.5), coupe(-30, 6.2, 77.8, ZT), coupe(-22, 6.5, 75.4, ZT), coupe(-8, 6.6, 75.2, ZT),
               coupe(-4.6, 6.6, 75.2, ZT), coupe(-3.8, 6.6, 75.2, ZT, ebr=1.3), coupe(-2.6, 6.6, 75.2, ZT, ebr=.5), coupe(-1.4, 6.6, 75.2, ZT, ebr=1.6),
               coupe(0, 6.6, 75.2, ZT), coupe(13, 6.6, 75.2, ZT), coupe(13.6, 6.4, 75.3, ZT-.6)], 'acier', lisse=30.)
# table polie par les coups : plus large au milieu, là où l'on frappe
maillage('Poli', [(x, y, ZT+.04) for x, y in ((-29, -3.6), (-19, -4.4), (-9, -5.6), (3, -5.9), (11.5, -5), (12.4, 2.4), (6, 5.5), (-7, 5.2), (-18, 3.8), (-29, 3.4))],
         [list(range(10))], 'acier_poli', lisse=5.)
# oeil carré (porte-outils) et oeil rond (perçage) au talon
boite('Oeil_carre', (-25.5, .4, ZT+.02), (2.8, 2.8, .12), 'trou', .02)
tour('Oeil_rond', [(1.05, 0), (0, .06)], Matrix.Translation((-21, -.6, ZT+.005)), 'trou', 10)
# les deux creux polis du talon : le frappeur y rebondit pour parler (deux rebonds : assez)
for x, y in ((-18.3, 2.3), (-16.4, 2.9)):
    tour('Creux', [(1., .05), (.75, .09), (.55, .02), (0, .0)], Matrix.Translation((x, y, ZT+.04)), 'fer_noir', 10)
# ressaut à trancher et bigorne
def ell(x, top, rz, ry, n=12):
    return [(x, ry*math.cos(a), top-rz+rz*math.sin(a)) for a in np.linspace(0, math.tau, n, endpoint=False)]
loft('Ressaut', [coupe(13.2, 6.1, 76, 81.4), coupe(17, 5.6, 75.8, 81.4)], 'acier')
loft('Bigorne', [ell(16.6, 81.5, 3.6, 5.6), ell(21, 81.5, 3.3, 4.6), ell(26, 81.45, 2.7, 3.5), ell(31, 81.4, 1.9, 2.4), ell(35.5, 81.5, 1.2, 1.4), ell(38, 81.6, .5, .55)], 'acier', lisse=50.)
maillage('Fil_poli', [V3(p) for x, t, w in ((17, 81.55, 1.7), (24, 81.52, 1.4), (31, 81.46, .9), (35, 81.55, .4)) for p in ((x, -w, t-w*.14), (x, 0, t+.04), (x, w, t-w*.14))],
         [[i*3+k, i*3+k+3, i*3+k+4, i*3+k+1] for i in range(3) for k in range(2)], 'acier_poli', lisse=40.)
# fêlure à la racine de la bigorne et frette posée à chaud, serrée par une oreille vissée
fil('Felure', [(19.2, -4.9, 78.6), (20.3, -4.82, 77.8), (19.5, -4.7, 76.9), (20.6, -3.9, 75.9)], .16, 'trou', 4)
loft('Frette', [ell(21.4, 81.85, 3.62, 4.92, 14), ell(23.8, 81.8, 3.37, 4.4, 14)], 'fer_noir', bouts=False)
boite('Oreille_frette', (22.6, 0, 74.3), (2.2, 3.4, 1.9), 'fer_noir', .3)
boulon((22.6, -1.7, 74.3), -UY, .7, 'bronze', True)
# cordon de soudure de la table rechargée : irrégulier, repris d'une autre main au talon
for y in (-6.62, 6.62):
    pts = [(x, y+rnd.uniform(-.06, .06), 78.9+rnd.uniform(-.22, .22)) for x in np.linspace(-23, 12.5, 17)]
    fil('Soudure', pts, .24, 'tole_rouillee', 4)
# frappe au poinçon sur la joue
for t, x, z, h, y in (('VII  118', -.6, 69.4, 2.3, -4.72), ('PRESSES', -.8, 66.6, 1.5, -5.02)):
    boite('Meplat', (x, y+.25, z), (h*5.6, .5, h*1.25), 'acier', .06)
    texte(t, base3((x, y-.003, z), UX, -UY), h, 'encre', 0)

# ------------------------------------------------------------- brides à coins : l'enclume ne doit pas marcher
for s in (1, -1):
    x = -13.4 if s < 0 else 11.4
    for c in (1, -1):
        fil('Bride', [(x, c*9.0, 61.4), (x, c*10.4, 61.6), (x, c*11.6, 58.8), (x, c*13.6, 58.5)], .85, 'fer_noir', 6)
        boulon((x, c*12.9, 59.2), UZ, .9)
    boite('Traverse_bride', (x, 0, 61.3), (2, 18.6, 1.1), 'fer_noir', .25)
# coins chassés entre bride et pied (têtes matées par la masse)
for x, c, m in ((-13.4, -1, 'acier'), (11.4, -1, 'tole_rouillee'), (11.4, 1, 'acier')):
    fil('Coin', [(x, c*5.4, 62.2), (x, c*12.3, 62.0)], .65, m, 4)
    tour('Tete_matee', [(0, -.3), (.9, -.2), (1.25, .35), (0, .6)], repere((x, c*12.4, 62.0), (0, c, 0)), m, 8)

# ------------------------------------------------------------- masse à main posée en travers de la table
def tete_masse(Mx, L, c, mat='fer_noir'):
    def oct_(x, k): h = c*k/2; b = h*.62; return [Mx@V3((x, y, z)) for y, z in ((-h, -b), (-b, -h), (b, -h), (h, -b), (h, b), (b, h), (-b, h), (-h, b))]
    loft('Tete', [oct_(-L/2, .78), oct_(-L/2+.8, 1.), oct_(-1.6, 1.), oct_(-1.2, 1.14), oct_(1.2, 1.14), oct_(1.6, 1.), oct_(L/2-1, .9), oct_(L/2, .55)], mat, lisse=25.)
    tour('Frappe', [(c*.3, 0), (0, .12)], Mx@repere((-L/2+.03, 0, 0), (-1, 0, 0)), 'acier_poli', 8)
def manche(a, b, r, couches=True):
    a, b = V3(a), V3(b); d = (b-a).normalized()
    fil('Manche', [a, b], r, 'acier', 8)
    # poignée de toile d'amiante ligaturée, noircie par la paume
    p0 = a.lerp(b, .62); p1 = a.lerp(b, .96)
    fil('Toile', [p0, p1], r*1.32, 'toile', 8)
    for k in (.64, .8, .94): collier(a.lerp(b, k), d, r*1.36, 'fer_noir' if k != .8 else 'cuivre')
    tour('Bout', [(r*1.4, 0), (r*1.55, .8), (0, 1.3)], repere(b-d*.3, d), 'laiton_mat', 8)
HM = base3((-9.5, 0, ZT+2.9), UX, UZ)
tete_masse(HM, 11, 5.6)
manche((-9.5, -1.5, 86.0), (-12.5, -16.2, 82.4), 1.05)

# ------------------------------------------------------------- pièce en cours : une phalange de main d'Ouvré, oeil percé
fil('Phalange', [(0.5, 1.6, 83.95), (8, .8, 83.95)], 1.2, 'tole_rouillee', 6)
tour('Oeil_piece', [(.75, -1.), (1.9, -.9), (2.1, 0), (1.9, .9), (.75, 1.)], Matrix.Translation((9.6, .65, 83.9)), 'tole_rouillee', 12)
tour('Oeil_trou', [(.8, 1.0), (0, .75)], Matrix.Translation((9.6, .65, 83.9)), 'trou', 10)
boite('Patron', (4.6, -3.4, ZT+.22), (7.5, 2.2, .45), 'fer_blanc', .08)
# gabarit : quatre crans, un par épaisseur de phalange
for k in range(4): maillage('Cran', [(2.2+k*1.6+sx*(.18+.06*k), -4.3+sy*.3, ZT+.455) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[0, 1, 2, 3]], 'trou')

# ------------------------------------------------------------- cercle porte-outils sur le billot
tour('Cercle', arrondir([(13.3, 43.2), (15.0, 43.4), (15.0, 46.6), (13.3, 46.8)], .25), Matrix.Identity(4), 'fer_noir', 18)
for a in (-2.55, -1.57, -.62, .5, 2.4):
    boulon((14.82*math.cos(a), 14.82*math.sin(a), 45), (math.cos(a), math.sin(a), 0), .6, 'acier', True)
def anneau(c, r):
    c = V3(c); n = V3((c.x, c.y, 0)).normalized(); t = UZ.cross(n)
    pts = [c+n*math.cos(a)*r+t*math.sin(a)*r for a in np.linspace(0, math.tau, 9)]
    fil('Anneau', pts, .45, 'fer_noir', 4)
    fil('Queue', [c-n*r, c-n*(r+1.8)], .55, 'fer_noir', 4)
# tenailles : deux branches rivées, mâchoires en bec, pendues par les mâchoires
def tenaille(ang, z):
    n = V3((math.cos(ang), math.sin(ang), 0)); t = UZ.cross(n); o = n*16.3
    P = lambda u, v, w: o+t*u+n*v+UZ*(z+w)
    for s_, dv in ((1, -.45), (-1, .45)):
        fil('Branche', [P(s_*.55, dv, 4.6), P(s_*1.7, dv, 3.2), P(s_*1.5, dv, 1.2), P(0, dv, -.6), P(-s_*1.3, dv, -4), P(-s_*1.5, dv, -13), P(-s_*2.3, dv, -22)], .62, 'fer_noir')
        fil('Usure_poignee', [P(-s_*1.62, dv, -15), P(-s_*2.2, dv, -21)], .68, 'acier_poli')
    tour('Rivet_tenaille', [(1.15, .9), (.8, 1.45), (0, 1.55)], repere(P(0, 0, -.6), n), 'bronze', 8)
    anneau(P(0, 0, 2.6), 1.9)
tenaille(-2.35, 43.4)
# tranche à chaud et poinçon, passés dans leurs anneaux
for ang, lon, kind in ((-.86, 19, 'tranche'), (-.5, 15, 'poincon')):
    x, y = 16.4*math.cos(ang), 16.4*math.sin(ang)
    anneau((x, y, 45.6), 1.3)
    fil('Tige_outil', [(x, y, 46.6), (x, y, 46-lon)], .9, 'acier', 6)
    tour('Tete_outil', [(.85, -.4), (1.75, .1), (1.8, 1.8), (1.2, 2.6), (0, 2.7)], Matrix.Translation((x, y, 46)), 'fer_noir', 8)
    if kind == 'tranche':
        loft('Lame', [[(x-.9, y-.7, 28), (x+.9, y-.7, 28), (x+.9, y+.7, 28), (x-.9, y+.7, 28)], [(x-2.1, y-.1, 23.6), (x+2.1, y-.1, 23.6), (x+2.1, y+.1, 23.6), (x-2.1, y+.1, 23.6)]], 'acier_poli', lisse=20.)
    else: tour('Pointe', [(.9, 0), (.18, -4), (0, -4.1)], Matrix.Translation((x, y, 31.2)), 'acier_poli', 6)
# burette d'huile pour la trempe des outils, accrochée au cercle côté droit
tour('Godet', [(0, 0), (2.5, 0), (2.8, .4), (2.8, 6.4), (1.1, 8), (1.1, 8.8), (0, 8.8)], Matrix.Translation((11.6, 12.2, 39.2)), 'cuivre', 12)
fil('Bec_godet', [(12.4, 13, 46.4), (14.4, 15, 49.4)], .42, 'laiton', 5)
fil('Patte_godet', [(9.8, 10.4, 45), (11.6, 12.2, 45)], .7, 'fer_noir', 5)

# ------------------------------------------------------------- masse à deux mains adossée sous la bigorne
tete_masse(base3((29.5, 2.5, 4.3), (0, 1, 0), UZ), 14, 8.4, 'tole_rouillee')
manche((29.5, 2.5, 7.5), (16.6, 1.5, 59.5), 1.35)
# cale de repos : un crochet du billot retient le manche
fil('Crochet_masse', [(15.2, 3.6, 55), (19.3, 3.6, 55), (19.6, .2, 55), (17.6, -.6, 55)], .5, 'fer_noir', 5)

# ------------------------------------------------------------- mâchefer et écailles : ils tombent sous la bigorne et devant
def eclat(c, r, mat, aplat=.45):
    Q = Matrix.Rotation(rnd.uniform(0, 6.3), 3, 'Z')@Matrix.Rotation(rnd.uniform(-.25, .25), 3, 'X'); c = V3(c); W = []
    for k in range(5):
        a = math.tau*k/5+rnd.uniform(-.35, .35); l = rnd.uniform(.65, 1.4); W.append(Q@V3((l*math.cos(a), l*math.sin(a), 0))*r)
    W.append(Q@V3((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), aplat*rnd.uniform(.7, 1.6)))*r)
    V = [c+w for w in W]; z0 = min(v.z for v in V)
    V = [V3((v.x, v.y, max(0., v.z-z0))) for v in V]
    o = maillage('Machefer', V, [[k, (k+1) % 5, 5] for k in range(5)]+[[4, 3, 2, 1, 0]], mat, lisse=15.)
    return o
# tas principal sous la bigorne, traînée vers le devant, éclats perdus derrière
for i in range(30):
    if i < 15: x, y = 24+rnd.gauss(0, 5), -8+rnd.gauss(0, 4); r = rnd.uniform(.9, 2.6)
    elif i < 22: x, y = rnd.uniform(-14, 18), -15.5+rnd.gauss(0, .8); r = rnd.uniform(.5, 1.2)
    else: x, y = rnd.uniform(-33, -18), rnd.uniform(-12, 12); r = rnd.uniform(.6, 1.6)
    x = max(-34, min(35.5, x)); y = max(-15.4, min(14, y))
    eclat((x, y, 0), r, rnd.choice(['charbon', 'cendre', 'tole_rouillee', 'fer_noir', 'charbon']), .75 if i < 6 else .4)
for k in range(3): eclat((24+k*3, -8+(k % 2)*2, 1.2), 2.2-k*.3, 'charbon', .9)
# une chute de barre coupée à la tranche, jamais ramassée
fil('Chute', [(-27, -9, 1.1), (-18.5, -13, 1.1)], 1.1, 'tole_rouillee', 6)

# ------------------------------------------------------------- jeu
ancre('interaction', (0, -18, 80), (0, -1, 0), action='forger')
ancre('poste', (-4, -55, 0), (0, 1, 0), metier='forgeron')
ancre('main', (-12.1, -14.4, 82.8), (0, -1, 0), cote='droite')
collision(boite('COL_billot', (0, 0, 29), (32, 32, 58), 'trou', 0), True)
collision(boite('COL_enclume', (3, 0, 70.5), (70, 14, 25), 'trou', 0), True)
exporter(tolerer=('Machefer', 'Chute', 'Texte', 'Echancrure', 'Cran'), fiche=dict(titre='Enclume', resume="Enclume de forge louée au poste, sanglée sur un vieux cylindre à vapeur plein de sable ; masses, tenailles et tranche à portée, mâchefer au pied."), taille=(75, 35, 89))
