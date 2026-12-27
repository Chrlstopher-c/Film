"""Plancher des Presses (VIL-STRATE-PRE-01, chéneau PRE-05) : dalle répétable de 12 x 12 m, sol des Presses et plafond de la rue.
Effort : tôle -> solives (pas de 150) -> poutre médiane et demi-poutres de rive de 500 (deux dalles voisines forment la poutre entière) -> goussets d'angle -> piliers.
Vapeur : quadrillage calorifugé (axes à 300) -> piquage -> diffuseur sous le caillebotis -> air des Presses. Condensats : quadrillage de cuivre (axes à 130).
Eau : rigole de la tôle -> avaloir -> descente à clapet -> condensats. Courant : trois câbles par nappe (axes à 470), boîtes aux croisements.
Raccord : les quatre rives portent les mêmes traversées aux mêmes cotes, symétriques : la dalle se pose dans les quatre sens."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('plancher_presses', 'structure')
sin, cos, pi = math.sin, math.cos, math.pi; rg = np.random.default_rng(417)
H = 600.; QUART = [Matrix.Rotation(k*pi/2, 4, 'Z') for k in range(4)]
ZV, ZC, ZE = -82., -64., -57.                       # axes : vapeur, condensats, câbles
NU = ('tole_rouillee', .85)

def plat(L, mat, x0, x1, y0, y1, z, T=None):
    L.add(mat, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], [(x0*.01, y0*.01), (x1*.01, y0*.01), (x1*.01, y1*.01), (x0*.01, y1*.01)], T)

# ================= 1. DESSUS : moulinet de panneaux, pavés de laitier, caillebotis, rigole
D = Lot('Dessus'); Dr = Lot('Rivets_dessus')
def tole(x0, x1, y0, y1, mat=None, vis=True, j=1.1):
    if mat is None: mat = [('plaque_sol', .1), ('plaque_sol', .55), ('plaque_sol', .3), ('fonte', .2), ('plaque_sol', .8)][int(rg.integers(5))]
    x0 += j; x1 -= j; y0 += j; y1 -= j; z = float(rg.uniform(-.35, 0.)); plat(D, mat, x0, x1, y0, y1, z)
    D.add(NU, [(x0, y0, -1.6), (x1, y0, -1.6), (x1, y1, -1.6), (x0, y1, -1.6)], [(3, 2, 1, 0)])
    if vis: Dr.rivets([(a, b, z) for a in (x0+8, x1-8) for b in (y0+8, y1-8)], UZ, 1.6, 'acier', True)
# nord : trois grandes tôles ; est, sud, ouest : tôles coupées autrement ; centre : autour du caillebotis
tole(-591, -330, 200, 591); tole(-330, -40, 200, 591); tole(-40, 200, 200, 591)
for a, b in ((-200, 90), (90, 380), (380, 591)): tole(200, 300, a, b)
for a, b in ((-200, 20), (20, 300), (300, 591)): tole(460, 591, a, b)
for a, b in ((-200, 90), (90, 330), (330, 591)): tole(a, b, -591, -232)
tole(-200, 591, -216, -200, vis=False, j=.3); tole(-200, -180, -232, -216, vis=False, j=.1); tole(560, 591, -232, -216, vis=False, j=.1)
for a, b in ((-591, -250), (-250, 200)): tole(-591, -480, a, b)
for a, b in ((-591, -380), (-380, -60), (-60, 200)): tole(-350, -200, a, b)
tole(-200, -40, -200, 40); tole(-40, 200, -200, 40, mat='tole', j=.9); tole(-200, 200, 180, 200, vis=False, j=.2); tole(-200, -130, 40, 180, j=.2); tole(130, 200, 40, 180, j=.2)

# couvre-joints de rive (la moitié de chacun ; la voisine apporte l'autre)
for T in QUART:
    V = [(-600, -600, .6), (600, -600, .6), (591, -591, .6), (-591, -591, .6), (-591, -591, -1.6), (591, -591, -1.6)]
    D.add(('plaque_sol', .7), V, [(0, 1, 2, 3), (3, 2, 5, 4)], T=T)
    Dr.rivets([tuple(T@V3((x, -595, .6))) for x in np.linspace(-552, 552, 13)], UZ, 1.5, 'acier', True)

# bandes de pavés de laitier : fond maçonné, boutisses saillantes en rive, quelques pavés soulevés ou remplacés
def paves(x0, x1, y0, y1):
    plat(D, ('pave', .2), x0+.5, x1-.5, y0+.5, y1-.5, -.5)
    D.add(NU, [(x0, y0, -5), (x1, y0, -5), (x1, y1, -5), (x0, y1, -5)], [(3, 2, 1, 0)])
    for x in (x0, x1):                                                                 # cornière d'arrêt
        D.boite(x-2, x+2, y0, y1, -1, .7, ('tole_rouillee', .6), '-z')
    y = y0+4
    while y < y1-14:
        l = float(rg.uniform(40, 62)); l = min(l, y1-3-y)
        for x, w in ((x0+3, 16), (x1-19, 16)):
            dz = float(rg.uniform(.2, 1.1))
            v = [(x, y), (x+w, y), (x+w, y+l-1.4), (x, y+l-1.4)]; c = [(a+(1.4 if a == x else -1.4), b+(1.4 if b == y else -1.4)) for a, b in v]
            m = 'bitume' if rg.random() < .7 else 'pave'
            D.add((m, .25), [(a, b, -.6) for a, b in v]+[(a, b, dz) for a, b in c], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (4, 5, 6, 7)] if x == x1-19 else [(0, 1, 5, 4), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)])
        y += l
paves(300, 460, -200, 591); paves(-480, -350, -591, 200)
for x, y, a in ((372, 112, .3), (404, -76, -.4), (-418, -300, .2), (-396, 90, -.25), (366, 420, .1)):
    T = Matrix.Translation((x, y, 0))@Matrix.Rotation(a, 4, 'Z'); D.add(('pave', .65), [(u, v, z) for u, v, z in ((-13, -8, -.6), (13, -8, -.6), (13, 8, -.6), (-13, 8, -.6), (-11, -6, .5), (11, -6, -.2), (11, 6, .9), (-11, 6, 1.6))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], T=T)

# caillebotis : cadre cornière, barreaux, la fosse sombre et le diffuseur dessous
for a, b, c, d in ((-134, 134, 36, 42), (-134, 134, 178, 184), (-134, -128, 42, 178), (128, 134, 42, 178)): D.boite(a, b, c, d, -5, .8, 'fonte', '-z')
for x in np.linspace(-121, 121, 21): D.boite(x-1.3, x+1.3, 42, 178, -3.4, .2, 'acier' if abs(x) < 50 else 'fer_noir', '-y+y')
for y in (76, 110, 144): D.boite(-128, 128, y-.9, y+.9, -2.6, -.4, 'fer_noir', '-x+x')
for x in (-122, 122):
    for y in (49, 171): D.boulon((x, y, .8), UZ, 2.2, 'laiton')

# rigole de tôle pliée et son avaloir à grille
D.add('fonte', [(x, y, z) for x in (-180, 560) for y, z in ((-234, .5), (-231, .5), (-228, -6), (-220, -6), (-217, .5), (-214, .5))], [(i, i+1, i+7, i+6)[::-1] for i in range(5)]+[(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)])
D.add(('bitume', .2), [(-178, -227.5, -4.8), (558, -227.5, -4.8), (558, -220.5, -4.8), (-178, -220.5, -4.8)], [(0, 1, 2, 3)])
D.boite(116, 144, -237, -211, -.4, 1., 'fonte', '-z')
for x in (121, 126, 131, 136, 141): D.boite(x-1.2, x+1.2, -234, -214, 1., 1.6, 'trou', '-z')

# regards : couronne, tampon à empreintes, poignée de laiton ; la cheminée de visite pend dessous
def regard(x, y, r, a):
    D.rev([(r+7, -1), (r+6, .9), (r+1.5, 1.), (r+1, -.2)], (x, y, 0), UZ, 'fonte', 14, False)
    D.rev([(r, -.2), (r-1, .7), (r*.55, .8), (r*.5, 1.3), (0, 1.3)], (x, y, 0), UZ, 'tole_rouillee', 14, False)
    D.rivets([(x+(r+4)*cos(a+k*pi/4), y+(r+4)*sin(a+k*pi/4), .9) for k in range(8)], UZ, 1.6, 'acier', True)
    for s in (-1, 1):
        u = V3((cos(a), sin(a), 0)); v = V3((-sin(a), cos(a), 0)); c = V3((x, y, .8))+u*s*r*.68
        D.tube([c-v*7, c-v*6+UZ*1.8, c+v*6+UZ*1.8, c+v*7], 1.1, 'laiton', 4)
    D.rev([(r*.9, -26), (r*.9, -1)], (x, y, 0), UZ, 'fer_noir', 8, False); D.rev([(r*.98, -28), (r*.98, -23)], (x, y, 0), UZ, 'fonte', 8)
regard(-190, 390, 34, .5); regard(-266, -240, 27, -.9)

# réparations : tôle rapportée vissée dépareillé, témoin de laiton sur une fissure
T = Matrix.Translation((60, -90, 0))@Matrix.Rotation(.12, 4, 'Z')
D.boite(-52, 52, -34, 34, -.4, .9, ('tole_rouillee', .1), '-z', T=T)
for i, (u, v) in enumerate(((-45, -27), (0, -28), (45, -27), (45, 27), (2, 28), (-45, 27), (-46, 1), (46, -2))): D.rivets([tuple(T@V3((u, v, .9)))], UZ, 2.4 if i % 3 else 3., ('laiton_mat' if i == 4 else 'acier'), i % 3 > 0)
for k, (a, b) in enumerate(zip(((-330, 372), (-317, 381), (-309, 397), (-297, 400)), ((-317, 381), (-309, 397), (-297, 400), (-290, 414)))): D.barreau((*a, .15), (*b, .15), 1.1, .2, 'trou')
T = Matrix.Translation((-312, 391, 0))@Matrix.Rotation(-.6, 4, 'Z'); D.boite(-13, 13, -3.5, 3.5, 0, .8, 'laiton', '-z', T=T)
Dr.rivets([tuple(T@V3((u, 0, .8))) for u in (-9, 9)], UZ, 1.6, 'bronze')
# traces : cendre poussée contre les reliefs, huile égouttée là où les Bras posent leurs burettes, limaille
def tache(x, y, rx, ry, mat, n=9, z=.22):
    P_ = [(x+rx*cos(a)*rg.uniform(.45, 1.), y+ry*sin(a)*rg.uniform(.45, 1.), z) for a in np.arange(n)*2*pi/n]
    D.add(mat, [(x, y, z+.05)]+P_, [(0, i+1, (i+1) % n+1) for i in range(n)], [(p[0]*.01, p[1]*.01) for p in [(x, y)]+P_])
for x, y, rx, ry in ((40, -207, 120, 9), (284, 130, 15, 90), (-334, 40, 14, 70), (-150, 46, 16, 55)): tache(x, y, rx, ry, ('cendre', .75))
for x, y, rx, ry in ((-205, -120, 34, 26), (-168, -96, 9, 8), (120, 330, 46, 30), (-60, 207, 38, 12), (505, -330, 24, 40)): tache(x, y, rx, ry, ('bitume', .05), z=.3)
D.col(-600, 600, -600, 600, -40, 0); D.fin(); Dr.fin()

# ================= 2. CHARPENTE : demi-poutres de rive, poutre médiane, solives
P = Lot('Poutres'); R = Lot('Rivets')
def onglet(L, w, z0, z1, mat, T):
    V = [(x, y, z) for z in (z0, z1) for x, y in ((-600, -600), (600, -600), (600-w, -600+w), (-600+w, -600+w))]
    L.add(mat, V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6)], T=T)
for k, T in enumerate(QUART):
    n = T@V3((0, -1, 0))
    onglet(P, 11, -4.6, -1.6, 'fer_noir', T); onglet(P, 13, -52, -48.6, 'fer_noir', T)
    V = [(-598, -598, -48.6), (598, -598, -48.6), (598, -598, -4.6), (-598, -598, -4.6), (-596.6, -596.6, -48.6), (596.6, -596.6, -48.6), (596.6, -596.6, -4.6), (-596.6, -596.6, -4.6)]
    P.add(('fer_noir', .25), V, [(0, 1, 2, 3), (5, 4, 7, 6)], T=T)
    for u in (-450, -300, -150, 0, 150, 300, 450):
        P.boite(u-1, u+1, -596.6, -590, -48.6, -4.6, 'fer_noir', '-y-z+z', T=T)
        if abs(u) in (150, 450): R.rivets([tuple(T@V3((u+4.5, -598, z))) for z in (-18, -34)], n, 1.3, 'fer_noir', True)
    for u in (-300, 0, 300):                                                       # éclisses : joints de tôle d'âme, vus de la rue
        P.boite(u-13, u+13, -599., -598, -46, -7, 'tole_rouillee', '+y', T=T)
        R.rivets([tuple(T@V3((u+a, -599, z))) for a in (-8, 8) for z in (-14, -39)], n, 1.5, 'acier', True)
    R.rivets([tuple(T@V3((u, -598, z))) for u in np.linspace(-567, 567, 19) if min(abs(u-v) for v in (-300, 0, 300)) > 18 for z in (-8.5, -44.5)], n, 1.4, 'fer_noir', True)
    R.rivets([tuple(T@V3((u, -591, -52))) for u in np.linspace(-540, 540, 10)], (0, 0, -1), 1.5, 'fer_noir', True)
    # gousset d'angle : quart de plat octogonal sous les semelles, quatre dalles font le sabot complet
    P.prisme([(-600, -600), (-548, -600), (-548, -578), (-578, -548), (-600, -548)], 2.6, 'fonte', T=T@Matrix.Translation((0, 0, -54.6)), dos=True)
    for x, y in ((-560, -590), (-590, -560)):
        p = T@V3((x, y, -54.6)); P.boulon(p, (0, 0, -1), 2.6, 'fer_noir')
# poutre médiane de 500, d'une rive à l'autre
for z0, z1 in ((-4.6, -1.6), (-52, -48.6)): P.boite(-596, 596, -10, 10, z0, z1, 'fer_noir', '-x+x')
P.boite(-596.6, 596.6, -.8, .8, -48.6, -4.6, ('fer_noir', .25), '-x+x-z+z')
for x in (-525, -375, -225, -75, 75, 225, 375, 525):
    for s in (-1, 1):
        P.boite(x-.9, x+.9, *sorted((s*.8, s*9)), -48.6, -4.6, 'fer_noir', '-z+z')
for s in (-1, 1):
    R.rivets([(x, s*.8, z) for x in np.linspace(-560, 560, 15) for z in (-8.5, -44.5)], (0, s, 0), 1.3, 'fer_noir', True)
    R.rivets([(x, s*6.5, -52) for x in np.linspace(-540, 540, 9)], (0, 0, -1), 1.4, 'fer_noir', True)
    for e in (-1, 1): P.boite(*sorted((e*596.6, e*593)), *sorted((s*.8, s*9)), -46, -7, 'fonte', '-z+z')
# témoin de laiton sur une fissure ancienne de l'âme
P.boite(168, 196, -1.9, -.6, -33, -26, 'laiton', '+y'); R.rivets([(x, -1.9, -29.5) for x in (172, 192)], (0, -1, 0), 1.7, 'bronze')
# solives de 240, au pas de 150, assemblées par équerres
def solive(x, y0, y1):
    P.boite(x-.6, x+.6, y0, y1, -23, -1.6, ('tole_rouillee', .5), '-y+y-z+z')
    P.boite(x-5.5, x+5.5, y0, y1, -25, -23, 'fer_noir', '-y+y'); P.boite(x-5.5, x+5.5, y0, y1, -3.4, -1.6, 'fer_noir', '-y+y+z')
for x in (-450, -300, -150, 0, 150, 300, 450):
    for y0, y1 in ((-596, -.8), (.8, 596)):
        if x == 0 and y0 > 0: solive(x, y0, 30); solive(x, 190, y1)
        else: solive(x, y0, y1)
        for y in ((y0,) if y0 < -1 else (y1,)):
            d = 4 if y == y0 else -4; P.boite(x+.6, x+3, *sorted((y, y+d)), -22, -5, 'fonte', '-z+z'); R.rivets([(x+3, y+d/2, z) for z in (-9, -18)], (1, 0, 0), 1.1, 'acier', True)
for y in (30, 190):                                                                 # chevêtres de la fosse
    P.boite(-150, 150, y-.6, y+.6, -23, -1.6, 'fer_noir', '-x+x-z+z'); P.boite(-150, 150, y-4, y+4, -25, -23, 'fer_noir', '-x+x')
# contreventement : tirants à lanterne en croix dans deux travées, pas dans les autres
for (x0, x1, y0, y1) in ((-450, -300, -590, -300), (300, 450, 300, 590), (150, 300, -130, -12)):
    for a, b, z in (((x0, y0), (x1, y1), -28), ((x1, y0), (x0, y1), -31)):
        a, b = V3((*a, z)), V3((*b, z)); P.cyl(a, b, 1.2, 'fer_noir', 5, False); m = a.lerp(b, .5); u = (b-a).normalized(); P.cyl(m-u*9, m+u*9, 2.6, 'bronze', 6)
        for q in (a, b): P.boite(q.x-5, q.x+5, q.y-5, q.y+5, z-1, z+6, 'fonte')
P.fin(); R.fin()

# ================= 3. RÉSEAUX : quadrillages identiques sur les quatre rives
V_ = Lot('Vapeur'); C = Lot('Cuivre'); E = Lot('Cables')
for k in (0, 1):                                                                    # 0 : le long de X ; 1 : le long de Y
    T = QUART[k]
    for v in (-300, 300):
        X = [-600, -440, -140, 140, 440, 600]
        for a, b in zip(X, X[1:]): V_.cyl(T@V3((a, v, ZV)), T@V3((b, v, ZV)), 11, ('toile', .2), 8, False)
        for x in X[1:-1]: V_.cyl(T@V3((x-2.5, v, ZV)), T@V3((x+2.5, v, ZV)), 10.8, 'laiton_mat', 8, False, r2=11.5)
    for v in (-130, 130):
        C.cyl(T@V3((-600, v, ZC)), T@V3((600, v, ZC)), 4.5, 'cuivre', 8, False)
        for x in (70,):
            C.cyl(T@V3((x-3.5, v, ZC)), T@V3((x+3.5, v, ZC)), 7, 'bronze', 8)
# suspentes : étriers sous les semelles (rives et médiane)
def etrier(T, x, y, z, r, zh, mat='fer_noir'):
    """collier demi-rond de rayon r autour d'un tube le long de Y local, pendu à zh"""
    pts = [(x-r, y, zh), (x-r, y, z-r*.5), (x-r*.45, y, z-r), (x+r*.45, y, z-r), (x+r, y, z-r*.5), (x+r, y, zh)]
    V_.tube([T@V3(p) for p in pts], 1.2, mat, 3)
