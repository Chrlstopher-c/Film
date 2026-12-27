"""Presse à paquets du quai de la Grise (VIL-INT-PRESSE). Origine au sol sous l'axe du vérin ; -Y vers la rue, -X vers la grue de l'est (trémie), +X vers le pont et l'Artère (vapeur, plateau).
Place : quartier.json (11, 53), tournée de 180° : le rail de grue du quai (y local = +130, champignon à z = 11,6) vient buter sous les selles du multiplicateur, tampons à z = 67,6.
Trois corps : la trémie penchée à gauche ; le bâti (deux colonnes Ø 28 en diagonale autour de l'axe, traverse en ventre, vérin debout) ; à droite le condenseur et l'auvent du plateau.
Cinq réponses : Veine (colonne montante de droite, vanne à volant, soupape) -> vapeur Ø 56 couché -> huile Ø 12,5 à 180 bar -> tuyaux d'acier cintrés -> came et tiroirs -> trois parois ;
rejet : échappement au condenseur à ailettes, buée au presse-étoupe, condensats au pied ; entretien : le presseur (leviers de secours, pompe à bras, graisseurs, lampe à dégeler)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('presse_a_paquets', 'structure')
rg = np.random.default_rng(417)
pi, cos, sin = math.pi, math.cos, math.sin
ZF = 80.                                             # fond de chambre (dessus du sommier)
ZC = 146.                                            # dessus de chambre
CG, CD = V3((-64, 58, 0)), V3((64, -58, 0))          # colonnes
ANG = math.atan2(CD.y-CG.y, CD.x-CG.x); DEMI = (CD-CG).length/2; RZ = Matrix.Rotation(ANG, 4, 'Z')

def carre(L, p, c, h, mat='fer_noir', a=0.):
    """écrou carré de côté c, hauteur h, posé en p"""
    L.boite(-c/2, c/2, -c/2, c/2, 0, h, mat, T=Matrix.Translation(V3(p))@Matrix.Rotation(a, 4, 'Z'))
def glace(L, p, h, r=1.8):
    """stalactite : âme blanche et gaine de verre"""
    x, y, z = p; L.cyl((x, y, z+1), (x+rg.uniform(-1, 1), y, z-h), r, 'verre', 5, False, .15); L.cyl((x, y, z+.5), (x, y, z-h*.55), r*.45, 'porcelaine', 4, False, .1)
def glacons(L, a, b, n, hmax=20):
    a, b = V3(a), V3(b)
    for i in range(n): glace(L, a.lerp(b, (i+rg.uniform(.1, .9))/n), rg.uniform(5, hmax), rg.uniform(.9, 2.3))
def ligne(nom, pts, r=2.6, mat='acier', coude=9, ecrous=()):
    """tuyau d'acier cintré, raccords à écrous de laiton"""
    T = coudes([V3(p) for p in pts], coude); o = tuyau(nom, T, r, mat, lisse=False)
    L = Lot('Raccords')
    for p, q in ((pts[0], pts[1]), (pts[-1], pts[-2])):
        p, d = V3(p), (V3(q)-V3(p)).normalized(); L.cyl(p-d*1, p+d*7, r*1.7, 'laiton_mat', 6)
    for p, d in ecrous: L.cyl(V3(p)-V3(d)*4, V3(p)+V3(d)*4, r*1.75, 'fonte', 6); L.cyl(V3(p)-V3(d)*7, V3(p)+V3(d)*7, r*1.3, 'laiton_mat', 6)
    L.fin()

# ===================== 1. SOL : platines, ancrages, taches, butoirs de rail =====================
S = Lot('Platines')
# plaques de tôle rapportées, seulement là où l'on marche et où ça goutte : le quai se voit entre elles
for k, (x, y, lx, ly, a) in enumerate(((-72, -128, 96, 80, .05), (188, -117, 116, 118, 0.), (44, -152, 112, 46, -.07), (-226, -112, 66, 128, .03), (-180, -150, 74, 56, -.1), (-168, 10, 108, 128, .04), (206, 126, 92, 66, -.12))):
    Tm = Matrix.Translation((x, y, 0))@Matrix.Rotation(a, 4, 'Z'); h_ = 1.3+(k % 3)*.25
    S.prisme([(-lx/2+9, -ly/2), (lx/2, -ly/2), (lx/2, ly/2-14), (lx/2-12, ly/2), (-lx/2, ly/2), (-lx/2, -ly/2+9)], h_, 'tole_rouillee' if k in (2, 5) else 'plaque_sol', T=Tm)
    S.rivets([Tm@V3((u*(lx/2-8), v*(ly/2-10), h_+.3)) for u in (-1, 1) for v in (-1, 1)], UZ, 2., 'acier', True)
for x0, x1, y0, y1, m in ((-118, 96, -80, 80, 'fonte'), (-244, -96, 92, 104, 'fer_noir'), (-240, -182, -18, 50, 'fonte'), (22, 176, 92, 108, 'fer_noir'), (22, 176, 150, 166, 'fer_noir'), (-200, -62, 150, 166, 'fer_noir'), (-200, -62, 92, 108, 'fer_noir')):
    S.boite(x0, x1, y0, y1, 0, 6, m, '-z')
    for x in (x0+7, x1-7):
        for y in (y0+7, y1-7): S.boulon((x, y, 6), (0, 0, 1), 3.2, 'acier')
for sx, x in ((-1, -241), (1, 241)):                 # butoirs en bout de rail, tampons à la hauteur de ceux des grues
    S.boite(x-13, x+13, 112, 118, 0, 92, 'peinture_noire', '-z'); S.boite(x-13, x+13, 142, 148, 0, 92, 'peinture_noire', '-z'); S.boite(x-12, x+12, 116, 144, 46, 90, 'fonte')
    S.cyl((x+sx*12, 130, 67.6), (x+sx*16, 130, 67.6), 7, 'acier_poli', 8); S.cyl((x+sx*16, 130, 67.6), (x+sx*19, 130, 67.6), 14, 'fonte', 12)
    S.barreau((x-sx*13, 115, 80), (x-sx*40, 115, 6), 8, 4, 'fer_noir'); S.barreau((x-sx*13, 145, 80), (x-sx*40, 145, 6), 8, 4, 'fer_noir')
    for y in (112, 148): S.rivets([(x+u, y+(-.5 if y < 130 else .5), z) for u in (-8, 8) for z in (20, 50, 80)], (0, -1 if y < 130 else 1, 0), 2.2, 'acier')
    S.boite(x-13, x+13, 112, 148, 86, 92, 'peinture_rouge'); S.col(x-19, x+19, 112, 148, 0, 92)
S.fin()

# ===================== 2. SOMMIER de fonte, colonnes, traverse en ventre =====================
B = Lot('Sommier')
cont = [(-108, -48), (-82, -74), (84, -74), (92, -66), (92, 40), (60, 70), (-44, 74), (-90, 74), (-108, 56)]
B.prisme(cont, 10, 'fonte', T=Matrix.Translation((0, 0, 4)))
B.prisme([(x*.93, y*.93) for x, y in cont], 58, 'fonte', T=Matrix.Translation((0, 0, 14)))
B.prisme(cont, ZF-72, 'fonte', T=Matrix.Translation((0, 0, 72)))
for x in (-92, -66, 48, 80): B.boite(x-4, x+4, -74, -66, 12, 74, 'fonte'); B.rivets([(x, -74, 22), (x, -74, 62)], (0, -1, 0), 2.4, 'acier')
for y in (-30, 14, 52): B.boite(84, 92, y-4, y+4, 12, 74, 'fonte')
for x in (-96, -50, 0, 50, 82): B.boulon((x, -68, ZF), (0, 0, 1), 3.4, 'acier')
B.col(-108, 92, -74, 74, 0, ZF)
# caisson de refoulement rapporté, posé de travers
B.boite(-60, 0, -76.4, -73, 26, 64, 'tole_rouillee', T=Matrix.Translation((-30, 0, 45))@Matrix.Rotation(.05, 4, 'Y')@Matrix.Translation((30, 0, -45)))
B.rivets([(x, -76.6, z) for x in (-54, -38, -22, -6) for z in (31, 59)], (0, -1, 0), 2.2, 'bronze')
B.fin()

K = Lot('Colonnes')
for C in (CG, CD):
    x, y = C.x, C.y
    K.cyl((x, y, 0), (x, y, 628), 14, 'acier', 16, False); K.rev([(14, 626), (12, 633), (7, 640), (1, 640)], (x, y, 0), UZ, 'acier_poli', 12)
    for z, h in ((ZF, 24), (392, 24), (512, 28), (596, 24)):
        K.rev([(14, 0), (23, 0), (23, 4), (14, 5)], (x, y, z-4 if z > ZF else z), UZ, 'acier_poli', 14)
        carre(K, (x, y, z), 42, h, 'fonte', ANG+rg.uniform(-.18, .18))
        for a in (0, pi/2, pi, -pi/2): K.boulon((x+21.5*cos(a+ANG), y+21.5*sin(a+ANG), z+h*.5), (cos(a+ANG), sin(a+ANG), 0), 2.2, 'peinture_rouge' if z == 392 else 'acier')
    for z in (382, 374, 363): K.rev([(14, 0), (17.5+rg.uniform(-1, 2), 1.5), (16, 4), (14, 5)], (x, y, z), UZ, 'encre', 12)     # graisse figée en anneaux
    for z in (130, 250): K.rev([(14, 0), (15.6, .5), (15.6, 4), (14, 4.5)], (x, y, z), UZ, 'bronze', 14, False)
    K.col(x-17, x+17, y-17, y+17, 0, 640)
K.fin()

# traverse : prisme en ventre dans le plan des colonnes
MT = RZ@Matrix(((1, 0, 0, 0), (0, 0, -1, 34), (0, 1, 0, 0), (0, 0, 0, 1)))
def bas(x): return 458-40*(1-(x/122)**2)
def haut(x): return 500+14*(1-(x/122)**2)
xs = np.linspace(-122, 122, 17)
Tv = Lot('Traverse')
cont = [(x, bas(x)) for x in xs]+[(x, haut(x)) for x in xs[::-1]]
Tv.prisme(cont, 68, 'peinture_verte', T=MT, dos=True)
for y in (-37, 37):                                   # semelles haute et basse moulées, raidisseurs
    for i in range(16):
        a, b = xs[i], xs[i+1]
        for f, mat in ((bas, 'fonte'), (haut, 'fonte')):
            Tv.barreau(RZ@V3((a, y, f(a))), RZ@V3((b, y, f(b))), 8, 9, mat, haut=RZ@V3((0, 1, 0)))
