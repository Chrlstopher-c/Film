"""Passerelle de rue (VIL-ARCHI-STRU-05, 07) : un tablier de 9,1 m pendu par quatre suspentes à deux potences de fonte, comme un plateau de balance.
Effort : tablier -> leviers sous les bouts -> suspentes -> potences -> sommiers des culées ; les haubans arrière retiennent les potences.
Pesée : les quatre leviers tirent un même arbre sous le tablier -> bras -> tringle -> fléau de laiton -> crémaillère -> engrenages -> aiguille. Même arbre, second cadran à l'autre bout.
Vapeur : capillaire calorifugé sous la tôle (dégivrage), lyres aux deux joints, purgeur au bout est, champignon de tirage au faîte. Pluie : voûte -> chéneaux -> descente (+Y) et chaîne de pluie (-Y) -> rue.
Repère : X franchit la rue (façades à x = ±480), dessus du tablier à z = 0, moitié couverte vers -X, peson principal vers +X, côté -Y. Écran de vitres côté +Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from archi import _ga, _ampoule; from machines import anime, _roue_dentee; from export import exporter
from mathutils.geometry import tessellate_polygon
demarrer('passerelle_rue', 'structure'); cos, sin, pi = math.cos, math.sin, math.pi; rg = np.random.default_rng(417)
XT, YG, N = 455., 80., 14; PAS = 2*XT/N; NX = [-XT+PAS*i for i in range(N+1)]              # tablier : bouts, plan des longerons, panneaux
ZB = lambda x: -19-43*(1-(x/XT)**2)                                                           # membrure basse en ventre : la hauteur suit le moment
YZ = lambda x: base3((x, 0, 0), UY, UX)                                                       # plan (y, z), épaisseur vers +X
W = 0.34                                                                                       # battements par seconde du peson sous le vent

def perf(L, C, ep, mat, T):
    """plaque percée : C[0] contour, C[1:] trous ; de 0 à ep vers +Z de T"""
    P = [p for c in C for p in c]; n = len(P); t = tessellate_polygon([[V3((*p, 0)) for p in c] for c in C]); F = []; k = 0
    for a, b, c in t: s = (P[b][0]-P[a][0])*(P[c][1]-P[a][1])-(P[b][1]-P[a][1])*(P[c][0]-P[a][0]); a, b, c = (a, b, c) if s > 0 else (a, c, b); F += [(n+a, n+b, n+c), (c, b, a)]
    for i, c in enumerate(C):
        m = len(c); s = sum(c[j][0]*c[(j+1) % m][1]-c[(j+1) % m][0]*c[j][1] for j in range(m)); d = (s > 0) == (i == 0)
        for j in range(m): a, b = k+j, k+(j+1) % m; F.append((a, b, n+b, n+a) if d else (b, a, n+a, n+b))
        k += m
    L.add(mat, [(*p, 0) for p in P]+[(*p, ep) for p in P], F, T=T)
def aile(L, a, b, w, e, mat, n):
    """aile de fonte : plat de largeur w mesurée selon n, normale au plan de l'âme, quelle que soit la pente"""
    a, b = V3(a), V3(b); L.barreau(a, b, w, e, mat, haut=(b-a).cross(V3(n)), bouts=False)
rond = lambda x, y, r, n=9: [(x+r*cos(a), y+r*sin(a)) for a in np.arange(n)*2*pi/n]

def cadran_peson(M, R_, nom, n=18):
    """cadran d'émail de 0 à 800 kg, rouge au-delà de 600, aiguille posée à 40 : la cendre que personne n'a balayée"""
    k_ = R_/14.4; L = Lot('Cadran_'+nom, M@Matrix.Scale(k_, 4)); L.rev([(15, -1), (15, 6), (16.2, 6.6), (16.2, 8.6), (13.6, 9.2), (13.3, 6)], (0, 0, 0), UZ, 'laiton', n, False); L.rev([(13.7, 5.8), (13.7, 6)], (0, 0, 0), UZ, 'email_blanc', n); L.rev([(13.6, 8.4), (8, 9.3)], (0, 0, 0), UZ, 'verre', 14)
    for k in range(33):
        t = math.radians(225-270*k/32); g = k % 4 == 0; r0, r1, w = 13.2*(.66 if g else .77), 13.2*.9, .3 if g else .13; L.add('encre_rouge' if k > 24 else 'encre', [(q*cos(t)-e*w*sin(t), q*sin(t)+e*w*cos(t), 6.05) for q, e in ((r0, 1), (r0, -1), (r1, -1), (r1, 1))], [(0, 1, 2, 3)])
    L.rev([(1.4, 6), (1.4, 6.9), (.3, 7.2)], (0, 0, 0), UZ, 'laiton', 7); L.fin(); t = math.radians(225-270*40/800); L = Lot('Aiguille_'+nom, M@Matrix.Scale(k_, 4)); L.add('encre', [(x*cos(t)-y*sin(t), x*sin(t)+y*cos(t), 6.4) for x, y in ((-3.6, -.6), (10.6, 0), (-3.6, .6))], [(0, 1, 2)]); anime(L.fin(), M, (0, 0, 0), (0, 0, 1), 'bat', W, .21, nom='aiguille_'+nom)

# ================= 1. TABLIER : longerons ajourés en ventre de poisson
U = [(-6, -14), (0, -14), (0, 3), (-6, 3), (-6, 1.6), (-1.2, 1.6), (-1.2, -12.6), (-6, -12.6), (-6, -14)]; T_ = [(-4.5, 0), (4.5, 0), (4.5, 1.6), (-4.5, 1.6), (-4.5, 0)]
L = Lot('Tablier'); G = 'fer_noir'
for s in (-1, 1):
    y = s*YG; L.trajet([(-XT, y-3*s, 0), (XT, y-3*s, 0)][::-s], [(-3-a, b) for a, b in U[::-1]], G)
    L.trajet([(x, y, ZB(x)) for x in NX], T_, G)
    for i, x in enumerate(NX):
        L.boite(x-2.4, x+2.4, y-s*.6-1.2, y-s*.6+1.2, ZB(x)+3, -12, G, '-z+z')
        z = ZB(x); g = 9 if 0 < i < N else 6
        L.prisme([(x-g, z+1), (x+g, z+1), (x+g*.8, z+9), (x+3, z+15), (x-3, z+15), (x-g*.8, z+9)], 1.2, G, _ga(0, 0, y+(1.6 if s > 0 else -.4)), True)
        L.rivets([(x+a, y+s*1.7, z+b) for a, b in ((-5, 4.5), (5, 4.5))], (0, s, 0), 1.1, G, True)
        if i < N:                                                                             # diagonales tendues vers le milieu, contre-diagonales dans les deux panneaux du centre
            a, b = (i, i+1) if i < N/2 else (i+1, i); L.barreau((NX[a], y+s*.9, -13), (NX[b], y+s*.9, ZB(NX[b])+6), .8, 5, G, bouts=False)
            if i in (6, 7): L.barreau((NX[b], y-s*2.4, -13), (NX[a], y-s*2.4, ZB(NX[a])+6), .8, 4, G, bouts=False)
    # éclisse de réparation : membrure fendue par le gel, doublée d'un plat plus neuf
    if s < 0: L.boite(NX[4]+12, NX[4]+54, y-1.4, y-.02-0, -12.4, 1, 'tole_rouillee', '+y'); L.rivets([(NX[4]+16+8.5*j, y-1.5, q) for j in range(5) for q in (-9.5, -1.6)], (0, -1, 0), 1.3, 'acier', True)