for T in QUART:
    for u in (-300, 300): etrier(T, u, -592, ZV, 12.4, -51)
    for u in (-130, 130): etrier(T, u, -592, ZC, 5.6, -51)
for x in (-300, 300): etrier(Matrix(), x, 0, ZV, 12.4, -51)
for x in (-130, 130): etrier(Matrix(), x, 0, ZC, 5.6, -51)
# croisements : quatre nourrices, chacune avec son organe
for x in (-300, 300):
    for y in (-300, 300):
        c = V3((x, y, ZV)); V_.rev([(9, -15), (16, -7), (16, 7), (9, 15)], c, UZ, 'fonte', 8)
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)):
            d = V3(d); V_.cyl(c+d*13, c+d*23, 14, 'fonte', 8)
            u = d.cross(UZ); V_.rivets([tuple(c+d*23+u*math.cos(a)*13+UZ*math.sin(a)*13) for a in (pi/4, 3*pi/4)], d, 1.7, 'acier', True)
# (300, 300) robinet d'isolement : tige vers la rue, volant rouge
c = V3((300, 300, ZV)); V_.cyl(c-UZ*14, c-UZ*29, 3, 'laiton', 7)
V_.tube([c+V3((13*cos(a), 13*sin(a), -30)) for a in np.linspace(0, 2*pi, 13)[:-1]], 1.6, 'peinture_rouge', 5, True)
for a in (0, 2.09, 4.19): V_.barreau(c+V3((0, 0, -29)), c+V3((13*cos(a), 13*sin(a), -30)), 2, 1.2, 'peinture_rouge')
# (-300, -300) purgeur à flotteur : goutte
c = V3((-300, -300, ZV)); V_.rev([(3, -34), (10, -31), (10, -18), (4, -14)], c, UZ, 'bronze', 9); V_.cyl(c-UZ*34, c-UZ*38, 2.2, 'laiton', 6); C.tube([c+V3((0, 0, -36)), c+V3((17, 0, -36)), c+V3((19, 0, -33))], 1.8, 'cuivre', 6)
vapeur((-281, -300, ZV-36), (.3, 0, -1), .5, .06, .4, 'goutte', .6)
# piquage du diffuseur : de la nappe y = 300 au caillebotis
pts = [(-60, 300, ZV+9), (-60, 300, -36), (-60, 270, -32), (-60, 130, -30), (-60, 116, -17), (-44, 110, -13), (96, 110, -13)]
V_.tube([V3(p) for p in pts], 4.2, 'cuivre', 7, False, True)
V_.cyl((-60, 300, ZV+8), (-60, 300, ZV+16), 7, 'bronze', 8); V_.cyl((-60, 226, -31.3), (-60, 234, -31.1), 6.4, 'bronze', 8)
for x in (-30, 6, 42, 78): V_.cyl((x-2, 110, -13), (x+2, 110, -13), 5.4, 'laiton', 7)
V_.cyl((96, 110, -13), (101, 110, -13), 5.4, 'bronze', 7)
vapeur((10, 112, -5), (.1, 0, 1), .45, .45, .45, 'vapeur', .25)
# câbles : trois par nappe, pendants entre les rives et les boîtes de croisement
for k in (0, 1):
    T = QUART[k]
    for s in (-1, 1):
        for i, dv in enumerate((-8, 0, 8)):
            pts = []
            for a, b in ((-600, -470), (-470, 0), (0, 470), (470, 600)):
                f = (9 if b-a > 200 else 2)*(1+.25*((i+k) % 3))
                for t in np.linspace(0, 1, 4 if b-a > 200 else 2)[:-1]: pts.append(T@V3((a+(b-a)*t, s*470+dv, ZE-f*sin(pi*t))))
            pts.append(T@V3((600, s*470+dv, ZE)))
            E.tube(pts, 1.5 if i != 1 else 2.1, 'bitume' if i != 2 else 'laiton_mat' if s > 0 and k == 0 else 'fer_noir', 3)
        for x in (-588, 588):                                                    # traverses et isolateurs de porcelaine
            E.boite(x-2, x+2, s*470-13, s*470+13, -54, -52, 'fonte', T=T)
            for dv in (-8, 0, 8): E.rev([(1.5, -7.6), (3.5, -4.5), (1.3, 1)], T@V3((x, s*470+dv, -53)), UZ, 'porcelaine', 4, False)
