"""Chaudière multitubulaire de la nef II (ENE-CHAU-CORPS, ENE-CHAU-FOY), façade vers -Y. Une par emplacement, répétée dix fois (pas 8,10 m, 6,20 m de large).
Trois corps : le massif de brique du foyer (grille à chaîne), le corps de chauffe en retrait (collecteur à tampons et deux ballons pendus dans la charpente), l'économiseur à l'arrière droit.
Vapeur : ballons -> collecteur de tête -> brides à (x = +/-110, y 180, z 1398), où le piquage de la nef la prend. Charbon : trémie de la nef (0, 230, 1400) -> goulotte -> trémie de façade -> guillotine -> grille.
Feu : grille -> faisceau -> arrière -> économiseur -> carneau au sol. Cendre : cendriers sous les portes. Grille : moteur à vapeur -> vis -> roue 40 -> 12/84 (module 8) -> 12/84 (module 20, roue de 1 680)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from meca import _developpante; from anim import *; from archi import *; from machines import *; from export import exporter
import archi, machines as mc
demarrer('chaudiere', 'structure')
rnd = np.random.default_rng(91)
I4 = Matrix.Identity(4); F = -UY
FACE = base3((0, 0, 0), UX, -UY)                          # plan de façade : x, z, +Z local vers l'allée
HX, HS = 296., 520.                                       # demi-largeur du massif, hauteur du massif
def al(a, b): return float(rnd.uniform(a, b))
def cad(p, r, maxi, rouge, val, n=(0, -1, 0), anim_=None): cadran(base3(p, UX, n), r, maxi, rouge, val, 30 if r > 12 else 16, anim_)

# ================= 1. MASSIF DE BRIQUE : façade, flancs, dos =================
XD = 170.                                                 # seconde porte de foyer (ouverte)
baies = [baie(0, 90, 60, 45, 'droit', nu=True), baie(XD, 90, 60, 45, 'droit', nu=True), baie(0, 18, 76, 44, 'arc', 9, nu=True), baie(XD, 18, 76, 44, 'arc', 9, nu=True), baie(-230, 330, 44, 30, 'droit', nu=True)]
AV = pan((0, 0, 0)); mur(AV, 2*HX, HS, baies, 'brique', 36, arcs=None, appui=None, linteau=None, chants='', col=False, suie=.75)
# flancs : brique, deux regards par côté, assises en encorbellement
for s in (-1, 1):
    Mf = pan((s*HX, 310, 0), (s, 0, 0))                    # x local : +Y si s > 0, -Y sinon
    yl = lambda y: (y-310)*s
    mur(Mf, 620, HS, [baie(yl(175), 190, 46, 62, 'arc', 9, nu=True), baie(yl(455), 300, 40, 40, 'rond', nu=True)], 'brique', 36, arcs=None, appui=None, linteau=None, chants='', col=False, suie=.6)
    soubassement(Mf, 620, 62, 8, 'pierre', detail=1)
    bandeau(Mf, 620, HS-34, 'brique', 'dents')
    bandeau(Mf, 620, 262, 'pierre', 'plat', baies=[])
mur(pan((0, 620, 0), (0, 1, 0)), 2*HX, HS, [], 'brique', 30, arcs=None, chants='', col=False, suie=.8)
L = Lot('Massif_dessus'); L.boite(-HX-6, HX+6, -2, 626, HS-3, HS+6, 'refractaire'); L.boite(-HX-10, -HX+2, -8, 626, HS+6, HS+14, 'pierre'); L.boite(HX-2, HX+10, -8, 626, HS+6, HS+14, 'pierre')
L.boite(-HX-4, HX+4, -10, 30, HS+6, HS+10, 'plaque_sol'); L.col(-HX, HX, 0, 620, 0, HS)
# plinthe de façade interrompue devant les cendriers
for a, b in ((-HX, -42), (42, XD-42), (XD+42, HX)): L.boite(a, b, -12, 2, 0, 16, 'pierre'); L.boite(a, b, -7, 2, 16, 24, 'pierre')
# réparations de brique : reprises en réfractaire clair, à la façade
for x, z, l, h in ((255, 205, 60, 78), (-55, 410, 46, 38), (100, 455, 72, 30)):
    for k in range(int(h//9)):
        for j in range(int(l//22)): d = (k % 2)*11; L.boite(x-l/2+j*22+d, x-l/2+j*22+d+20.4, -1.4-al(0, .6), 1, z-h/2+k*9, z-h/2+k*9+7.8, 'refractaire' if rnd.random() < .8 else 'brique', '+y')
L.fin()

# ---- carneaux : armatures de fonte (les poteaux de façade montent jusqu'à la charpente), tirants croisés
def poteau_i(L, x, y, z0, z1, l=20., p=16., mat='fer_noir'):
    L.boite(x-l/2, x+l/2, y-p/2, y-p/2+3.5, z0, z1, mat, '-z'); L.boite(x-l/2, x+l/2, y+p/2-3.5, y+p/2, z0, z1, mat, '-z'); L.boite(x-2, x+2, y-p/2+3.5, y+p/2-3.5, z0, z1, mat, '-z+z')
    L.boite(x-l/2-6, x+l/2+6, y-p/2-6, y+p/2+4, z0, z0+9, 'fonte', '-z'); L.rivets([(x+a, y-p/2-.5, z) for z in np.arange(z0+40, z1-10, 46) for a in (-l/2+3, l/2-3)], F, 2.2, 'fonte', True)
Os = Lot('Ossature')
for x in (-106., 118.): poteau_i(Os, x, -7, 0, HS+4, 17, 13)
for x in (-HX-6, HX+6): poteau_i(Os, x, 0, 0, 1384, 20, 18); poteau_i(Os, x, 612, 0, 1384, 20, 18)
# sablière au sommet du massif, tirants de façade et de flanc avec leurs écrous
Os.boite(-HX-16, HX+16, -15, -5, HS-22, HS-6, 'fer_noir'); Os.rivets([(x, -15.5, HS-14) for x in np.arange(-HX, HX+1, 39)], F, 2.4, 'fonte', True)
for x in (-106, 118, -HX-6, HX+6):
    Os.rev([(8, 0), (8, 5), (4.6, 6), (4.6, 11)], (x, -13, HS-60), F, 'fonte', 8)
for s in (-1, 1):
    X = s*(HX+8)
    for y in (175, 455): poteau_i(Os, s*(HX+3), y+95, 0, HS, 14, 12)
    Os.cyl((X, 4, 470), (X, 612, 150), 1.6, 'acier', 6, False); Os.cyl((X+s*3, 4, 150), (X+s*3, 612, 470), 1.6, 'acier', 6, False)
    Os.rev([(5, -7), (5, 7)], (X+s*1.5, 308, 310), UX, 'laiton_mat', 8)                       # ridoir : on le reprend après chaque chauffe
    for y, z in ((4, 470), (4, 150), (612, 150), (612, 470)): Os.boite(X-4, X+4, y-7, y+7, z-7, z+7, 'fonte'); Os.boulon((X+s*4.5, y, z), (s, 0, 0), 3.4, 'fer_noir')
# charpente haute : sablières, chevalet des ballons, étriers ; contrefiches d'angle
for y in (40., 640.):
    Os.boite(-HX-20, HX+20, y-9, y+9, 1356, 1366, 'fer_noir'); Os.boite(-HX-20, HX+20, y-9, y+9, 1380, 1384, 'fer_noir'); Os.boite(-HX-20, HX+20, y-1.5, y+1.5, 1366, 1380, 'fer_noir', '-z+z')
    Os.rivets([(x, y-9.5, 1361) for x in np.arange(-HX-10, HX+11, 34)], F, 2.0, 'fonte', True)
    for s in (-1, 1): Os.barreau((s*(HX+2), y, 1240), (s*(HX-110), y, 1356), 7, 7, 'fer_noir', UY)
for s in (-1, 1):
    Os.boite(s*(HX+6)-6, s*(HX+6)+6, -5, 640, 1368, 1384, 'fer_noir')
    for z in (700, 1060): Os.barreau((s*(HX+6), 4, z), (s*(HX+6), 612, z), 8, 8, 'fer_noir', UX)
    Os.cyl((s*(HX+9), 4, HS+20), (s*(HX+9), 612, 1056), 1.5, 'acier', 5, False); Os.cyl((s*(HX+12), 612, HS+20), (s*(HX+12), 4, 1056), 1.5, 'acier', 5, False)
for y in (4., 612.):
    for s in (-1, 1):
        for k, (dx, dz) in enumerate(((0, 0), (9, -14))):
            P = [(s*(HX-4-dx-(150-dx)*(1-math.cos(t))), y, 1188+dz+(166-dz*.4)*math.sin(t)) for t in np.linspace(0, math.pi/2, 9)]; Os.tube(P, 4.6 if k == 0 else 2.6, 'fer_noir', 6, bouts=True)
        for t in (.35, .9, 1.35): a = V3((s*(HX-4-150*(1-math.cos(t))), y, 1188+166*math.sin(t))); Os.cyl(a, (a.x+s*16, y, a.z-22), 1.6, 'fer_noir', 5, False)
# poutre de palier des poulies de grille de la nef (z 1398, y 64 à 76)
Os.boite(-HX-6, HX+6, 60, 80, 1384, 1398, 'fer_noir'); Os.boite(-HX-6, HX+6, 66, 74, 1366, 1384, 'fer_noir', '-z+z')
for s in (-1, 1):
    for x in (124, 176): Os.boite(s*x-9, s*x+9, 58, 82, 1394, 1400, 'fonte')
Os.fin()

# ================= 2. BOUCHES DE FOYER, CENDRIERS =================
def bouche(x, ouverte=False, nom='porte'):
    """cadre de fonte 600 x 450 à 900 du sol, chambre de feu, grille à barreaux et braise ; porte levée en coulisses par chaîne et pédale"""
    L = Lot('Cadre_'+nom)
    for q in (-1, 1): L.boite(x+q*34-4.5, x+q*34+4.5, -7, 3, 82, 204, 'fonte', '+y'); L.boite(x+q*34+(q*4.5-1 if q > 0 else -5.5), x+q*34+(q*4.5+1 if q > 0 else -3.5), -10, -6, 92, 200, 'acier_poli')   # coulisses
    L.boite(x-39, x+39, -9, 3, 82, 90, 'fonte', '+y'); L.boite(x-31, x+31, -24, -2, 87, 90, 'acier_poli')              # seuil, creusé par les pelles
    L.boite(x-18, x+18, -24.6, -2, 88.6, 89.6, 'acier'); [L.boite(x+q*41-2.4, x+q*41+2.4, -3.2, 1, 90, 160, 'acier') for q in (-1, 1)]; L.boite(x-37, x+37, -3.6, 1, 147, 152, 'acier'); L.boite(x-39, x+39, -8, 3, 135, 147, 'fonte', '+y'); L.boite(x-44, x+44, -11, 3, 196, 208, 'fonte', '+y')
    L.rivets([(x+a, -7.2, z) for a in (-34, 34) for z in (102, 124, 160, 185)]+[(x+a, -8.2, 141) for a in (-20, 0, 20)], F, 2.4, 'laiton')
    # chambre : joues et voûte réfractaire, grille
    L.boite(x-42, x-30, 36, 120, 80, 150, 'refractaire'); L.boite(x+30, x+42, 36, 120, 80, 150, 'refractaire'); L.boite(x-42, x+42, 36, 130, 135, 150, ('refractaire', 1.)); L.boite(x-42, x+42, 118, 130, 76, 140, ('refractaire', .9))
    L.boite(x-42, x+42, 4, 118, 74, 82, 'refractaire'); L.boite(x-30, x+30, 0, 38, 88, 90, ('refractaire', .7)); L.boite(x-30, x-29, 0, 38, 90, 135, 'refractaire'); L.boite(x+29, x+30, 0, 38, 90, 135, 'refractaire'); L.boite(x-30, x+30, 2, 38, 134, 136, 'refractaire')
    for k in range(9): u = x-30+k*7.5; L.boite(u+1, u+6, 8, 112, 82, 88, ('acier', .5))                                  # barreaux de la chaîne
    L.boite(x-30, x+30, 114, 118, 82, 134, ('braise', .12))
    for k in range(26):                                                       # langues de flamme, couchées vers l'arrière par le tirage
        u = al(-27, 27); h = al(10, 34)*(1-abs(u)/60); w = al(1.6, 4.2); y = al(96, 111); L.add(('braise', al(.3, .75)), [(x+u-w, y, 87), (x+u+w, y, 87), (x+u+al(-4, 4), y+al(1, 6), 90+h)], [(0, 1, 2), (2, 1, 0)])
    L.fin()
    # lit de braise : morceaux irréguliers, plus chaud au fond
    B = Lot('Braise_'+nom)
    for k in range(46):
        u, v = al(-27, 27), al(12, 108); r = al(3.4, 7.6); c = V3((x+u, v, 87.)); P = [c+V3((al(.6, 1)*r*math.cos(a), al(.6, 1)*r*math.sin(a), al(-.5, .5))) for a in np.arange(5)*2*math.pi/5]; h = c+V3((al(-2, 2), al(-2, 2), r*al(.35, .7)+al(0, 1.5)))
        q = [c.lerp(h, .0)+(p_-c)*.6+V3((0, 0, (h.z-c.z)*.75)) for p_ in P]; V_ = P+q+[h]
        B.add(('braise', al(.2, .8)) if rnd.random() < .6 else 'charbon', V_, [(i, (i+1) % 5, 5+(i+1) % 5, 5+i) for i in range(5)]+[(5+i, 5+(i+1) % 5, 10) for i in range(5)])
    B.fin()
    # porte de fonte doublée de brique, hublot de mica ; contrepoids à côté
    D = Lot('Porte_'+nom); D.boite(x-31, x+31, -9, -5, 89, 137, 'fonte'); D.boite(x-28, x+28, -5, -.5, 92, 134, 'refractaire'); D.boite(x-30, x+30, -11, -9, 92, 96, 'fer_noir'); D.boite(x-30, x+30, -11, -9, 128, 132, 'fer_noir')
    D.rev([(6.4, 0), (6.4, 3), (4.4, 4)], (x, -9, 113), F, 'laiton', 14); D.rev([(4.6, 0), (4.6, 3.6)], (x, -9, 113), F, ('lueur', 1.4), 14); D.boite(x-.6, x+.6, -12.8, -12.2, 108, 118, 'fer_noir'); [D.boite(x+a-1.2, x+a+1.2, -11, -9, 95, 131, 'fer_noir') for a in (-18, 18)]; D.boite(x-26, x+26, -9.6, -9, 99, 104, 'acier'); D.boite(x-24, x+24, -9.4, -5, 89.2, 90.6, ('lueur', 1.2)); [D.boulon((x+8.6*math.cos(a), -11.5, 113+8.6*math.sin(a)), F, 1.0, 'acier') for a in np.arange(4)*math.pi/2+.79]
    D.rivets([(x+a, -10, z) for a in (-25, -14, 14, 25) for z in (94, 130)], F, 2.0, 'acier'); D.cyl((x-14, -12, 103), (x+14, -12, 103), 1.6, 'laiton', 6); [D.boite(x+a-1.5, x+a+1.5, -12, -9, 101.5, 104.5, 'fonte') for a in (-13, 13)]
    D.boite(x-3, x+3, -10, -5, 137, 143, 'fer_noir')
    for q in (-1, 1): L2 = D.boite(x+q*31.2-.7, x+q*31.2+.7, -8, -5.5, 93, 133, ('braise', .9)); D.tube(coudes([(x+12, -9, 122), (x+12, -18, 122), (x+24, -18, 122), (x+24, -9, 122)], 3), 1.3, 'laiton', 6, bouts=True)
    od = D.fin()
    cp = Lot('Contrepoids_'+nom); cp.boite(x+44, x+56, -12, -3, 138, 178, 'fonte'); cp.rivets([(x+50, -12.5, z) for z in (146, 170)], F, 3, 'laiton'); cp.cyl((x+50, -9, 178), (x+50, -9, 228), .9, 'acier', 5); ocp = cp.fin()
    R_ = Lot('Renvoi_'+nom); R_.cyl((x, -9, 143), (x, -9, 232), .9, 'acier', 5); R_.cyl((x, -9, 232), (x+50, -9, 232), .9, 'acier', 5)
    for u in (0, 50): R_.rev([(7, -2), (7, 2)], (x+u, -9, 232), F, 'laiton_mat', 12); R_.boite(x+u-2.5, x+u+2.5, -9, 4, 236, 241, 'fonte', '+y'); R_.boite(x+u-2.5, x+u+2.5, -2, 2, 225, 241, 'fonte')
    R_.fin()
    # pédale : chaîne sur le côté, on reste de biais
    P = Lot('Pedale_'+nom); P.boite(x-72, x-50, -44, -20, 8, 11, 'plaque_sol'); P.boite(x-64, x-58, -28, 1, 3, 9, 'fer_noir'); P.cyl((x-61, -15, 11), (x-61, -11, 128), .8, 'acier', 4); P.cyl((x-61, -11, 128), (x-39, -9, 140), .8, 'acier', 4); P.rev([(5, -2), (5, 2)], (x-61, -9, 130), F, 'fonte', 8); P.boite(x-66, x-56, -10, 4, 125, 135, 'fonte', '+y'); op = P.fin()
    return od, ocp, op
porte0 = bouche(0, False, 'axe'); porteD = bouche(XD, True, 'droite')
# porte de droite : levée et calée pour l'enfournement
for o in porteD[0]: o.matrix_world = Matrix.Translation((0, 0, 50))@o.matrix_world
for o in porteD[1]: o.matrix_world = Matrix.Translation((0, 0, -44))@o.matrix_world
barre('Chaine_droite', (XD+50, -9, 182), (XD+50, -9, 228), .9, 'acier')
lampe((XD, -16, 118), 750, (1., .38, .08), 11, d=(0, -1, -.25), angle=170, groupe='forge', ombre=True)
vapeur((XD, 6, 124), (0, -1, .6), .5, .28, .7, 'chaleur'); vapeur((XD, 40, 98), (0, -.4, 1), .6, .1, .9, 'braises', 2.)
# porte de l'axe : commandée par le jeu
pa = pivot('porte_axe', (0, -7, 92)); attacher(porte0[0], pa); pc = pivot('contrepoids_axe', (50, -8, 160)); attacher(porte0[1], pc); pp = pivot('pedale_axe', (-61, -18, 9), axe=UX); attacher(porte0[2], pp)
def ouvre(t):
    k = lisse01(0, 1, t); k = k+.05*math.sin(math.pi*k)*(t > .6); placer(pa, dz=50*k); placer(pc, dz=-44*k); tourner(pp, z=-10*min(1, t*2.5))
cycle('repos', .1, lambda t: None); cycle('ouvre', .6, ouvre, boucle=False); cycle('ferme', .35, lambda t: ouvre((1-t)**1.6), boucle=False)

# ---- cendriers : portes à lames entrouvertes, sole basse, tas de cendre
for x, ouv in ((0., 0.), (XD, 1.)):
    L = Lot('Cendrier')
    L.boite(x-42, x+42, -6, 3, 14, 20, 'fonte', '+y'); L.boite(x-44, x-38, -6, 3, 18, 66, 'fonte', '+y'); L.boite(x+38, x+44, -6, 3, 18, 66, 'fonte', '+y'); L.boite(x-44, x+44, -7, 3, 62, 70, 'fonte', '+y')
    L.boite(x-38, x+38, 34, 80, 16, 62, ('refractaire', 1.)); L.boite(x-38, x+38, 4, 44, 17, 19, ('braise', .25) if ouv else 'cendre')
    if ouv:
        for z in (24, 33, 42, 51): L.boite(x-37, x+37, -2, 2, z, z+3.4, 'fonte', '')
    else:
        L.boite(x-37, x+37, -5, -1, 20, 60, 'fonte'); [L.boite(x-30, x+30, -6, -4.6, z, z+3, 'trou') for z in (28, 36, 44, 52)]; L.boite(x-6, x+6, -10, -5, 40, 46, 'laiton')
        L.rivets([(x+a, -5, z) for a in (-33, 33) for z in (24, 56)], F, 2., 'acier')
    for a in (-30, 30): L.rev([(3.4, -5), (3.4, 5)], (x+a, -6, 62), UX, 'fer_noir', 8)
    L.fin()
depot(XD-52, XD+56, -60, 4, 0, 13, 'cendre', 4); depot(-44, 30, -48, 6, 0, 6, 'cendre', 2)
# houille répandue devant les portes : morceaux
H = Lot('Houille_epandue')
for x0, y0, n in ((-70, -35, 16), (XD+70, -30, 20), (XD-85, -18, 8), (90, -48, 6)):
    for k in range(n):
        c = V3((x0+al(-28, 28), y0+al(-20, 16), 1.5)); r = al(2.5, 6); P = [c+V3((r*math.cos(a)*al(.6, 1), r*math.sin(a)*al(.6, 1), -1.5)) for a in np.arange(4)*math.pi/2]+[c+V3((al(-1, 1), al(-1, 1), r*al(.6, 1.2)))]
        H.add('charbon', P, [(i, (i+1) % 4, 4) for i in range(4)])
H.fin()

# ================= 3. ENTRAÎNEMENT DE LA GRILLE (à gauche) =================
A3 = V3((-214, -17, 112))                                  # tambour de la grille
def vers(p, deg, a): return p+V3((math.cos(math.radians(deg))*a, 0, math.sin(math.radians(deg))*a))
A2 = vers(A3, 50, 96.); A1 = vers(A2, 108, 38.4)
# étage module 20 : pignon 12 sur A2, roue 84 sur A3 (1 680 au primitif)
w40, w84a, w84 = .05, -.05*12/84, .05*12/84*12/84
def angle(a, b): return math.atan2(b.z-a.z, b.x-a.x)
def plan(p, y): return V3((p.x, y, p.z))
phi2 = angle(A2, A3); _, ph84 = engrener(base3((0, 0, 0), UX, -UY), 2., 12, 84, phi2, 0.)
mc._roue_dentee('Roue_1680', I4, A3, F, 2., 84, 15., 'laiton_mat', w84, ph84, UX, bras=6)
mc._roue_dentee('Pignon_m20', I4, plan(A2, -17), F, 2., 12, 17., 'acier', -w84a*-1 if False else w84a, 0., UX)
# étage module 8 : pignon 12 sur A1, roue 84 (672) sur A2
phi1 = angle(A1, A2); _, ph84a = engrener(base3((0, 0, 0), UX, -UY), .8, 12, 84, phi1, 0.)
mc._roue_dentee('Roue_672', I4, plan(A2, -34), F, .8, 84, 7., 'bronze', w84a, ph84a, UX, bras=6)
mc._roue_dentee('Pignon_m8', I4, plan(A1, -34), F, .8, 12, 9., 'acier', w40, 0., UX)
# roue à vis de 40 dents (non comptée dans les trains droits : elle engrène avec la vis)
wr = plaque('Roue_vis', _developpante(.8, 40, bras=5, trou=2.6), 6., base3((A1.x, -46, A1.z), UX, -UY), 'bronze', .1); anime([wr], I4, (A1.x, -46, A1.z), F, 'tourne', w40, nom='roue_vis')
zv = A1.z+16+3.6                                           # vis sans fin, horizontale, au-dessus
V = Lot('Vis_sans_fin'); V.cyl((A1.x-30, -46, zv), (A1.x+18, -46, zv), 3.4, 'acier_poli', 10)
for k in range(3):
    pts = [(A1.x-22+k*0+t*40, -46+4.4*math.cos(2*math.pi*(t*40/2.51+k/3)), zv+4.4*math.sin(2*math.pi*(t*40/2.51+k/3))) for t in np.linspace(0, 1, 60)]
    if k == 0: V.tube(pts, 1.0, 'acier', 4)
anime(V.fin(), I4, (A1.x, -46, zv), UX, 'tourne', 2.0, nom='vis')
# moteur à vapeur de nef, 120 tr/min : cylindre couché à gauche, petit volant
M = Lot('Moteur_grille')
M.rev([(12, 0), (12, 5), (9.6, 6), (9.6, 40), (12, 41), (12, 46), (6, 49)], (A1.x-92, -46, zv), UX, 'peinture_verte', 14); [M.rev([(10.3, -1.4), (10.3, 1.4)], (A1.x-92+q, -46, zv), UX, 'laiton', 14, False) for q in (14, 32)]
M.cyl((A1.x-46, -46, zv), (A1.x-30, -46, zv), 2., 'acier_poli', 8); M.boite(A1.x-50, A1.x-38, -54, -38, zv-22, zv-9, 'fonte'); M.boite(A1.x-95, A1.x-44, -40, 2, zv-22, zv-15, 'fonte', '+y'); M.boite(A1.x-90, A1.x-52, -52, -40, zv+9, zv+18, 'peinture_verte')
M.tube(coudes([(A1.x-70, -46, zv+18), (A1.x-70, -46, zv+56), (A1.x-70, 4, zv+56)], 10), 4.2, 'cuivre', 8, bouts=True); mc._vanne(M, (A1.x-70, -46, zv+38), UZ, F, 4.2, 9)
M.tube(coudes([(A1.x-84, -46, zv-10), (A1.x-84, -46, zv-34), (A1.x-84, 4, zv-34)], 8), 3.2, 'fer_noir', 7, bouts=True)
M.fin()
vapeur((A1.x-60, -58, zv+4), (0, -.4, 1), .3, .06, .6, 'vapeur', 2.)
X = -HX-10
ec = Lot('Echappement_grille'); ec.tube(coudes([(A1.x-84, 4, zv-34), (A1.x-84, 24, zv-34), (X, 24, zv-34), (X, 250, zv-34), (X, 250, 620)], 22), 7, ('tole_rouillee', .8), 9, bouts=True)
ec.rev([(7, 0), (26, 24), (26, 190), (12, 220), (12, 300), (18, 302), (18, 306), (12, 308)], (X, 250, 610), UZ, ('tole', .85), 14); [ec.rev([(25.6, -5), (28.5, -4), (28.5, 4), (25.6, 5)], (X, 250, z), UZ, 'fer_noir', 14, False) for z in (650, 730, 790)]
ec.tube([(X, 250, 912), (X, 250, 1350)], 11, ('tole', .9), 9, bouts=True); ec.rev([(11, 0), (23, 14), (23, 34), (3, 52)], (X, 250, 1340), UZ, 'zinc', 12); [ec.boite(X-4, -HX, 244, 256, z-4, z+4, 'fer_noir') for z in (560, 880, 1200)]; ec.fin()
vapeur((X, 250, 1396), (0, 0, 1), .5, .18, 1.4, 'vapeur', 2.)
# volant de l'arbre de vis, visible au-dessus
vo = Lot('Volant_vis'); mc._jante(vo, V3((A1.x-40, -46, zv)), UX, 17, 5, 3, 'fonte', 20); mc._rayons(vo, V3((A1.x-40, -46, zv)), UX, 3, 15, 5, 3, 2, 'peinture_rouge'); vo.rev([(4.6, -4), (4.6, 4)], (A1.x-40, -46, zv), UX, 'bronze', 10); anime(vo.fin(), I4, (A1.x-40, -46, zv), UX, 'tourne', 2.0, nom='volant_vis')
# bâti : platine, entretoises, paliers, axes, regard d'huile
B = Lot('Bati_grille')
B.prisme([(-HX-2, 0), (-130, 0), (-118, 215), (-150, 262), (-214, 272), (-264, 232)], 4, 'fonte', FACE@Matrix.Translation((0, 0, -3)), True)
for p, y0, r in ((A3, -27, 9.5), (plan(A2, -17), -41, 6.2), (plan(A1, -46), -52, 4.)):
    B.cyl((p.x, 3, p.z), (p.x, y0, p.z), r*.62, 'acier_poli', 10); B.rev([(r*1.7, 0), (r*1.7, 4), (r*1.15, 8)], (p.x, 2, p.z), F, 'fonte', 12); B.rev([(r*.9, 0), (r*.9, 2.6), (r*.4, 4)], (p.x, y0, p.z), F, 'laiton', 10); B.boulon((p.x, y0-4, p.z), F, r*.42, 'acier')
for x, z in ((-290, 8), (-140, 8), (-128, 200), (-262, 222), (-290, 100)): B.boulon((x, -6, z), F, 2.8, 'fer_noir')
B.boite(A1.x+18, A1.x+26, -52, 2, zv-5, zv+5, 'bronze'); B.boite(A1.x-34, A1.x-27, -52, 2, zv-5, zv+5, 'bronze'); B.rev([(2.6, 0), (2.6, 8)], (A1.x+22, -46, zv+5), UZ, 'laiton', 8); B.rev([(3.6, 0), (3.6, 7), (1.5, 9)], (A1.x+22, -46, zv+13), UZ, 'verre_ambre', 8)
# garde basse rouge et carter à huile sous la grande roue
B.boite(-HX-6, -128, -60, -2, 0, 8, 'fonte'); B.boite(-HX-4, -130, -58, -56, 6, 30, 'tole'); B.boite(-HX-4, -130, -58, -4, 6, 8, 'bitume'); B.boite(-HX-4, -130, -30, -4, 8, 12, ('bitume', 1.)); B.fin()
ga = Lot('Garde_grille')
for x in (-HX-2, -214, -128): ga.cyl((x, -58, 0), (x, -58, 62), 2, 'fer_noir', 6, False); ga.rev([(3.6, 0), (3.6, 4), (1.5, 7)], (x, -58, 62), UZ, 'laiton', 8)
ga.cyl((-HX-2, -58, 60), (-128, -58, 60), 2.4, 'peinture_rouge', 8); ga.cyl((-HX-2, -58, 36), (-128, -58, 36), 1.4, 'fer_noir', 5, False); ga.col(-HX-6, -124, -62, 0, 0, 62); ga.fin()
ancre('interaction', (-214, -74, 120), (0, 1, 0), action='graisser')
# manivelle de secours pendue à deux crochets, rayon 400
mv = Lot('Manivelle');
for x in (-91, -63): mv.boite(x-2, x+2, -14, 2, 219, 232, 'fer_noir', '+y'); mv.boite(x-2, x+2, -16, -12, 224, 238, 'fer_noir')
mv.cyl((-92, -15, 232), (-52, -15, 232), 2.6, 'acier', 8); mv.boite(-58, -51, -19, -11, 194, 236, 'acier'); mv.boite(-57, -52, -19, -11, 180, 196, 'acier'); mv.cyl((-55, -18, 186), (-55, -38, 186), 3.2, 'laiton', 8); mv.boite(-93, -83, -20, -10, 227, 237, 'fonte'); mv.fin()
ancre('interaction', (-75, -60, 200), (0, 1, 0), action='manivelle')

# ================= 4. TRÉMIE DE FAÇADE, GUILLOTINE, GOULOTTE =================
T = Lot('Tremie_facade')
def bac(x0, x1, y0, y1, z0, x2, x3, y2, y3, z1, mat):
    Vv = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x2, y2, z1), (x3, y2, z1), (x3, y3, z1), (x2, y3, z1)]
    T.add(mat, Vv, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (0, 3, 2, 1)])
bac(-70, 70, -36, 4, 254, -100, 100, -54, 8, 338, ('tole', .85))
for x in (-70, 70):
    T.barreau((x, -37, 254), (x*1.43, -55, 338), 6, 3, 'fer_noir', UY)
T.boite(-103, 103, -57, 8, 336, 344, 'fer_noir'); T.boite(-72, 72, -38, 4, 248, 256, 'fer_noir')
T.rivets([(x, -54.8, 339.8) for x in np.arange(-96, 97, 12)], F, 1.8, 'fonte', True); T.rivets([(x, -36.6, 252) for x in np.arange(-66, 67, 12)], F, 1.8, 'fonte', True)
for u, v in ((-33, 300), (30, 283), (8, 318)):
    y = -36-(v-254)*18/84
    T.add(('tole_rouillee', .7), [(u-18, y+1.6, v-12), (u+14, y+1.6, v-12), (u+14, y-3.4, v+10), (u-18, y-3.4, v+10)], [(0, 1, 2, 3)]); T.rivets([(u+a, -36-(v+b-254)*18/84-1.4, v+b) for a in (-15, 11) for b in (-9, 7)], F, 1.6, 'acier', True)
for x in (-96, 96): T.barreau((x, 2, 250), (x, -46, 334), 7, 5, 'fonte', UX)                       # consoles
T.fin()
# guillotine de couche : porte et deux crémaillères à pignon commun, volant à gauche
G = Lot('Guillotine'); G.boite(-78, 78, -30, -12, 232, 250, 'fonte'); G.boite(-68, 68, -34, -30, 224, 240, 'acier'); [G.boite(s*80-4, s*80+4, -30, -8, 222, 282, 'fonte') for s in (-1, 1)]
for x in (-60, 60):
    G.boite(x-2.2, x+2.2, -36, -31, 232, 290, 'acier_poli'); [G.boite(x-3.6, x+3.6, -37, -34, z, z+2.2, 'acier') for z in np.arange(242, 290, 5.0)]
G.cyl((-88, -40, 270), (88, -40, 270), 2.6, 'acier', 8); [G.boite(x-4, x+4, -44, -8, 266, 274, 'fonte') for x in (-84, 84)]
for x in (-60, 60): G.rev([(9, -4), (9, 4)], (x, -40, 270), UX, 'bronze', 14); [G.boite(x-3.4, x+3.4, -41, -39, 270+9*math.sin(a)-1.2, 270+9*math.sin(a)+1.2, 'bronze') for a in np.linspace(-1.2, 1.2, 4)]
mc._volant(G, (-88, -40, 270), (-1, 0, 0), 19, 'peinture_rouge', 8); G.fin()
for o in (): pass
# goulotte : de la bride de la nef (0, 230, 1400) à la trémie ; polie par le dedans, bosselée dehors
pts = coudes([(0, 230, 1400), (0, 196, 1344), (0, 26, 1020), (0, 4, 440), (0, -22, 342)], 46)
G = Lot('Goulotte'); G.tube(pts, 24, ('tole_rouillee', 1.), 10)
for zz, yy in ((980, 24.6), (840, 19), (680, 13), (510, 6.5)): G.rev([(23.6, -4), (26, -3), (26, 3), (23.6, 4)], (0, yy, zz), (0, .04, 1), 'fer_noir', 12, False)
G.fin()
Gb = Lot('Goulotte_brides')
for p, d, r in (((0, 222, 1386), (0, -.55, -.83), 28), ((0, 26, 1020), (0, -.46, -.89), 27), ((0, 9, 640), (0, 0, -1), 27), ((0, -3, 390), (0, -.3, -.95), 27)): mc._bride(Gb, p, d, r/1.55, 'fonte', 8)
for p in ((0, 122, 1195), (0, 60, 1085)): pass
for z, yc in ((880, 20.6), (760, 16.2), (600, 10.1)):
    Gb.boite(-30, 30, yc-28, yc-22, z-4, z+4, 'fer_noir'); [Gb.boite(*sorted((q*24, q*30)), yc-28, 100, z-4, z+4, 'fer_noir') for q in (-1, 1)]; Gb.boite(-30, 30, 94, 100, z-4, z+4, 'fer_noir')
Gb.boite(-17, -3, -10.5, -4, 720, 744, 'laiton_mat'); Gb.boite(-22, 16, -15.5, -6, 560, 590, ('tole_rouillee', .5)); Gb.rivets([(x, -15.6, z) for x in (-16, 10) for z in (564, 586)], F, 1.8, 'acier', True)
Gb.fin()

# ================= 5. CORPS DE CHAUFFE : collecteur à tampons, faisceau, ballons =================
# caissons du faisceau (15 degrés vers l'arrière)
C = Lot('Faisceau_caisson')
prof = [(120, HS), (600, HS), (600, 760), (560, 786), (140, 898), (120, 898)]       # (y, z)
for s in (-1, 1): C.add(('tole', .9), [(s*236, y, z) for y, z in prof], [tuple(range(len(prof)))[::s]])
C.add(('tole', .75), [(x, y, z) for y, z in prof[1:5] for x in (-236, 236)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(3)])
for s in (-1, 1):
    for y in (150, 270, 390, 510):
        z1 = 896-(y-140)*.268; C.boite(s*236-3, s*236+3, y-4, y+4, HS, z1, 'fer_noir'); C.rivets([(s*239.5, y, z) for z in np.arange(HS+18, z1-10, 30)], (s, 0, 0), 2.2, 'fonte', True)
    for y, z in ((210, 640), (450, 620)):                                   # tampons de brossage latéraux
        C.boite(s*236-2, s*238, y-34, y+34, z-24, z+24, 'fonte') if s > 0 else C.boite(-238, -234, y-34, y+34, z-24, z+24, 'fonte')
        C.rivets([(s*238, y+a, z+b) for a in (-27, 27) for b in (-17, 17)], (s, 0, 0), 3, 'laiton_mat'); C.cyl((s*238, y-14, z), (s*243, y-14, z), 1.6, 'laiton', 6); C.boite(min(s*238, s*244), max(s*238, s*244), y-16, y+16, z-2, z+2, 'fer_noir')
# fond du corps arrière
C.fin()
# collecteur avant : 16 caissons de 12 cm de chaque côté, un tampon Ø 120 par tube
K = Lot('Collecteur'); N = 11
rondes = {(-1, 3, 6), (-1, 3, 7), (1, 9, 2), (1, 2, 9)}
for s in (-1, 1):
    for i in range(14):
        x = s*(46+i*13.6)
        K.boite(x-6, x+6, 92, 126, 548, 882, 'fonte', '+y')
        for j in range(N):
            z = 566+j*29.4+(i % 2)*9
            if z > 868: continue
            rouge = (s, i, j) in rondes
            if (s, i, j) in ((-1, 8, 2), (1, 5, 6)): K.rev([(5.6, 0), (5.6, .6)], (x, 92, z), F, 'trou', 10); K.rev([(5.9, 0), (5.9, 2.4)], (x, 83, z-13), UZ, 'acier', 8); continue
            K.rev([(5.9, 0), (5.9, 2.4), (4.2, 3.6)], (x, 92, z), F, 'encre_rouge' if rouge else ('fonte' if rnd.random() < .8 else 'acier'), 8, False); K.rev([(1.7, 0), (1.7, 4.8)], (x, 89, z), F, 'acier', 5)
            K.boite(x-5.2, x+5.2, 86.8, 89.4, z-1.3, z+1.3, 'fer_noir', '+y')
            if rnd.random() < .07: K.add(('porcelaine', .4), [(x-1.4, 85.7, z-5), (x+1.4, 85.7, z-5), (x+al(-1, 1), 88, z-al(16, 30))], [(0, 2, 1)])     # coulures de calcaire
for x, z, ss in ((-150, 700, 1), (96, 640, 2), (200, 792, 3)): K.boite(x-17, x+17, 89.4, 93, z-12, z+12, ('tole_rouillee', .6)); K.rivets([(x+a, 89.2, z+b) for a in (-13, 0, 13) for b in (-8, 8)], F, 2.4, 'acier', True)
for x, z, n in ((-64, 852, 4), (186, 600, 3)): [K.boite(x+k*6, x+k*6+1.6, 85.6, 87, z-7, z+7, 'porcelaine') for k in range(n)]; K.boite(x-3, x+n*6, 85.4, 87, z-1, z+1, 'porcelaine')
K.boite(-240, 240, 88, 130, 540, 552, 'fer_noir'); K.boite(-240, 240, 88, 130, 880, 896, 'fer_noir'); K.boite(-240, 240, 92, 128, 896, 904, 'fonte')
K.boite(-8, 8, 92, 126, 548, 882, 'fer_noir')
for s in (-1, 1): K.boite(s*236-6, s*236+6, 86, 128, 540, 896, 'fer_noir'); K.rivets([(x, 88.1, 888) for x in np.arange(s*40-0, s*232, s*24)], F, 2.4, 'laiton_mat')
K.fin()
# tubulures vers les ballons, collecteur arrière et retours
U = Lot('Tubulures')
for s in (-1, 1):
    for x in (s*70, s*170): U.tube(coudes([(x, 110, 900), (x, 110, 960), (x, 130, 1000), (x, 150, 1060)], 30), 10, ('laine_laitier', .7), 8, bouts=True); mc._bride(U, (x, 110, 908), UZ, 10); mc._bride(U, (x, 140, 1030), (0, .45, .9), 10)
    for x in (s*90, s*150): U.tube(coudes([(x, 570, 778), (x, 640, 760), (x, 640, 1000), (x, 610, 1062)], 34), 11, ('laine_laitier', .7), 8, bouts=True); mc._bride(U, (x, 640, 880), UZ, 11)
U.boite(-200, 200, 570, 626, 748, 796, 'fonte'); [U.rev([(7, 0), (7, 4)], (x, 626, 772), UY, 'acier', 7) for x in np.arange(-186, 187, 31)]
U.fin()

# les deux ballons Ø 160 pendus par étriers
BX, BZ, BR = 112., 1134., 78.
def ballon(s):
    x = s*BX; L = Lot('Ballon_'+'gd'[s > 0]); L.rev([(12, -26), (38, -22), (60, -12), (72, 0), (BR, 14), (BR, 560), (72, 574), (60, 586), (38, 596), (12, 600)], (x, 68, BZ), UY, ('tole', .9 if s < 0 else .75), 26, True)
    for y in (84, 214, 344, 474, 610):
        L.rev([(BR-.4, -7), (BR+2.4, -6), (BR+2.4, 6), (BR-.4, 7)], (x, y, BZ), UY, 'fer_noir' if y != 344 else 'tole', 26, False)
        L.rivets([(x+(BR+2.6)*math.cos(a), y, BZ+(BR+2.6)*math.sin(a)) for a in np.linspace(0, 2*math.pi, 26, endpoint=False)], UY if False else (0, -1, 0), 2.0, 'fonte', True) if False else None
        for a in np.linspace(0, 2*math.pi, 20, endpoint=False): n = V3((math.cos(a), 0, math.sin(a))); L.rivets([V3((x, y-3, BZ))+n*(BR+2.6)], n, 2.6, 'fonte', True)
    for y in (200, 600):                                                        # étriers : jamais posés sur la brique
        L.tube([(x+(BR+4)*math.cos(a), y, BZ+(BR+4)*math.sin(a)) for a in np.linspace(math.pi, 2*math.pi, 13)], 3.6, 'acier', 6)
        for q in (-1, 1): L.cyl((x+q*(BR+4), y, BZ), (x+q*(BR+4), y, 1308), 3.4, 'acier', 7); L.boite(x+q*(BR+4)-8, x+q*(BR+4)+8, y-8, y+8, 1300, 1308, 'bronze'); L.boulon((x+q*(BR+4), y, 1308), UZ, 4, 'fer_noir')
    L.fin()
ballon(-1); ballon(1)
tr = Lot('Chevalets_ballons')
for y in (200, 600): tr.boite(-HX-4, HX+4, y-9, y+9, 1308, 1334, 'fer_noir'); tr.boite(-HX-4, HX+4, y-13, y+13, 1334, 1338, 'fer_noir'); tr.rivets([(x, y-9.1, 1321) for x in np.arange(-HX+14, HX, 30)], F, 2.4, 'fonte', True); [tr.boite(s*(HX+6)-10, s*(HX+6)+10, y-9, y+9, 1334, 1368, 'fer_noir') for s in (-1, 1)]
for s in (-1, 1): tr.boite(s*(HX+6)-8, s*(HX+6)+8, 196, 204, 1308, 1368, 'fer_noir'); tr.boite(s*(HX+6)-8, s*(HX+6)+8, 596, 604, 1308, 1368, 'fer_noir')
tr.fin()
# collecteur de vapeur en tête : départ vers la nef à (±110, 180, 1398)
Vp = Lot('Vapeur_tete')
Vp.tube([(-150, 180, 1290), (150, 180, 1290)], 19, ('laine_laitier', .8), 11, bouts=True)
for s in (-1, 1):
    Vp.tube(coudes([(s*110, 180, 1205), (s*110, 180, 1394)], 10), 17, ('laine_laitier', .7), 10); mc._bride(Vp, (s*110, 180, 1214), UZ, 17, n=8); mc._bride(Vp, (s*110, 180, 1394), UZ, 17, n=8)
    Vp.rev([(19.4, -4), (21, -3), (21, 3), (19.4, 4)], (s*60, 180, 1290), UX, 'laiton_mat', 14, False)
mc._bride(Vp, (0, 180, 1290), UX, 19); Vp.fin()
vapeur((128, 180, 1350), (.6, -.4, 1), .35, .1, 1.1, 'vapeur', 1.3)
# manomètre Ø 600 sur la tête du ballon gauche, au bout d'un siphon
mn = Lot('Mano_support'); mn.tube(coudes([(-112, 66, 1088), (-112, 24, 1088), (-112, 24, 1102)], 9), 3, 'cuivre', 7, bouts=True); mn.boite(-134, -90, 24, 58, 1136, 1146, 'fonte'); mn.fin()
cad((-112, 22, 1132), 30, 25, 16.5, 15.6, anim_=(.03, 3.))
# niveaux d'eau à la tête du ballon droit : deux verres, trois robinets d'épreuve
nv = Lot('Niveaux')
for u in (-22, 22):
    x = BX+u
    for z in (1102, 1150): nv.cyl((x, 58, z), (x, 24, z), 3.4, 'laiton', 7); nv.rev([(5, -5), (5, 5)], (x, 24, z), UZ, 'laiton', 8); mc._volant(nv, (x, 24, z), F, 6, 'peinture_noire', 6)
    nv.cyl((x, 24, 1105), (x, 24, 1147), 2.6, 'verre', 8, False); [nv.cyl((x+a, 20, 1105), (x+a, 20, 1147), .5, 'laiton', 5) for a in (-4, 4)]
    nv.cyl((x, 24, 1102), (x, 24, 1054), 1.8, 'cuivre', 6)
for k, z in enumerate((1084, 1096, 1108)): nv.cyl((BX-46, 62, z), (BX-46, 22, z), 2, 'laiton', 6); nv.boite(BX-52, BX-40, 18, 23, z-1.2, z+1.2, 'acier')
nv.boite(BX-44, BX-4, 44, 58, 1070, 1160, 'tole'); nv.boite(BX-30, BX-14, 22, 23, 1124, 1126, 'encre_rouge')
nv.cyl((BX-22, 24, 1054), (BX+22, 24, 1054), 2.2, 'cuivre', 7); nv.cyl((BX, 24, 1054), (BX, 66, 1054), 2.6, 'cuivre', 7)
nv.fin()
for u in (-22, 22):
    o = barre('Colonne_eau', (BX+u, 24, 1110), (BX+u, 24, 1131), 1.7, 'vitre_sale'); anime([o], I4, (BX+u, 24, 1120), UZ, 'glisse', .8, 1.5, .25 if u > 0 else 0., nom='niveau')
ancre('interaction', (BX-46, -30, 560+20), (0, 1, 0), action='robinet_epreuve')
# trou d'homme ovale sur la tête gauche, barrette et un boulon
th = Lot('Trou_homme'); P = [(-112+20*math.cos(a), 1086+14*math.sin(a)) for a in np.linspace(0, 2*math.pi, 16, endpoint=False)]; th.prisme(P, 14, 'fonte', base3((0, 56, 0), UX, F)); th.boite(-136, -88, 38, 44, 1083, 1089, 'acier'); th.boulon((-112, 38, 1086), F, 4, 'fer_noir'); th.fin()
# soupapes : clapet de bronze, levier et contrepoids, deux colonnes d'échappement par la toiture
for s, y, ph in ((-1, 330, 0.), (1, 410, .4)):
    x = s*BX; z = BZ+BR
    S = Lot('Soupape'); S.rev([(16, 0), (16, 8), (9, 12), (9, 34), (15, 38), (15, 46)], (x, y, z-6), UZ, 'bronze', 14); S.rivets([(x+12*math.cos(a), y+12*math.sin(a), z+2.4) for a in np.arange(6)*math.pi/3], UZ, 3, 'acier')
    S.boite(x-3, x+3, y+6, y+12, z+30, z+70, 'fonte'); S.tube(coudes([(x, y-10, z+24), (x, y-70, z+30), (x, y-70, 1360)], 24), 8, 'tole', 9, bouts=True); S.rev([(8, 0), (15, 10), (15, 26), (2, 36)], (x, y-70, 1348), UZ, 'zinc', 12); S.fin()
    lv = Lot('Levier'); lv.barreau((x, y+9, z+66), (x, y-4, z+66), 5, 5, 'acier'); lv.barreau((x, y+9, z+66), (x+s*0, y+120, z+66), 3.4, 6, 'acier'); lv.rev([(12, -8), (13, -5), (13, 5), (12, 8)], (x, y+110, z+55), UZ, 'fonte', 12); lv.cyl((x, y+110, z+60), (x, y+110, z+66), 1.2, 'acier', 5); lv.rev([(2.2, -3), (2.2, 0)], (x, y+115, z+47), UZ, 'fer_noir', 6); lv.cyl((x, y, z+40), (x, y, z+66), 2, 'acier', 6)
    anime(lv.fin(), I4, (x, y+9, z+66), UX, 'bat', 4., .012, ph, nom='levier_soupape')
    ancre('interaction', (x, y, z+60), (0, -1, 0), action='tarer_soupape') if s < 0 else None
vapeur((-BX, 330-70, 1388), (0, -.3, 1), 1.4, .25, 2.2, 'vapeur', .15)
# vanne de prise Ø 250 et son volant sous le collecteur, chaîne de visite
vv = Lot('Vanne_prise'); mc._vanne(vv, (0, 180, 1290), UX, F, 19, 36); vv.fin()

# ================= 6. ÉCONOMISEUR (arrière droit) et carneau =================
E = Lot('Economiseur')
EX0, EX1, EY0, EY1, EZ = -40., 292., 638., 872., 700.
E.boite(EX0, EX1, EY0, EY1, 96, 108, 'fer_noir'); E.boite(EX0-6, EX1+6, EY0-6, EY1+6, EZ-12, EZ, 'fer_noir')
for x in (EX0, EX1):
    for y in (EY0, EY1): E.boite(x-7, x+7, y-7, y+7, 0, EZ, 'fer_noir', '-z'); E.boite(x-14, x+14, y-14, y+14, 0, 8, 'fonte', '-z')
# fonds de tôle : dos et côté gauche
E.boite(EX0, EX1, EY1-5, EY1, 108, EZ-12, ('tole', .9)); E.boite(EX0-1, EX0+4, EY0, EY1, 108, EZ-12, ('tole_rouillee', .7))
for y, z in ((EY1+1, 300), (EY1+1, 520)): E.boite(EX0, EX1, y-2, y+2, z-4, z+4, 'fer_noir'); E.rivets([(x, y+2.5, z) for x in np.arange(EX0+20, EX1, 30)], UY, 2.4, 'fonte', True)
E.boite(EX0, EX1, EY0, EY0+4, 108, EZ-12, ('tole', .7))
# tubes verticaux à l'air sur le flanc droit, derrière des barreaux
for i, y in enumerate(np.linspace(EY0+20, EY1-20, 9)):
    E.cyl((EX1-24, y, 108), (EX1-24, y, EZ-12), 6.4, ('fonte', .6), 8, False); E.cyl((EX1-52, y+8, 108), (EX1-52, y+8, EZ-12), 6.4, ('fonte', .9), 8, False)
for y in (EY0+2, EY1-2): E.boite(EX1-8, EX1+2, y-3, y+3, 108, EZ-12, 'fer_noir')
for z in (110, 400, EZ-16): E.boite(EX1-6, EX1+4, EY0, EY1, z-6, z+6, 'fonte')
# trémie à suie en pied et porte de ramonage
for s0, s1 in ((0, 1),):
    Vv = [(EX0, EY0, 96), (EX1, EY0, 96), (EX1, EY1, 96), (EX0, EY1, 96), (70, 700, 30), (170, 700, 30), (170, 800, 30), (70, 800, 30)]; E.add(('tole', .9), Vv, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); E.boite(74, 166, 704, 796, 24, 32, 'fonte'); E.boite(90, 150, 794, 806, 40, 72, 'fonte'); E.rev([(2, 0), (2, 24)], (120, 806, 56), UY, 'laiton', 6)
E.col(EX0, EX1+6, EY0, EY1+6, 0, EZ); E.fin()
depot(EX0+20, EX1+10, 815, 880, 0, 10, 'cendre', 7)
# chaînes et poulies des grattoirs : la moitié monte quand l'autre descend
for k, y in enumerate((EY0+50, EY0+116, EY0+182, EY0+232)):
    C = Lot('Grattoir'); x = EX1+10; C.cyl((x, y, 140), (x, y, 780), .9, 'acier', 5)
    for z in np.arange(150, 700, 50): C.rev([(2.6, -.8), (2.6, .8)], (x, y, z), UX, 'fonte', 6, False)
    z = 300 if k % 2 else 470; C.boite(x-8, x+8, y-12, y+12, z-7, z+7, 'fonte'); C.boite(EX1-10, x, y-3, y+3, z-2, z+2, 'acier')
    anime(C.fin(), I4, (x, y, 400), UZ, 'glisse', .03, 28., .5*(k % 2), nom='grattoir')
A = Lot('Arbre_grattoirs'); A.cyl((EX1+10, EY0+30, 784), (EX1+10, EY1-10, 784), 3.4, 'acier_poli', 8)
for y in (EY0+50, EY0+116, EY0+182, EY0+232): A.rev([(17, -2.4), (17, 2.4)], (EX1+10, y, 784), UY, 'bronze', 14); A.rev([(19, -1), (19, 1)], (EX1+10, y, 784), UY, 'bronze', 12, False)
mc._jante(A, V3((EX1+10, EY1-4, 784)), UY, 26, 6, 4, 'fonte', 20); mc._rayons(A, V3((EX1+10, EY1-4, 784)), UY, 3, 24, 5, 4, 3, 'peinture_rouge')
anime(A.fin(), I4, (EX1+10, 700, 784), F, 'tourne', .03, nom='arbre_grattoirs')
P = Lot('Paliers_grattoirs')
for y in (EY0+22, EY1-20): P.boite(EX1-14, EX1+16, y-7, y+7, EZ-2, 778, 'fonte'); P.rev([(8, -8), (8, 8)], (EX1+10, y, 784), UY, 'bronze', 10)
P.fin()
# carneau du faisceau vers l'économiseur, descente vers le carneau du sol
Cn = Lot('Carneau'); Cn.boite(20, 260, 614, 660, 580, 700, ('tole', .9)); Cn.boite(20, 260, 614, 660, 560, 580, 'fer_noir'); Cn.rivets([(x, 613.6, z) for x in np.arange(34, 256, 22) for z in (570, 694)], (0, -1, 0), 2.2, 'fonte', True)
Cn.tube(coudes([(130, 730, EZ), (130, 730, 752), (130, 840, 752), (130, 840, 0)], 36), 28, ('tole_rouillee', .9), 12); Cn.fin()
Cn = Lot('Carneau_brides'); [mc._bride(Cn, (130, 840, z), UZ, 28, n=10) for z in (260, 520)]; Cn.boite(100, 160, 808, 872, 0, 14, 'brique'); Cn.fin()

# ================= 7. PASSERELLE DE BROSSAGE, ÉCHELLE =================
caillebotis(-HX+4, HX-4, -34, 88, HS+14, 7)
g = Lot('Passerelle_fers')
for x in (-HX+10, -106, 118, HX-10): g.barreau((x, -34, HS+9), (x, 4, HS+9), 7, 8, 'fer_noir'); g.barreau((x, -30, HS+4), (x, -12, HS-44), 6, 6, 'fer_noir', UX)
g.boite(-HX+4, -130, -36, -32, HS+6, HS+14, 'fer_noir'); g.boite(-HX+4, HX-4, -36, -32, HS+4, HS+12, 'fer_noir'); g.fin()
garde_corps([(-HX+6, -32, HS+14), (232, -32, HS+14)], 108, 92)
garde_corps([(-HX+6, -32, HS+14), (-HX+6, 80, HS+14)], 108, 112); garde_corps([(HX-6, 26, HS+14), (HX-6, 80, HS+14)], 108, 60)
echelle(AV, 262, 0, HS+14, 44, 24, crinoline=False)
caillebotis(198, HX+2, 96, 560, 1072, 8)
g = Lot('Plateforme_ballon')
for y in (100, 330, 556): g.boite(196, HX+10, y-4, y+4, 1058, 1069, 'fer_noir'); g.barreau((HX+4, y, 990), (232, y, 1062), 6, 6, 'fer_noir', UY)
g.boite(194, 200, 96, 560, 1060, 1072, 'fer_noir'); g.fin()
garde_corps([(200, 96, 1072), (200, 560, 1072)], 96, 120)
garde_corps([(HX-8, 160, 1072), (HX-8, 560, 1072)], 96, 120)
echelle(pan((0, 140, 0), (0, -1, 0)), 268, HS+14, 1072, 40, 24, crinoline=False)
ancre('chemin', (262, 26, HS+14), (0, 0, 1), id='passerelle_d', liens='passerelle_g'); ancre('chemin', (-200, 26, HS+14), (0, 0, 1), id='passerelle_g', liens='passerelle_d')
ancre('interaction', (-120, -10, HS+100), (0, 1, 0), action='brosser_tubes')
# clé à tête carrée et tampons posés à terre par le brosseur
cl = Lot('Cle_tampons'); cl.boite(180, 232, 18, 22, HS+13, HS+17, 'acier'); cl.boite(174, 184, 15, 25, HS+13, HS+19, 'acier')
for x, y in ((150, 30), (158, 48), (200, 52), (-190, 46)): cl.rev([(6, 0), (6, 3), (4, 4)], (x, y, HS+13), UZ, 'fonte', 8); cl.rev([(1.7, 0), (1.7, 3)], (x, y, HS+18), UZ, 'acier', 5)
cl.fin()

# ================= 8. FAÇADE À HAUTEUR D'OEIL, FLANCS =================
# numéro de façade (le jeu pose le texte), consignes
def plaque_(x, z, l, h, y=-11.5, mat='email_bleu'):
    L = Lot('Cadre_plaque'); L.boite(x-l/2-3, x+l/2+3, y, 2, z-h/2-3, z+h/2+3, 'fonte'); L.boite(x-l/2, x+l/2, y-1, y, z-h/2, z+h/2, mat); L.rivets([(x+a*(l/2+1), y-1, z+b*(h/2+1)) for a in (-1, 1) for b in (-1, 1)], F, 1.6, 'laiton'); L.fin()
plaque_(94, 172, 42, 34); panneau('numero_1', (94, -13.2, 172), (0, -1, 0), 40)
affiche(AV, -62, 262, 'cons_tete_chaude', 46, y=-2) if False else None
affiche(AV, 96, 112, 'cons_braise_seuil', 34)
affiche(AV, 90, 384, 'cons_soupape', 56)
affiche(AV, 222, 414, 'cons_controle', 70)
# pelle, ringard et racloir aux crochets, à droite de la porte ouverte
pl = Lot('Pelle'); pl.cyl((232, -13, 46), (232, -10, 168), 2, 'acier', 7); pl.boite(226, 238, -15, -8, 168, 172, 'fer_noir'); pl.prisme([(-14, 0), (14, 0), (17, 30), (-17, 30)], 2, 'acier', base3((232, -15, 14), UX, F)); pl.boite(215, 249, -17, -14, 12, 16, 'acier'); pl.fin()
rg = Lot('Ringards');
for k, (x, z0) in enumerate(((268, 20), (280, 44))):
    rg.cyl((x, -10, z0), (x, -10, 222), 1.5, 'fer_noir', 6); rg.tube([(x, -10, 222), (x, -12, 232), (x-6, -12, 232)], 1.5, 'fer_noir', 5); rg.boite(x-6, x+1, -12, -8, z0-4, z0, 'fer_noir')
for z in (120, 205): rg.boite(260, 288, -9, 4, z-3, z+3, 'fonte', '+y')
rg.boite(254, 290, -14, 4, 226, 232, 'fonte', '+y'); rg.fin()
# seau d'eau et bidon de graisse près du train
sx = Lot('Seau')
sx.rev([(14, 0), (17, 30), (18, 31), (15.4, 31), (13, 3)], (-108, -34, 0), UZ, 'fer_blanc', 14); sx.rev([(15, 0), (15, .4)], (-108, -34, 26), UZ, ('verre', .5), 14); sx.tube([(-126, -34, 30), (-122, -36, 46), (-108, -36, 52), (-94, -36, 46), (-90, -34, 30)], .8, 'acier', 4)
sx.rev([(7, 0), (7.6, 12), (5, 20), (2.4, 24)], (-93, -38, 0), UZ, 'laiton_mat', 10); sx.tube([(-93, -38, 24), (-81, -44, 32)], .9, 'laiton', 5); sx.fin()
# compteur de vapeur, robinet de purge au pied, bec qui fume
compteur(AV, -56, 306, .62, graine=3)
pg = Lot('Purge'); pg.tube(coudes([(284, 2, 300), (284, -18, 300), (284, -18, 34), (284, -30, 30)], 10), 4.4, 'cuivre', 8, bouts=True); mc._vanne(pg, (284, -18, 248), UZ, F, 4.4, 9); pg.boite(276, 292, -24, -10, 70, 100, 'fonte'); pg.fin()
vapeur((284, -34, 28), (0, -.8, -.2), .45, .07, .9, 'vapeur', .5)
# tuyauterie d'alimentation de la façade gauche haut : eau à la pompe
tu = Lot('Alimentation'); tu.tube(coudes([(-276, 4, 540), (-276, -20, 540), (-276, -20, 470), (-190, -20, 470), (-190, -20, 366), (-190, 0, 366)], 14), 6.6, ('laine_laitier', .8), 9, bouts=True); mc._bride(tu, (-276, -20, 505), UZ, 6.6); mc._bride(tu, (-224, -20, 470), UX, 6.6); mc._vanne(tu, (-190, -20, 420), UZ, F, 6.6, 14)
for x, z in ((-250, 470), (-190, 390)): tu.boite(x-3, x+3, -18, 2, z-3, z+3, 'fer_noir', '+y')
tu.fin()
# regard de voûte vitré (-230, 330) : on voit le feu
rv = Lot('Regard'); rv.boite(-256, -204, -7.6, 2, 322, 368, 'fonte', '+y'); rv.boite(-247, -213, -7, -5.4, 331, 359, ('braise', .5)); rv.boite(-249, -211, -8.4, -7, 329, 361, 'verre_ambre'); [rv.boite(x-1, x+1, -9.6, -8.2, 329, 361, 'fer_noir') for x in (-238, -222)]; rv.rivets([(x, -7.8, z) for x in (-252, -208) for z in (326, 364)], F, 2.4, 'laiton'); rv.fin()
# lanterne sourde sur la façade
appl = Lot('Hublot_lampe'); appl.boite(-134, -112, -14, 2, 312, 334, 'fonte', '+y'); appl.rev([(9, 0), (9, 5), (7, 11)], (-123, -13, 323), F, 'verre_ambre', 12); [appl.tube([(-123+10*math.cos(a), -13, 323+10*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)], .7, 'fer_noir', 4)]; appl.cyl((-133, -20, 323), (-113, -20, 323), .7, 'fer_noir', 4); appl.cyl((-123, -20, 313), (-123, -20, 333), .7, 'fer_noir', 4); appl.fin()
ap = Lot('Lampe_porte'); ap.boite(-6, 6, -9, 0, 210, 222, 'fonte'); ap.tube(coudes([(0, -8, 218), (0, -26, 218), (0, -26, 208)], 5), 1.4, 'laiton', 6); ap.cyl((-3, -26, 212), (3, -26, 212), .6, 'laiton', 5); ap.cyl((0, -26, 206), (0, -26, 214), 1.2, 'laiton', 6); ap.rev([(3, 0), (11, -9), (11.6, -9.6), (2, 2)], (0, -26, 213), UZ, 'peinture_verte', 14, False); ap.rev([(2.6, 0), (3, -7), (.2, -9)], (0, -26, 210), UZ, ('lampe', 1.), 8); ap.fin()
lampe((0, -32, 204), 45, (1., .62, .28), 4, d=(0, .25, -1), angle=140, groupe='atelier')
lampe((-123, -28, 323), 60, (1., .66, .3), 6, groupe='atelier')
# ---- flancs : portes de visite, purges, compteur, réparations
for s in (-1, 1):
    Mf = pan((s*HX, 310, 0), (s, 0, 0)); yl = lambda y: (y-310)*s
    L = Lot('Regards_flancs', Mf); x = yl(175); L.boite(x-26, x+26, -4, 2, 186, 257, 'fonte', '+y'); L.boite(x-19, x+19, -6, -4, 196, 246, 'fonte'); L.boite(x-21, x-13, -8, -5, 212, 220, 'laiton'); L.cyl((x+22, -6, 200), (x+22, -6, 244), 1.6, 'acier', 6); L.rivets([(x+a, -4.6, z) for a in (-22, 22) for z in (192, 251)], F, 2.8, 'acier')
    L.boite(x-16, x+16, -6, -2, 254, 266, 'laiton_mat'); x = yl(455); L.rev([(23, 0), (23, 5), (19, 7)], (x, 1, 320), F, 'fonte', 16); L.rev([(16, 0), (16, 7)], (x, 0, 320), F, 'fonte', 16); L.boite(x-3, x+3, -10, -6, 306, 334, 'acier'); [L.boulon((x+19*math.cos(a), -5, 320+19*math.sin(a)), F, 2, 'fer_noir') for a in np.arange(6)*math.pi/3]
    rapiecage(Mf, yl(350), 140, 70, 52, 'tole_rouillee', 3 if s > 0 else 5); rapiecage(Mf, yl(90), 392, 46, 66, 'tole', 7)
    L.fin()
    # conduite de vidange le long du flanc, vanne à hauteur de main
    d = Lot('Vidange'); X = s*(HX+16); d.tube(coudes([(s*(HX-6), 560, 488), (X, 560, 488), (X, 560, 120), (X, 330, 120), (X, 330, 0)], 18), 8, ('tole_rouillee', .8), 9, bouts=True); mc._bride(d, (X, 560, 300), UZ, 8); mc._vanne(d, (X, 440, 120), UY, (0, 0, 1), 8, 15)
    for y, z in ((560, 420), (560, 200)): d.boite(*sorted((s*HX, X)), y-4, y+4, z-4, z+4, 'fer_noir')
    d.fin()
    ancre('interaction', (s*(HX+52), 440, 120), (-s, 0, 0), action='purger') if s > 0 else None
compteur(pan((HX, 310, 0), (1, 0, 0)), 40, 150, .4, graine=5); compteur(pan((-HX, 310, 0), (-1, 0, 0)), -50, 168, .7, genre='courant', graine=8)
vapeur((-(HX+24), 330, 10), (-.5, -.2, 1), .4, .08, .5, 'vapeur', .25)
# barreaux de rechange sur leur râtelier : un neuf gris clair au milieu des violacés
for s in (-1, 1):
    Mf = pan((s*HX, 310, 0), (s, 0, 0)); yl = lambda y: (y-310)*s; Rk = Lot('Ratelier', Mf)
    x = yl(245 if s < 0 else 250)
    for z in (96, 190): Rk.boite(x-52, x+52, -18, 2, z-3, z+3, 'fer_noir', '+y'); Rk.boite(x-52, x-46, -18, -14, z-3, z+12, 'fer_noir'); Rk.boite(x+46, x+52, -18, -14, z-3, z+12, 'fer_noir')
    if s < 0:
        for k in range(6):
            u = x-40+k*16; Rk.boite(u-4, u+4, -14, -6, 99, 99+al(52, 62), ('acier', .1) if k == 3 else ('fonte', .9)); Rk.boite(u-7, u+7, -15, -5, 99, 108, ('fonte', .8))
        Rk.boite(x-30, x+30, -7, -5, 120, 122, 'porcelaine')
    else:
        for k in range(4): u = x-36+k*24; Rk.rev([(9, 0), (9, 2), (5.6, 16), (2, 18)], (u, -10, 193), UZ, 'fonte', 10); Rk.boite(u-1.2, u+1.2, -11.2, -8.8, 210, 224, 'acier')
        for z in (120, 134): Rk.cyl((x-58, -12, z), (x+58, -12, z), 1.4, 'acier', 6); Rk.boite(x-48, x-44, -13, 2, z-2, z+2, 'fer_noir', '+y'); Rk.boite(x+44, x+48, -13, 2, z-2, z+2, 'fer_noir', '+y')
    Rk.fin()
# flancs : conduite de soufflage des tubes, à lyre de dilatation, sur ferrures
for s in (-1, 1):
    X = s*(HX+13); d = Lot('Soufflage'); zc = 392 if s < 0 else 428
    d.tube(coudes([(s*(HX-6), 60, zc), (X, 60, zc), (X, 250, zc), (X, 250, zc+52), (X, 330, zc+52), (X, 330, zc), (X, 520, zc), (s*(HX-6), 520, zc)], 14), 6.6, ('laine_laitier', .85), 9, bouts=True)
    for y in (100, 215, 370, 480): d.boite(*sorted((s*HX, X)), y-3, y+3, zc-12, zc-7, 'fer_noir'); d.rev([(7.6, -4), (7.6, 4)], (X, y, zc), UY, 'fer_noir', 9, False); d.boite(X-2, X+2, y-2.6, y+2.6, zc-10, zc-6, 'fer_noir')
    for y in (150, 440): mc._bride(d, (X, y, zc), UY, 6.6)
    mc._vanne(d, (X, 410, zc), UY, (0, 0, 1), 6.6, 12); d.fin()
    vapeur((X+s*6, 252, zc+24), (s, 0, .5), .3, .05, .8, 'vapeur', .7) if s > 0 else None
# dos : trappe à mâchefer (on décolle au ringard), mâchefer tiré, échelle de crampons, portes de l'économiseur
Bk = pan((0, 620, 0), (0, 1, 0)); Ar = Lot('Arriere', Bk)                          # x local = -X
x = 160                                                    # soit X = -160
Ar.boite(x-58, x+58, -5, 2, 24, 112, 'fonte', '+y'); Ar.boite(x-46, x+46, -8, -5, 34, 100, 'fonte'); Ar.boite(x-42, x+42, -9, -8, 40, 44, ('braise', .5)); [Ar.boite(x+a-3, x+a+3, -12, -8, 34, 100, 'fer_noir') for a in (-30, 30)]
Ar.cyl((x-8, -12, 66), (x+8, -12, 66), 2.4, 'laiton', 7); Ar.boite(x-10, x-6, -13, -8, 62, 70, 'fer_noir'); Ar.boite(x+6, x+10, -13, -8, 62, 70, 'fer_noir'); Ar.rivets([(x+a, -5.4, z) for a in (-52, 52) for z in (30, 68, 106)], F, 3, 'acier')
Ar.boite(x-64, x+64, -14, 0, 114, 122, 'tole_rouillee')
for z in range(150, 520, 34): Ar.boite(x+92, x+124, -13, -10, z, z+3, 'acier'); Ar.boite(x+92, x+96, -12, 2, z, z+3, 'fer_noir'); Ar.boite(x+120, x+124, -12, 2, z, z+3, 'fer_noir')
for x2, z in ((60, 300), (200, 330)): Ar.boite(x2-30, x2+30, -5, 2, z-34, z+34, 'fonte', '+y'); Ar.boite(x2-23, x2+23, -7, -5, z-27, z+27, 'fonte'); Ar.rivets([(x2+a, -5.4, z+b) for a in (-27, 27) for b in (-30, 30)], F, 3, 'laiton_mat'); Ar.cyl((x2-6, -10, z), (x2+6, -10, z), 1.6, 'acier', 6); Ar.boite(x2-7, x2-5, -10, -6, z-2, z+2, 'fer_noir'); Ar.boite(x2+5, x2+7, -10, -6, z-2, z+2, 'fer_noir')
Ar.tube(coudes([(-10, 2, 470), (-10, -18, 470), (-10, -18, 60), (-10, 2, 60)], 14), 6, ('tole_rouillee', .8), 9, bouts=True); mc._vanne(Ar, (-10, -18, 150), UZ, F, 6, 13); mc._bride(Ar, (-10, -18, 300), UZ, 6)
Ar.fin()
depot(-230, -90, 612, 690, 0, 26, 'cendre', 11)
m = Lot('Machefer')
for k in range(26):
    c = V3((al(-220, -100), al(632, 690), al(6, 20))); q = al(5, 13); P = [c+V3((q*math.cos(a)*al(.6, 1), q*math.sin(a)*al(.6, 1), -5)) for a in np.arange(5)*2*math.pi/5]+[c+V3((al(-3, 3), al(-3, 3), q*al(.5, 1)))]
    m.add(('charbon', 1.) if k % 3 else ('cendre', 1.), P, [(i, (i+1) % 5, 5) for i in range(5)])
m.fin()
ancre('interaction', (-160, 690, 80), (0, -1, 0), action='decoller_machefer')
Ec = Lot('Portes_economiseur')
for z, x2 in ((200, 60), (430, 180), (560, 40)):
    Ec.boite(x2-32, x2+32, EY1-2, EY1+3, z-28, z+28, 'fonte'); Ec.rivets([(x2+a, EY1+3.2, z+b) for a in (-26, 26) for b in (-22, 22)], UY, 3, 'laiton_mat'); Ec.cyl((x2-7, EY1+7, z), (x2+7, EY1+7, z), 1.8, 'acier', 6); [Ec.boite(x2+a-1, x2+a+1, EY1+2, EY1+7, z-2, z+2, 'fer_noir') for a in (-6, 6)]; [Ec.boite(x2-36, x2-30, EY1+2, EY1+5, z+b-3, z+b+3, 'fer_noir') for b in (-18, 18)]
for x2, z, w, h in ((230, 280, 48, 70), (120, 620, 80, 40)): Ec.boite(x2-w/2, x2+w/2, EY1-1, EY1+2, z-h/2, z+h/2, ('tole_rouillee', .7)); Ec.rivets([(x2+a*(w/2-5), EY1+2.2, z+b*(h/2-5)) for a in (-1, 1) for b in (-1, 1)], UY, 3, 'acier')
Ec.tube(coudes([(EX0+18, EY1-2, 650), (EX0+18, EY1+16, 650), (EX0+18, EY1+16, 40), (EX0+18, EY1-2, 40)], 12), 5, 'cuivre', 8, bouts=True); Ec.fin()
# ================= 8 bis. COURONNEMENT, RÉPÉTITEURS, VOLUMES ARRIÈRE =================
# fronton en arc : ferme de tête à la façade, elle porte le répétiteur de pression et les trois sifflets
# tête de ferme en avant des poulies de grille de la nef (x = +/-150, y de 40 à 100, z 1425 à 1485)
Cr = Lot('Fronton'); zarc = lambda x: 1384+82*(1-(x/(HX+6))**2)
xs = np.linspace(-(HX+6), HX+6, 25)
for a, b in zip(xs[:-1], xs[1:]): Cr.barreau((a, 24, zarc(a)), (b, 24, zarc(b)), 16, 9, 'fer_noir', UY)
for x in (-228, -152, -76, 76, 152, 228):
    Cr.barreau((x, 24, 1381), (x, 24, zarc(x)), 7, 7, 'fer_noir', UY); Cr.rivets([(x, 16.6, zarc(x))], F, 3.4, 'fonte')
for a, b in ((-228, -152), (-152, -76), (76, 152), (152, 228)): q = (a, b) if a > 0 else (b, a); Cr.cyl((q[0], 24, 1384), (q[1], 24, zarc(q[1])), 2.4, 'fer_noir', 5, False)
Cr.boite(-HX-6, HX+6, 16, 32, 1376, 1386, 'fer_noir'); Cr.boite(-48, 48, 20, 32, 1380, 1464, 'fonte'); Cr.rivets([(x, 19.6, z) for x in (-42, 42) for z in (1388, 1456)], F, 3.4, 'laiton')
for s in (-1, 1): Cr.rev([(9, 0), (9, 5), (4, 8), (3, 22), (7, 25), (1, 36)], (s*(HX+6), 24, 1382), UZ, 'laiton', 10)
# trois sifflets de tailles différentes, un tuyau de prise qui les nourrit
Cr.cyl((-42, 30, 1463), (42, 30, 1463), 4, 'cuivre', 8)
for x, h, r in ((-26, 24, 5.5), (0, 32, 7.5), (27, 18, 4.5)):
    Cr.rev([(2.4, 0), (2.4, 5), (r, 7), (r*.4, 9), (r*.95, 11), (r*.95, h-3), (r*.5, h), (1, h+1)], (x, 30, 1462), UZ, 'laiton', 12); Cr.cyl((x-r, 30, 1470), (x-r-6, 30, 1463), .8, 'acier', 4)
Cr.tube(coudes([(56, 180, 1290), (56, 180, 1362), (56, 30, 1362), (56, 30, 1463), (38, 30, 1463)], 9), 3.4, 'cuivre', 7, bouts=True); Cr.fin()
cad((0, 20.5, 1422), 37, 25, 16.5, 15.6, anim_=(.03, 3.))
vapeur((0, 30, 1494), (0, -.3, 1), .5, .08, .7, 'vapeur', .3)
# répétiteur à hauteur d'oeil, sur le poteau entre les portes : un capillaire le relie au collecteur
rp = Lot('Repetiteur'); rp.boite(-117, -95, -15, -12, 158, 212, 'fonte'); rp.rivets([(x, -15.4, z) for x in (-113, -99) for z in (162, 208)], F, 1.8, 'laiton')
rp.tube(coudes([(-106, -17, 208), (-106, -17, 505), (-106, -17, 620), (-106, 94, 620)], 12), 1.7, 'cuivre', 6, bouts=True)
for z in (290, 380, 470): rp.boite(-109.5, -102.5, -19, -12, z-2, z+2, 'laiton')
mc._volant(rp, (-106, -17, 252), F, 6, 'peinture_noire', 6); rp.fin()
cad((-106, -14.5, 185), 22, 25, 16.5, 15.6, anim_=(.03, 3.))
# colonne de détente debout sur l'économiseur, et sa cheminée de décharge : le dos descend en gradins
co = Lot('Colonne_detente'); cx, cy = 222., 768.
co.rev([(56, 0), (56, 8), (46, 12), (46, 300), (50, 302), (50, 312), (42, 330), (24, 350), (8, 360), (8, 374), (13, 378), (2, 388)], (cx, cy, EZ-2), UZ, ('tole', .8), 20)
for z in (740, 830, 920): co.rev([(45.8, -5), (49, -4), (49, 4), (45.8, 5)], (cx, cy, z), UZ, 'fer_noir', 20, False); co.rivets([V3((cx+49.4*math.cos(a), cy+49.4*math.sin(a), z)) for a in (0, .5, 1.0, 1.5, 2.0, -.5)], (1, 1, 0), 2.6, 'fonte')
co.tube(coudes([(cx, cy, 960), (cx-100, cy, 990), (cx-100, 650, 990), (cx-100, 600, 900)], 26), 12, ('laine_laitier', .75), 8, bouts=True); mc._bride(co, (cx-100, 690, 990), UY, 12)
co.cyl((cx+52, cy-10, 760), (cx+52, cy-10, 940), 2.4, 'verre', 8, False); [co.boite(cx+42, cx+55, cy-13, cy-7, z-3, z+3, 'laiton') for z in (760, 940)]
co.fin()
ch = Lot('Cheminee_econo'); hx, hy = 16., 786.
ch.rev([(38, 0), (38, 10), (27, 24), (27, 420), (31, 424), (31, 436), (23, 440), (23, 520), (30, 524), (30, 530), (21, 534)], (hx, hy, EZ-2), UZ, ('tole_rouillee', .85), 16)
for z in (820, 960, 1100): ch.rev([(26.8, -4), (29.6, -3), (29.6, 3), (26.8, 4)], (hx, hy, z), UZ, 'fer_noir', 16, False)
ch.rev([(3, 0), (40, 8), (38, 14), (4, 34)], (hx, hy, 1240), UZ, 'zinc', 16); [ch.cyl((hx+20*math.cos(a), hy+20*math.sin(a), 1228), (hx+28*math.cos(a), hy+28*math.sin(a), 1251), 1.4, 'fer_noir', 4) for a in np.arange(4)*math.pi/2]
for a in (0.3, 2.84): ch.cyl((hx+28*math.cos(a), hy, 1100), (hx+200*math.cos(a), 660, 704), 1., 'acier', 4, False)
ch.fin()
vapeur((hx, hy, 1262), (0, 0, 1), .5, .16, 1.2, 'fumee', 1.5)
# épingles de l'économiseur : au dos, les coudes de retour des tubes d'eau, dans leurs cadres
ep = Lot('Epingles')
for x0, x1, z0, n in ((92, 176, 262, 5), (196, 284, 470, 7), (-4, 100, 330, 6)):
    zz = z0+n*26
    for q in (x0-13, x1+13): ep.boite(q-3, q+3, EY1-2, EY1+4, z0-10, zz+2, 'fer_noir')
    for k in range(n):
        z = z0+k*26
        for q, s in ((x0, -1), (x1, 1)): ep.tube([(q+s*9*math.sin(t), EY1+3.6, z+9-9*math.cos(t)) for t in np.linspace(0, math.pi, 8)], 4.6, ('fonte', .65), 7, bouts=True)
        for dz in (0, 18): ep.cyl((x0, EY1+1, z+dz), (x1, EY1+1, z+dz), 4.6, ('fonte', .8), 7); [ep.rev([(6, -2), (6, 2)], (q, EY1+1.6, z+dz), UX, 'laiton_mat' if (k, dz) == (2, 0) else 'acier', 7) for q in (x0+6, x1-6)]
# cornières de la trémie à suie
for a, b in (((EX0, EY0, 96), (70, 700, 30)), ((EX1, EY0, 96), (170, 700, 30)), ((EX1, EY1, 96), (170, 800, 30)), ((EX0, EY1, 96), (70, 800, 30))): ep.cyl(a, b, 3.4, 'fer_noir', 6)
ep.fin()
# flancs : arcs de décharge en brique sur sommiers de pierre, portes de visite à nervures et mica
for s in (-1, 1):
    Mf = pan((s*HX, 310, 0), (s, 0, 0)); yl = lambda y: (y-310)*s; Ac = Lot('Arcs_flanc', Mf)
    for yc, demi in ((140, 112), (412, 116)):
        x = yl(yc); R_ = (demi**2+74**2)/(2*74.); a0 = math.asin(demi/R_); zc = 352+74-R_
        T_ = np.linspace(-a0, a0, 18)
        for k in range(17):
            A_ = (x+R_*math.sin(T_[k]), -3.5, zc+R_*math.cos(T_[k])); B_ = (x+R_*math.sin(T_[k+1]-.006), -3.5, zc+R_*math.cos(T_[k+1]-.006))
            Ac.barreau(A_, B_, 34 if k == 8 else 26, 11 if k == 8 else 8, 'pierre' if k == 8 else ('refractaire' if k % 2 else 'brique'), (0, -1, 0))
        for q in (-1, 1): Ac.boite(x+q*demi-17, x+q*demi+17, -11, 2, 328, 356, 'pierre'); Ac.boite(x+q*demi-10, x+q*demi+10, -8, 2, 306, 328, 'pierre')
    x = yl(455); Ac.rev([(46, 0), (46, 3), (40, 4)], (x, 1.5, 320), F, ('fonte', .7), 20)
    for a in np.arange(8)*math.pi/4+.4: Ac.barreau((x+16*math.cos(a), -4, 320+16*math.sin(a)), (x+43*math.cos(a), -4, 320+43*math.sin(a)), 5, 5, 'fonte', (0, -1, 0)); Ac.boulon((x+41*math.cos(a+.39), -3, 320+41*math.sin(a+.39)), F, 2.4, 'acier')
    Ac.rev([(8, 0), (8, 5)], (x, -7, 320), F, 'laiton', 12); Ac.rev([(5.4, 0), (5.4, 6)], (x, -7, 320), F, ('braise', .8), 12); Ac.fin()
# ================= 9. POSTES ET COLLISIONS =================
for x, k in ((0, 'axe'), (XD, 'droite')):
    ancre('poste', (x, -128, 0), (0, 1, 0), metier='chauffeur'); ancre('interaction', (x, -38, 112), (0, -1, 0), action='enfourner', porte=k)
cb = Lot('Collisions'); cb.col(-HX-8, HX+8, -12, 0, 0, 24); cb.col(-104, 104, -58, 0, 224, 346); cb.col(-HX, HX, -36, 0, HS+2, HS+14); cb.col(228, 290, -22, 0, 0, 236); cb.col(-126, -90, -56, -20, 0, 32); cb.col(-118, -84, -30, 0, 156, 214)
for s in (-1, 1): cb.col(*sorted((s*(HX+2), s*(HX+32))), 320, 572, 0, 150)
cb.fin()
exporter(dict(titre='Chaudière multitubulaire de la nef II', resume='Une des dix chaudières : grille à chaîne, trémie, train de la grille, collecteur à tampons et deux ballons', fiche='docs/energie/chaudiere-mere/corps-de-chauffe.md'), taille=(620, 900, 1400),
         tolerer=('Graduation', 'Colonne_eau', 'Compteur_email_blanc', 'Compteur_laiton'))