for i, x in enumerate(NX):                                                                    # pièces de pont, puis contreventement bas
    x_ = min(max(x, -XT+3), XT-3); L.boite(x_-3, x_+3, -YG+2, YG-2, -12, -1.6, G, '-y+y')
    if i in (2, 4, 6, 8, 10, 12): L.barreau((x, -YG, ZB(x)+2), (x, YG, ZB(x)+2), 5, 3, G, bouts=False)
    if i in (2, 4, 6, 8, 10): [L.barreau((x, -YG*k, ZB(x)+3+k*.5), (NX[i+2], YG*k, ZB(NX[i+2])+3+k*.5), 4, .8, G, bouts=False) for k in (-1, 1)]
# tôle larmée : sept plaques vissées, une refaite, une à claire-voie d'où monte la tiédeur du capillaire
for i in range(7):
    a, b = -XT+130*i+.4, -XT+130*(i+1)-.4; h = rg.uniform(-.1, .15)
    if i == 4:
        [L.boite(q-.35, q+.35, -74, 74, -3.6, -.1, G, '-z-y+y') for q in np.linspace(a+.5, b-.5, 25)]; [L.boite(a, b, q-.5, q+.5, -3, -.7, G, '-x+x-z') for q in (-74, -45, -15, 15, 45, 74)]; continue
    L.boite(a, b, -75, 75, -1.6, h, 'plaque_sol'); L.rivets([(x, y, h) for x in (a+5, (a+b)/2, b-5) for y in (-71, 71)]+[(x, 0, h) for x in (a+5, b-5)], UZ, 1.2, 'acier', True)
L.boite(-196, -128, -30, 41, -.5, .75, 'tole_rouillee', '-z'); L.rivets([(x, y, .75) for x in (-191, -162, -133) for y in (-25, 36)], UZ, 1.3, 'acier', True)      # pièce rapportée sur une plaque percée
LV = []; LF = []                                                                              # larmes de la tôle polies par les pas : serrées au milieu, plus rares au bord
for x in np.arange(-446, 450, 11):
    if 65 <= x <= 196: continue
    for y in np.arange(-30, 31, 10):
        y_ = y+4*sin(x*.013)+(5 if round(x/11) % 2 else 0)
        if rg.random() > .7-(abs(y)/36)**1.5: continue
        a = .785 if round(y/10+x/11) % 2 else -.785; u, v = V3((cos(a), sin(a), 0))*2.9, V3((-sin(a), cos(a), 0))*.85; k = len(LV); c = V3((x, y_, .27)); LV += [tuple(c-u), tuple(c-v), tuple(c+u), tuple(c+v)]; LF.append((k, k+1, k+2, k+3))
L.add('acier', LV, LF)
L.fin()