for x in (-470, 470):
    for y in (-470, 470):
        E.boite(x-17, x+17, y-17, y+17, -66, -52, 'fonte'); E.boite(x-13, x+13, y-13, y+13, -67.4, -66, 'tole_rouillee', '+z'); E.rivets([(x+a, y+b, -67.4) for a in (-9, 9) for b in (-9, 9)], (0, 0, -1), 1.6, 'laiton', True)
        for a, b in ((-8, -8), (8, 8)): E.cyl((x+a, y+b, -52), (x+a, y+b, -2), 1.6, 'fer_noir', 5, False)
# faisceaux de service : trois petits tubes tirés d'une boîte à travers une travée, remontés dans la tôle ; brides rivées
for pts in (((470, -453, -59), (380, -420, -33), (375, -380, -31), (375, -60, -31), (375, -40, -26), (375, -40, -2)),
            ((-453, 470, -59), (-420, 420, -33), (-380, 415, -31), (-90, 415, -31), (-72, 415, -26), (-72, 415, -2))):
    P_ = [V3(p) for p in pts]; u = V3((1, 0, 0)) if abs(P_[3].y-P_[2].y) > 50 else V3((0, 1, 0))
    for i, (dv, rr, m) in enumerate(((-6, 1.9, 'cuivre'), (0, 2.6, 'bitume'), (6, 1.5, 'fer_noir'))): E.tube([p+u*dv for p in P_], rr, m, 4)
    for t in (.2, .8):
        q = P_[2].lerp(P_[3], t); e = V3((11, 2.5, 7)) if u.x else V3((2.5, 11, 7)); E.boite(q.x-e.x, q.x+e.x, q.y-e.y, q.y+e.y, q.z-3.5, q.z-2, 'laiton_mat')
        E.boite(q.x-2, q.x+2, q.y-2, q.y+2, q.z-2, -24, 'fer_noir', '-z+z')