for x in (-104, -84, -44, 44, 84, 104):
    for y in (-35, 35): Tv.barreau(RZ@V3((x, y, bas(x)+3)), RZ@V3((x, y, haut(x)-3)), 7, 5, 'fonte', haut=RZ@V3((1, 0, 0)))
for s, y in ((-1, -40), (1, 40)):
    Tv.rivets([RZ@V3((x, s*34.3, bas(x)+9)) for x in np.linspace(-112, 112, 17) if abs(x) > 34], RZ@V3((0, s, 0)), 2.8, 'bronze')
    Tv.rivets([RZ@V3((x, s*34.3, haut(x)-9)) for x in np.linspace(-112, 112, 17) if abs(x) > 34], RZ@V3((0, s, 0)), 2.8, 'bronze')
Tv.fin()
boite_col((0, 0, 466), (244, 70, 96), RZ)
Gl = Lot('Glace')
glacons(Gl, RZ@V3((-90, -37, bas(90)-2)), RZ@V3((-34, -37, bas(34)-4)), 7, 24)
glacons(Gl, RZ@V3((36, 37, bas(36)-4)), RZ@V3((80, 37, bas(80)-2)), 4, 14)

# ===================== 3. VÉRIN DEBOUT Ø 50 et plateau de presse =====================
V = Lot('Verin_debout')
V.rev([(19, 340), (30, 342), (30, 362), (37, 364), (37, 376), (31, 378), (31, 562), (38, 564), (38, 578), (30, 580), (26, 594), (9, 598)], (0, 0, 0), UZ, 'fonte', 28)
for z in (400, 540): V.rev([(31, -5), (33.5, -4), (33.5, 4), (31, 5)], (0, 0, z), UZ, 'fer_noir', 28, False)
for k in range(8):
    a = k*pi/4+.2
    for z in (376, 578): V.boulon((33.5*cos(a), 33.5*sin(a), z), (0, 0, 1), 3, 'acier')
    V.cyl((34*cos(a), 34*sin(a), 376), (34*cos(a), 34*sin(a), 420), 2.2, 'acier', 6)
V.rev([(16, 326), (22, 328), (22, 342), (19, 344)], (0, 0, 0), UZ, 'laiton', 20)      # presse-garniture que le presseur resserre
for k in range(4): V.boulon((19*cos(k*pi/2+.5), 19*sin(k*pi/2+.5), 327), (0, 0, -1), 2.6, 'acier')
# soupape de sécurité à levier et contrepoids, au sommet
V.rev([(10, 596), (10, 612), (6, 616), (4, 622)], (0, 0, 0), UZ, 'laiton', 14)
V.barreau((-44, -4, 626), (24, -4, 620), 3.4, 3.4, 'acier'); V.cyl((-44, -4, 602), (-44, -4, 624), 2, 'fer_noir', 6); V.rev([(9, 0), (11, 3), (11, 18), (7, 21)], (-44, -4, 582), UZ, 'fonte', 12); V.cyl((20, -4, 602), (20, -4, 624), 2.2, 'fer_noir', 6)
V.fin()
vapeur((0, 0, 624), (0, 0, 1), .25, .1, .9, genre='vapeur', rythme=.3)
plaque_id((0, -31.8, 540), (0, -1, 0), [('VÉRIN 4-17', 3.6), ('180 BAR', 4.6), ('ÉPROUVÉ À 250', 2.6)], 30, 20)

p3 = pivot('paroi3', (0, 0, 158))
M3 = Lot('Plateau')
M3.cyl((0, 0, 166), (0, 0, 330), 15, 'acier_poli', 18, False); M3.rev([(15, 0), (21, 2), (21, 9), (16, 11)], (0, 0, 166), UZ, 'fonte', 18)
M3.boite(-15, 15, -15, 15, 150, 158, 'acier'); M3.boite(-18, 18, -18, 18, 158, 168, 'peinture_rouge')
for x in (-14, 14):
    for y in (-14, 14): M3.boulon((x, y, 168), (0, 0, 1), 2.4, 'acier')
M3.boite(-15.8, 15.8, -15.8, 15.8, 150, 152, 'laiton')       # joint racleur
M3.fin(p3)

# ===================== 4. CHAMBRE de 120 x 60 et ses trois parois =====================
X0, X1 = -105., 15.; Y0, Y1 = -15., 45.
H = Lot('Chambre')
H.boite(X0-2, X1+2, Y0-2, Y1+2, ZF-1, ZF+1.4, 'plaque_sol')
for y in (0, 24): H.boite(X0, X1-2, y-2.5, y+2.5, ZF+1, ZF+2.4, 'bronze')            # rails de glissement
# face avant : une lèvre basse et deux montants ; tout le travail se voit par-dessus
H.boite(X0-6, -17, Y0-8, Y0, ZF, 93, 'tole'); H.boite(X0-6, -17, Y0-10, Y0-6, 93, 97, 'acier_poli')
for x in (-108, -19):
    H.boite(x-3, x+3, Y0-12, Y0-6, ZF, ZC, 'fer_noir'); H.rivets([(x, Y0-12, z) for z in (86, 104, 124, 141)], (0, -1, 0), 2.2, 'bronze')
H.rivets([(x, Y0-10, 87) for x in np.linspace(-96, -30, 6)], (0, -1, 0), 2.2, 'bronze')
H.boite(X0-8, -16, Y0-12, Y0-1, ZC, ZC+9, 'fonte'); H.boite(X0-8, -16, Y1-2, Y1+10, ZC, ZC+9, 'fonte')
for k in range(10): H.boite(-101+k*9.2, -99.4+k*9.2, Y0-12.6, Y0-12, ZC+1, ZC+(8 if k % 5 == 0 else 5), 'email_blanc')      # réglette de course
# face arrière peinte en clair : le vrac sombre s'y découpe
H.boite(X0-6, -17, Y1, Y1+8, ZF, ZC, 'tole'); H.boite(X0, -17, Y1-.5, Y1, ZF+2, ZC-2, 'peinture_creme')
for x in (-98, -70, -42, -20): H.boite(x-3, x+3, Y1+8, Y1+13, ZF, ZC, 'fer_noir')
H.boite(X1+.5, X1+10, Y0-10, Y1+4, ZF, ZC+6, 'tole'); H.boite(X1-.2, X1+.5, Y0, Y1, ZF+2, ZC-2, 'peinture_creme')
for y in (-18, 4, 28): H.boite(X1+10, X1+16, y-3, y+3, ZF, ZC+6, 'fer_noir'); H.rivets([(X1+16, y, z) for z in (88, 108, 128, 146)], (1, 0, 0), 2.2, 'bronze')
H.rivets([(x, Y0-12, ZC+4.5) for x in np.linspace(-106, -24, 9)], (0, -1, 0), 2.6, 'acier')
H.boite(-17.5, -14.5, Y0-13, Y0-3, ZF, 214, 'fonte'); H.boite(14.5, 17.5, Y0-13, Y0-3, ZF, 214, 'fonte'); H.boite(-17.5, 17.5, Y0-13, Y0-3, 208, 214, 'fonte')
H.col(X0-12, X1+16, Y0-12, Y1+13, ZF, ZC+9)
# sillons et éclats de laiton collés aux angles
for k in range(14):
    x = rg.uniform(X0, -30); z = rg.uniform(ZF+1, ZF+10)
    H.boite(x, x+rg.uniform(3, 9), Y0-9, Y0-8, z, z+rg.uniform(.6, 1.6), 'laiton' if k % 2 else 'acier_poli')
for x, y in ((X0-6, Y0-9),):
    for k in range(7): H.boite(x+rg.uniform(-3, 5), x+rg.uniform(6, 10), y-1, y+1, ZF+k*9+rg.uniform(0, 4), ZF+k*9+6, 'laiton')
H.fin()

p1 = pivot('paroi1', (X0, 15, 112))
W = Lot('Paroi_1')
W.boite(X0-1, X0+4, Y0+.6, Y1-.6, ZF+2, ZC-1, 'peinture_rouge'); W.boite(X0-9, X0-1, Y0+4, Y1-4, ZF+6, ZC-8, 'fonte')
for z in (ZF+18, ZC-20): W.boite(X0-16, X0-8, 1, 29, z-3, z+3, 'fonte')
for z in (96, 112, 128):
    for y in (-8, 36): W.boulon((X0+4, y, z), (1, 0, 0), 2.6, 'acier_poli')
W.boite(X0-1.5, X0+4.6, Y0+1, Y1-1, ZC-3, ZC, 'acier_poli'); W.boite(X0+3.6, X0+4.6, Y0+1, Y1-1, ZF+3, ZF+6, 'acier_poli')
# témoin de course : un guidon rouge qui sort par le haut et court devant la trémie
W.barreau((X0+1, -14, ZC-4), (X0+1, -14, 166), 4, 3, 'fer_noir', haut=(1, 0, 0))
W.boite(X0-11, X0+13, -15, -13, 164, 186, 'peinture_rouge'); W.boite(X0-7, X0+9, -15.6, -15, 172.5, 177.5, 'email_blanc')
W.cyl((X0-112, 15, 113), (X0-9, 15, 113), 7, 'acier_poli', 12, False); W.cyl((X0-20, 15, 113), (X0-12, 15, 113), 11, 'acier', 10)
W.fin(p1)
# vérin couché de la paroi 1
C1 = Lot('Verin_paroi1')
C1.rev([(12, 0), (16, 2), (16, 8), (14, 10), (14, 86), (17, 88), (17, 96), (10, 98)], (-222, 15, 113), UX, 'fonte', 20)
for x in (-214, -180, -140): C1.rev([(14, -3), (16, -2), (16, 2), (14, 3)], (x, 15, 113), UX, 'fer_noir', 18, False)
C1.rev([(9, 0), (11, 2), (11, 12)], (-126, 15, 113), UX, 'laiton', 14)
for k in range(4): C1.boulon((-114, 15+8*cos(k*pi/2+.4), 113+8*sin(k*pi/2+.4)), (1, 0, 0), 2, 'acier')
for x in (-206, -146):
    C1.boite(x-7, x+7, 4, 26, 92, 101, 'fonte'); C1.barreau((x, -4, 6), (x, 6, 96), 9, 7, 'fer_noir'); C1.barreau((x, 40, 6), (x, 24, 96), 9, 7, 'fer_noir'); C1.barreau((x, -1, 34), (x, 35, 34), 6, 4, 'fer_noir')
    C1.boite(x-10, x+10, -12, 4, 0, 5, 'fonte'); C1.boite(x-10, x+10, 32, 48, 0, 5, 'fonte')