# ================= 2. CULÉES ET POTENCES : la balance
cap = [(75-(75-6)*sin(t), 243-(93)*(1-cos(t))*1.0) for t in np.linspace(0, pi/2, 8)]        # dessous de la volée, en quart d'arc de (75, 243) à (6, 150)
POT = [(-6, 9), (6, 9), *cap[::-1], (81, 243), (81, 252), (10, 263), (-6, 263), (-11, 250), (-6, 205)]
TROUS = [rond(24, 243, 11.5, 12), rond(43, 246.5, 6.4, 9), rond(9.6, 218, 6.2, 8)]
for e in (-1, 1):
    L = Lot('Potence'); X = 500; fu = lambda u, z: (e*(X-u), z); V = 'peinture_verte'
    for s in (-1, 1):
        y = s*90; C = [[fu(*p) for p in c] for c in (POT, *TROUS)]; perf(L, C, 4, V, _ga(0, 0, y+2))
        for a, b in ((-6, 6),): [L.boite(min(e*(X-u)-1, e*(X-u)+1), e*(X-u)+1, y-4.5, y+4.5, 9, 150 if u > 0 else 205, V, '-z') for u in (a, b)]      # ailes du montant
        r = [fu(u, z) for u, z in [(6, 150)]+[(u, z) for u, z in cap[::-1]]+[(81, 243)]]                                                                      # aile courbe sous la volée
        for (x0, z0), (x1, z1) in zip(r[1:], r[2:]): aile(L, (x0, y, z0), (x1, y, z1), 9, 1.6, V, UY)
        L.barreau((e*(X-81), y, 252.5), (e*(X-10), y, 263.5), 9, 1.6, V)
        L.boite(e*X-12, e*X+12, y-5.5 if s < 0 else y-7, y+7 if s < 0 else y+5.5, -.5, 5, 'fonte', '-z'); L.boite(e*X-8.5, e*X+8.5, y-5, y+5, 5, 11, 'fonte', '-z'); [L.rev([(2.2, -.2), (2, 2)], (e*X+a, y, 5), UZ, m, 4) for a, m in ((-10.2, 'acier'), (10.2, 'porcelaine'))]
        L.boite(e*X-7.6, e*X+7.6, y-5, y+5, 98, 104, V); L.rev([(3.4, 0), (1.8, 4), (4.4, 8.5), (3.2, 12), (.4, 14.5)], (e*X, y, 262.5), UZ, 'laiton_mat', 7)
        # hauban arrière : barre ronde et lanterne de réglage, ancrée au bout de la culée
        p, q = V3((e*(X+8), y, 256)), V3((e*645, y, 4)); L.cyl(p, q, .95, 'acier', 6); d = (q-p).normalized(); m = p+d*195; L.rev([(2, -8), (2, 8)], m, d, 'laiton_mat', 6); L.boite(e*645-6, e*645+6, y-3, y+3, -1, 7, 'fonte'); L.cyl((e*645, y-4, 4), (e*645, y+4, 4), 1.6, 'acier', 6)
        # suspente : rotule de bronze, tendeur, chape sous le longeron
        x = e*425; L.boite(x-5, x+5, y-3.6, y+3.6, 239, 244, 'fonte'); L.rev([(1.6, 0), (3.6, 2), (3.6, 5), (1.6, 7)], (x, y, 232.5), UZ, 'bronze', 6); L.cyl((x, y, 234), (x, y, -29), .85, 'acier', 6); L.rev([(1.9, 0), (1.9, 16)], (x, y, 168), UZ, 'laiton_mat', 6)
        # levier : la suspente tire son bout court, le longeron s'appuie dessus à 11 cm, le bout long file vers l'arbre
        T = YZ(x-1.3); P = [(s*94, -34), (s*94, -28), (s*80, -26.6), (s*4, -29.4), (s*4, -32.6), (s*78, -38)]; L.prisme(P if s < 0 else P[::-1], 2.6, 'acier', T, True); L.rev([(2.2, -2.4), (2.2, 2.4)], (x, y, -31), UX, 'bronze', 7); L.boite(x-4, x+4, s*80-3, s*80+3, -27.4, ZB(x)+.6, 'bronze')
    # traverse de tête : arc de fonte à anneaux, concentrique à la voûte
    ar = [(93*sin(t), 163.7+93*cos(t)) for t in np.linspace(1.18, -1.18, 13)]; top = [(-88.2, 262), (-70, 263), (-30, 270), (0, 280), (30, 270), (70, 263), (88.2, 262)]
    perf(L, [[(88.2, 199)]+ar+[(-88.2, 199)]+top, *[rond(s*a, b, r, 11 if r > 8 else 8) for s in (-1, 1) for a, b, r in ((73, 245, 11), (49, 255, 6.4))], rond(0, 266.5, 5, 8)], 3, V, YZ(e*X-1.5))
    [aile(L, (e*X, *a), (e*X, *b), 8, 1.4, V, UX) for a, b in zip(ar, ar[1:])]
    [aile(L, (e*X, *a), (e*X, *b), 7, 1.4, V, UX) for a, b in zip(top, top[1:])]
    # culée : deux sommiers en caisson, deux longrines, tôle d'embarquement qui glisse sur le tablier (dilatation 2,6 mm, balancement 20 mm)
    for x in (X, 640): L.boite(e*x-9, e*x+9, -95, 95, -20, -.6, 'fonte'); L.rivets([(e*x+(e if x > X else -e)*9.05, y, z) for y in np.linspace(-84, 84, 7) for z in (-10,)], (e if x > X else -e, 0, 0), 1.4, G, True)
    for y in (-78, -26, 26, 78): L.boite(min(e*509, e*631), max(e*509, e*631), y-4, y+4, -15, -1, G, '-x+x')
    c = [(446, .3), (447, .9), (652, .9), (658, .1), (658, -1.4), (486, -1.4), (480, .2)]; L.prisme([(e*x, z) for x, z in (c[::-1] if e > 0 else c)], 150, 'plaque_sol', _ga(0, 0, 75), True); L.boite(min(e*446.5, e*478), max(e*446.5, e*478), -34, 30, .8, 1.02, 'acier', '-z')
    L.rivets([(e*x, y, .9) for x in (492, 570, 646) for y in (-68, -23, 23, 68)], UZ, 1.3, 'acier', True)
    L.fin()

# ================= 3. ARBRE DU PESON sous le tablier, bielles et paliers
L = Lot('Arbre_peson'); ax = (14, -25.)
for i in (1, 4, 7, 10, 13): L.prisme([(ax[0]-4.5, ax[1]-4), (ax[0]+4.5, ax[1]-4), (ax[0]+4.5, ax[1]+4), (ax[0]+8, -11.5), (ax[0]-8, -11.5), (ax[0]-4.5, ax[1]+4)], 6, 'fonte', YZ(NX[i]-3), True); L.rev([(3.1, -4.2), (3.1, 4.2)], (NX[i], *ax), UX, 'bronze', 8)
L.fin(); L = Lot('Arbre_mobile'); L.cyl((-452, *ax), (440, *ax), 2.2, 'acier_poli', 8); [L.rev([(3.2, -3), (3.2, 3)], (x, *ax), UX, 'bronze', 8) for x in (-425, 425, 398, -449)]
L.prisme([(-91, -26.4), (11, -28.4), (17, -25), (11, -21.6), (-91, -23.6)], 2.2, 'acier', YZ(397)); L.prisme([(92, -23.6), (17, -21.6), (11, -25), (17, -28.4), (92, -26.4)], 2.2, 'acier', YZ(-450)); AMP_B = .0068
anime(L.fin(), Matrix(), (0, *ax), (1, 0, 0), 'bat', W, .0009, nom='arbre_peson')
L = Lot('Bielles')
for x in (-425, 425): L.boite(x-2, x+2, -5, 5, -33.5, -28.4, 'bronze'); L.boite(x-1.4, x+1.4, -3, 15, -28.6, -25.6, 'acier')
L.fin()