# calorifuge refait à neuf sur un tronçon : laine de laitier ficelée de deux feuillards
for x0, x1, y in ((-92, 38, -300), (180, 250, 300)):
    V_.cyl((x0, y, ZV), (x1, y, ZV), 12.3, 'laine_laitier', 8)
    for x in (x0+10, x1-10): V_.cyl((x-1.2, y, ZV), (x+1.2, y, ZV), 12., 'fer_blanc', 8, False, r2=13.)
# avaloir : descente à clapet jusqu'aux condensats
C.cyl((130, -224, -5), (130, -224, -26), 5.5, 'cuivre', 8, False); C.rev([(8, 0), (8, 4), (5.5, 9)], (130, -224, -40), UZ, 'bronze', 8); C.cyl((130, -224, -31), (130, -224, -62), 4.2, 'cuivre', 7, False); C.boite(136, 141, -227, -221, -38, -33, 'laiton'); C.cyl((130, -224, -35.5), (143, -224, -35.5), 1.1, 'laiton', 5)
C.cyl((130, -230, ZC), (130, -218, ZC), 7, 'bronze', 8)
# chéneau de condensation sous la semelle médiane, pente vers la nappe de cuivre
sec = [(-7, 0), (-6, -6), (-2, -8), (2, -8), (6, -6), (7, 0)]
for x0, x1, z0, z1 in ((-270, -138, -57, -60),):
    V = [(x, 4+y, z+w) for x, z in ((x0, z0), (x1, z1)) for y, w in sec]; C.add('cuivre', V, [(i, i+1, i+7, i+6) for i in range(5)]+[(i+6, i+7, i+1, i) for i in range(5)])
    for x in (-262, -205, -146):
        C.boite(x-1.5, x+1.5, -3.5, -2.5, -66, -52, 'fonte'); C.boite(x-1.5, x+1.5, 10.5, 11.5, -66, -52, 'fonte'); C.boite(x-1.5, x+1.5, -3.5, 11.5, -67, -66, 'fonte')
    C.tube([(-138, 4, -66), (-132, 4, -68), (-130, 4, -66)], 2.4, 'cuivre', 6)