C1.col(-224, -114, -6, 40, 0, 132); C1.fin()

p2 = pivot('paroi2', (0, Y1, 112))
W = Lot('Paroi_2')
W.boite(-14, 14, Y1-4, Y1+.6, ZF+2, ZC-2, 'peinture_rouge'); W.boite(-10, 10, Y1, Y1+8, ZF+8, ZC-10, 'fonte')
W.boite(-14, 14, Y1-4.8, Y1-3.6, ZF+3, ZF+6, 'laiton'); W.boite(-14, 14, Y1-4.8, Y1-3.6, ZC-7, ZC-4, 'laiton')
W.cyl((0, Y1+6, 113), (0, Y1+46, 113), 5.5, 'acier_poli', 10, False); W.fin(p2)
C2 = Lot('Verin_paroi2')
C2.rev([(7, 0), (10, 2), (10, 8), (8.6, 10), (8.6, 36), (11, 38), (11, 46), (6, 48)], (0, Y1+48, 113), (0, -1, 0), 'fonte', 16) if False else C2.rev([(7, 0), (9, 2), (9, 6), (11.5, 8), (11.5, 42), (13, 44), (13, 50), (8, 52)], (0, Y1+12, 113), UY, 'fonte', 16)
for y in (Y1+22, Y1+38): C2.rev([(11.5, -2), (13, -1.5), (13, 1.5), (11.5, 2)], (0, y, 113), UY, 'fer_noir', 16, False)
C2.boite(-9, 9, Y1+56, Y1+62, 80, 120, 'fonte'); C2.barreau((0, 104, 10), (0, 104, 86), 12, 8, 'fer_noir', haut=(0, 1, 0)); C2.barreau((-14, 74, 6), (-4, 104, 94), 8, 5, 'fer_noir', haut=(1, 0, 0))
C2.boite(-22, 14, 68, 108, 0, 5, 'fonte'); C2.col(-14, 14, 54, 108, 0, 128); C2.fin()

lampe_ampoule((-56, -22, 143), (0, .7, -1), 2.4, True, 'laiton', 45, (1., .72, .4), 3.)
Lc = Lot('Patte_lampe'); Lc.tube([(-56, -22.1, 143.1), (-56, -24.5, 147), (-56, -21, 151)], 1.4, 'fer_noir', 5); Lc.fin()
# porte à guillotine de sortie, son petit vérin et ses guides
porte_p = pivot('porte_sortie', (0, Y0-8, 80))
G = Lot('Porte')
for x0, x1 in ((-14.8, -11), (11, 14.8)): G.boite(x0, x1, Y0-9, Y0-6, ZF+1, 126, 'peinture_rouge')
for z0, z1 in ((ZF+1, 85), (119, 126)): G.boite(-11.2, 11.2, Y0-9, Y0-6, z0, z1, 'peinture_rouge')
for x in (-5.5, 0, 5.5): G.cyl((x, Y0-7.5, 84), (x, Y0-7.5, 120), 1.1, 'acier_poli', 6, False)
G.rivets([(x, Y0-9, z) for x in (-13, 13) for z in (84, 122)], (0, -1, 0), 1.8, 'laiton')
G.cyl((0, Y0-8, 126), (0, Y0-8, 172), 2.6, 'acier_poli', 8); G.fin(porte_p)
Gv = Lot('Verin_porte'); Gv.cyl((0, Y0-8, 164), (0, Y0-8, 210), 6, 'fer_noir', 12); Gv.cyl((0, Y0-8, 164), (0, Y0-8, 170), 7.5, 'laiton', 12); Gv.cyl((0, Y0-8, 208), (0, Y0-8, 216), 7.5, 'fonte', 12); Gv.fin()
glace(Gl, (-4, Y0-14, 208), 14); glace(Gl, (9, Y0-13, 208), 9)