# ================= 4. PESON PRINCIPAL (bout +X, côté -Y) : fléau, crémaillère, engrenages, cadran, cloche
XP, YP, ZP = 436., -77., 150.; L = Lot('Peson')
L.prisme([(-9, 3), (9, 3), (6, 14), (4.6, 96), (8, 106), (-8, 106), (-4.6, 96), (-6, 14)], 12, 'peinture_verte', YZ(XP-8)@Matrix.Translation((YP-2, 0, 0)), True); L.boite(XP-12, XP+7, YP-14, YP+9, 2.5, 7, 'fonte', '-z'); [L.boulon((XP+a, YP+b, 7), UZ, 1.5, 'acier') for a in (-9.6, 4.4) for b in (-11.5, 6.5)]
L.boite(XP-13, XP+4, YP-13, YP+13, 105, 109, 'fonte'); L.boite(XP+1, XP+3.6, YP-15.6, YP+15.6, 109, 127, 'fonte'); [L.barreau((XP+2, YP+s*13, 126), (XP+2, YP+s*13.5, 143), 2.6, 3, 'fonte') for s in (-1, 1)]
panneau('cons_plancher', (XP+4.9, YP, 118), (1, 0, 0), 28); L.boite(XP+3.5, XP+4.7, YP-14.6, YP+14.6, 110.4, 125.6, 'laiton_mat', '-x'); L.rivets([(XP+4.7, YP+a*13.4, 118+b*6.4) for a in (-1, 1) for b in (-1, 1)], UX, .8, 'fer_noir', True)
# cage arrière : quatre entretoises, anneau et glace. On voit le train d'engrenages en traversant
B = base3((XP, YP, ZP), UY, UX)
L.rev([(16.6, -1), (17.4, -1), (17.4, 1.2), (12.5, 1.2), (12.5, 0), (16.6, -.2)], (XP-1.6, YP, ZP), UX, 'laiton_mat', 20, False); [L.cyl((XP-13, YP+15.6*cos(a), ZP+15.6*sin(a)), (XP, YP+15.6*cos(a), ZP+15.6*sin(a)), .8, 'laiton', 6) for a in np.arange(4)*pi/2+.785]
L.rev([(14, 0), (17, 0), (17, 1.6), (14, 1.6), (14, 0)], (XP-14, YP, ZP), UX, 'laiton', 20, False); L.rev([(14.4, .7), (14.4, .9)], (XP-14, YP, ZP), UX, 'verre', 14)
L.fin(); cadran_peson(B, 15., 'est', 24)
an = math.radians(-118); d = .4*(14+36)/2; cw = (YP+d*cos(an), ZP+d*sin(an)); ph = pi/14+pi/2
p1 = _roue_dentee('Pignon_aiguille', Matrix(), (XP-5, YP, ZP), (1, 0, 0), .4, 14, 2.2, 'acier', 0., 0., UY)
p2 = _roue_dentee('Roue_peson', Matrix(), (XP-5, *cw), (1, 0, 0), .4, 36, 1.6, 'laiton', 0., an+pi+pi/36+(an)*14/36, UY)
p1['libre'] = [3., W, .21, 0.]; p2['libre'] = [3., W, -.21*14/36, 0.]
L = Lot('Pignon_cremaillere'); r3 = .4*14/2; L.rev([(r3-.45, -1.1), (r3-.45, 1.1)], (XP-9, *cw), UX, 'acier', 10); [L.barreau((XP-9, cw[0]+(r3-.6)*cos(a), cw[1]+(r3-.6)*sin(a)), (XP-9, cw[0]+(r3+.38)*cos(a), cw[1]+(r3+.38)*sin(a)), 2.2, .55, 'acier', haut=(0, -sin(a), cos(a))) for a in np.arange(14)*2*pi/14]; L.cyl((XP-12.6, *cw), (XP-1, *cw), .9, 'acier_poli', 6); attacher(L.fin(), p2)
L = Lot('Cremaillere'); yr = cw[0]-r3; am = .21*14/36*r3; L.boite(XP-10, XP-8, yr-2.4, yr-.45, 119, 151, 'acier'); [L.boite(XP-10, XP-8, yr-.5, yr+.38, cw[1]+(k+.5)*.4*pi-.33, cw[1]+(k+.5)*.4*pi+.33, 'acier', '-y') for k in range(-7, 7)]; anime(L.fin(), Matrix(), (XP-9, yr, 135), (0, 0, 1), 'glisse', W, -am, nom='cremaillere')
# fléau : couteau à 18 cm de la crémaillère, tringle à 12, longue queue graduée et son curseur de tare
XF, YF, ZF = XP-27, yr-1.4, 119.; L = Lot('Fleau'); af = am/18
L.prisme([(XF+19.5, ZF-1.6), (XF+19.5, ZF+1.6), (XF+4, ZF+3), (XF-10, ZF+3), (XF-112, ZF+1.5), (XF-112, ZF-1.5), (XF-10, ZF-3), (XF+4, ZF-3)], 1.6, 'laiton', _ga(0, 0, YF+.8), True); [L.boite(XF-20-8*k-.3, XF-20-8*k+.3, YF-1.1, YF+1.1, ZF, ZF+(3.4 if k % 5 == 0 else 2.6), 'encre', '-z') for k in range(11)]
L.boite(XF-72, XF-60, YF-3.6, YF+3.6, ZF-8, ZF+5, 'fonte'); L.rev([(2.2, 0), (2.2, 3), (1, 3.6)], (XF-66, YF, ZF+5), UZ, 'laiton', 8); L.rev([(1, -4), (4.4, -2), (4.4, 5), (1, 7)], (XF-112, YF, ZF-6), UZ, 'fonte', 9); L.rev([(1.5, -2.4), (1.5, 2.4)], (XF, YF, ZF), UY, 'acier_poli', 6)
anime(L.fin(), Matrix(), (XF, YF, ZF), (0, 1, 0), 'bat', W, af, nom='fleau')
L = Lot('Bati_fleau'); [L.boite(XF-3, XF+3, YF+s*2.2-.6, YF+s*2.2+.6, ZF-9, ZF+2.4, 'bronze') for s in (-1, 1)]; L.boite(XF-4, XF+4, YF-3, YF+3, ZF-13, ZF-8.6, 'fonte'); L.cyl((XF, YF, 3), (XF, YF, ZF-12), 2., 'peinture_verte', 8); L.rev([(4.4, 0), (4.4, 1.5), (2.2, 4)], (XF, YF, 2.6), UZ, 'fonte', 8)
[L.boite(XF-101, XF-97, YF-2.6*s-.5, YF-2.6*s+.5, ZF-12, ZF+6, 'bronze') for s in (-1, 1)]; L.boite(XF-101, XF-97, YF-3, YF+3, ZF-14, ZF-11.5, 'bronze'); L.cyl((XF-99, YF, 3), (XF-99, YF, ZF-13), 1.4, 'fer_noir', 6); L.fin()                        # fourche de repos
L = Lot('Tringle'); xt = XF-12; L.cyl((xt, YF, -26), (xt, YF, ZF-1), .8, 'acier', 6); L.boite(xt-2, xt+2, YF-1.8, YF+1.8, -29, -22, 'bronze'); L.boite(xt-1.6, xt+1.6, YF-2, YF+2, ZF-4.5, ZF+1, 'bronze'); L.rev([(1.7, -5), (1.7, 5)], (xt, YF, 60), UZ, 'laiton_mat', 6); anime(L.fin(), Matrix(), (xt, YF, 60), (0, 0, 1), 'glisse', W, af*12, nom='tringle')
# cloche de dépassement : le taquet de la roue lève le marteau à 600
L = Lot('Cloche'); zc = ZP+33; L.boite(XP-4, XP-2, YP-1.5, YP+1.5, ZP+15, zc+6, 'fer_noir'); L.boite(XP-4, XP+6, YP-1.5, YP+1.5, zc+5, zc+7, 'fer_noir'); L.rev([(8.6, -9), (8, -7.6), (6, -4), (5, 0), (2.6, 3), (1.2, 4.4)], (XP+4, YP, zc+1), UZ, 'laiton', 12); L.barreau((XP-1.8, YP-5, ZP+15.6), (XP-1.8, YP-11, zc-6), .8, 1.6, 'acier'); L.rev([(0.4, -2), (1.8, -1), (1.8, 1), (.4, 2)], (XP+.5, YP-10.8, zc-6), UX, 'acier', 7); L.fin()