V_.fin(); C.fin(); E.fin()

# ================= 4. LANTERNES, GLACE
A = Lot('Lanternes')
def lanterne(x, y, zc, rot):
    """traverse entre deux solives, chaîne, chapeau, verre ambré sous cage ; bas à zc-15"""
    A.boite(x-76, x+76, y-3, y+3, -28, -25, 'fer_noir', col=False)
    for i in range(int((-28-(zc+19))/11)+1):
        z = -29-i*11; u = UX if i % 2 else UY
        A.tube([V3((x, y, z))+u*2.6*a+UZ*b for a, b in ((-1, 1), (1, 1), (1, -10), (-1, -10))], .8, 'fer_noir', 4, True)
    A.rev([(14.5, 10), (15.5, 11), (7, 17), (3, 19), (1.5, 23)], (x, y, zc), UZ, 'tole_rouillee', 10)
    A.rev([(7, -10), (10.5, -4), (10.5, 5), (8, 10)], (x, y, zc), UZ, ('lampe', 2.6), 8, False)
    A.rev([(2.5, -16), (8, -13), (9.5, -10), (7, -9)], (x, y, zc), UZ, 'laiton', 9)
    for k in range(4):
        a = rot+k*pi/2; A.tube([V3((x+r*cos(a), y+r*sin(a), zc+z)) for r, z in ((8.5, -11), (12.5, -3), (12.5, 5), (11, 11))], .75, 'laiton_mat', 4)
    A.tube([V3((x+12.8*cos(a), y+12.8*sin(a), zc+1)) for a in np.linspace(0, 2*pi, 9)[:-1]], .8, 'laiton_mat', 4, True)
    lampe((x, y, zc), 70., portee=11., groupe='rue'); ancre('accroche', (x+60, y, -28), (0, 0, -1), UY, sorte='lanterne')