# ===================== 5. TRÉMIE penchée à gauche =====================
# quatre coins de la bouche (haute, inclinée vers -X) et de la goulotte
HB = [V3((-244, -52, 286)), V3((-104, -52, 334)), V3((-104, 68, 334)), V3((-244, 68, 286))]
BS = [V3((-90, -6, 162)), V3((-44, -6, 174)), V3((-44, 34, 174)), V3((-90, 34, 162))]
MI = [V3((-206, -38, 234)), V3((-104, -38, 266)), V3((-104, 56, 266)), V3((-206, 56, 234))]
def nappe(L, a, b, c, d, mat, ep=2.4):
    """tôle entre quatre points (sens a b c d), double face"""
    a, b, c, d = V3(a), V3(b), V3(c), V3(d); n = (b-a).cross(d-a).normalized()*ep
    L.add(mat, [a, b, c, d, a+n, b+n, c+n, d+n], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
T = Lot('Tremie')
mats = ('peinture_noire', 'tole', 'tole_rouillee', 'tole')
for haut_, bas_, k0 in ((HB, MI, 0), (MI, BS, 1)):
    for i in range(4):
        j = (i+1) % 4
        nappe(T, haut_[i], haut_[j], bas_[j], bas_[i], mats[(i+k0) % 4] if (i, k0) != (0, 0) else 'peinture_noire')
        a, b = haut_[i], haut_[j]; c, d = bas_[j], bas_[i]
        n = (b-a).cross(d-a).normalized()
        if n.dot((a+b+c+d)/4-V3((-130, 9, 240))) < 0: n = -n
        for u in (.0, 1.):                       # cornières d'angle rivées
            p, q = a.lerp(b, u), d.lerp(c, u); T.couture(p+n*2.6, q+n*2.6, 15, 2.2, 'bronze', tuple(n))
        T.barreau(a+n*2, d+n*2, 7, 4, 'fer_noir', haut=n)
for P, w, e, m in ((HB, 11, 9, 'fer_noir'), (MI, 8, 6, 'fer_noir'), (BS, 7, 5, 'fonte')):
    for i in range(4): T.barreau(P[i], P[(i+1) % 4], w, e, m)
# lèvre rabattue : un bord plié vers l'intérieur et poli par la benne
T.barreau(HB[0].lerp(HB[1], .1)+V3((0, 0, 7)), HB[0].lerp(HB[1], .72)+V3((0, 3, 4)), 9, 3, 'acier_poli')
T.barreau(HB[0].lerp(HB[1], .72)+V3((0, 3, 4)), HB[0].lerp(HB[1], .9)+V3((0, 9, -1)), 8, 3, 'acier_poli')
# pièces rapportées
for (x, z, m) in ((-204, 244, 'tole_rouillee'), (-134, 306, 'peinture_verte')):
    n = (HB[1]-HB[0]).cross(MI[0]-HB[0]).normalized(); y = -52+(334-z)*.16
    T.boite(-19, 19, -1, 1, -15, 15, m, T=base3((x, y-4.5, z), (1, 0, .12), (0, 0, 1)))
    T.rivets([(x+u, y-6, z+w+u*.12) for u in (-14, 0, 14) for w in (-11, 11)], (0, -1, 0), 2.3, 'acier')
# la consigne du poste, pendue à la face de la trémie, au-dessus des têtes
T.boite(-224, -112, -58, -55, 250, 284, 'peinture_creme'); T.boite(-227, -109, -55, -53, 247, 287, 'fer_noir')
for x in (-214, -124): T.barreau((x, -53, 280), (x, -40, 286), 4, 3, 'fer_noir', haut=(0, 0, 1)); T.barreau((x, -53, 254), (x, -34, 258), 4, 3, 'fer_noir', haut=(0, 0, 1))
T.rivets([(x, -58, z) for x in (-220, -116) for z in (254, 280)], (0, -1, 0), 2.2, 'bronze')
for i, (t_, h_) in enumerate((('MATRICULE TROUVÉ : REPRIS', 7.6), ('PAQUET NON PLOMBÉ : REFUSÉ', 7.))): texte(t_, base3((-168, -58.1, 275-i*15), (1, 0, 0), (0, -1, 0)), h_, 'encre_rouge' if i else 'encre', .5)
T.fin()
boite_col((-160, 9, 250), (160, 114, 160))
# charge de ferraille dans la trémie
def ferraille(L, c, R, n, mats=('tole_rouillee', 'laiton_mat', 'acier', 'fer_noir', 'cuivre', 'tole'), e=1.):
    c = V3(c)
    for i in range(n):
        p = c+V3((rg.uniform(-R[0], R[0]), rg.uniform(-R[1], R[1]), rg.uniform(-R[2], R[2]))); d = V3(rg.uniform(-1, 1, 3)).normalized(); m = mats[rg.integers(len(mats))]; k = rg.integers(5)
        if k == 0: L.cyl(p-d*13*e, p+d*13*e, rg.uniform(2, 5)*e, m, 6)
        elif k == 1: L.rev([(5*e, -2), (11*e, -2), (11*e, 2), (5*e, 2), (5*e, -2)], p, d, m, 9, False); [L.boite(10.4*e, 13.6*e, -1.6, 1.6, -2, 2, m, T=repere(p, d, a)) for a in np.arange(7)*.9]
        elif k == 2: L.boite(-rg.uniform(8, 17)*e, rg.uniform(8, 17)*e, -rg.uniform(4, 10)*e, rg.uniform(4, 10)*e, -.8, .8, m, T=repere(p, d, rg.uniform(0, 6)))
        elif k == 3: L.tube([p, p+d*14*e, p+d*14*e+V3(rg.uniform(-1, 1, 3))*12*e, p+V3(rg.uniform(-1, 1, 3))*20*e], 1.6, m, 4)
        else: L.boite(-6*e, 6*e, -6*e, 6*e, -4*e, 4*e, m, T=repere(p, d, rg.uniform(0, 6)))
F = Lot('Charge'); ferraille(F, (-170, 8, 276), (44, 36, 14), 46); ferraille(F, (-128, 8, 302), (14, 40, 8), 14); ferraille(F, (-80, 14, 196), (14, 12, 16), 10); F.fin()
# jambes de trémie en cornières, contreventées
J = Lot('Jambes')
for x, y, z, xs_ in ((-232, -46, 282, -238), (-232, 66, 282, -238), (-116, -46, 322, -112), (-126, 80, 318, -122)):
    J.barreau((xs_, y, 0), (x, y, z), 9, 9, 'fer_noir', haut=(0, 1, 0)); J.boite(xs_-11, xs_+11, y-11, y+11, 0, 4, 'fonte', '-z')
    for u in (-7, 7): J.boulon((xs_+u, y-7, 4), (0, 0, 1), 2.2, 'acier'); J.boulon((xs_+u, y+7, 4), (0, 0, 1), 2.2, 'acier')
    J.col(xs_-7, xs_+7, y-7, y+7, 0, z)
for y in (-46, 66):
    J.barreau((-237, y-5, 20), (-117, -51 if y < 0 else 72, 212), 6, 2.4, 'acier', haut=(0, 1, 0)); J.barreau((-115, y-5 if y < 0 else 74, 24), (-233, y-6, 214), 6, 2.4, 'acier', haut=(0, 1, 0))
J.barreau((-235, -46, 150), (-235, 66, 150), 7, 5, 'fer_noir'); J.barreau((-236, -46, 30), (-233, 66, 240), 5, 2.4, 'acier', haut=(1, 0, 0))
J.fin()
glacons(Gl, HB[0]+V3((0, -5, -5)), HB[0].lerp(HB[3], 1)+V3((0, 5, -5)), 6, 17)

# ===================== 6. MULTIPLICATEUR couché en pied (vapeur Ø 56 -> huile Ø 12,5) =====================
YM, ZM = 130., 56.
Mu = Lot('Multiplicateur')
Mu.rev([(24, 0), (33, 2), (33, 12), (30, 14), (30, 118), (33, 120), (33, 132), (20, 136)], (36, YM, ZM), UX, 'fonte', 26)       # cylindre à vapeur
for x in (58, 92, 126): Mu.rev([(30, -13), (32.5, -12), (32.5, 12), (30, 13)], (x, YM, ZM), UX, 'laine_laitier', 26, False)
for x in (45, 75, 109, 143): Mu.rev([(32.5, -3), (34, -2), (34, 2), (32.5, 3)], (x, YM, ZM), UX, 'laiton_mat', 26, False)
for k in range(10):
    a = k*2*pi/10+.15
    for x, s in ((36, -1), (168, 1)): Mu.boulon((x, YM+27*cos(a), ZM+27*sin(a)), (s, 0, 0), 2.8, 'acier')
Mu.rev([(10, 0), (13, 2), (13, 8), (11.6, 10), (11.6, 108), (14, 110), (14, 118), (8, 120)], (-178, YM, ZM), UX, 'fonte', 18)      # cylindre à huile
for x in (-160, -126, -92): Mu.rev([(11.6, -3), (13.4, -2), (13.4, 2), (11.6, 3)], (x, YM, ZM), UX, 'fer_noir', 18, False)
Mu.cyl((-60, YM, ZM), (36, YM, ZM), 4.6, 'acier_poli', 12, False)
Mu.rev([(8, 0), (10.5, 2), (10.5, 14), (7, 16)], (-60, YM, ZM), UX, 'laiton', 16); Mu.rev([(13, 0), (14, 2), (14, 16), (10, 18)], (18, YM, ZM), UX, 'laiton', 16)      # presse-étoupes
for x, s in ((-44, 1), (18, -1)):
    for k in range(4): Mu.boulon((x, YM+9*cos(k*pi/2+.7), ZM+9*sin(k*pi/2+.7)), (s, 0, 0), 2, 'acier')
# crosshead et tirants entre les deux cylindres
Mu.rev([(9, 0), (10, 2), (10, 10), (9, 12)], (-18, YM, ZM), UX, 'fonte', 14)
for s in (-1, 1): Mu.cyl((-64, YM+s*19, ZM), (38, YM+s*19, ZM), 2.6, 'acier', 8, False); [Mu.boite(x-3, x+3, YM+s*19-5, YM+s*19+5, ZM-5, ZM+5, 'fonte') for x in (-58, 34)]
for x in (-162, -86, 56, 148):                       # selles à cheval sur le rail
    w = 13 if x < 0 else 34
    for y in (YM-28, YM+28): Mu.boite(x-7, x+7, y-6, y+6, 0, 30, 'fonte', '-z')
    Mu.prisme([(-34, 18), (34, 18), (34, 34), (min(w, 26), ZM-w*.45), (-min(w, 26), ZM-w*.45), (-34, 34)], 14, 'fonte', T=Matrix(((0, 0, 1, x-7), (1, 0, 0, YM), (0, 1, 0, 0), (0, 0, 0, 1))), dos=True)
    for y in (YM-28, YM+28): Mu.boulon((x, y, 34), (0, 0, 1), 2.8, 'acier')
Mu.col(-182, 174, YM-34, YM+34, 0, ZM+32); Mu.fin()
vapeur((-52, YM-10, ZM+8), (0, -.4, 1), .35, .08, .5, genre='vapeur', rythme=.9)
vapeur((24, YM+4, ZM+14), (0, .2, 1), .25, .07, .4, genre='vapeur', rythme=1.4)
plaque_id((104, YM-33.8, ZM+2), (0, -1, 0), [('MULTIPLICATEUR', 3.2), ('10 BAR / 180 BAR', 3.6), ('ATELIER DES VANNES N° 88', 2.2)], 46, 17)
graisseur((30, YM, ZM+13.6), (0, 0, 1), 1.6); graisseur((-52, YM, ZM+10), (0, 0, 1), 1.3)

# bâche d'huile et d'eau, au bout gauche, avec niveau et pompe à bras de secours
R_ = Lot('Bache')
R_.boite(-236, -186, -16, 46, 6, 68, 'tole', col=True); R_.boite(-239, -183, -19, 49, 68, 73, 'fer_noir')
R_.rivets([(x, -16.1, z) for x in np.linspace(-231, -191, 4) for z in (13, 62)], (0, -1, 0), 2, 'bronze')
R_.rev([(6, 0), (6, 5), (9, 6), (9, 10)], (-222, 20, 73), UZ, 'laiton', 10)
for z in (22, 54): R_.cyl((-196, -16, z), (-196, -23, z), 2.6, 'laiton', 6)
R_.cyl((-196, -23, 19), (-196, -23, 57), 2.2, 'verre_ambre', 8)
R_.rev([(8, 0), (8, 30), (10, 32), (10, 36), (4, 38)], (-206, 26, 73), UZ, 'fonte', 12); R_.boite(-210, -202, -8, 30, 108, 114, 'fonte'); R_.barreau((-206, -6, 111), (-206, -62, 134), 4, 4, 'acier', haut=(1, 0, 0)); R_.cyl((-214, -62, 134), (-198, -62, 134), 2.6, 'laiton', 8)
R_.fin()

# ===================== 7. TUYAUTERIE d'huile, boîte à came =====================
# boîte de distribution : platine, tiroirs, train d'horlogerie
D = Lot('Boite_came')
D.boite(28, 128, 34, 44, 90, 196, 'fonte'); D.boite(25, 131, 32, 46, 196, 203, 'fer_noir'); D.boite(36, 46, 44, 54, 0, 92, 'fer_noir'); D.boite(112, 122, 44, 54, 0, 92, 'fer_noir'); D.boite(28, 52, 40, 60, 0, 5, 'fonte'); D.boite(106, 130, 40, 60, 0, 5, 'fonte')
for x in (33, 123):
    for z in (95, 190): D.boulon((x, 34, z), (0, -1, 0), 3, 'acier')
for i, x in enumerate((40, 60, 80, 100, 118)):       # cinq tiroirs d'eau sous la came, clapets de laiton
    D.cyl((x, 29, 96), (x, 29, 108), 6, 'bronze', 10); D.cyl((x, 29, 108), (x, 29, 120+3*(i % 2)), 2.2, 'acier_poli', 6); D.rev([(1, 0), (4, 1), (4, 3), (1, 4)], (x, 29, 120+3*(i % 2)), UZ, 'laiton', 8)
D.cyl((34, 27, 130), (124, 27, 130), 2.2, 'acier_poli', 8)
for i, x in enumerate((40, 60, 80, 100, 118)): D.prisme([(9*cos(a)+(5 if abs(a-i*1.3) < .9 else 0)*cos(a), 9*sin(a)+(5 if abs(a-i*1.3) < .9 else 0)*sin(a)) for a in np.linspace(0, 2*pi, 14)[:-1]], 5, 'bronze', T=Matrix(((0, 0, 1, x-2.5), (1, 0, 0, 27), (0, 1, 0, 130), (0, 0, 0, 1))), dos=True)
D.col(26, 131, 22, 56, 0, 203); D.fin()
train('Came_horlogere', repere((48, 29, 162), (0, -1, 0)), [(2.0, 12, 24, 0.), (2.0, 12, 16, math.radians(-25))], .22, mats=('laiton', 'laiton_mat', 'bronze'))
Ax = Lot('Axes_came'); [Ax.cyl((x, 36, z), (x, y, z), q, 'acier_poli', 10) for x, z, y, q in ((48, 162, 24, 4.0), (84, 162, 9, 7.8), (109.4, 150.2, 9, 5.2))]; Ax.cyl((48, 30, 162), (48, 27, 130), 1.6, 'acier', 6); Ax.fin()
plaque_id((104, 33.6, 184), (0, -1, 0), [('CAME 4-17', 3.2), ('UNE PAROI À LA FOIS', 2.4)], 34, 12)

# tuyaux cintrés, de la sortie d'huile aux quatre vérins (r 2.8 = Ø 40 paroi 6)
ligne('Huile_depart', [(-172, YM, ZM+12), (-172, YM, 168), (-20, YM, 168), (-20, 74, 168), (34, 56, 168), (34, 40, 168)], 2.9, ecrous=[((-100, YM, 168), (1, 0, 0))])
ligne('Huile_retour', [(-186, 20, 40), (-150, 20, 40), (-150, 104, 40), (-30, 104, 40), (40, 96, 40), (40, 80, 100), (40, 46, 100)], 2.4, mat='fer_noir')
ligne('Huile_paroi1_a', [(40, 36, 110), (30, 62, 110), (30, 68, 186), (-214, 68, 186), (-214, 15, 186), (-214, 15, 128)], 2.4, ecrous=[((-90, 68, 186), (1, 0, 0))])
ligne('Huile_paroi1_b', [(60, 40, 110), (60, 80, 110), (60, 80, 152), (-124, 80, 152), (-124, 15, 152), (-124, 15, 128)], 2.4)
ligne('Huile_paroi2', [(80, 40, 108), (80, 76, 108), (80, 76, 134), (0, 76, 134), (0, 88, 134), (0, 88, 122)], 2.4)
ligne('Huile_porte', [(100, 30, 122), (100, 12, 122), (26, -30, 122), (26, -34, 190), (4, -23, 190)], 1.8)
ligne('Huile_verin_haut', [(118, 40, 180), (96, -22, 190), (90, -56, 210), (90, -56, 394), (60, -40, 400), (40, -10, 400), (26, 0, 400)], 3.2, coude=14, ecrous=[((90, -56, 300), (0, 0, 1))])
ligne('Huile_verin_bas', [(108, 40, 192), (100, 50, 200), (60, 46, 350), (40, 26, 356), (24, 12, 356)], 2.6, coude=12, ecrous=[])
Sup = Lot('Supports_tuyaux')
for z in (260, 420): Sup.barreau((72, -58, z), (92, -56, z), 6, 4, 'fer_noir'); Sup.boite(85, 95, -61, -51, z-4, z+4, 'fonte')
for x in (-210, -40): Sup.barreau((x, 68, 0), (x, 68, 184), 6, 6, 'fer_noir', haut=(0, 1, 0)); Sup.boite(x-6, x+6, 62, 74, 182, 191, 'fonte'); Sup.boite(x-9, x+9, 60, 78, 0, 4, 'fonte', '-z'); Sup.col(x-4, x+4, 64, 72, 0, 186)
Sup.fin()
cadran(repere((90, -66, 252), (0, -1, 0)), 12, 250, 200, 62, divisions=25, animer=(.35, 2.1))
Mn = Lot('Prise_mano'); Mn.cyl((90, -56, 252), (90, -70, 252), 2.2, 'laiton', 8); Mn.cyl((90, -63, 252), (90, -67, 252), 13, 'laiton', 16); Mn.fin()
for a, b, n, h in (((-190, 68, 183), (-60, 68, 183), 8, 26), ((-160, YM, 165), (-50, YM, 165), 6, 30), ((-120, 80, 149), (-60, 80, 149), 3, 16), ((6, -30, 119), (80, -6, 119), 3, 12)):
    glacons(Gl, a, b, n, h)
# réchaud du presseur : il dégèle les raccords à la lampe
lampe_ampoule((-148, 93, 118), (0, .35, -1), 3.0, True, 'laiton_mat', 40, (1., .45, .18), 4.)
Rc = Lot('Rechaud'); Rc.tube([(-148, 93, 118), (-148, 93, 150), (-148, 68, 186)], .9, 'fer_noir', 4); Rc.fin()

# ===================== 8. VEINE : montante, volant de sécurité, soupape, échappement au condenseur =====================
A = Lot('Veine')
pts = coudes([(246, 168, 0), (246, 168, 122), (190, 168, 122), (150, YM, 122), (150, YM, ZM+30)], 14)
A.tube(pts[:len(pts)], 9.5, 'laine_laitier', 10)
for p, d in (((246, 168, 6), UZ), ((246, 168, 60), UZ), ((210, 168, 122), UX), ((150, YM, 108), UZ)):
    p, d = V3(p), V3(d); A.cyl(p-d*4, p+d*4, 13, 'fonte', 14); 
    for k in range(6): q = repere(p+d*4, d)@V3((11.4*cos(k*pi/3), 11.4*sin(k*pi/3), 0)); A.boulon(q, d, 1.7, 'acier')
A.cyl((246, 168, 76), (246, 168, 100), 14, 'bronze', 14)                  # vanne d'admission
A.cyl((246, 160, 88), (246, 138, 88), 3, 'acier_poli', 8)
A.rev([(16, 0), (18, 3), (14, 5)], (246, 168, 0), UZ, 'fonte', 14)
# soupape de la conduite et purgeur
A.cyl((205, 168, 122), (205, 168, 150), 4, 'laiton', 10); A.rev([(7, 0), (7, 12), (4, 15)], (205, 168, 150), UZ, 'laiton', 12); A.barreau((182, 168, 167), (222, 168, 164), 3, 3, 'fer_noir'); A.rev([(6, 0), (6, 12)], (184, 168, 150), UZ, 'fonte', 10)
A.cyl((246, 168, 24), (232, 148, 24), 3, 'laiton', 8); A.rev([(7, -8), (9, -5), (9, 6), (5, 8)], (232, 148, 24), UZ, 'bronze', 10)
A.col(226, 260, 154, 180, 0, 130); A.fin()
volant((246, 137, 88), (0, -1, 0), 25, mat='peinture_rouge', bras=5, tige=4)
vapeur((205, 168, 168), (.2, 0, 1), .45, .09, 1.2, rythme=.18); vapeur((232, 146, 14), (-.4, -.2, -.7), .2, .06, .4, genre='goutte', rythme=1.6)
panneau('prop_veine', (246, 156.6, 52), (0, -1, 0), 26)
ancre('prise_vapeur', (246, 154, 88), (0, -1, 0))

# condenseur : collecteur haut, quatre colonnes à ailettes, bâche basse, évent coiffé
YK = 68.
Co = Lot('Condenseur')
for x in (148, 243): Co.barreau((x, YK+19, 0), (x, YK+19, 396), 8, 8, 'fer_noir', haut=(0, 1, 0)); Co.boite(x-10, x+10, YK+9, YK+29, 0, 4, 'fonte', '-z')
for z in (86, 210, 372): Co.barreau((148, YK+19, z), (243, YK+19, z), 7, 4, 'fer_noir', haut=(0, 1, 0))
Co.barreau((148, YK+22, 92), (243, YK+22, 368), 5, 2, 'acier', haut=(0, 1, 0)); Co.barreau((243, YK+22, 92), (148, YK+22, 368), 5, 2, 'acier', haut=(0, 1, 0))
for i, x in enumerate((157, 184, 211, 236)):
    top = 368-6*(i % 2)
    Co.cyl((x, YK, 70), (x, YK, top), 5.4, 'cuivre', 10, False)
    for z in np.arange(96, top-14, 13.5):
        if not (i == 2 and 190 < z < 245): Co.rev([(5.4, -1.2), (12.5, -.5), (12.5, .5), (5.4, 1.2)], (x, YK, z+rg.uniform(-.6, .6)), UZ, 'fer_blanc' if (i == 1 and z < 150) else 'cuivre', 10, False)
    Co.cyl((x, YK, 76), (x, YK, 88), 7.4, 'laiton_mat', 10); Co.cyl((x, YK, top-12), (x, YK, top), 7.4, 'laiton_mat', 10)
Co.rev([(5.4, -26), (9, -24), (9, 24), (5.4, 26)], (211, YK, 218), UZ, 'fonte', 12, False)          # manchon de réparation boulonné
for z in (200, 218, 236): Co.boite(200, 222, YK-11, YK-7, z-2.4, z+2.4, 'fer_noir'); Co.boulon((203, YK-11, z), (0, -1, 0), 1.8, 'acier'); Co.boulon((219, YK-11, z), (0, -1, 0), 1.8, 'acier')
Co.cyl((146, YK, 376), (248, YK, 376), 15, 'tole', 18); Co.cyl((146, YK, 376), (150, YK, 376), 18, 'fonte', 18); Co.cyl((244, YK, 376), (248, YK, 376), 18, 'fonte', 18)
Co.couture((158, YK-15, 376), (236, YK-15, 376), 11, 1.8, 'bronze')
Co.boite(146, 248, YK-18, YK+18, 40, 72, 'tole_rouillee'); Co.boite(143, 251, YK-21, YK+21, 70, 76, 'fer_noir')
for x in (154, 240): Co.boite(x-6, x+6, YK-16, YK+16, 0, 41, 'fonte', '-z')
Co.rivets([(x, YK-18.4, z) for x in np.linspace(152, 242, 9) for z in (46, 66)], (0, -1, 0), 2, 'bronze')
Co.cyl((226, YK, 390), (226, YK, 432), 7, 'tole', 10, False); Co.rev([(14, 0), (13, 3), (2, 11)], (226, YK, 437), UZ, 'zinc', 14); Co.rev([(6.8, 0), (.5, 0)], (226, YK, 430), UZ, 'trou', 10, False)
for a in (0, 2.1, 4.2): Co.cyl((226+6*cos(a), YK+6*sin(a), 430), (226+10*cos(a), YK+10*sin(a), 438), .9, 'fer_noir', 4, False)
Co.col(143, 251, YK-21, YK+28, 0, 396); Co.fin()
ligne('Echappement', [(58, YM, ZM+28), (58, YM, 210), (120, 110, 250), (146, 100, 300), (156, 92, 376), (168, YK+8, 376)], 7, mat='tole', coude=20, ecrous=[((58, YM, 160), (0, 0, 1))])
ligne('Condensats', [(146, YK, 56), (134, YK, 56), (134, YK, 14), (134, 170, 14)], 3, mat='zinc', coude=8)
vapeur((226, YK, 436), (.1, 0, 1), .8, .2, 1.1, genre='vapeur', rythme=.25); vapeur((134, 172, 12), (0, 1, -.4), .3, .06, .3, genre='goutte', rythme=.8)
glacons(Gl, (150, YK-19, 40), (244, YK-19, 40), 8, 19)

# ===================== 9. PLATEAU DE PESÉE, cadran de Ø 60, auvent =====================
PX, PY = 184., -116.
p_pl = pivot('plateau', (PX, PY, 18))
P = Lot('Plateau_peseee', )
P.boite(134, 234, -166, -66, 15, 22, 'plaque_sol')
for x0, x1, y0, y1 in ((134, 234, -166, -161), (134, 234, -71, -66), (134, 139, -161, -71), (229, 234, -161, -71)): P.boite(x0, x1, y0, y1, 22, 24.5, 'laiton' if y0 == -166 else 'fer_noir')
for k in range(5): P.boite(146+k*18, 152+k*18, -154+(k % 2)*5, -80+(k % 2)*5, 22, 22.8, 'acier_poli')
for x in (142, 184, 226):
    for y in (-163.5, -68.5): P.boulon((x, y, 24.5), (0, 0, 1), 2, 'acier')
P.fin(p_pl)
Q = Lot('Bascule')
Q.boite(130, 238, -170, -62, 0, 6, 'fonte', '-z'); 
for x in (136, 232):
    for y in (-164, -68): Q.boite(x-7, x+7, y-7, y+7, 6, 15, 'fonte'); Q.boulon((x+(-9 if x < 184 else 9), y, 6), (0, 0, 1), 2.6, 'acier')
Q.cyl((184, -66, 10), (184, -46, 10), 3.4, 'acier', 8); Q.barreau((184, -48, 10), (206, -48, 10), 5, 5, 'acier'); Q.cyl((206, -48, 10), (206, -48, 142), 2.4, 'acier_poli', 8, False)
for z in (50, 100): Q.boite(201, 211, -48, -40, z-3, z+3, 'fonte')
Q.col(130, 238, -170, -62, 0, 22); Q.fin()
cadran(repere((192, -40, 172), (0, -1, 0)), 30, 100, 80, 27, divisions=50, animer=(.14, .7))
Po = Lot('Potence_cadran')
Po.rev([(12, 0), (13, 6), (7, 10), (6, 134), (8, 136), (8, 141)], (192, -36, 0), UZ, 'fonte', 14); Po.cyl((192, -40, 172), (192, -30, 172), 31.5, 'fonte', 20); Po.boite(182, 202, -44, -30, 138, 146, 'fonte'); Po.col(184, 212, -50, -28, 0, 204); Po.fin()
# auvent sur deux poteaux : zinc dépareillé, pente vers la rue
Au = Lot('Auvent')
for x in (130, 250):
    Au.rev([(9, 0), (9, 5), (5.4, 9), (4.4, 250), (6, 254), (6, 262)], (x, -36, 0), UZ, 'fonte', 12)
    Au.barreau((x, -36, 266), (x, -172, 236), 6, 7, 'fer_noir', haut=(0, 0, 1)); Au.barreau((x, -38, 198), (x, -118, 247), 4, 4, 'fer_noir', haut=(1, 0, 0))
    Au.rivets([(x, -41, z) for z in (205, 240)], (0, -1, 0), 2.6, 'acier'); Au.col(x-6, x+6, -42, -30, 0, 262)
Au.barreau((130, -36, 212), (250, -36, 212), 6, 6, 'fer_noir'); Au.barreau((130, -36, 262), (256, -36, 262), 7, 7, 'fer_noir'); Au.barreau((122, -168, 237), (258, -168, 237), 6, 6, 'fer_noir')
xs = [122, 149, 176, 204, 231, 260]
for i, (a, b) in enumerate(zip(xs, xs[1:])):
    m = ('zinc', 'zinc', 'tole_rouillee', 'zinc', 'tole')[i]; y0 = -178+(6 if i == 3 else 0); dz = (i % 2)*1.2
    nappe(Au, (a-1, y0, 238+dz), (b+1, y0, 238+dz), (b+1, -28, 270+dz), (a-1, -28, 270+dz), m, 2)
    for u in (.3, .7):
        x = a+(b-a)*u; Au.barreau((x, y0, 241+dz), (x, -28, 273+dz), 4, 2.6, m, haut=(0, 0, 1))
    Au.rivets([((a+b)/2+v, -168, 243+dz) for v in (-9, 9)], (0, -.2, 1), 2, 'acier')
for x in np.arange(126, 256, 13): Au.boite(x, x+11, -179, -176.5, 226+(int(x) % 3), 239, 'tole' if x != 191 else 'tole_rouillee')
Au.fin()
glacons(Gl, (124, -178, 226), (258, -178, 226), 11, 22)
lanterne((158, -124, 251), 26, 90, 8.5, pose=False)
Pl = Lot('Plaques_poste')
Pl.boite(212, 254, -40, -38, 196, 228, 'email_blanc'); Pl.boite(210, 256, -38.5, -36, 194, 230, 'fonte'); Pl.fin()
for i, (t_, h_) in enumerate((('LE PRESSEUR PÈSE', 3.6), ('FER : 0,6 TH LE KILO', 3.2), ('CUIVRE AU TABLEAU', 3.2))): texte(t_, base3((233, -40.04, 221-i*9), (1, 0, 0), (0, -1, 0)), h_, 'encre' if i else 'encre_rouge', .5)

# ===================== 10. GLISSIÈRE à rouleaux, paquet, piles =====================
CH = [V3((0, -18, 79)), V3((2, -60, 70)), V3((12, -96, 58)), V3((60, -112, 46)), V3((130, -116, 32))]
Gs = Lot('Glissiere')
def cote(p, d, s): n = V3((-d.y, d.x, 0)).normalized(); return p+n*s
for i in range(len(CH)-1):
    a, b = CH[i], CH[i+1]; d = (b-a); d2 = d.normalized()
    for s in (-19, 19): Gs.barreau(cote(a, d2, s)+V3((0, 0, 2)), cote(b, d2, s)+V3((0, 0, 2)), 3, 9, 'fer_noir')
    n = max(2, int(d.length/11.5))
    for k in range(n):
        q = a+d*((k+.5)/n); Gs.cyl(cote(q, d2, -17), cote(q, d2, 17), 4.5, 'acier_poli' if (i+k) % 5 else 'fonte', 8); Gs.cyl(cote(q, d2, -22), cote(q, d2, 22), 1.6, 'laiton_mat', 6, False)
for p in (CH[2], CH[3], CH[4]):
    d2 = V3((1, -.2, 0)).normalized()
    for s in (-19, 19):
        q = cote(p, d2, s); Gs.barreau((q.x, q.y, 0), q+V3((0, 0, -2)), 5, 5, 'fer_noir', haut=(0, 1, 0)); Gs.boite(q.x-6, q.x+6, q.y-6, q.y+6, 0, 3, 'fonte', '-z')
Gs.boite(225, 231, -136, -96, 22, 40, 'fonte'); Gs.boite(224, 225.4, -131, -101, 27, 37, 'peinture_rouge')     # butée
Gs.col(-24, 150, -136, -40, 20, 52); Gs.fin()

def paquet(L, c, w, d, h, mat, rz=0., graine=0, plomb=True):
    """paquet écrasé : facettes de métaux mêlés, arêtes défoncées, roues et tubes aplatis pris dans la masse, deux feuillards, un plomb"""
    r = np.random.default_rng(graine); T = Matrix.Translation(V3(c))@Matrix.Rotation(rz, 4, 'Z'); n = 5
    mel = dict(laiton_mat=('laiton_mat', 'laiton_mat', 'laiton', 'cuivre', 'bronze'), cuivre=('cuivre', 'cuivre', 'laiton_mat', 'bronze', 'peinture_verte'),
               tole_rouillee=('tole_rouillee', 'tole_rouillee', 'fer_noir', 'tole', 'peinture_verte'), fer_noir=('fer_noir', 'tole', 'tole_rouillee', 'acier', 'peinture_noire'))[mat]
    w2, d2 = w/2, d/2
    G_ = {}                                              # une grille commune aux faces : le bloc reste fermé
    def pt(i, j, k):
        if (i, j, k) not in G_:
            p = V3((-w2+w*i/(n-1), -d2+d*j/(n-1), h*k/2))
            q = V3((r.uniform(-2.2, 2.2), r.uniform(-2.2, 2.2), r.uniform(-1.8, 1.8)*(min(1., h/8) if k else 0.)))
            G_[i, j, k] = p+q
        return G_[i, j, k]
    faces = []
    for i in range(n-1):
        faces += [[pt(i, 0, k), pt(i+1, 0, k), pt(i+1, 0, k+1), pt(i, 0, k+1)] for k in range(2)]+[[pt(i+1, n-1, k), pt(i, n-1, k), pt(i, n-1, k+1), pt(i+1, n-1, k+1)] for k in range(2)]
        faces += [[pt(n-1, i, k), pt(n-1, i+1, k), pt(n-1, i+1, k+1), pt(n-1, i, k+1)] for k in range(2)]+[[pt(0, i+1, k), pt(0, i, k), pt(0, i, k+1), pt(0, i+1, k+1)] for k in range(2)]
        faces += [[pt(i, j, 2), pt(i+1, j, 2), pt(i+1, j+1, 2), pt(i, j+1, 2)] for j in range(n-1)]
    for f in faces: L.add(mel[r.integers(5)], f, [(0, 1, 2, 3)], T=T)
    for u in (-w*.22, w*.24): L.boite(u-1., u+1., -d2-1.6, d2+1.6, -.2, h+1.4, 'encre', T=T)
    if plomb: L.rev([(3.2, 0), (2.4, 2)], T@V3((w*.24, -d2-1.5, h*.55)), T.to_3x3()@V3((0, -1, 0)), 'zinc', 8)
    for k in range(3):                                   # moignons : tube aplati, roue dentée, tringle tordue
        x = r.uniform(-w2+4, w2-4); m = mel[r.integers(5)]
        if k == 0: L.cyl(T@V3((x, -d2+2, h*.5)), T@V3((x+r.uniform(-5, 5), -d2-5, h*r.uniform(.3, .9))), r.uniform(1.4, 2.6), 'acier', 6)
        elif k == 1:
            o = T@V3((x, r.uniform(-4, 4), h+.6)); L.rev([(2, -.9), (6, -.9), (6, .9), (2, .9)], o, UZ, m, 9, False)
            for a in np.arange(7)*.9: L.boite(5.6, 8, -1.1, 1.1, -.9, .9, m, T=Matrix.Translation(o)@Matrix.Rotation(a, 4, 'Z'))
        else: L.tube([T@V3((x, -d2+3, h*.8)), T@V3((x+6, -d2-3, h*.7)), T@V3((x+3, -d2-4, h*.15)), T@V3((x+11, -d2-2, h*.3))], .9, m, 4)
paq = pivot('paquet', (184, -116, 26))
Pq = Lot('Paquet_sortant'); paquet(Pq, (184, -116, 22.5), 28, 28, 6.5, 'laiton_mat', -.1, 3); Pq.fin(paq)

St = Lot('Piles')
# tas de laiton devant : paquets posés à la volée, de travers
for i, (x, y, z, a, h) in enumerate(((46, -155, 0, .12, 8), (81, -159, 0, -.2, 6), (49, -153, 8.5, -.3, 6.5), (83, -154, 6.5, .34, 9), (55, -159, 15.5, .2, 7.5), (78, -156, 16, -.12, 6), (64, -154, 23.5, 1.25, 8))):
    paquet(St, (x, y, z), 29, 29, h, 'laiton_mat' if i % 3 != 1 else 'cuivre', a, 10+i, plomb=i > 3)
St.col(30, 100, -174, -140, 0, 32)
# tas de fer contre le pont : paquets épais, la dent de pignon qui dépasse
for i, (x, y, z, a, h) in enumerate(((240, -10, 0, .1, 13), (240, 25, 0, -.16, 10), (241, -7, 13.5, -.24, 10), (239, 24, 10.5, .2, 14), (240, 6, 25, 1.3, 12))):
    paquet(St, (x, y, z), 30, 29, h, 'tole_rouillee' if i % 3 else 'fer_noir', a, 30+i)
q = V3((223.5, -2, 27))
St.prisme([(0, -6), (0, 6), (-7, 3.6), (-9, 1.2), (-9, -1.2), (-7, -3.6)], 6, 'acier', T=Matrix(((1, 0, 0, q.x), (0, 0, -1, q.y+3), (0, 1, 0, q.z), (0, 0, 0, 1))), dos=True)
St.cyl((q.x-3, q.y-2.8, q.z), (q.x-3, q.y-4, q.z), 1.4, 'encre', 6)         # le poinçon de compagnie
St.col(222, 258, -26, 42, 0, 44); St.fin()

# ===================== 11. LEVIERS DE SECOURS, plaques, service =====================
Lv = Lot('Leviers')
Lv.boite(-106, -64, -90, -74, 0, 6, 'fonte'); Lv.boite(-104, -66, -88, -76, 6, 24, 'fonte'); Lv.boite(-104, -66, -89, -87, 23, 26, 'laiton_mat')
for i, (x, ang) in enumerate(((-97, .5), (-85, .2), (-73, .42))):
    pied = V3((x, -82, 16)); top = pied+V3((0, -52*sin(ang), 52*cos(ang))); d = (top-pied).normalized()
    Lv.barreau(pied, top, 4., 3., 'acier', haut=(1, 0, 0)); Lv.cyl(top-d*1.5, top+d*11, 2.8, ('laiton', 'laiton', 'peinture_rouge')[i], 8)
    Lv.cyl((x-4, -82, 16), (x+4, -82, 16), 3.6, 'bronze', 10)
Lv.col(-106, -64, -112, -72, 0, 74); Lv.fin()
for i, x in enumerate((-97, -85, -73)): texte(('I', 'II', 'III')[i], base3((x, -89.2, 14), (1, 0, 0), (0, -1, 0)), 7, 'laiton', 1.4)
# clé de serrage et burette posées sur le sommier
Sv = Lot('Outils'); Sv.barreau((24, -70, ZF+2), (70, -64, ZF+2), 4, 2.4, 'acier'); Sv.rev([(8, 0), (8, 2.4)], (72, -64, ZF+.8), UZ, 'acier', 8); Sv.boite(72, 82, -66, -62, ZF+.8, ZF+3.4, 'trou')
Sv.rev([(7, 0), (7.6, 12), (2.4, 18), (1.8, 21)], (-96, -44, ZF), UZ, 'cuivre', 12); Sv.cyl((-96, -44, ZF+20), (-86, -54, ZF+31), .9, 'laiton', 6); Sv.tube([(-101, -40, ZF+15), (-106, -36, ZF+11), (-101, -40, ZF+4)], 1, 'fer_noir', 4); Sv.fin()
plaque_id((62, -74.3, 30), (0, -1, 0), [('PRESSE À PAQUETS', 3.4), ('CONCESSION 4-0417', 2.4), ('OUVRIR : 12 TH', 3.2)], 34, 26)
graisseur((64, -71, 120), (0, -1, 0), 1.6); graisseur((-64, 44, 120), (0, -1, 0), 1.6)
# corde de manœuvre : chaîne de la soupape jusqu'au presseur
chaine([(-44, -4, 582), (-88, 40, 540), (-86, 40, 300), (-90, 34, 130)], pas=7, w=2.4, ferme=False, mat='acier')
Ch = Lot('Poignee_chaine'); Ch.rev([(5, -1), (6, 0), (5, 1)], (-90, 34, 124), (0, 1, 0), 'laiton', 10, False); Ch.fin()

# sémaphore sur la colonne gauche : « trémie pleine » pour la grue
sem = pivot('semaphore', (CG.x-20, CG.y, 570), axe=(0, 1, 0))
Se = Lot('Semaphore_fixe'); Se.boite(CG.x-24, CG.x-12, CG.y-6, CG.y+6, 558, 582, 'fonte'); Se.fin()
Se = Lot('Semaphore')
Se.cyl((CG.x-20, CG.y-10, 570), (CG.x-20, CG.y-6, 570), 6, 'laiton', 10); Se.barreau((CG.x-6, CG.y-8, 570), (CG.x-90, CG.y-8, 570), 7, 3, 'fer_noir', haut=(0, 1, 0))
Se.prisme([(-128, -13), (-74, -9), (-74, 9), (-128, 13), (-116, 0)], 3, 'peinture_rouge', T=Matrix(((1, 0, 0, CG.x), (0, 0, -1, CG.y-8), (0, 1, 0, 570), (0, 0, 0, 1))), dos=True)
Se.boite(CG.x-108, CG.x-100, CG.y-11.6, CG.y-10.8, 560, 580, 'email_blanc'); Se.rev([(6, 0), (5, 3)], (CG.x-10, CG.y-10, 570), (0, -1, 0), 'signal_rouge', 10)
Se.cyl((CG.x-20, CG.y-12, 570), (CG.x-20, CG.y, 570), 4, 'fonte', 8)
Se.fin(sem)
lampe((CG.x-10, CG.y-18, 570), 25, (1., .12, .05), 5., groupe='signal')
# lampe d'atelier sous la traverse : elle éclaire la chambre
lampe_ampoule((-34, -30, 396), (-.15, .1, -1), 4.2, True, 'laiton', 140, (1., .62, .28), 8.)
La = Lot('Potence_lampe'); La.tube([(-34, -30, 395.6), (-34, -30, 418), (-20, -14, 432)], 1.4, 'fer_noir', 6); La.rev([(16, 0), (14, 4), (5, 10), (3, 14)], (-34, -30, 392), UZ, 'peinture_verte', 14, False); La.fin()

# ===================== 12. BRAS-TRIEUR de service et ses trois bacs =====================
Ba = Lot('Bacs')
for i, (x0, x1, y0, y1, m, mats) in enumerate(((-256, -206, -172, -122, 'peinture_noire', ('laiton', 'laiton_mat', 'cuivre')), (-200, -150, -176, -126, 'tole', ('tole_rouillee', 'fer_noir', 'tole')), (-256, -212, -108, -64, 'peinture_rouge', ('acier', 'bronze')))):
    Ba.boite(x0, x1, y0, y1, 0, 3, m, '-z')
    for a, b, c, d in ((x0, x1, y0, y0+2.4), (x0, x1, y1-2.4, y1), (x0, x0+2.4, y0, y1), (x1-2.4, x1, y0, y1)): Ba.boite(a, b, c, d, 0, 46, m, '-z'); Ba.boite(a-1, b+1, c-1, d+1, 45, 48, 'fer_noir')
    Ba.rivets([(x, y0-.4, z) for x in (x0+5, x1-5) for z in (8, 38)], (0, -1, 0), 2, 'bronze')
    ferraille(Ba, ((x0+x1)/2, (y0+y1)/2, 30), (10, 10, 6), 9, mats); Ba.boite(x0+2, x1-2, y0+2, y1-2, 2, 27, mats[0]); Ba.col(x0, x1, y0, y1, 0, 48)
Ba.fin()
for i, (t_, x, y) in enumerate((('LAITON', -231, -172), ('FER', -175, -176), ('MATRICULE', -234, -108))): texte(t_, base3((x, y-.04, 28), (1, 0, 0), (0, -1, 0)), 6.5 if i < 2 else 5.4, 'email_blanc', .5)
# bras : épaule E, coude K, pince au repos au-dessus du bac des matricules
E = V3((-134, -112, 172)); L1, L2 = 108., 104.
B0 = V3((-232, -90, 100))
coude0 = cinematique2(E, B0, L1, L2, pli=(.2, -.3, 1))
Bs = Lot('Fut_bras'); Bs.rev([(19, 0), (20, 6), (12, 10), (9.5, 150), (13, 154), (13, 160)], (E.x, E.y, 0), UZ, 'fonte', 16); Bs.rivets([(E.x+16*cos(a), E.y+16*sin(a), 9) for a in np.arange(6)*pi/3], UZ, 3, 'acier'); Bs.col(E.x-14, E.x+14, E.y-14, E.y+14, 0, 176); Bs.fin()
ep = pivot('bras_epaule', E); co = pivot('bras_coude', coude0, ep); pc_ = pivot('bras_pince', B0, co)
def segment(nom, a, b, r, piv, mat):
    d = (b-a).normalized(); s = d.cross(UZ).normalized() if abs(d.z) < .98 else UX
    L = Lot(nom)
    for q in (-1, 1): L.barreau(a+s*q*(r+2), b+s*q*(r*.7+2), r*1.5, 3, mat, haut=s)
    L.cyl(a-s*(r+6), a+s*(r+6), r*.9, 'bronze', 12); L.cyl(a-s*(r+8), a+s*(r+8), r*.4, 'laiton', 8)
    L.cyl(a.lerp(b, .12)+V3((0, 0, r*1.2)), a.lerp(b, .62)+V3((0, 0, r*1.2)), 3.4, 'fer_noir', 8); L.cyl(a.lerp(b, .62)+V3((0, 0, r*1.2)), b.lerp(a, .08)+V3((0, 0, 2)), 1.8, 'acier_poli', 8)
    L.tube([a.lerp(b, t)+s*(r*.5)+V3((0, 0, -6-6*sin(t*pi))) for t in np.linspace(0, 1, 7)], 1.3, 'mailles', 4)
    for t in (.3, .7): L.cyl(a.lerp(b, t)-s*(r+1), a.lerp(b, t)+s*(r+1), 2, 'acier', 6)
    for t in (.12, .62, .92): L.barreau(a.lerp(b, t), a.lerp(b, t)+V3((0, 0, r*1.2+1)), 4, 3, 'fer_noir', haut=s)
    L.fin(piv)
segment('Humerus', E, coude0, 7.5, ep, 'peinture_verte')
segment('Avant_bras', coude0, B0, 5.5, co, 'laiton_mat')
with pris(ep):
    Lt = Lot('Epaule'); Lt.rev([(12, 0), (14, 3), (14, 9), (8, 14)], (E.x, E.y, E.z-12), UZ, 'laiton', 16); Lt.fin()
# pince à trois doigts et œil de tri
Pn = Lot('Pince')
Pn.rev([(7, -9), (9, -6), (9, 4), (5, 8)], (B0.x, B0.y, B0.z), UZ, 'fonte', 12)
for k in range(3):
    a = k*2.09+.4; u = V3((cos(a), sin(a), 0))
    Pn.barreau(B0+u*7+V3((0, 0, -6)), B0+u*15+V3((0, 0, -20)), 4, 3, 'acier', haut=u); Pn.barreau(B0+u*15+V3((0, 0, -20)), B0+u*5+V3((0, 0, -34)), 3.4, 2.6, 'acier_poli', haut=u)
Pn.cyl(B0+V3((3, -8, 3)), B0+V3((3, -15, 3)), 4.4, 'laiton', 10); Pn.cyl(B0+V3((3, -15, 3)), B0+V3((3, -16, 3)), 3.2, 'verre_ambre', 10)
Pn.fin(pc_)

for p_, d_, q_ in (((-34, -30, 396), (-.15, .1, -1), 4.2), ((-148, 93, 118), (0, .35, -1), 3.0)):      # collerette des ampoules
    d_ = V3(d_).normalized(); Cl = Lot('Collerette'); Cl.cyl(V3(p_)+d_*q_*.7, V3(p_)+d_*q_*1.15, q_*.68, 'laiton_mat', 8); Cl.fin()
# tas de ferraille en attente au pied de la trémie
Rb = Lot('Rebut_au_sol'); ferraille(Rb, (-180, 8, 8), (30, 34, 5), 26); ferraille(Rb, (-176, -54, 5), (18, 14, 3), 6); Rb.fin()
for o in bpy.context.scene.objects:                   # le tas repose sur le quai : rien ne le traverse
    if o.type == 'MESH' and o.name.startswith('Rebut_au_sol'):
        for v in o.data.vertices: v.co.z = max(v.co.z, .4)
# charge dans la chambre : dix poignées de ferraille, chacune poussée par les parois
VRAC = []
for i, (x, y, z) in enumerate(((-90, 2, 92), (-88, 26, 98), (-70, 12, 91), (-66, 30, 93), (-50, 0, 96), (-44, 22, 92), (-28, 8, 93), (-24, 30, 98), (-6, 2, 92), (-2, 24, 94))):
    pv = pivot('vrac%d' % i, (x, y, z)); Vr = Lot('Vrac%d' % i)
    ferraille(Vr, (x, y, z), (5, 5, 3), 4, e=.68); Vr.tube([(x, y, z+2), (x+4, y+1, z-3), (x+2, y+3, ZF+.5)], 1.3, 'acier', 4); Vr.fin(pv); VRAC.append((pv, V3((x, y, z))))
# la pièce triée : une plaque de matricule arrachée à son pignon
piece = pivot('piece_triee', (-232, -90, 70))
Pt = Lot('Piece_triee'); Pt.boite(-243, -221, -91.6, -90, 62, 76, 'email_blanc'); Pt.rivets([(x, -91.6, z) for x in (-240, -224) for z in (65, 73)], (0, -1, 0), 1.4, 'laiton')
Pt.rev([(3, -2), (9, -2), (9, 2), (3, 2)], (-232, -88, 62), UY, 'bronze', 10, False); Pt.fin(piece)
texte('4-0417', base3((-232, -91.7, 69), (1, 0, 0), (0, -1, 0)), 5.6, 'encre', .4)
attacher([o for o in bpy.context.scene.objects if o.type == 'FONT' and o.parent is None and (o.matrix_world.translation-V3((-232, -91.7, 69))).length < 9], piece)
Gl.fin()
# suie et calcaire : taches au sol sous les purges
for x, y, r in ((232, 146, 16), (134, 162, 12), (20, -92, 22), (146, -160, 10)):
    Ta = Lot('Tache'); n = 11; Ta.add('encre' if r > 14 else 'porcelaine', [(x, y, 1.9)]+[(x+r*rg.uniform(.5, 1.2)*cos(a), y+r*.7*rg.uniform(.5, 1.2)*sin(a), 1.2) for a in np.arange(n)*2*pi/n], [(0, i+1, (i+1) % n+1) for i in range(n)]); Ta.fin()

# ===================== 13. ANCRES =====================
ancre('poste', (-62, -138, 0), (0, 1, 0), metier='presseur')
ancre('interaction', (184, -172, 105), (0, -1, 0), action='vendre_rebut')
for i, p in enumerate(((184, -222, 0), (184, -320, 0), (184, -418, 0))): ancre('file', p, (0, 1, 0), rang=i)
ancre('accroche', (-64, 40, 560), (0, -1, 0), sorte='lanterne')

# ===================== 14. CYCLES =====================
def rampe(t, a, b): x = min(1, max(0, (t-a)/(b-a))); return x*x*(3-2*x)
def creneau(t, a, b, c, d): return rampe(t, a, b)-rampe(t, c, d)
def chemin(pts, u):
    k = min(len(pts)-2, int(u*(len(pts)-1))); v = u*(len(pts)-1)-k; return pts[k].lerp(pts[k+1], v)
def bras(cible, pli=(.2, -.3, 1)):
    k = cinematique2(E, cible, L1, L2, pli=pli); orienter(ep, E, coude0, E, k); orienter(co, coude0, B0, k, cible)
    placer(pc_); bpy.context.view_layer.update()
    orienter(pc_, B0, B0+UX*10, cible, cible+UX*10)
REPOS = V3((184, -116, 26))
CACHE = V3((0, 0, 70))                                # sous le dessus du sommier : invisible
def travail(t):
    w1 = 90*creneau(t, .08, .24, .78, .90); w2 = 30*creneau(t, .26, .38, .66, .76); w3 = 63*creneau(t, .40, .55, .60, .68)
    placer(p1, dx=w1); placer(p2, dy=-w2); placer(p3, dz=-w3)
    placer(porte_p, dz=42*creneau(t, .64, .70, .86, .93))
    # le vrac est chassé, serré puis écrasé par les trois parois ; la charge suivante tombe de la goulotte
    for i, (pv, c) in enumerate(VRAC):
        if t < .55:
            x = min(max(c.x, X0+11+w1), X1-10); y = min(c.y, Y1-12-w2); z = max(84., min(c.z, 150-w3-8))
            if t > .24: x = max(x, -1+(c.x % 5))
        elif t < .91: x, y, z = c.x, c.y, 55.
        else:
            u = rampe(t, .91+.004*i, .96+.004*i); x = -67+(c.x+67)*u; y = 14+(c.y-14)*u; z = 180+(c.z-180)*u*u
        placer(pv, x-c.x, y-c.y, z-c.z)
    # le paquet : pesé, enlevé, formé sous le plateau, poussé sur les rouleaux jusqu'à la bascule
    if t < .30: q = REPOS
    elif t < .52: q = CACHE
    elif t < .56: q = CACHE.lerp(V3((0, 0, 82)), rampe(t, .52, .55))
    elif t < .72: q = V3((0, 0, 82))
    else: q = chemin([V3((0, 0, 82))]+[p+V3((0, 0, 6)) for p in CH[:-1]]+[V3((134, -116, 33)), REPOS], rampe(t, .72, .88))
    d = q-REPOS; placer(paq, d.x, d.y, d.z)
    placer(p_pl, dz=-1.6*(1-creneau(t, .28, .31, .86, .89)))
    tourner(sem, y=38*creneau(t, .05, .12, .84, .92))
    haut_ = V3((-160, -52, 318)); mid = V3((-222, -100, 232))
    u = creneau(t, .08, .30, .52, .80)
    but = chemin([B0, mid, haut_], u); bras(but)
    # la plaque : prise dans la trémie, portée, lâchée dans le bac rouge
    if .30 <= t < .80: q = but+V3((0, 0, -30))
    elif .80 <= t < .86: q = (B0+V3((0, 0, -30))).lerp(V3((-232, -90, 8)), ((t-.80)/.06)**2)
    else: q = V3((-232, -90, 8))
    d = q-V3((-232, -90, 70)); placer(piece, d.x, d.y, d.z)
def repos(t):
    placer(p1); placer(p2); placer(p3); placer(porte_p); placer(paq); placer(p_pl, dz=-1.6)
    for pv, c in VRAC: placer(pv)
    b = B0+V3((10*sin(2*pi*t), 6*sin(4*pi*t), 9*(1-cos(2*pi*t))))
    tourner(sem, y=1.5*sin(2*pi*t)); bras(b)
    d = b+V3((0, 0, -30))-V3((-232, -90, 70)); placer(piece, d.x, d.y, d.z)
cycle('travail', 12., travail)
cycle('repos', 6., repos)

exporter(dict(titre='Presse à paquets', resume='La ferraille du quai réduite en paquets plombés de 30 kg', fiche='docs/ville/interieurs/presse-a-paquets.md', metier='presseur'), taille=(520, 360, 640), tolerer=('Graduation',))