# second cadran (bout -X, côté +Y), mû par le même arbre : tringle montante, boîte de renvoi close
L = Lot('Peson_ouest'); xo, yo = -XT-5, 78.; L.boite(xo+.6, xo+12, yo-9, yo+9, 128, 172, 'fonte'); L.boite(xo-.4, xo+3, yo-15.4, yo+15.4, 109, 128, 'fonte'); L.boite(xo-1.4, xo-.2, yo-14.6, yo+14.6, 110.4, 125.6, 'laiton_mat', '+x'); L.rivets([(xo-1.4, yo+a*13.4, 118+b*6.4) for a in (-1, 1) for b in (-1, 1)], -UX, .8, 'fer_noir', True); panneau('cons_plancher', (xo-1.7, yo, 118), (-1, 0, 0), 28)
L.cyl((-449, 90, -27), (-449, 90, 132), .8, 'acier', 6); L.boite(-451, -447, 82, 91.5, 130, 134, 'bronze'); L.boite(-451, -447, 88, 92, -29, -22, 'bronze'); [L.boulon((xo+a, yo+9, z), UY, 1.1, 'laiton') for a, z in ((3, 131), (9.6, 131), (3, 169), (9.6, 169))]; L.fin(); 
cadran_peson(base3((xo+1, yo, ZP), -UY, -UX), 14.4, 'ouest')

# ================= 5. MOITIÉ COUVERTE : cinq fermes de fonte, voûte de zinc, écran de vitres côté vent
PX_ = [-455., -325., -195., -65., 65.]; XA, XB = -560., 96.; YR, ZS, ZC, RV = 81., 196., 163.7, 86.3; A0 = math.asin(YR/RV); arc = lambda r, n=9, a=A0: [(r*sin(t), ZC+r*cos(t)) for t in np.linspace(-a, a, n)]
L = Lot('Abri'); V = 'peinture_verte'
for i, x in enumerate(PX_):
    for s in (-1, 1): L.rev([(4.6, 2.8), (4.6, 7), (2.7, 12), (2.4, 178), (3.9, 182), (3.2, 185), (4.6, 191)], (x+(3 if i == 0 else 0), s*YG, 0), UZ, V, 8, False) if s < 0 else L.boite(x+(3 if i == 0 else 0)-3.4, x+(3 if i == 0 else 0)+3.4, YG-3.4, YG+3.4, 2.8, 191, V, '-z+z'); s < 0 and L.rev([(2.5, 95.5), (3.7, 97.5), (2.5, 101)], (x+(3 if i == 0 else 0), s*YG, 0), UZ, 'laiton_mat', 8, False)
XF_ = [-556, *[x+(3 if i == 0 else 0) for i, x in enumerate(PX_)]]
for x in XF_:
    f = x in (-452, -325, -195, -65, 65); P = arc(RV-3, 8 if f else 6); Q = arc(RV-(8 if f else 5.5), 8 if f else 6); perf(L, [Q+P[::-1]], 2.4, V, YZ(x-1.2))
    if f:
        for s in (-1, 1):                                                                     # aisseliers : gousset d'angle percé d'un anneau, dans le plan de l'arc et le long de la sablière
            perf(L, [[(s*78, 172), (s*76.5, 196), (s*66, 208), (s*54, 218.5), (s*60, 205), (s*67, 190)][::-s], rond(s*70.5, 196, 3.4, 7)], 1.6, V, YZ(x-.8))
            s < 0 and [L.prisme([(x+k*2, 168), (x+k*4.4, 180), (x+k*12, 188), (x+k*25, 191.2), (x+k*2, 191.2)][::k], 1.8, V, _ga(0, 0, s*YG+.9), True) for k in (-1, 1)]
for s in (-1, 1): L.boite(XA, XB, s*YG-3, s*YG+3, 190.6, 196.5, V); [L.barreau((XA+2, a, b), (XB-2, a, b), 3, 3, 'fer_noir', bouts=False) for a, b in (arc(RV-4.5, 7)[2 if s < 0 else 4],)]
# peau : feuilles de zinc à joints debout, quelques-unes refaites, deux de verre armé
nf = 11; J = np.linspace(XA, XB, nf+1); mt = ['zinc', 'zinc', 'tole_rouillee', 'zinc', 'verre', 'zinc', 'zinc', 'fer_blanc', 'zinc', 'vitre_sale', 'zinc']
for k in range(nf):
    n = 6; o = arc(RV+rg.uniform(.1, .4), n+1, A0+.07); q = arc(RV-1.4, n+1, A0+.07); a, b = J[k], J[k+1]
    L.add(mt[k], [(x, y, z) for x in (a, b) for y, z in o]+[(x, y, z) for x in (a, b) for y, z in q], [(i, n+1+i, n+2+i, i+1)[::1] for i in range(n)]+[(2*n+2+i, 2*n+3+i, 3*n+4+i, 3*n+3+i) for i in range(n)]+[(0, 2*n+2, 3*n+3, n+1), (n, 2*n+1, 4*n+3, 3*n+2)])
for k, x in enumerate(J):
    o, q = arc(RV+4, 7, A0+.07), arc(RV-.4, 7, A0+.07); x = min(max(x, XA+.8), XB-.8); perf(L, [q+o[::-1]], 1.4, 'zinc', YZ(x-.7)) if k not in (0, nf) else None
for x, k in ((XA, -1), (XB, 1)):                                                               # rives : bandeau et lambrequin de tôle découpée, un jour et une dent manquante
    perf(L, [arc(RV-9, 13, A0)+arc(RV+4.4, 13, A0+.05)[::-1]], 1.6, V, YZ(x-.8)); D = np.linspace(-A0+.02, A0-.02, 16)
    for i, (a, b) in enumerate(zip(D, D[1:])):
        if (i, k) in ((4, 1), (11, -1)): continue
        p = [((RV-r)*sin(t), ZC+(RV-r)*cos(t)) for r, t in ((8.8, a+.004), (8.8, b-.004), (14, b-.012), (17.5, (a+b)/2), (14, a+.012))]; L.prisme(p[::-1], .6, V, YZ(x-.3), k < 0)
