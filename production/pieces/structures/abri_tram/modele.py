"""Abri d'arrêt de tramway (VIL-ARCHI-MOB-05), 3 x 1,2 x 2,7 m. Trois corps : travée d'attente sous berceau de zinc,
aileron bas à volet à lames (gauche, en retrait), tourelle-poêle à vapeur avec ballon et cheminée (droite).
Vapeur : le Capillaire sort du trottoir au pied de la tourelle, monte au ballon (soupape, manomètre), file le long de la corniche,
redescend au serpentin sous le banc ; le condensat revient au purgeur et retourne sous le pavé. Eau de pluie : berceau -> chéneau -> descente."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('abri_tram', 'structure')
rg = np.random.default_rng(5)
FER, FONTE, ZINC = 'fer_noir', 'fonte', 'zinc'
XG, XD = -102., 88.          # poteaux de la travée
def arc(y): return 225+27*(1-(y/62.)**2)          # berceau (axe X)

# ================= ossature : quatre pieds boulonnés, fermes, corniche
L = Lot('Ossature')
for x in (XG, XD):
    for y in (-50, 50):
        L.boite(x-11, x+11, y-9, y+9, 0, 2.6, FONTE, '-z'); L.rev([(8, 2), (8, 7), (5, 14), (4.4, 18)], (x, y, 0), UZ, FONTE, 8, False)
        for a in (-8, 8):
            for b in (-6.5, 6.5): L.boulon((x+a, y+b, 2.4), UZ, 1.5, 'acier')
        L.cyl((x, y, 2), (x, y, arc(y)-4), 3.6, FER, 8, False)
        L.rev([(4.4, 0), (5.6, 3), (5.6, 8), (4.2, 10)], (x, y, 193), UZ, 'laiton_mat' if y < 0 else FONTE, 8, False)
        for s in ((1,) if x == XG else (-1,)): L.barreau((x+s*2, y, 181), (x+s*30, y, 214), 2.4, 2.4, FER); L.rev([(4.6, -1.6), (4.6, 1.6)], (x+s*16, y, 202), UY, FONTE, 8)
for y in (-50, 50):                       # sablières
    L.boite(XG-8, XD+8, y-3, y+3, 212, 221, FER); L.couture((XG-4, y-3.2, 216.5), (XD+4, y-3.2, 216.5), 17, 1., 'bronze', n=(0,-1,0), fin=True)
for x in (XG, -32, 34, XD):               # cintres du berceau avec poinçon et tirant
    P = [(x, y, arc(y)-3.2) for y in np.linspace(-60, 60, 11)]
    for a, b in zip(P, P[1:]): L.barreau(a, b, 3.4, 3, FER)
    L.barreau((x, -55, 221), (x, 55, 221), 2.2, 2.2, FER); L.barreau((x, 0, 221), (x, 0, arc(0)-4), 2, 2, FER, haut=UX)
    for s in (-1, 1): L.barreau((x, 0, 223), (x, s*34, arc(34)-4), 1.6, 1.6, FER, haut=UX)
L.fin()

# ================= toit : berceau de zinc à joints debout, lanterneau décalé, lambrequin, chéneau
Z = Lot('Toit')
ys = np.linspace(-61, 61, 13)
def feuille(x0, x1, mat, lev):
    V = [(x, y, arc(y)+lev+.3*math.sin(y*.11+x)) for x in (x0, x1) for y in ys]; n = len(ys)
    Z.add(mat, V, [(i, n+i, n+i+1, i+1) for i in range(n-1)]); Z.add(mat, [(x, y, z-1.4) for x, y, z in V], [(i+1, n+i+1, n+i, i) for i in range(n-1)])
    Z.add(mat, [(x, y, arc(y)+lev-o) for x in (x0, x1) for y in (-61, 61) for o in (0, 1.4)], [(0,1,3,2), (4,6,7,5)])
bords = [XG-6, -62, -26, 14, 50, XD+6]
for i, (a, b) in enumerate(zip(bords, bords[1:])): feuille(a, b+1.5, ('tole_rouillee' if i == 3 else (ZINC, .25+.3*rg.random())), 0. if i % 2 else .7)
for x in bords:                                       # joints debout
    for a, b in zip(ys, ys[1:]): Z.barreau((x, a, arc(a)+1.6), (x, b, arc(b)+1.6), 1.8, 3.2, ZINC, haut=UZ)
Z.rivets([(x+q, y, arc(y)+1) for x in (14, 50) for q in (3.5, -3.5) for y in (-52, -30, -8, 14, 36, 55)], UZ, 1., 'acier', True)
# rives bombées (tympans) rivetées aux deux bouts
for x, s in ((XG-5, -1), (XD+5, 1)):
    ya = np.linspace(-58, 58, 9); V = [(x, y, 217) for y in ya]+[(x, y, arc(y)-.6) for y in ya]; n = len(ya)
    F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; Z.add('tole', V, F if s > 0 else [f[::-1] for f in F]); Z.add('tole', [(x-s*1.2, y, z) for x, y, z in V], [f[::-1] for f in F] if s > 0 else F)
    Z.boite(x-1.8, x+1.8, -60, 60, 214.5, 219, FER)
    Z.rivets([(x+s*.1, y, z) for y in np.linspace(-46, 46, 7) for z in (223,)], (s,0,0), 1.2, 'bronze', True)
# lanterneau à lames, décalé : l'air vicié de l'attente s'en va
for x in (-52, -4): 
    for y in (-18, 18): Z.boite(x-1.6, x+1.6, y-1.6, y+1.6, arc(y)-1, 267, FER)
for y in (-19, 19):
    for k, z in enumerate((255.5, 260, 264.5)): Z.barreau((-53, y*(1+.02*k), z), (-3, y*(1+.02*k), z), 4.6, 1., ZINC, haut=V3((0, -y/19*.8, 1)).normalized())
for s in (-1, 1): Z.barreau((-57, s*24, 266.5), (-57, 0, 272.5), 3, 1.4, ZINC, haut=UZ)
V = [(x, y, z) for x in (-58, 2) for y, z in ((-25, 266), (0, 273.5), (25, 266))]; Z.add((ZINC, .5), V, [(0,3,4,1), (1,4,5,2)]); Z.add(ZINC, [(x, y, z-1.3) for x, y, z in V], [(1,4,3,0), (2,5,4,1)])
Z.add(ZINC, V, [(0,1,2), (3,5,4)])
Z.barreau((-58, 0, 273.8), (2, 0, 273.8), 3, 2, 'cuivre')
# lambrequin de tôle découpée en façade (une dent manque)
m = 19; a0, a1 = XG-6, XD+6; V = []; F = []
for i in range(m):
    a, b = a0+(a1-a0)*i/m, a0+(a1-a0)*(i+1)/m
    if i == 13: continue
    h = 214 if i != 7 else 216; c = len(V); V += [(a+.3, -61.6, arc(61)+.5), (a+.3, -61.6, h), ((a+b)/2, -61.6, h-8), (b-.3, -61.6, h), (b-.3, -61.6, arc(61)+.5)]; F.append((c, c+1, c+2, c+3, c+4))
Z.add('peinture_verte', V, F); Z.add('peinture_verte', [(x, y+.8, z) for x, y, z in V], [f[::-1] for f in F])
Z.boite(a0, a1, -62.2, -58.5, arc(61)-.5, arc(61)+3.4, ZINC)
# chéneau arrière en cuivre et descente
prof = [(56.5, arc(60)-.5), (57.5, arc(60)-6), (62, arc(60)-7), (64, arc(60)-1), (63, arc(60)+.5), (61.4, arc(60)-5), (58.5, arc(60)-4.4)]
prof = [(y-2.5, z) for y, z in prof]
n = len(prof); V = [(x, y, z-(1.5 if x > 0 else 0)*0) for x in (XG-7, XD+7) for y, z in prof]; Z.add('cuivre', V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))])
Z.tube(coudes([(XG+6, 58, 220), (XG+6, 58, 207), (XG+9, 56, 193), (XG+9, 56, 14), (XG+9, 46, 4)], 5), 3.2, ZINC, 7)
for z in (40, 130, 188): Z.rev([(4.2, -1.6), (4.2, 1.6)], (XG+9, 56, z), UZ, FER, 8); Z.boite(XG+7.5, XG+10.5, 56, 60, z-1, z+1, FER)
Z.fin()
depot(XG+4, -62, -30, 40, 249.5, 3.5, 'cendre', 3); depot(20, XD, -42, 20, 247.5, 3., 'cendre', 8)

# ================= paroi arrière : allège de tôle, vitres armées, réparations
def vitre(x0, x1, z0, z1, y, mat='verre', pas=19., sens=1):
    G = Lot('Vitre'); G.add(mat, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0,1,2,3)]); G.add(mat, [(x0, y+.6, z0), (x1, y+.6, z0), (x1, y+.6, z1), (x0, y+.6, z1)], [(3,2,1,0)])
    w, h = x1-x0, z1-z0
    for c in np.arange(-w+pas, h, pas):           # fil armé en losange
        u0 = max(0, -c); u1 = min(w, h-c)
        if u1-u0 > 4:
            for s in ((1, -1) if sens else (1,)): G.barreau((x0+(u0 if s > 0 else w-u0), y-.25, z0+c+u0), (x0+(u1 if s > 0 else w-u1), y-.25, z0+c+u1), .35, .35, 'acier', haut=UY, bouts=False)
    G.fin()
P = Lot('Paroi')
P.boite(XG+3, XD-3, 50, 53, 8, 62, ('tole', .7)); P.boite(XG+2, XD-2, 47.5, 53.5, 60, 66, FONTE); P.boite(XG+2, XD-2, 48, 53.5, 6, 10, FONTE)
for x in (XG+3, -58, -2, 37, XD-3): P.boite(x-2, x+2, 47.5, 53.5, 8, 212, FER); P.couture((x, 47.3, 16), (x, 47.3, 56), 13, .9, 'bronze', fin=True)
for x0, x1 in ((XG+5, -60), (-56, -4), (0, 35), (39, XD-5)): 
    P.boite(x0, x1, 48.5, 52.5, 200, 203, FER); P.boite(x0, x1, 48.5, 52.5, 206, 209, FER)
    for i in range(int((x1-x0)/9)): u = x0+5+i*9; P.boite(u-1.2, u+1.2, 49.5, 51.5, 208, 212, FER, '-z+z')   # claire-voie
for x0, x1 in ((XG+10, -68), (-46, -16), (6, 30)):
    for k in range(5): z = 20+k*7; P.boite(x0, x1, 49.2, 50.2, z, z+2.4, 'trou', '+y'); P.boite(x0-.8, x1+.8, 47.8, 49.8, z+2.4, z+3.6, ('tole', .6))
P.boite(-44, -16, 47.6, 52, 182, 212, FONTE)
P.bosse(40, 78, 14, 48, 1.4, 'tole_rouillee', .6, 50); P.rivets([(x, 48.4, z) for x in (43, 59, 75) for z in (17, 45)], (0,-1,0), 1.3, 'acier')
P.fin()
vitre(XG+5, -60, 66, 200, 50.8); vitre(-56, -4, 66, 200, 50.8, sens=1, pas=21); vitre(39, XD-5, 66, 200, 50.8, sens=1)
# vitre crevée remplacée par une tôle d'affiche rivée
R_ = Lot('Rapiecage'); R_.boite(0, 35, 49.5, 51, 66, 200, ('tole', .5)); R_.boite(2, 33, 48.6, 50, 150, 192, 'tole_rouillee', '+y'); R_.rivets([(x, 49.4, z) for x in (3, 17.5, 32) for z in (70, 112, 147)], (0,-1,0), 1.5, 'acier'); R_.rivets([(x, 48.5, z) for x in (4, 31) for z in (153, 189)], (0,-1,0), 1.3, 'bronze'); R_.fin()
affiche(pan((17.5, 49.5, 0)), 0, 108, 'tram_suspension', 32, cadre=None, graine=3)
affiche(pan((59, 48, 0)), 0, 17, 'graf_ferreol', 33, cadre=None, graine=4)
# rayures des cheminées dorsales
S = Lot('Rayures')
for x, z in ((-90, 168), (-84, 176), (-36, 182), (-28, 170), (55, 174), (66, 180), (-22, 160)):
    S.barreau((x, 50.2, z), (x+rg.uniform(3, 7), 50.2, z+rg.uniform(10, 22)), .7, .3, 'fer_blanc', haut=UY)
S.fin()

# ================= écran de façade gauche (l'ouverture reste à 148 cm)
E = Lot('Ecran'); x0, x1 = XG+4, -63.
E.boite(x1-2.4, x1+2.4, -53, -47, 2, 212, FER); E.boite(x1-7, x1+7, -56, -44, 0, 2.6, FONTE, '-z'); E.boulon((x1-4, -54, 2.4), UZ, 1.4, 'acier'); E.boulon((x1+4, -46, 2.4), UZ, 1.4, 'acier')
for z0, z1 in ((10, 14), (88, 95), (192, 196)): E.boite(x0-2, x1, -52, -48, z0, z1, FER)
E.boite(x0, x1-2, -51, -49.5, 14, 88, ('tole', .65)); E.bosse(x0+5, x1-7, 24, 76, 1.6, 'peinture_verte', 1.2, -51)
E.boite(x0-2, x1+1, -53, -47, 95, 98.5, 'laiton_mat')        # appui lustré par les coudes
E.fin(); vitre(x0, x1-2, 98, 192, -50, pas=18)

# ================= banc à Veine : trois places
B = Lot('Banc'); bx0, bx1 = -72., 80.
for u in (bx0+6, bx0+55, bx1-55, bx1-6):
    B.boite(u-2, u+2, 20, 25, 0, 47, FONTE, '-z'); B.barreau((u, 22, 12), (u, 48, 44), 4, 3.5, FONTE, haut=UY); B.barreau((u, 20, 47), (u, 50, 47), 4.5, 3, FONTE); B.boite(u-6, u+6, 17, 28, 0, 1.8, FONTE, '-z'); B.boulon((u-3.5, 19, 1.8), UZ, 1.1, 'acier')
    B.barreau((u, 45, 48), (u, 49, 88), 3, 3, FONTE, haut=UY)
for k in range(5): y = 20+k*7; B.boite(bx0, bx1, y, y+5, 48.6, 51, FONTE)
for k, z in enumerate((64, 74, 84)): y = 44.5+(z-50)*.07; B.boite(bx0+(3 if k == 2 else 0), bx1-(18 if k == 1 else 0), y, y+2.4, z-3.6, z+3.6, FONTE)
B.boite(bx1-17.5, bx1, 46.8, 49, 70.5, 77.5, 'tole_rouillee'); B.rivets([(x, 46.6, 74) for x in (bx1-15, bx1-3)], (0,-1,0), 1.4, 'acier')
for x in (-45, 4, 55): B.boite(x-17, x+17, 21, 46, 50.6, 51.35, 'acier_poli', '-z')
for x in (-20.5, 29.5):                                  # accoudoirs de laiton
    B.tube(coudes([(x, 22, 50), (x, 22, 65), (x, 46, 68), (x, 48, 60)], 5), 1.7, 'laiton', 6, bouts=True)
B.fin()

# ================= serpentin de Capillaire sous le banc, à ailettes
C = Lot('Serpentin')
chem = [(XD-9, 40, 37), (-84, 40, 37), (-84, 40, 27), (XD-9, 40, 27), (XD-9, 40, 17), (-84, 40, 17)]
C.tube(coudes(chem, 4.6), 3.3, 'cuivre', 7, bouts=True)
for z, a, b in ((37, -66, 66), (27, -66, 70), (17, -76, 56)):
    for x in np.arange(a, b, 7.5):
        if not (-20 < x < -4 and z == 27): C.rev([(6, -.5), (6, .5)], (x, 40, z), UX, 'laiton_mat' if z == 37 else 'cuivre', 8)
for x in (-74, -11, 62): C.boite(x-1.6, x+1.6, 42, 50.5, 12, 41, FER)
C.fin()

# ================= tourelle-poêle : caisson ajouré, colonne chauffante, ballon, cheminée
T = Lot('Tourelle'); tx0, tx1, ty0, ty1 = 96., 147., -8., 52.; xc, yc = (tx0+tx1)/2, (ty0+ty1)/2
T.boite(tx0-3, tx1+3, ty0-3, ty1+3, 0, 7, FONTE, '-z'); T.boite(tx0-1, tx1+1, ty0-1, ty1+1, 7, 16, ('fonte', .8))
for x in (tx0, tx1):
    for y in (ty0, ty1):
        T.boite(x-3, x+3, y-3, y+3, 14, 112, FONTE); T.rev([(4.4, 0), (4.4, 4), (2, 8)], (x, y, 117), UZ, 'laiton_mat', 8)
        T.boulon((x, y, 6.8), UZ, 1.6, 'acier')
for x in (tx0+5, tx1-5):
    for y in (ty0+3, ty1-5): T.boite(x-2.4, x+2.4, y-2.4, y+2.4, 112, 172, FONTE)
for z0, z1 in ((58, 66), (112, 117)): T.trajet([(tx0, ty0, z0), (tx1, ty0, z0), (tx1, ty1, z0), (tx0, ty1, z0)], [(-3, 0), (3.6, 0), (4.6, (z1-z0)/2), (3.6, z1-z0), (-3, z1-z0)], FONTE, ferme=True)
T.boite(tx0-2, tx1+2, ty0-3, ty1+3, 171, 176, FONTE); T.boite(tx0, tx1, ty0-1, ty1+1, 176, 179, ZINC)
# bas : grille chaude, barreaux sur face et flancs
for x in np.linspace(tx0+8, tx1-8, 6): T.cyl((x, ty0, 16), (x, ty0, 59), 1.2, FER, 5, False)
for y in np.linspace(ty0+9, ty1-9, 5): T.cyl((tx1, y, 16), (tx1, y, 59), 1.2, FER, 5, False); T.cyl((tx0, y, 16), (tx0, y, 59), 1.2, FER, 5, False)
# milieu : tôles rivetées avec ouïes ; haut : hublot des tubes
T.boite(tx0+2, tx1-2, ty0-.5, ty0+1.5, 66, 112, ('peinture_verte', .6)); T.rivets([(x, ty0-.7, z) for x in (tx0+6, xc, tx1-6) for z in (70, 108)], (0,-1,0), 1.2, 'bronze', True)
for x in (tx0+.6, tx1-.6): T.boite(x-1, x+1, ty0+2, ty1-2, 66, 112, ('tole', .6)); 
for k in range(5): T.barreau((tx1+1.4, ty0+10, 74+k*7), (tx1+1.4, ty1-10, 74+k*7), 3, 1, FER, haut=V3((.6, 0, 1)).normalized())
T.boite(tx0+2, tx1-2, ty1-1.5, ty1+.5, 16, 112, ('tole', .7))
for x in np.linspace(tx0+9, tx1-9, 4): T.cyl((x, yc+6, 14), (x, yc+6, 172), 4.2, 'cuivre', 7, False)
for z in np.arange(22, 56, 8): T.boite(tx0+4, tx1-4, yc+1, yc+11, z, z+1.2, 'laiton_mat')
for z in (122, 160): T.boite(tx0+2, tx1-2, yc+1, yc+11, z, z+4, 'fonte')
T.boite(tx0+3, tx1-3, yc+10, yc+11, 16, 60, ('braise', .12))
T.fin()
# ballon riveté, dôme, soupape à levier
K = Lot('Ballon'); o = (xc, yc+1, 0)
K.rev([(19, 178), (19, 181), (23, 183), (23, 226), (20.5, 231), (13, 236), (5, 238)], o, UZ, ('tole', .45), 14)
for z in (188, 222): K.rev([(23.8, z-2), (23.8, z+2)], o, UZ, 'laiton_mat', 14, False); K.rivets([(xc+23.9*math.cos(t), yc+1+23.9*math.sin(t), z) for t in np.linspace(-np.pi, np.pi, 12, endpoint=False)], (0,-1,0), 1., 'bronze', True)
K.cyl((xc-12, yc-6, 230), (xc-12, yc-6, 242), 2.4, 'laiton', 8); K.barreau((xc-22, yc-6, 243), (xc-3, yc-6, 243), 1.6, 1.6, 'acier'); K.rev([(3.5, -3), (3.5, 3)], (xc-22, yc-6, 239.5), UZ, FONTE, 8); K.cyl((xc-22, yc-6, 242), (xc-22, yc-6, 240), .8, 'acier', 5)
# cheminée et collerettes
K.cyl((xc+6, yc+6, 232), (xc+6, yc+6, 280), 6.4, 'tole', 10, False); K.rev([(8.4, 236), (8.4, 239)], (xc+6, yc+6, 0), UZ, 'laiton_mat', 10); K.rev([(8.4, 262), (8.4, 265)], (xc+6, yc+6, 0), UZ, 'laiton_mat', 10); K.rev([(5.6, 279), (5.6, 279.6)], (xc+6, yc+6, 0), UZ, 'trou', 10)
for s in (-1, 1): K.barreau((xc+6+s*17, yc+2, 228), (xc+6+s*6, yc+6, 268), .8, .8, 'acier')
# Plaque d'arrêt sur deux pattes devant le ballon
for x in (xc-11, xc+11): K.boite(x-1.5, x+1.5, -1, yc-18, 192, 196, FER); K.boite(x-1.5, x+1.5, -1, yc-18, 216, 220, FER)
K.fin()
affiche(pan((xc, -1.5, 0)), 0, 182, 'tram_arret', 34, graine=2)
K2 = Lot('Croisillon'); [K2.barreau((xc+6-6.4, yc+6, 277), (xc+6+6.4, yc+6, 277), 1., 1.4, FER) for _ in (0,)]; K2.barreau((xc+6, yc+6-6.4, 277), (xc+6, yc+6+6.4, 277), 1., 1.4, FER); K2.cyl((xc+6, yc+6, 276), (xc+6, yc+6, 280.5), 1.6, 'bronze', 6); K2.fin()
# sémaphore « rame en vue » : bras à disque rouge au-dessus du toit, battu par son contrepoids
sx, sz = xc+6, 268.
F_ = Lot('Semaphore_fixe'); F_.rev([(8, -4), (8, 4)], (sx, yc+6, sz), UZ, FONTE, 8); F_.cyl((sx, yc+6, sz), (sx, yc-4, sz), 2, 'acier', 8); F_.fin()
W_ = Lot('Bras_signal', Matrix.Translation((sx, yc-4, sz)))
W_.barreau((-52, 0, 4), (6, 0, -.5), 5, 1.4, 'peinture_rouge', haut=UY); W_.rev([(10, -1), (10, 1)], (-56, 0, 4.3), (0,-1,0), 'peinture_rouge', 12); W_.rev([(5.4, -1.5), (5.4, 1.5)], (-56, 0, 4.3), (0,-1,0), 'email_blanc', 10); W_.barreau((6, 0, -.5), (16, 0, -6), 3, 1.2, FER, haut=UY); W_.rev([(4.4, -2), (4.4, 2)], (17, 0, -6.5), UY, FONTE, 8); W_.rev([(2.6, -2.5), (2.6, 2.5)], (0, 0, 0), UY, 'laiton', 8)
os_ = W_.fin(); piv = pivot('semaphore', (sx, yc-4, sz), None, (0, 1, 0)); attacher(os_, piv); piv['libre'] = [3, .16, .12, 0.]
# mitre tournante à cuillères
M_ = Lot('Mitre', Matrix.Translation((xc+6, yc+6, 277.5)))
M_.rev([(1.2, 0), (1.2, 9)], (0,0,0), UZ, 'acier', 6); M_.rev([(10, 4.6), (8.5, 6.4), (2, 8.2)], (0,0,0), UZ, 'cuivre', 10)
for i in range(4):
    a = i*np.pi/2; d = V3((math.cos(a), math.sin(a), 0)); t = V3((-d.y, d.x, 0)); M_.barreau(d*1+V3((0,0,5)), d*10+V3((0,0,5)), 1.2, 1., FER); M_.rev([(3.4, 0), (2.4, 2.4), (.4, 3.4)], d*11+V3((0,0,5)), t, 'cuivre', 7)
O = M_.fin(); pv = rotor(O[0], .28); attacher(O[1:], pv)

# ================= aileron gauche : bas, en retrait, volet à lames réglé à la tringle
A = Lot('Aileron'); ax0, ax1, ay0, ay1 = -147., XG-1, -30., 55.
for x, y in ((ax0, ay0), (ax0, ay1), (ax1-3, ay0)):
    A.boite(x-.5, x+5.5 if x < ax1-10 else x+4, y-3, y+3, 0, 205, FER, '-z'); A.boite(x-1.5, x+10, y-6, y+6, 0, 2.4, FONTE, '-z'); A.boulon((x+7.5, y-3.5, 2.2), UZ, 1.3, 'acier')
for y in (ay0, ay1):
    for z0, z1 in ((10, 16), (96, 101), (198, 205)): A.boite(ax0, ax1+2, y-2, y+2, z0, z1, FER)
for z0, z1 in ((10, 16), (68, 72), (198, 205)): A.boite(ax0, ax0+4, ay0, ay1, z0, z1, FER)
A.boite(ax0+1, ax0+3, ay0+3, ay1-3, 16, 68, ('tole', .8)); A.boite(ax0+2, ax1, ay1-1, ay1+1, 16, 198, ('tole', .55))
A.boite(ax0+2, ax1, ay0-1, ay0+1, 16, 96, ('peinture_verte', .5)); A.bosse(ax0+9, ax1-7, 26, 86, 1.6, 'peinture_verte', 1.2, ay0-1)
A.boite(ax0+2, ax1, ay0-1, ay0+1, 101, 198, ('tole', .5))
A.couture((ax0+5, ay0-1.3, 21), (ax1-3, ay0-1.3, 21), 9, 1.1, 'bronze', fin=True); A.couture((ax0+5, ay0-1.3, 92), (ax1-3, ay0-1.3, 92), 9, 1.1, 'bronze', fin=True)
# toit à un pan, plus bas, rabattu vers l'extérieur ; une patte le porte sur la sablière
V = [(ax0-3, ay0-7, 208), (ax1+2, ay0-7, 217), (ax1+2, ay1+5, 217), (ax0-3, ay1+5, 208)]; A.add((ZINC, .6), V, [(0,1,2,3)]); A.add(ZINC, [(x, y, z-1.6) for x, y, z in V], [(3,2,1,0)])
for y in (ay0-7, -2, 24, ay1+5): A.barreau((ax0-3, y, 209), (ax1+2, y, 218), 1.8, 2.8, ZINC)
A.barreau((ax0-3, ay0-7, 207), (ax0-3, ay1+5, 207), 4, 4, 'cuivre')
for y in (ay0, ay1): A.barreau((ax0+2, y, 204), (XG, y, 213), 3, 3, FER, haut=UY)
A.boite(XG-4, XG+2, ay1-3, ay1+3, 196, 218, FER)
A.fin()
# lames de volet, côté venelle : huit lames pivotantes sur tringle, battent au vent des rames
for k in range(8):
    z = 82+k*14.5; T_ = Lot('Lame', repere((ax0+2, (ay0+ay1)/2, z), (0, 1, 0)))
    # Z local suit le monde Y : X local = monde X, Y local = monde -Z
    a = math.radians(38+(6 if k == 2 else 0)); c, sn = math.cos(a), math.sin(a)
    pts = [(-5.4*c, -5.4*sn), (5.4*c, 5.4*sn)]
    T_.barreau((pts[0][0], pts[0][1], 0), (pts[1][0], pts[1][1], 0), 1., 1., ('tole', .5) if k != 5 else 'tole_rouillee') if False else None
    L2 = 38.
    V = [(x, y, zz) for zz in (-L2, L2) for x, y in ((pts[0][0], pts[0][1]), (pts[1][0], pts[1][1]), (pts[1][0]-sn*1.1, pts[1][1]+c*1.1), (pts[0][0]-sn*1.1, pts[0][1]+c*1.1))]
    T_.add('tole_rouillee' if k == 5 else ('tole', .4), V, [(0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7), (3,2,1,0), (4,5,6,7)])
    T_.rev([(1.6, -L2-3), (1.6, L2+3)], (0,0,0), UZ, FER, 6)
    o_ = T_.fin(); pv_ = oscillant(o_[0], .07, .9, phase=k*.09); attacher(o_[1:], pv_)
G = Lot('Tringle')
G.boite(ax0-2.4, ax0-.8, ay0+6, ay0+8.4, 82, 184, 'acier', )
for k in range(8): z = 82+k*14.5; G.cyl((ax0-1.6, ay0+7, z), (ax0+2, ay0+7, z), .9, 'acier', 5)
G.cyl((ax0-1.6, ay0+7, 108), (ax0-3, ay0+7, 108), 2.4, 'laiton', 8); G.barreau((ax0-2.6, ay0+7, 108), (ax0-2.6, ay0+22, 98), 2.2, 1.6, 'laiton', haut=UX); G.rev([(2.6, 0), (3, 6), (1.2, 9)], (ax0-2.6, ay0+22, 98), (0,0,-1), 'laiton', 8)
G.fin()
ancre('interaction', (ax0-4, ay0+20, 98), (-1, 0, 0), action='regler_volet')
affiche(pan((-124.5, ay0-1.4, 0)), 0, 112, 'tram_ligne4_horaire', 40, graine=6)
ancre('interaction', (-124.5, ay0-4, 140), (0,-1,0), action='lire_horaires')
S = Lot('Cendre_pied'); depot(ax0+2, ax1-2, ay0-6, ay0+2, .6, 2.4, 'cendre', 4); S.fin()
depot(-95, -40, 36, 56, .8, 3., 'cendre', 11); depot(40, 88, 38, 58, .8, 3.5, 'cendre', 12)

# ================= conduites : le Capillaire du trottoir au ballon, à la corniche, au serpentin, au purgeur
P = Lot('Conduites')
def pipe(pts, r, mat, coude=6.): P.tube(coudes(pts, coude), r, mat, 7, bouts=True)
def bride_(p, d, r): P.rev([(r*1.6, -1.4), (r*1.6, 1.4)], p, d, FONTE, 8)
pipe([(142, 57, -1), (142, 57, 164), (142, 36, 190), (132, 30, 198)], 4.4, 'laine_laitier', 8)          # arrivée
for z in (30, 90, 150): bride_((142, 57, z), UZ, 4.4); P.boite(142-1.2, 142+1.2, 50, 57, z-6, z-4, FER)
P.rev([(7.5, 0), (7.5, 3), (5, 5)], (142, 57, -.5), UZ, FONTE, 8)
pipe([(xc-14, yc+14, 204), (90, 56, 219), (-78, 56, 219), (-86, 52, 211), (-88, 46, 193), (-88, 45, 41), (-86, 40, 37), (-80, 40, 37)], 2.8, 'cuivre', 7)   # corniche puis descente
for x in (-50, 0, 50): P.boite(x-1.2, x+1.2, 52, 57, 216, 222, FER); P.rev([(3.8, -1), (3.8, 1)], (x, 56, 219), UX, 'laiton_mat', 8)
bride_((-88, 45, 120), UZ, 2.8); bride_((30, 56, 219), UX, 2.8)
pipe([(XD-9, 40, 17), (XD-4, 42, 17), (XD-2, 45, 12), (XD-2, 45, -.5)], 2.4, 'cuivre', 3)             # condensat
# purgeur thermostatique au pied droit
P.rev([(5.5, 6), (6.5, 9), (6.5, 17), (4, 20)], (XD-2, 45, 0), UZ, 'laiton', 10); P.rev([(3, 20), (3, 23)], (XD-2, 45, 0), UZ, 'fonte', 6)
P.fin()
# vannes et manomètre à portée de main sur la tourelle
R1_ = Lot('Vanne')
R1_.tube(coudes([(tx0+12, ty0+4, 66), (tx0+12, ty0-9, 66), (tx0+12, ty0-9, 98), (tx0+12, ty0+4, 98)], 4), 2.2, 'cuivre', 7)
R1_.rev([(4.4, -5), (5, -3), (5, 3), (4.4, 5)], (tx0+12, ty0-9, 82), UZ, 'laiton', 8); R1_.cyl((tx0+12, ty0-13, 82), (tx0+12, ty0-18, 82), 1.4, 'acier', 6)
R1_.fin()
def volant_rouge(p, r=8.):
    W = Lot('Volant'); c = V3(p); W.tube([c+V3((r*math.cos(t), 0, r*math.sin(t))) for t in np.linspace(0, 2*np.pi, 13)[:-1]], 1.7, 'peinture_rouge', 6, ferme=True)
    for i in range(3): t = i*2*np.pi/3+.4; W.barreau(c, c+V3((r*math.cos(t), 0, r*math.sin(t))), 2.2, 1.6, 'peinture_rouge', haut=UY)
    W.rev([(2.2, -2), (2.2, 2)], c, UY, 'laiton', 8); W.fin()
volant_rouge((tx0+12, ty0-18, 82))
ancre('interaction', (tx0+12, ty0-18, 82), (0,-1,0), action='purger_serpentin')
cadran(base3((xc+8, ty0-3.4, 90), (1, 0, 0), (0, -1, 0)), 11., 6, 4.5, 2.6, divisions=20, animer=(.05, .9))
Q = Lot('Mano'); Q.rev([(11.6, 0), (11.6, 1.6)], (xc+8, ty0-3.2, 90), (0,-1,0), 'laiton', 12); Q.cyl((xc+8, ty0, 90), (xc+8, ty0-4.6, 90), 3.6, 'laiton', 8); Q.fin()
affiche(pan((xc, ty0-.8, 0)), 0, 138, 'tarif_tram', 34, graine=8)
T2 = Lot('Fronton_t'); T2.boite(tx0+2, tx1-2, ty0-.4, ty0+2, 114, 172, ('tole', .5)); T2.boite(tx0+2, tx1-2, ty0-.2, ty0+1.4, 134, 170, ('tole', .4)); T2.couture((tx0+4, ty0-.4, 168), (tx1-4, ty0-.4, 168), 9, 1.1, 'bronze', fin=True); T2.boite(tx0+3, tx1-3, ty0-.5, ty0+1.4, 122, 136, ('tole', .6)); T2.fin()
plaque_id((xc, ty0-.45, 129), (0,-1,0), [('N° 0261', 4.6)], 24, 8)
# grille de caniveau tiède le long du banc
H = Lot('Caniveau'); H.boite(-56, 66, -8, 4, -1.6, -.2, 'trou', '-z'); [H.boite(x-1, x+1, -8, 4, -.4, .9, FONTE, '-z') for x in np.arange(-55, 66, 4.6)]; H.boite(-58, 68, -10, -8, -.4, 1.1, FONTE, '-z'); H.boite(-58, 68, 4, 6, -.4, 1.1, FONTE, '-z'); H.fin()

# ---- réparations de fortune et traces d'attente
M3 = Lot('Reparations')
M3.boite(tx0+6, tx0+30, ty1-.2, ty1+1.6, 74, 104, ('tole_rouillee', .5)); M3.rivets([(x, ty1+1.4, z) for x in (tx0+9, tx0+27) for z in (78, 100)], (0,1,0), 1.3, 'acier')
for z in (170, 178): M3.rev([(4.2, -1.2), (4.2, 1.2)], (-88, 45.4, z), UZ, 'acier', 8)       # manchon boulonné sur la descente
M3.boite(-90.4, -85.6, 41.2, 43.4, 170, 179, 'toile')
M3.boite(XG-4.6, XG+4.6, -54.6, -45.4, 98, 122, 'acier_poli', '-z+z')                     # poteau poli là où l'on s'adosse
M3.fin()
depot(tx0, tx1, ty0, ty1, 179.2, 1.6, 'cendre', 21)

# ================= lampes
applique(pan((-30, 47.5, 0)), 0, 195, 'hublot', puissance=75., portee=7., graine=1)
M2 = Lot('Fanal'); M2.cyl((xc-12, yc+8, 230), (xc-12, yc+8, 249), 1.2, FER, 6); M2.rev([(3, 248), (4.6, 251)], (xc-12, yc+8, 0), UZ, 'laiton', 8); M2.rev([(4.2, 251), (4.8, 256), (3, 260)], (xc-12, yc+8, 0), UZ, 'verre_ambre', 8); M2.rev([(1.6, 252), (1.6, 258)], (xc-12, yc+8, 0), UZ, 'signal_rouge', 6); M2.rev([(4.6, 260), (.6, 263.5)], (xc-12, yc+8, 0), UZ, 'laiton_mat', 8); M2.cyl((xc-12, yc+8, 249), (xc-12, yc+8, 255), .8, 'laiton', 6); M2.fin()
lampe((xc-12, yc+8, 256), 25., (1., .35, .2), 6., groupe='signal')

# ================= vapeur, ancres
vapeur((xc+6, yc+6, 288), (0,0,1), .8, .14, .9, 'vapeur', .35)
vapeur((XD-2, 45, 6), (-.2, -1, .2), .4, .08, .5, 'vapeur', .12)
vapeur((0, -2, 1.5), (0,0,1), .3, .16, .25, 'chaleur')
vapeur((XG+9, 46, 4), (0, -1, -.3), .15, .05, .3, 'goutte', .4)
for x in (-45, 4, 55): ancre('assise', (x, 30, 51.6), (0,-1,0), dossier=True, chaleur=35)
for r, x in enumerate((55, 8, -38, -80 if False else -45)):
    pass
for r, x in enumerate((66, 26, -14, -46)): ancre('file', (x, -30, 0), (1, 0, 0), rang=r)
ancre('chemin', (12, -62, 0), id='seuil', liens='abri'); ancre('chemin', (12, -20, 0), id='abri', liens='seuil')

# ================= collisions
boite_col((( XG+XD)/2, 52, 110), (XD-XG, 8, 220))
boite_col(((ax0+ax1)/2, (ay0+ay1)/2, 105), (ax1-ax0+2, ay1-ay0+4, 210))
boite_col(((XG+4-63)/2+0, -50, 100), (-63-XG-4+6, 6, 200))
boite_col(((tx0+tx1)/2, (ty0+ty1)/2, 100), (tx1-tx0+6, ty1-ty0+6, 200))
boite_col(((bx0+bx1)/2, 36, 26), (bx1-bx0, 34, 52))
for x, y in ((XG, -50), (XD, -50), (XD, 50), (XG, 50)): boite_col((x, y, 110), (9, 9, 220))
exporter(dict(titre="Abri d'arrêt", resume="Abri de tramway chauffé au Capillaire : banc à trois places, volet à lames, horaires et poêle à vapeur", fiche='docs/ville/architecture/mobilier-urbain.md'), taille=(300, 120, 270), tolerer=('Depot', 'Caniveau_trou', 'Caniveau_fonte', 'Applique_verre_ambre', 'Applique_lampe', 'Graduation'))