lanterne(225, -215, -105, .2); lanterne(-225, 215, -99, .7)
A.fin()

G = Lot('Glace')
def glacon(p, l, r):
    a, b = rg.uniform(-.8, .8, 2); G.rev([(.12, -l), (r*.45, -l*.5), (r, 0)], (p[0], p[1], p[2]+.6), (a*.02, b*.02, 1), 'verre', 4, False)
def grappe(c, u, n, lmax):
    for i in range(n):
        t = (i-(n-1)/2)*rg.uniform(4.5, 7); e = 1-abs(i-(n-1)/2)/n*1.4
        glacon((c[0]+u[0]*t, c[1]+u[1]*t, c[2]), float(lmax*e*rg.uniform(.5, 1.)), float(rg.uniform(1.3, 2.8)))
for k, T in enumerate(QUART):
    for u, n, l in (((-215, 6, 30), (388, 4, 20)), ((-412, 5, 22), (68, 3, 15)), ((-30, 7, 34),), ((236, 5, 26), (-505, 3, 18)))[k]:
        grappe(T@V3((u, -592, -52)), T@V3((1, 0, 0)), max(2, n-3), l*1.1)
grappe((-205, 4, -67), (1, 0, 0), 4, 26); grappe((-440, 130, -68), (1, 0, 0), 4, 21); grappe((130, -224, -41), (0, 1, 0), 2, 12)
G.fin()

exporter(dict(titre='Plancher des Presses', resume='Dalle de tôle larmée et de pavés de laitier sur poutres rivées, plafond de la rue', fiche='docs/ville/strates/presses.md'), au_sol=False, taille=(1200, 1200, 128))