L.boite(XA+20, XB-20, -5, 5, ZC+RV-.4, ZC+RV+2.6, 'zinc'); [L.boite(x-.6, x+.6, -10, 10, ZC+RV-1.5, ZC+RV+7, 'zinc') for x in J[1:-1:2]]; L.boite(XA+12, XB-12, -10, 10, ZC+RV+6.4, ZC+RV+7.6, 'zinc')              # faîtière à fente d'aération
# champignon de tirage : la fente du faîtage ne suffisait pas, la vapeur du capillaire givrait les vitres par dedans
xc, zf = -372., ZC+RV+7; L.rev([(9, -1), (6, 3), (6, 13), (7.5, 14)], (xc, 0, zf), UZ, 'zinc', 8, False); L.cyl((xc, 0, zf), (xc, 0, zf+27), 1, 'fer_noir', 5); L.fin()
Lc = Lot('Champignon'); Lc.rev([(17, 17), (4, 23), (2.4, 27), (.4, 29)], (xc, 0, zf), UZ, 'cuivre', 10, False); [Lc.barreau((xc+6.6*cos(a), 6.6*sin(a), zf+15), (xc+15.5*cos(a+.5), 15.5*sin(a+.5), zf+19), .7, 6, 'laiton_mat', haut=(0, 0, 1), bouts=False) for a in np.arange(6)*pi/3]; Lc.rev([(1, 15), (7, 15), (7, 16), (1, 16)], (xc, 0, zf), UZ, 'fer_noir', 8, False); anime(Lc.fin(), Matrix(), (xc, 0, zf+20), (0, 0, 1), 'tourne', .35, nom='champignon'); L = Lot('Abri_rives')
# chéneaux : ils s'arrêtent avant les suspentes ; descente à droite, chaîne de pluie à gauche
for s in (-1, 1):
    A = np.linspace(pi, 2*pi, 6); S = [(4.4*cos(t), 193.5+4.4*sin(t)) for t in A]; S2 = [(3.8*cos(t), 193.7+3.8*sin(t)) for t in A[::-1]]; T = Matrix.Translation((0, s*86.8, 0)); xg = -414
    for U_ in (S, S2): L.trajet([(xg, s*86.6, 0), (XB, s*86.6, 0)], U_, 'cuivre', bouts=False)
    [L.rev([(.4, 0), (4.4, 0), (4.4, .6), (.4, .6)], (x, s*86.6, 193.2), UX, 'cuivre', 8) for x in (xg, XB-.6)]; [L.boite(x-1, x+1, min(s*82, s*91.4), max(s*82, s*91.4), 193.4, 194.6, 'fer_noir') for x in np.arange(-380, 90, 78)]
L.tube(coudes([(88, 86.6, 190), (88, 86.6, 178), (74, 87, 160), (74, 87, -26), (74, 94, -36)], 5), 2.7, 'zinc', 7); [L.boite(70, 78, 80, 90.3, z, z+2.4, 'fer_noir') for z in (150, 60, -9)]; L.rev([(3.6, 0), (3.6, 7)], (74, 87, 36), UZ, 'cuivre', 7)
[L.rev([(.8, 0), (2.6, 4), (2.2, 4), (.6, .6)], (90, -86.6, 188-21*k), UZ, 'cuivre', 4, False) for k in range(1, 10)]; L.cyl((90, -86.6, 191), (90, -86.6, -12), .35, 'acier', 4, False); L.rev([(1.8, -14), (1.8, -10)], (90, -86.6, 0), UZ, 'fonte', 6)
L.fin()

# écran +Y : allège de tôle nervurée, trois châssis vitrés, un carreau de tôle, un trou bouché
L = Lot('Ecran')
for b, (x0, x1) in enumerate(((-448, -329), (-321, -199), (-191, -69), (-61, 61))):
    y = YG; w = (x1-x0)/3; L.boite(x0, x1, y-.4, y+.4, 3, 97, 'peinture_verte' if b != 2 else 'tole_rouillee', '-z')
    for sd in (-1, 1):                                                                        # nervures en losange : la tôle ne bat pas au vent
        f = lambda v: y+sd*v; [L.barreau((p, f(.9), q), (p2, f(.9), q2), 1.6, 3.4, 'fonte', bouts=False) for p, q, p2, q2 in (((x0+x1)/2, 13, x0+8, 51), (x0+8, 51, (x0+x1)/2, 90), ((x0+x1)/2, 90, x1-8, 51), (x1-8, 51, (x0+x1)/2, 13))]; L.boite(x0, x1, min(y, f(2.2)), max(y, f(2.2)), 3, 9, V, '-z'); sd < 0 and L.rivets([(x0+k*w*.5+6, f(.4), z) for k in range(6) for z in (13, 92)], (0, sd, 0), 1.1, 'fer_noir', True)
    L.boite(x0-1, x1+1, y-4, y+4, 96.5, 99.5, V); L.boite(x0, x1, y-1.6, y+1.6, 187, 191, V); [L.boite(x0+w*k-1.1, x0+w*k+1.1, y-1.6, y+1.6, 99, 188, V, '-z+z') for k in range(4)]; L.boite(x0, x1, y-1.3, y+1.3, 142, 144, V, '-x+x')
    for k in range(3):
        for j, (z0, z1) in enumerate(((99.5, 142), (144, 187))):
            m = {(0, 1, 0): 'tole', (1, 2, 1): 'fer_blanc', (2, 1, 0): None, (3, 2, 0): None}.get((b, k, j), 'verre' if (b*3+k+j*2) % 3 else 'vitre_sale')
            if m: L.boite(x0+w*k+1, x0+w*(k+1)-1, y-.3, y+.3, z0, z1, m, '-x+x-z+z')
            elif b == 2:                                                                       # éclats restés dans la feuillure
                a, c = x0+w*k+1, x0+w*(k+1)-1; [L.add('vitre_sale', [(p, y-.2, q) for p, q in t]+[(p, y+.2, q) for p, q in t], [tuple(range(len(t))), tuple(range(2*len(t)-1, len(t)-1, -1))]) for t in ([(a, z0), (a+22, z0), (a+9, z0+9), (a+5, z0+26), (a, z0+31)], [(c, z1), (c-16, z1), (c-6, z1-12), (c, z1-23)])]
            else: L.boite(x0+w*k+1, x0+w*(k+1)-1, y-.4, y+.4, z0, z0+20, 'tole_rouillee', '-x+x')
