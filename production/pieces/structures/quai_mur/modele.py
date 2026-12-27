"""Quai de la Grise, tronçon répétable de 24 m (VIL-TRANS-CANAL).
Repère : X le long du quai, Y = 0 rive des terres (la rue de 6 m s'y raccorde), Y = -700 nez de quai, le canal au-delà ; z = 0 le pavé, l'eau à -160, la banquette à -200, le pied à -260.
Raccord : nez de fonte, mur, assises, conduites, rails de grue et caniveau courent d'un bout à l'autre à la même section en x = -1200 et x = 1200 ; rien d'autre ne touche les bouts.
La vapeur : conduite calorifugée sous le nez, piquage au pied du cabestan de passe, cylindre, pignon, roue, tambour, câble à la chaîne du fond ; échappement par la tuyère du cylindre, condensats dans la conduite basse.
L'eau de pluie : pavé en pente, caniveau, dalots sous le nez, gargouilles au canal."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime; from export import exporter
demarrer('quai_mur', 'structure')
X = 1200.; rg = np.random.default_rng(17); NEZ = -700.; EAU = -160.; BQ = -200.; FOND = -260.; RAILS = (-150., -550.)
RY = lambda a: Matrix.Rotation(a, 4, 'Y')

def extr(L, mat, sec, x0, x1, bouts=True):
    """profil (y, z) filé le long de X : monter côté canal, aller vers les terres, redescendre"""
    n = len(sec); V = [(x0, y, z) for y, z in sec]+[(x1, y, z) for y, z in sec]; per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(sec, float), axis=0).T))]*.01
    u = [(x0*.01, p) for p in per]+[(x1*.01, p) for p in per]; L.add(mat, V, [(j, n+j, n+j+1, j+1) for j in range(n-1)], u)
    if bouts: L.add(mat, V, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))])

def manivanne(c, n, R, axe0):
    """volant de vanne : jante rouge, quatre rayons, tige vers axe0"""
    Mv = repere(c, n); L = Lot('Vanne'); P = [Mv@V3((R*math.cos(t), R*math.sin(t), 0)) for t in np.linspace(0, 2*math.pi, 13)[:-1]]
    L.tube(P, R*.11, 'peinture_rouge', 5, True)
    for i in (0, 3, 6, 9): L.cyl(c, P[i], R*.07, 'peinture_rouge', 4, False)
    L.cyl(axe0, V3(c)+V3(n)*R*.14, R*.13, 'laiton', 6); L.fin()
def brides(p, d, r, l): 
    L = Lot('Corps_vanne'); p = V3(p); d = V3(d); L.cyl(p-d*l, p+d*l, r*1.25, 'laiton_mat', 8)
    for s in (-1, 1): L.cyl(p+d*s*l, p+d*s*(l+3), r*1.6, 'fonte', 8)
    L.fin()

# ================ 1. TABLIER : pavé bombé, ornières, reprises
P = Lot('Tablier'); xs = np.linspace(-X, X, 21); ys = [NEZ+22, -620, -568, -532, -455, -380, -310, -240, -168, -132, -96, -40, 0]
def zsol(x, y):
    ph = 2*math.pi*(x+X)/(2*X); z = -.4+(math.sin(ph*5+y*.013)+math.sin(ph*11-y*.021))*.35
    for o in (-240., -455.): z -= 1.6*math.exp(-((y-o)/22.)**2)
    if y in (0, NEZ+22) or abs(y+150) < 30 or abs(y+550) < 30: z = -.5
    return z
V = [(x, y, zsol(x, y)) for x in xs for y in ys]; m = len(ys)
P.add('pave', V, [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)], [(x*.01, y*.01) for x, y, z in V])
def pave(x, y, w, d, a, mat, h):
    c, s = math.cos(a), math.sin(a); z = zsol(x, y)
    q = [(x+c*u-s*v, y+s*u+c*v) for u, v in ((-w, -d), (w, -d), (w, d), (-w, d))]; r = [(x+(px-x)*.8, y+(py-y)*.8) for px, py in q]
    P.add(mat, [(px, py, z-1.5) for px, py in q]+[(px, py, z+h) for px, py in r], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], [(px*.01+a, py*.01) for px, py in q+r])
# nappes de pavés déchaussés ou refaits : là où les roues et les barres travaillent
for cx, cy, n, mat in ((-880, -330, 18, 'pave'), (-520, -250, 16, 'bitume'), (-140, -620, 18, 'pave'), (120, -330, 18, 'pave'), (470, -520, 14, 'pierre'), (610, -200, 12, 'pave'), (960, -450, 14, 'bitume'), (1060, -230, 12, 'pave'), (-1050, -640, 10, 'pave'), (260, -100, 8, 'pierre')):
    k = int(math.ceil(n**.5*1.4))
    for i in range(n):
        x = cx+((i % k)-k/2)*25+(i//k % 2)*12+rg.uniform(-2, 2); y = cy+(i//k-n/k/2)*16+rg.uniform(-1.5, 1.5)
        if abs(y+150) > 40 and abs(y+550) > 40 and NEZ+40 < y < -20: pave(x, y, 10.5, 6.6, rg.uniform(-.07, .07), mat, rg.uniform(.5, 2.2))
P.col(-X, X, NEZ+22, 0, -30, 0); P.fin()

# ================ 2. RIVE DES TERRES : tranchée couverte de trappes, caniveau à barreaux
T = Lot('Trappes')
x = -X+6
for k, l in enumerate((168, 150, 168, 120, 168, 168, 150, 132, 168, 168, 150, 168, 96, 168, 168)):
    if x+l > X-4: break
    mat = 'tole_rouillee' if k in (3, 11) else 'plaque_sol'
    if k == 6:     # trappe levée d'un coin : on voit la conduite de prise
        T.boite(x+2, x+l-2, -84, -44, -.4, .1, 'trou', '-z'); T.cyl((x, -56, 0), (x+l, -56, 0), 5, 'cuivre', 8); T.cyl((x, -72, -1), (x+l, -72, -1), 3, 'fer_noir', 6)
        T.boite(x+l*.5, x+l-2, -84, -44, 2.5, 4., mat)
        T.boite(x+l*.5, x+l*.5+3, -86, -84, 0, 4, 'fer_noir', '-z')
    else:
        T.boite(x+1.2, x+l-1.2, -86, -42, -1, 1.1+(k % 3)*.25, mat, '-z')
        for u in (x+14, x+l-14): T.boite(u-6, u+6, -66, -62, 1.1, 1.7+(k % 3)*.25, 'trou', '-z')
        for u in (x+l*.3, x+l*.7): T.boite(u-7, u+7, -43, -38, 0, 2.4, 'fonte', '-z')
    x += l
# caniveau : deux cornières et des barreaux
for y in (-112, -96): T.boite(-X, X, y-1.4, y+1.4, -.8, 1.2, 'fonte', '-z')
T.boite(-X, X, -110.6, -97.4, -.6, -.1, 'trou', '-z')
for x in np.arange(-X+19, X, 40.):
    if not (330 < x < 368): T.boite(x-1.6, x+1.6, -110.6, -97.4, -.5, .9, 'fer_noir', '-z-y+y')
T.fin()

# ================ 3. RAILS DE GRUE (voie de 4 m, continue d'un tronçon à l'autre)
R_ = Lot('Voie')
for yr in RAILS:
    for s in (-1, 1):
        x = -X
        while x < X-1:
            x1 = min(x+300, X); R_.boite(x+.5, x1-.5, yr+s*5.5 if s > 0 else yr-19, yr+19 if s > 0 else yr-5.5, -1.2, 1.1, 'fonte', '-z'); x = x1
    extr(R_, 'acier', [(yr-5.5, -.8), (yr-5.5, 1.6), (yr-1.8, 2.8), (yr-1.8, 6.8), (yr-3.6, 8), (yr-3.6, 10.6), (yr-2.2, 11.6), (yr+2.2, 11.6), (yr+3.6, 10.6), (yr+3.6, 8), (yr+1.8, 6.8), (yr+1.8, 2.8), (yr+5.5, 1.6), (yr+5.5, -.8)], -X, X, False)
    for x in np.arange(-X+100, X, 300.):
        for s in (-1, 1): R_.boite(x-5, x+5, yr+s*4.5-3.5, yr+s*4.5+3.5, .8, 3.6, 'fer_noir', '-z+y-y' if False else '-z'); R_.rivets([(x, yr+s*11, 1.1)], UZ, 2., 'acier', True)
    for x in np.arange(-X+300, X, 600.): R_.boite(x-16, x+16, yr-4.6, yr-3.2, 2.5, 9, 'fer_noir'); R_.boite(x-16, x+16, yr+3.2, yr+4.6, 2.5, 9, 'fer_noir')   # éclisses
R_.fin()

# ================ 4. NEZ DE QUAI EN FONTE : huit sabots de 3 m, joints boulonnés, un remplacé par une tôle
NZ = Lot('Nez')
SEC = [(-708, -22), (-712, -17), (-712, -10), (-707, -7), (-712, -3), (-714, 4), (-712, 9), (-706, 12.5), (-694, 13), (-686, 8), (-684, 1.2), (-676, 1.2), (-674, -.6), (-674, -22), (-708, -22)]
for k in range(8):
    x0 = -X+300*k; x1 = x0+300
    if k == 5:
        sec = [(a+1.5 if a < -690 else a, b) for a, b in SEC]; extr(NZ, 'tole_rouillee', sec, x0+.7, x1-.7)
        NZ.rivets([(x, -712.4, -6) for x in np.arange(x0+14, x1-8, 27)], (0, -1, 0), 2.6, 'acier'); NZ.rivets([(x, -696, 12.8) for x in np.arange(x0+20, x1-8, 34)], UZ, 2.6, 'acier')
    else:
        extr(NZ, 'fonte', SEC, x0+.7, x1-.7)
        NZ.boulon((x0+14, -680, 1.2), UZ, 2.4, 'fer_noir')
        NZ.rivets([(x, -712.05, -13.5) for x in np.arange(x0+50, x1-30, 66)], (0, -1, 0), 2.2, 'bronze', True)
for x in np.arange(-X+300, X, 300.): NZ.boite(x-7, x+7, -712.8, -684, -22, -17, 'fer_noir')
# plaques d'acier poli aux places où les câbles frottent
for x, l in ((-640, 90), (-60, 70), (455, 60), (1010, 110)): NZ.boite(x-l/2, x+l/2, -709, -690, 12.6, 14, 'acier_poli', '-z')
NZ.col(-X, X, -712, NEZ+22, -22, 12); NZ.fin()

# ================ 5. MUR : brique, assises de pierre, contreforts, banquette
F = pan((0, -690, FOND))
mur(F, 2*X, -22-FOND, mat='brique', ep=34, chants='', col=False, pas=150, suie=.6)
W = Lot('Assises')
extr(W, 'pierre', [(-698, -34), (-700, -30), (-700, -22), (-684, -20), (-684, -34), (-698, -34)], -X, X, False)
x = -X
for k in range(40):
    l = (136, 98, 160, 112, 144, 92)[k % 6]; x1 = min(x+l, X)
    if x >= X-1: break
    d = rg.uniform(0, 3.5); W.boite(x+1, x1-1, -701-d, -689, -178+(k % 2)*3, -146, 'pierre', '+y'); x = x1
W.boite(-X, X, -693, -689, -176, -150, 'bitume', '+y-x+x')                      # ligne d'eau grasse derrière les joints
W.boite(-X, X, -691.4, -689, -146, -132, 'cendre', '+y-x+x')                    # laisse de glace et de cendre
# contreforts inégaux, coiffés de pierre
for x, w, s, h in ((-985, 36, 22, -38), (-505, 30, 16, -92), (330, 40, 26, -36), (830, 30, 18, -70), (1115, 24, 12, -96)):
    W.boite(x-w, x+w, -690-s, -689, FOND, h, 'brique', '+y-z'); W.boite(x-w-4, x+w+4, -694-s, -689, h, h+8, 'pierre', '+y')
    W.boite(x-w-3, x+w+3, -693-s, -689, -200, -184, 'pierre', '+y')
# reprise de brique réfractaire après une brèche
for j in range(9): W.boite(600+rg.uniform(-14, 14)+(j % 2)*12, 770+rg.uniform(-18, 18), -691.6, -689, -130+j*9, -122+j*9, 'refractaire', '+y')
# banquette sous l'eau et ses blocs de rive
W.boite(-X, X, -862, -689, FOND, BQ, 'pierre', '+y-z-x+x', col=True)
x = -X
while x < X-1:
    l = rg.uniform(90, 150); x1 = min(x+l, X); W.boite(x+1.5, x1-1.5, -872, -850, FOND, BQ+rg.uniform(1, 6), 'pierre', '-z'); x = x1
W.col(-X, X, -700, -672, FOND, -30); W.fin()

# ================ 6. CONDUITES SOUS LE NEZ : vapeur calorifugée, condensats, colliers, fuite
C = Lot('Conduites'); YV = -708.
C.cyl((-X, YV, -56), (X, YV, -56), 10.5, 'laine_laitier', 10, False); C.cyl((-X, -700, -84), (X, -700, -84), 5.5, 'cuivre', 8, False)
for x in np.arange(-X+150, X, 300.):
    C.cyl((x-4, YV, -56), (x+4, YV, -56), 11.4, 'tole', 10); C.boite(x-3.5, x+3.5, -705, -689, -72, -66, 'fer_noir'); C.boite(x-3.5, x+3.5, -697, -689, -92, -66, 'fer_noir'); C.boite(x-2.5, x+2.5, -704, -696, -92, -88, 'fer_noir')
for x in (-640, 440, 935): C.cyl((x-35, YV, -56), (x+35, YV, -56), 11.9, 'tole_rouillee', 10)
for x in (-300, 660): C.cyl((x-3, YV, -56), (x+3, YV, -56), 15.5, 'fonte', 10); C.cyl((x+4, YV, -56), (x+10, YV, -56), 15.5, 'fonte', 10)
C.fin()
brides((1040, YV, -56), (1, 0, 0), 10.5, 12); manivanne((1040, -735, -56), (0, -1, 0), 14, (1040, YV, -56))
vapeur((-640, -720, -52), (0, -.6, .8), .25, .12, .6)

# ================ 7. DALOTS ET GARGOUILLES (pluie), exutoire voûté (purges tièdes)
G_ = Lot('Gargouilles')
for x in (-860, 349, 960):
    G_.boite(x-16, x+16, -716, -689, -34, -22, 'fonte'); G_.boite(x-13, x-9, -746, -714, -36, -26, 'fonte'); G_.boite(x+9, x+13, -746, -714, -36, -26, 'fonte'); G_.boite(x-13, x+13, -746, -714, -40, -35, 'fonte')
    G_.boite(x-7, x+7, -690.8, -689, -150, -40, 'cendre', '+y'); vapeur((x, -746, -38), (0, -.3, -1), .3, .05, .4, 'goutte') if x != 960 else None
G_.fin()
def exutoire(x, z, r):
    Mx = base3((x, -690, z), (1, 0, 0), (0, -1, 0))
    tour('Couronne', [(r, -2), (r, 9), (r+4, 12), (r+11, 9), (r+13, 2), (r+13, -2)], Mx, 'fonte', 14); tour('Noir', [(r+.6, .6), (0, .6)], Mx, 'trou', 14); 
    L = Lot('Grille_exutoire')
    for u in np.linspace(-r*.7, r*.7, 5): h = math.sqrt(r*r-u*u)+2; L.boite(x+u-1.6, x+u+1.6, -701, -697, z-h, z+h, 'fer_noir')
    L.boite(x-r-1, x+r+1, -699, -695, z-3, z+2, 'fer_noir'); L.boite(x-r*.5, x+r*.6, -691.6, -689, z-r-62, z-r-8, 'cendre', '+y'); L.fin()
exutoire(-640, -122, 30); vapeur((-640, -706, -128), (0, -1, .3), .5, .2, .5)
exutoire(900, -124, 19)

# ================ 8. ESCALIER VERS L'EAU : palier haut, volée le long du mur, palier bas à fleur d'eau
E = Lot('Paliers')
E.boite(-330, -210, -842, -706, -5, 0, 'plaque_sol', col=True)
E.boite(28, 205, -842, -700, -145, -140, 'plaque_sol', col=True)
for x0, x1, z in ((-330, -210, -5), (28, 205, -145)):
    for y in (-836, -708): E.boite(x0, x1, y-3, y+3, z-12, z, 'fer_noir')
for x in (-318, -222): E.barreau((x, -836, -12), (x, -692, -90), 8, 5, 'fer_noir', UZ); E.boite(x-5, x+5, -693, -689, -100, -74, 'fer_noir')
for x in (48, 192): E.cyl((x, -832, BQ-2), (x, -832, -148), 5, 'fonte', 8); E.cyl((x, -832, BQ-2), (x, -832, BQ+4), 9, 'fonte', 8)
for x in (-150, -60, 30):
    z = -140*(x+210)/240-20; E.barreau((x, -834, z), (x, -692, z-52), 7, 5, 'fer_noir', UZ); E.barreau((x, -836, z), (x, -690, z), 5, 7, 'fer_noir', UZ)
for x in (-212, 30): E.boite(x-2, x+2, -712, -704, -4 if x < 0 else -146, 0 if x < 0 else -140, 'laiton_mat')
# mousse de glace sur les premières marches mouillées
E.fin()
escalier(pan((30, -778, -140), (1, 0, 0)), larg=112, n=8, marche=(17.5, 30.0), gc='')
lisse_vol = Lot('Lisse_volee')
for i in range(0, 9, 2): x = 30-30*i; lisse_vol.cyl((x, -837, -140+17.5*i-3), (x, -837, -40+17.5*i), 2., 'fer_noir', 6)
lisse_vol.cyl((30, -837, -40), (-210, -837, 100), 2.6, 'laiton_mat', 7); lisse_vol.pente if False else None; lisse_vol.col(-210, 30, -842, -832, -140, 40); lisse_vol.fin()
def lisse_gc(pts, h=100.):
    L = Lot('Garde')
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        a, b = V3(a), V3(b); n = max(1, round((b-a).length/90))
        for k in range(n+1 if i == len(pts)-2 else n):
            p = a.lerp(b, k/n); L.cyl(p+V3((0, 0, -3)), p+V3((0, 0, h)), 2., 'fer_noir', 6)
        L.cyl(a+V3((0, 0, h)), b+V3((0, 0, h)), 2.6, 'laiton_mat', 7); L.cyl(a+V3((0, 0, h*.5)), b+V3((0, 0, h*.5)), 1.5, 'fer_noir', 5)
        L.col(min(a.x, b.x)-3, max(a.x, b.x)+3, min(a.y, b.y)-3, max(a.y, b.y)+3, a.z, a.z+h)
    L.fin()
lisse_gc([(-330, -704, 0), (-330, -838, 0), (-210, -838, 0)])
lisse_gc([(30, -838, -140), (203, -838, -140), (203, -706, -140)])
H_ = Lot('Hublot'); H_.cyl((120, -689, -40), (120, -700, -40), 13, 'fonte', 10); H_.cyl((120, -700, -40), (120, -706, -40), 9, 'lampe', 8)
for a in (-5, 0, 5): H_.boite(120+a-.9, 120+a+.9, -708, -699, -50, -30, 'fer_noir')
H_.fin(); lampe((120, -714, -44), puissance=45, portee=5, couleur=(1.0, .62, .26))
# anneaux d'amarrage
def anneau(p, R, incl=0.):
    x, y, z = p; A = Lot('Anneau'); A.boite(x-11, x+11, y-3, y+3, z-11, z+11, 'fonte'); A.rivets([(x+a, y-3, z+b) for a in (-7, 7) for b in (-7, 7)], (0, -1, 0), 2, 'fer_noir'); A.boite(x-3, x+3, y-9, y, z-1, z+6, 'fonte')
    A.tube([(x+R*math.sin(t), y-6-(1-math.cos(t))*R*incl, z+2-R+R*math.cos(t)) for t in np.linspace(0, 2*math.pi, 8)[:-1]], 2.6, 'acier', 4, True); A.fin()
for x, z, R in ((-430, -110, 16), (130, -112, 14), (460, -112, 17), (1050, -108, 15)): anneau((x, -691, z) if x != 130 else (x, -692, -112), R, .25)

# ================ 9. ÉCHELLES DE SAUVETAGE, arceaux de laiton au-dessus du nez
for x in (-750, 690):
    echelle(pan((0, -692, 0)), x, BQ, 8, larg=46, recul=27, crinoline=False)
    A = Lot('Arceaux')
    for s in (-23, 23): A.tube(coudes([(x+s, -719, 0), (x+s, -719, 96), (x+s, -668, 96), (x+s, -668, -1)], 20), 2.4, 'laiton_mat', 4)
    A.boite(x-27, x+27, -673, -663, -.5, 1.6, 'fonte', '-z'); A.fin()

# ================ 10. BOLLARDS, câble de rive
def bitte(x, y, h, r, mat='fonte'):
    tour('Bollard', [(r*1.55, -1), (r*1.55, 4), (r*1.3, 7), (r, 12), (r*.82, h*.5), (r*.9, h-20), (r*1.45, h-11), (r*1.5, h-5), (r*1.05, h), (0, h+2)], Matrix.Translation((x, y, 0)), mat, 8)
    L = Lot('Semelle'); L.boite(x-r*2, x+r*2, y-r*1.8, y+r*1.8, -1, 2.2, 'fer_noir', '-z'); [L.boulon((x+a*r*1.65, y+a*r*1.45, 2.2), UZ, 2.3, 'acier') for a in (-1, 1)] if h > 60 else None
    L.tube([(x+r*.92*math.cos(t), y+r*.92*math.sin(t), h*.42+2.5*math.sin(2*t)) for t in np.linspace(0, 2*math.pi, 6)[:-1]], 1.1, 'acier_poli', 3, True); L.col(x-r*1.3, x+r*1.3, y-r*1.3, y+r*1.3, 0, h); L.fin()
bitte(-1075, -628, 62, 17); bitte(-610, -632, 74, 20); bitte(60, -626, 62, 17); bitte(1085, -630, 70, 19, 'fer_noir')
# bitte double à traverse : on s'y assied, on y amarre en huit
bitte(815, -628, 58, 11); bitte(880, -628, 58, 11)
barre('Traverse', (800, -628, 42), (895, -628, 42), 4.5, 'acier_poli'); ancre('assise', (847, -628, 58), (0, 1, 0))
ancre('interaction', (-610, -575, 45), (0, -1, 0), action='amarrer')
def rive(xs, y=-668):
    L = Lot('Rive')
    for x in xs: L.cyl((x, y, -1), (x, y, 64), 3.2, 'fer_noir', 6); L.cyl((x, y, -1), (x, y, 3), 8, 'fonte', 6); L.cyl((x, y, 64), (x, y, 70), 5, 'laiton_mat', 6)
    for a, b in zip(xs, xs[1:]):
        L.tube([(a+(b-a)*t, y, 59-13*math.sin(math.pi*t)) for t in np.linspace(0, 1, 6)], 1.7, 'acier', 4); L.col(a, b, y-4, y+4, 0, 66)
    L.fin()
for g in ((-1165, -990, -810), (-690, -570, -505), (-180, -20, 125, 280, 395), (745, 790), (930, 1035, 1165)): rive(g)

# ================ 11. CABESTAN DE PASSE (VIL-TRANS-CANAL-03) : massif, roue de 96, pignon, moteur à vapeur
cx, cy = 505., -615.
tour('Massif', [(62, -2), (62, 8), (56, 14), (30, 16), (30, 23), (0, 23)], Matrix.Translation((cx, cy, 0)), 'fonte', 8)
V_ = Lot('Ancrages'); [V_.boulon((cx+54*math.cos(.39+i*math.pi/4), cy+54*math.sin(.39+i*math.pi/4), 13.6), UZ, 3.2, 'acier') for i in range(8)]; V_.fin()
piv = None
g1 = roue('Roue_cabestan', 2., 24, 8., Matrix.Translation((cx, cy, 28)), 'bronze', tours=.16, trou=8, bras=4)
gx = cx+36
roue('Pignon_cabestan', 2., 12, 10., Matrix.Translation((gx, cy, 28))@Matrix.Rotation(math.pi/12, 4, 'Z'), 'acier', tours=-.32, trou=3.5)
barre('Arbre_pignon', (gx, cy, 0), (gx, cy, 74), 3.6, 'acier_poli')
tambour = tour('Tambour', [(0, 33), (33, 33), (35, 37), (33, 41), (27, 48), (25, 68), (27, 88), (34, 93), (36, 98), (30, 102), (14, 104), (14, 112), (0, 113)], Matrix.Translation((cx, cy, 0)), 'fonte', 14)
rt = rotor(tambour, .16)
L = Lot('Spires')
for k, z in enumerate((53, 63, 73)):
    r = 27.+abs(z-68)*.12; L.tube([(cx+r*math.cos(t), cy+r*math.sin(t), z) for t in np.linspace(0, 2*math.pi, 13)[:-1]], 2.6, 'acier', 4, True)
for i in range(6): a = i*math.pi/3; L.boite(cx+8*math.cos(a)-2, cx+8*math.cos(a)+2, cy+8*math.sin(a)-2, cy+8*math.sin(a)+2, 112, 118, 'laiton', '-z')
attacher(L.fin(), rt)
barre('Axe_tambour', (cx, cy, 20), (cx, cy, 120), 5, 'acier_poli')
K = Lot('Cabestan_fixe')
# câble qui file au canal par un rouleau de nez
K.tube([(cx-26, cy-3, 58), (cx-31, -690, 32), (cx-31, -712, 24), (cx-31, -722, 10), (cx-31, -726, -60), (cx-33, -742, -172)], 2.6, 'acier', 6)
for x in (cx-44, cx-18): K.boite(x-2.5, x+2.5, -712, -684, 8, 30, 'fonte')
K.cyl((cx-44, -706, 19), (cx-18, -706, 19), 8, 'acier_poli', 10)
# manivelle en tête d'arbre et cylindre horizontal sur chevalet
K.cyl((gx+55, cy, 0), (gx+55, cy, 56), 7, 'fonte', 8); K.cyl((gx+55, cy, -1), (gx+55, cy, 4), 17, 'fonte', 8); K.boite(gx+32, gx+90, cy-11, cy+11, 51, 57, 'fonte')
K.cyl((gx+44, cy, 70), (gx+90, cy, 70), 14, 'cuivre', 12)
for x in (gx+43, gx+88): K.cyl((x, cy, 70), (x+5, cy, 70), 16.5, 'fonte', 12)
K.boite(gx+54, gx+80, cy-8, cy+8, 82, 92, 'fonte'); K.cyl((gx+67, cy, 90), (gx+67, cy, 98), 4, 'laiton', 8)
K.boite(gx+14, gx+44, cy-13, cy-10, 66, 74, 'acier'); K.boite(gx+14, gx+44, cy+10, cy+13, 66, 74, 'acier')
# vapeur : montée depuis la conduite, piquage au tablier ; échappement en tuyère
K.tube(coudes([(gx+100, -700, -56), (gx+100, -668, -40), (gx+100, -668, 70), (gx+100, cy, 70), (gx+88, cy, 70)], 14), 5.5, 'cuivre', 8)
K.cyl((gx+100, -668, -1), (gx+100, -668, 6), 12, 'fonte', 10)
K.tube(coudes([(gx+66, cy+10, 60), (gx+66, cy+40, 60), (gx+66, cy+40, 236)], 12), 4.5, 'fer_noir', 8); K.cyl((gx+66, cy+40, 228), (gx+66, cy+40, 240), 8, 'tole', 8); K.cyl((gx+66, cy+40, 244), (gx+66, cy+40, 249), 15, 'tole', 8, r2=2); K.boite(gx+65, gx+67, cy+31, cy+33, 238, 246, 'fer_noir'); K.cyl((gx+66, cy+40, 118), (gx+66, cy+40, 126), 7, 'fonte', 8); K.cyl((gx+66, cy+40, 180), (gx+100, -668, 70), 1.3, 'acier', 4, False); K.boite(gx+62, gx+70, cy+36, cy+44, -1, 62, 'fer_noir')
K.col(cx-52, cx+52, cy-52, cy+52, 0, 105); K.col(gx+20, gx+105, cy-22, cy+40, 0, 90); K.fin()
with_ = Lot('Piston'); with_.cyl((gx+6, cy, 70), (gx+50, cy, 70), 3, 'acier_poli', 8); with_.boite(gx+4, gx+18, cy-9, cy+9, 66, 74, 'acier')
anime(with_.fin(), Matrix(), (gx+6, cy, 70), (1, 0, 0), 'glisse', .32, amp=8)
mv = Lot('Manivelle'); mv.cyl((gx, cy, 70), (gx, cy, 76), 13, 'fonte', 14); mv.cyl((gx+8, cy, 74), (gx+8, cy, 80), 3, 'acier_poli', 8)
anime(mv.fin(), Matrix(), (gx, cy, 73), (0, 0, 1), 'tourne', -.32)
brides((gx+100, -668, 34), (0, 0, 1), 6, 8); manivanne((gx+100, -642, 34), (0, 1, 0), 11, (gx+100, -668, 34))
vapeur((gx+66, cy+40, 252), (0, 0, 1), .7, .18, 1.6, rythme=.32)
ancre('poste', (cx-10, cy+75, 0), (0, -1, 0), metier='cabestanier')
ancre('interaction', (gx+100, -650, 34), (0, -1, 0), action='ouvrir_vapeur')

# ================ 12. BOSSOIR À MAIN : fût, col de cygne, treuil à engrenages, croc au-dessus de l'eau
bx, by = -455., -625.
tour('Pied_bossoir', [(30, -2), (30, 6), (19, 12), (15, 30), (11, 40), (10, 200), (13, 204), (13, 214), (8.5, 220), (0, 221)], Matrix.Translation((bx, by, 0)), 'fonte', 12)
V_ = Lot('Ancrages2'); [V_.boulon((bx+25*math.cos(i*math.pi/3), by+25*math.sin(i*math.pi/3), 6.2), UZ, 2.6, 'acier') for i in range(6)]; V_.fin()
B = Lot('Bossoir')
col_ = [(bx, by, 205), (bx, by-3, 280), (bx, by-30, 335), (bx, by-95, 368), (bx, by-170, 362), (bx, by-222, 340)]
B.tube(lissage(col_, 16), 7.5, 'peinture_noire', 8, False, True)
B.tube([(bx, by+4, 214), (bx, by-95, 366)], 2.2, 'acier', 5); B.tube([(bx, by-95, 366), (bx, by-95, 376)], 4, 'fonte', 6)
for y, z in ((by-222, 336), (by-6, 300)):
    B.boite(bx-7, bx-5, y-9, y+9, z-11, z+9, 'fer_noir'); B.boite(bx+5, bx+7, y-9, y+9, z-11, z+9, 'fer_noir'); B.cyl((bx-5, y, z-4), (bx+5, y, z-4), 9, 'bronze', 12)
B.tube([(bx, by+15, 104), (bx, by+12, 290), (bx, by-6, 312), (bx, by-222, 342), (bx, by-231, 332), (bx, by-231, 120)], 1.3, 'acier', 5)
B.cyl((bx, by-231, 106), (bx, by-231, 122), 6, 'fonte', 8); B.tube([(bx, by-231, 106), (bx, by-231, 92), (bx, by-238, 85), (bx, by-246, 90), (bx, by-245, 100)], 2.6, 'acier', 6, False, True)
# flasques du treuil
for x in (bx-18, bx+18): B.boite(x-2, x+2, by+4, by+28, 86, 124, 'fonte')
B.boite(bx-20, bx+20, by+4, by+10, 90, 96, 'fer_noir'); B.cyl((bx-16, by+17, 104), (bx+16, by+17, 104), 8, 'acier', 10)
B.col(bx-18, bx+18, by-18, by+30, 0, 220); B.fin()
Mg = base3((bx+22.5, by+17, 104), (0, 1, 0), (1, 0, 0))
roue('Treuil_roue', .8, 18, 3.5, Mg, 'laiton_mat', trou=3)
M2, ph = engrener(Mg, .8, 18, 12, math.radians(52))
roue('Treuil_pignon', .8, 12, 4.5, M2@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.6)
p2 = M2.translation; barre('Arbre_manivelle', (bx-18, p2.y, p2.z), (bx+32, p2.y, p2.z), 1.8, 'acier_poli'); barre('Manivelle', (bx+31, p2.y, p2.z), (bx+31, p2.y+19, p2.z-8), 1.8, 'acier'); barre('Poignee', (bx+30, p2.y+19, p2.z-8), (bx+47, p2.y+19, p2.z-8), 2.4, 'laiton')
barre('Arbre_treuil', (bx-18, by+17, 104), (bx+27, by+17, 104), 2.6, 'acier_poli')
ancre('poste', (bx+45, by+70, 0), (-.3, -1, 0), metier='treuilleur')
ancre('interaction', (bx+40, p2.y+19, p2.z-8), (0, 1, 0), action='tourner_treuil')

H_ = Lot('Charge'); hy = by-245                    # fagot de tôles de rebut resté au croc
for dx, dz in ((-30, 0), (30, 0)): H_.tube([(bx, hy, 92), (bx+dx, hy, 58)], 1.2, 'acier', 4)
for k in range(5): H_.boite(bx-38+rg.uniform(-4, 4), bx+38+rg.uniform(-4, 4), hy-19+rg.uniform(-3, 3), hy+19+rg.uniform(-3, 3), 34+k*5, 38+k*5, ('tole_rouillee', 'tole', 'tole_rouillee', 'fer_noir', 'tole')[k])
for dx in (-24, 24): H_.boite(bx+dx-2.5, bx+dx+2.5, hy-22, hy+22, 32, 59, 'fer_noir')
H_.fin()

# ================ 13. REPÈRE DES EAUX : mât à lanterne, cadran à flotteur, plaque de rue
mx, my = 975., -640.
tour('Mat', [(24, -2), (24, 8), (13, 16), (9, 40), (7, 255), (10, 258), (10, 266), (4, 272), (4, 286), (0, 292)], Matrix.Translation((mx, my, 0)), 'fonte', 10)
S = Lot('Mat_acc'); S.tube(coudes([(mx, my, 252), (mx, my+2, 268), (mx-48, my+2, 268)], 10), 2.6, 'fer_noir', 6); S.tube([(mx, my, 222), (mx-36, my+2, 268)], 1.4, 'fer_noir', 5)
# puits du flotteur contre le mur et tige qui remonte au cadran
S.cyl((mx+55, -700, -215), (mx+55, -700, -36), 9, 'tole', 10); [S.boite(mx+44, mx+66, -700, -688, z-3, z+3, 'fer_noir') for z in (-200, -110, -44)]
S.tube(coudes([(mx+55, -700, -40), (mx+55, -690, -4), (mx+55, -650, 30), (mx+55, my, 142), (mx+10, my, 142)], 16), 1.8, 'acier', 5)
S.cyl((mx+55, -660, -1), (mx+55, -660, 46), 3, 'fer_noir', 6)
S.boite(mx-11, mx+11, my+4, my+12, 128, 158, 'fonte'); S.boite(mx-46, mx+46, my+5, my+9, 196, 224, 'fer_noir')
S.col(mx-14, mx+14, my-14, my+14, 0, 280); S.fin()
cadran(base3((mx, my+11.3, 143), (-1, 0, 0), (0, 1, 0)), 17, 4, 3, 1.6, 8, animer=(.04, .2))
panneau('rue_gueuse', (mx, my+9.6, 210), (0, 1, 0), 90)
lanterne((mx-48, my+2, 266), 14, puissance=110, portee=11)
ancre('interaction', (mx, my+40, 140), (0, -1, 0), action='lire_niveau')

# ================ 14. BORNE DU PÉAGE DE LA CHAÎNE
px, py = -900., -608.
Q = Lot('Borne'); Q.boite(px-21, px+21, py-17, py+17, -1, 10, 'pierre', '-z'); Q.boite(px-15, px+15, py-12, py+12, 10, 112, 'fonte'); Q.boite(px-19, px+19, py-16, py+16, 112, 119, 'fonte'); Q.boite(px-12, px+12, py-9, py+9, 119, 128, 'fonte')
Q.boite(px-10, px+10, py+12, py+13.6, 92, 108, 'laiton_mat'); Q.boite(px-6, px+6, py+13.6, py+14.4, 99, 101.4, 'trou'); Q.boite(px-9, px+9, py+12, py+22, 44, 48, 'laiton'); Q.boite(px-9, px+9, py+20, py+22, 48, 54, 'laiton')
Q.rivets([(px+a, py+12, b) for a in (-11, 11) for b in (20, 50, 80)], (0, 1, 0), 2, 'bronze'); Q.col(px-19, px+19, py-16, py+16, 0, 128); Q.fin()
plaque_id((px, py+12.0, 74), (0, 1, 0), [('PAIE 2 TH', 4.4)], 28, 9)
ancre('interaction', (px, py+40, 100), (0, -1, 0), action='payer_peage'); ancre('file', (px, py+75, 0), (0, -1, 0), rang=0); ancre('file', (px+20, py+150, 0), (0, -1, 0), rang=1)

def tache(x, y, a, b, mat, z=.35):
    V = []
    for i in range(9):
        t = i*2*math.pi/9; q = rg.uniform(.55, 1.25); u, v = x+a*q*math.cos(t), y+b*q*math.sin(t); V.append((u, v, zsol(u, v)+z))
    U.add(mat, V, [tuple(range(9))], [(u*.01, v*.01) for u, v, w in V])
U = Lot('Usure')
# huile sous le treuil, le cabestan et les paliers de la grue ; flaques ; suie au pied du brasero
for x, y, a, b in ((-440, -560, 55, 30), (540, -540, 70, 42), (500, -690, 36, 16), (-190, -150, 60, 12), (260, -550, 90, 13), (-700, -550, 45, 10), (900, -150, 70, 11), (-900, -560, 30, 40)): tache(x, y, a, b, 'bitume')
for x, y, a, b in ((-80, -205, 38, 24), (690, -430, 52, 30), (-760, -200, 30, 22)):     # tôles de réparation rivetées
    z = zsol(x, y); U.boite(x-a, x+a, y-b, y+b, z-1, z+1.8, 'plaque_sol', '-z'); U.rivets([(x+i*(a-6), y+j*(b-6), z+1.8) for i in (-1, 0, 1) for j in (-1, 1)], UZ, 2.4, 'acier', True)
# traces de traîne des barres sur le pavé, du quai vers la rue
for x in (-560, -538, 60, 84, 1090): tache(x, -330+rg.uniform(-60, 60), 7, 140, 'cendre', .45)
U.fin()

# ================ 15. CE QUI TRAÎNE : câble lové, gaffes, charbon répandu, cendre
D = Lot('Lovage')
pts = [(245+(34-7*(i//24)+i*-.02)*math.cos(i*math.pi/12), -615+(34-7*(i//24)-i*.02)*math.sin(i*math.pi/12)*.92, 1.4+(i//24)*3.4+i*.03) for i in range(0, 56, 2)]
D.tube([(188, -672, 16), (205, -640, 3)]+pts, 2.6, 'acier', 4)
for j, y in enumerate((-384, -372)):
    D.cyl((-1150, y, 1.4+j*2.4), (-840, y-18, 1.4+j*2.4), 2.6, 'fer_noir', 6); D.tube([(-840, y-18, 1.4+j*2.4), (-826, y-19, 1.4+j*2.4), (-822, y-27, 1.4+j*2.4), (-832, y-30, 1.4+j*2.4)], 1.6, 'acier', 5)
def morceau(x, y, z, r):
    V = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, .8), (0, 0, -.5)], float)*r*rg.uniform(.6, 1.3, (6, 1)); a = rg.uniform(0, 6.3); c, s = math.cos(a), math.sin(a); V = V@np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
    D.add('charbon', V+(x, y, z), [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
for cx_, cy_, n, sp in ((-260, -250, 9, 55), (760, -310, 3, 90)):
    for i in range(n):
        a = rg.uniform(0, 6.3); q = abs(rg.normal(0, .5)); morceau(cx_+math.cos(a)*q*sp*1.6, cy_+math.sin(a)*q*sp, max(0, 1-q)*9+.5, rg.uniform(3, 8))
D.fin()
depot(-330, -190, -300, -200, -.5, 9, 'cendre', 3)
for x0, x1, y0, y1, e, g in ((-1190, -720, -30, -6, 6, 1), (-60, 420, -34, -4, 5, 2), (640, 1180, -28, -5, 7, 4), (-560, -420, -684, -650, 3, 5), (1000, 1160, -600, -572, 3, 6)): depot(x0, x1, y0, y1, -.6, e, 'cendre', g)

# ================ 16. AU RAS DE L'EAU : défenses de chaîne pendues au nez, laisse de suie et de glace
Ch = Lot('Defenses'); YC = -724.
def maillon(a, b, plat_):
    a, b = V3(a), V3(b); d = b-a; l = d.length; d.normalize(); n = V3((-d.z, 0, d.x)); m = (a+b)/2
    Mx = Matrix(((d.x, 0, n.x, m.x), (d.y, 1, n.y, m.y), (d.z, 0, n.z, m.z), (0, 0, 0, 1)))
    w, e = (5.2, 1.6) if plat_ else (1.6, 4.6)          # un maillon de face, le suivant de chant
    Ch.boite(-l*.64, l*.64, -e, e, -w, w, ('fer_noir', .25) if plat_ else ('fonte', .3), '-x+x', Mx)
for x0, x1, fond in ((-1160, -985, -122), (-570, -395, -132), (548, 668, -104), (752, 878, -128), (1085, 1190, -112)):
    for x in (x0, x1): Ch.boite(x-6, x+6, YC-4, -698, -30, -17, 'fonte')
    n = int((x1-x0+1.5*(-24-fond))/15); P_ = [(x0+(x1-x0)*t, YC, -26+(fond+26)*(1-(2*t-1)**2)) for t in np.linspace(0, 1, n+1)]
    for i, (a, b) in enumerate(zip(P_, P_[1:])): maillon(a, b, i % 2 == 0)
Ch.fin()
Gl = Lot('Laisse')
def lese(mat, y, z0, dz0, z1, dz1, pas=44.):
    """bande irrégulière contre le mur : la marque que l'eau laisse en montant et en baissant"""
    xs_ = np.linspace(-X, X, int(2*X/pas)+1); n = len(xs_); b = z0+rg.normal(0, dz0, n); h = z1+rg.normal(0, dz1, n); b[[0, -1]] = z0; h[[0, -1]] = z1
    Gl.add(mat, [(x, y, v) for x, v in zip(xs_, b)]+[(x, y, v) for x, v in zip(xs_, h)], [(i, i+1, n+i+1, n+i) for i in range(n-1)], [(x*.01, v*.01) for x, v in zip(xs_, b)]+[(x*.01, v*.01) for x, v in zip(xs_, h)])