L.cyl((-446, YG-9, 107), (62, YG-9, 107), 2.1, 'laiton_mat', 8); [L.barreau((x, YG-3.4, 98.6), (x, YG-9, 106), 2, 1.4, 'laiton_mat') for x in np.linspace(-430, 48, 9)]
L.fin()
IN = pan((0, YG-.5, 0)); affiche(IN, -388, 26, 'cons_sabots', 56, 'fonte', 3); affiche(IN, -20, 38, 'graf_tient', 38, None, 5)

# ================= 6. GARDE-CORPS
L = Lot('Garde_corps'); rose = lambda x, y, z: L.rev([(4.6, -1.7), (4.6, 1.7)], (x, y, z), UY, 'laiton_mat', 6)
def travee(a, b, y, g='croix', pot=''):
    """une travée : main courante de laiton, deux lisses, plinthe, croix de fer plat à rosace, barreaux ou chaîne ; pot : potelets aux bouts g, d"""
    F = 'fer_noir'; L.cyl((a, y, 108), (b, y, 108), 2.1, 'laiton_mat', 7, False); [L.cyl((a, y, z), (b, y, z), 1.2, F, 5, False) for z in (15, 93)]
    for c, x in (('g', a), ('d', b)):
        if c in pot: L.cyl((x, y, 2.6), (x, y, 106), 1.7, F, 6, False); L.rev([(4.4, 2.6), (4.4, 4.4), (1.7, 7)], (x, y, 0), UZ, F, 6, False); L.rev([(1.7, 102), (3.1, 104.6), (3.1, 108.6), (1.5, 110.8)], (x, y, 0), UZ, F, 6)
    if g == 'croix': [L.barreau((a, y+k*.6, z0), (b, y+k*.6, z1), 1, 3, F, bouts=False) for k, z0, z1 in ((-1, 15, 93), (1, 93, 15))]; rose((a+b)/2, y, 54)
    if g == 'barreaux': [L.barreau((x, y, 15), (x, y, 93), 1.3, 1.3, F, bouts=False) for x in np.arange(a+13, b-4, 13)]
    if g == 'chaine': [L.tube([(a+(b-a)*t, y, z-h*4*t*(1-t)) for t in np.linspace(0, 1, 9)], .9, 'acier', 4) for z, h in ((88, 14), (46, 10))]; L.barreau((a, y, 60), (a+22, y-3, 38), 1, 3, F)                          # croix arrachée par une charge, remplacée par deux chaînes
    L.col(a, b, y-3, y+3, 0, 110)
for a, b, g, p in ((-452, -325, 'croix', ''), (-325, -195, 'croix', ''), (-195, -65, 'croix', ''), (-65, 65, 'chaine', ''), (65, 196, 'croix', ''), (196, 320, 'barreaux', 'gd'), (320, 414, 'croix', 'd')): travee(a, b, -YG, g, p)
for a, b, p in ((65, 196, ''), (196, 325, 'gd'), (325, 451, 'd')): travee(a, b, YG, 'croix', p)
for e in (-1, 1):
    for y in (-YG, YG): a, b = sorted((e*484, e*648)); travee(a, b, y, 'croix', 'gd'); L.tube([(e*648, y, 108), (e*655, y, 106), (e*657, y, 99), (e*653, y, 93), (e*648, y, 95)], 2, 'laiton_mat', 6, bouts=True)
L.fin()

# ================= 7. RÉSEAUX : capillaire de dégivrage, 110 V
L = Lot('Capillaire'); yc, zc = 54, -18.5
pts = [(-657, yc, zc), (-486, yc, zc), (-486, yc, -36), (-462, yc, -36), (-462, yc, zc), (430, yc, zc), (430, yc, -30)]; L.tube(coudes(pts, 6), 3.6, 'toile', 6); L.tube(coudes([(430, yc, -38), (430, yc, -46), (447, yc, -46)], 4), 1.6, 'cuivre', 7, bouts=True)
for x in np.linspace(-430, 400, 9): L.rev([(4, -1.3), (4, 1.3)], (x, yc, zc), UX, 'fer_blanc', 6); L.boite(x-.8, x+.8, yc-.8, yc+.8, zc+3, -11, 'fer_noir', '-z+z') if min(abs(x-q) for q in NX) < 3 else None
[L.boite(NX[i]-1, NX[i]+1, yc-4.6, yc+4.6, zc-4.6, -11.5, 'fer_noir') for i in (1, 3, 5, 7, 9, 11)]; [L.rev([(6.4, -1.4), (6.4, 1.4)], p, UX, 'fonte', 9) for p in ((-655, yc, zc), (-442, yc, zc), (-439, yc, zc))]
L.rev([(3.8, 0), (6.4, 2), (6.4, 9), (3.8, 11)], (430, yc, -40), UZ, 'fonte', 9); L.cyl((424, yc, -35), (417, yc, -35), 1, 'laiton', 6); L.rev([(4.6, 0), (4.6, 1.4)], (417, yc, -35), -UX, 'peinture_rouge', 8)
[L.cyl((x, y, z), (x+.6, y, z-h), r, 'verre', 5, False, .15) for x, y, z, h, r in ((447, 54, -46, 13, 1.5), (443, 54, -46, 8, .9), (74, 94, -37, 22, 2), (70.5, 92, -34, 10, 1.1), (90, -86.6, -13, 16, 1.4), (-262, 81, ZB(-262)+1, 14, 1.2), (330, -81, ZB(330)+1, 11, 1), (-300, -81, ZB(-300)+1, 15, 1.4))]
# courant : deux fils sur porcelaines, de la culée ouest à la lanterne de la potence est
for x in (-452, -325, -195, -65, 65): L.boite(x-1, x+1, YG+2, YG+9, 199, 200.4, 'fer_noir'); [L.rev([(1.8, 0), (2.5, 2.4), (1.4, 6.4)], (x, y, 200.4), UZ, 'porcelaine', 5) for y in (83.6, 88)]
for j, y in enumerate((83.6, 88)):
    z = 206; P = [(-500, y, 214+j*3)]
    for a, b in zip((-500, -452, -325, -195, -65), (-452, -325, -195, -65, 65)): P += [(a+(b-a)*t, y, (P[0][2] if a == -500 else z)*(1-t)+z*t-6*4*t*(1-t)*(b-a)/130) for t in (.5, 1)]
    P += [(65+(496-65)*t, y, z*(1-t)+(236+j*4)*t-22*4*t*(1-t)) for t in (.14, .3, .5, .7, .86, 1)]; L.tube(P, .7, 'bitume', 3)
L.tube([(499, 86, 240), (499, 80, 258), (499, 60, 266), (499, 30, 273), (505, 6, 279), (514, 0, 279)], .8, 'fer_noir', 5); L.boite(494, 498, 81, 91, 230, 246, 'fonte'); L.boite(500, 520, -1.6, 1.6, 276, 279.4, 'peinture_verte')
L.fin()

# ================= 8. LAMPES, CE QUI TRAÎNE, COLLISIONS, ANCRES
lt = pivot('lanterne_vent', (516, 0, 277), None, (0, 1, 0))
with pris(lt): lanterne((516, 0, 278.6), 3., 95, 10.)
lt['libre'] = [3., .42, .035, .2]
L = Lot('Lampes')
q = V3((-196+65, 0, 243)); L.rev([(1.2, 3), (5, 3), (5, 0), (8, -2), (15, -8), (15.4, -9.4), (14, -8.6), (4, -2)], q, UZ, 'email_blanc', 12, False); L.cyl(q-UZ*2.4, q+UZ*7.5, 2, 'fonte', 7); _ampoule(L, q-UZ*2.6, -UZ, 3.); lampe(q-UZ*13, 95, portee=9, d=(0, 0, -1), angle=165)
A = [(497, -89.5, 204), (490, -88, 212), (478, -84, 213), (470, -81.5, 206)]; L.tube(lissage(A, 7), 1.1, 'fer_noir', 6); d = V3((-.45, .1, -1)).normalized(); o = V3((470, -81.5, 206)); L.rev([(.8, -1.4), (2.6, -1), (5, 3), (9.4, 8), (9.8, 9.2), (8.8, 8.4), (3, 3)], o, d, 'peinture_verte', 10, False); _ampoule(L, o+d*3.4, d, 2.3); lampe(o+d*11, 34, portee=4, d=tuple(d), angle=120)
L.fin()
# trois gueuses de tare de 100 kg enchaînées à la culée est : le régleur contrôle le peson avec
L = Lot('Gueuses')
for i, x in enumerate((556, 584, 612)):
    y = 63.5+(i == 1)*1.5; T = Matrix.Translation((x, y, 0))@Matrix.Rotation((i-1)*.09, 4, 'Z'); L.prisme([(-10.5, .8), (10.5, .8), (10.5, 20), (8, 23), (-8, 23), (-10.5, 20)], 21, 'fonte', T@_ga(0, 0, 10.5), True); L.tube([T@V3((5*cos(t), 0, 23+6.5*sin(t))) for t in np.linspace(0, pi, 7)], 1.1, 'acier', 5); L.boite(-5.5, 5.5, -11.1, -10.4, 7, 15, 'laiton_mat', '+y', T)
L.tube([(540, 77, 40), (550, 70, 30), (556, 63.5, 28), (570, 66, 25), (584, 65, 28), (598, 66, 25), (612, 63.5, 28), (626, 71, 32), (634, 77, 42)], .8, 'acier', 4); L.fin()
L = Lot('Cendre')
for x0, x1, s_, w, h in ((-440, -330, 1, 17, 4), (-318, -240, 1, 9, 2.4), (-185, -70, 1, 14, 3.4), (-60, 60, -1, 8, 2), (205, 330, 1, 13, 3), (340, 450, 1, 19, 4.4), (210, 320, -1, 11, 3), (520, 650, -1, 16, 4), (-640, -520, 1, 13, 3)):   # congère de cendre contre la plinthe, bord mangé par les pas
    n = 5; P = []
    for i in range(n+1): t = i/n; q = (sin(pi*t)**.6)*(.55+.45*sin(5.1*t+x0)*sin(9.7*t+w))+.02; x = x0+(x1-x0)*t; z0 = .9 if abs(x) > 480 else .25; P += [(x, s_*76.5, z0+h*q), (x, s_*(75-w*q*.45), z0+h*q*.55), (x, s_*(75-w*q), z0-.1)]
    L.add('cendre', P, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j)[::s_] for i in range(n) for j in (0, 1)])
L.fin()
L = Lot('Col'); L.col(-660, 660, -78, 78, -14, 0); L.col(-452, 65, 76, 84, 0, 196); L.col(-456, 96, -84, 84, 246, 256); [L.col(e*500-9, e*500+9, y-6, y+6, 0, 262) for e in (-1, 1) for y in (-90, 90)]; [L.col(x-4, x+4, -84, -76, 0, 196) for x in PX_]
L.col(XP-15, XP+11, -95, -60, 0, 192); L.col(300, XP-14, -88, -80, 0, 124); L.col(-472, -446, 62, 94, 0, 172); L.col(544, 624, 52, 78, 0, 26); L.fin()
vapeur((449, 54, -48), (.5, .1, -1), .5, .12, .7, 'vapeur', .12); vapeur((74, 96, -39), (0, .3, -1), .4, .05, .3, 'goutte', .5); vapeur((130, 10, -6), (0, 0, 1), .35, .5, .35, 'vapeur')
for i, (x, l) in enumerate(((-640, 'b'), (-455, 'a,c'), (0, 'b,d'), (455, 'c,e'), (640, 'd'))): ancre('chemin', (x, 0, 0), (0, 0, 1), UY, id='abcde'[i], liens=l, charge=600)
for e in (-1, 1): [ancre('file', (e*(560+80*r), -e*18, 0), (-e, 0, 0), rang=r) for r in (0, 1)]
ancre('interaction', (XP+48, -58, 0), (-1, -.3, 0), action='lire_peson'); ancre('interaction', (XP-66, -50, 0), (0, -1, 0), action='tarer_peson'); ancre('poste', (XP-52, -44, 0), (0, -1, 0), metier='régleur'); ancre('assise', (-260, 58, 0), (0, -1, 0))
if os.environ.get('COMPTE'):
    c = {}
    for o in bpy.data.objects:
        if o.type == 'MESH': k = o.name.split('.')[0]; c[k] = c.get(k, 0)+sum(len(p.vertices)-2 for p in o.data.polygons)
    print(sorted(c.items(), key=lambda q: -q[1])[:45])
exporter(dict(titre='Passerelle de rue', resume='Tablier suspendu qui pèse ceux qui passent, à moitié couvert', fiche='docs/ville/architecture/structures-et-passerelles.md'), au_sol=False, taille=(1320, 180, 330), tolerer=('Cadran_est_encre', 'Cadran_est_encre_rouge', 'Cadran_ouest_encre', 'Cadran_ouest_encre_rouge'))