lese(('bitume', .9), -691.9, -148, 2, -112, 9, 70.)     # suie et huile du canal
lese(('email_blanc', .7), -706.5, -167, 2, -146, 4, 60.)    # bourrelet de glace à la flottaison
Gl.boite(-X, X, -706.5, -700, -160, -156, ('email_blanc', .5), '+y-x+x')
for x, w, s_, h in ((-985, 36, 22, -38), (-505, 30, 16, -92), (330, 40, 26, -36), (830, 30, 18, -70), (1115, 24, 12, -96)):
    Gl.boite(x-w-5, x+w+5, -697-s_, -690, -166, -148, ('beton', .0), '+y')
for x0, z, n in ((-862, -36, 5), (-640, -149, 6), (347, -36, 4), (900, -140, 5), (-1040, -20, 6), (610, -20, 5), (-240, -20, 4), (1150, -20, 4)):   # glaçons aux gargouilles et sous le nez
    for i in range(n):
        x = x0+i*rg.uniform(4, 8); y = -712. if z == -20 else (-744. if z == -36 else -702.); l = rg.uniform(6, 26); r = rg.uniform(1.4, 3.)
        Gl.add(('zinc', .2), [(x-r, y-r*.6, z+1), (x+r, y-r*.6, z+1), (x, y+r, z+1), (x, y, z-l)], [(0, 3, 1), (1, 3, 2), (2, 3, 0)])
Gl.fin()

exporter(dict(titre='Quai de la Grise', resume='Vingt-quatre mètres de quai : nez de fonte, cabestan de passe, bossoir, péage de la chaîne, escalier vers l\'eau', fiche='docs/ville/transports/canaux-et-aeroport.md'), taille=(2400, 900, 0), au_sol=False, tolerer=('Graduation',))
