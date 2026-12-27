"""Bascule publique de la chaussée de la Gueuse (VIL-INT-BASC), variante exacte du tronçon sol_chaussee (16 x 12 m, mêmes coupes aux deux bouts).
Tablier de fonte de 3 x 4 m coupé par la voie, joint de 2 cm, porté par quatre couteaux sur le grand fléau couché dans la fosse ; regard vitré à l'ouest ;
tringle sous grille jusqu'au trottoir ouest, renvoi d'équerre, cabine du peseur (x -800 à -620, y 360 à 480) coiffée du grand cadran en tonnes,
petit cadran à boulon et sa dalle de 80 x 80 au sud.
Effort : essieu -> champignon -> tablier -> quatre couteaux -> fléau -> chevalets -> radier. Mesure : fléau -> tringle -> pendule à deux masses -> crémaillère -> aiguille.
Frein : pot à huile au pied de la cabine. Chaleur : huile du frein, poêle du peseur (cheminée). Entretien : le peseur (balai, burette, goupille)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('bascule_publique', 'structure')
A = np.random.default_rng(1107); sin, cos, pi = math.sin, math.cos, math.pi
Y = 600.; G = Lot('Sol')

# ---------------- outils
def rect(x0, x1, y0, y1): return [(x0,y0), (x1,y0), (x1,y1), (x0,y1)]
def plat(L, mat, x0, x1, y0, y1, z): L.add(mat, [(x,y,z) for x,y in rect(x0,x1,y0,y1)], [(0,1,2,3)])
def bande(L, mat, x0, z0, x1, z1, y0=-Y, y1=Y):
    """pan continu le long de Y entre les arêtes (x0, z0) et (x1, z1) ; la face visible est à gauche du tracé vu de l'avant"""
    d = math.hypot(x1-x0, z1-z0); u, v = (x1-x0)/d*.25, (z1-z0)/d*.25; x0, x1, z0, z1 = x0-u, x1+u, z0-v, z1+v     # les pans voisins se mordent
    L.add(mat, [(x0,y0,z0), (x1,y0,z1), (x1,y1,z1), (x0,y1,z0)], [(0,1,2,3)])
def miroir(L, mat, x0, z0, x1, z1, s, **k):
    if s > 0: bande(L, mat, x0, z0, x1, z1, **k)
    else: bande(L, mat, -x1, z1, -x0, z0, **k)
def dalle(L, P, z, mat, ch=1.3, prof=4.4, inc=(0,0)):
    """dalle convexe (sens direct) à arête abattue ; rend la fonction cote(x, y, h)"""
    P = np.array(P, float); c = P.mean(0); d = P-c; q = c+d*(1-ch*1.41/np.linalg.norm(d, axis=1)[:,None]); k = len(P)
    f = lambda x, y, h=0.: z+h+(x-c[0])*inc[0]+(y-c[1])*inc[1]
    L.add(mat, [(*a, f(*a)) for a in q]+[(*a, f(*a)-prof) for a in P], [tuple(range(k))]+[(i+k, (i+1) % k+k, (i+1) % k, i) for i in range(k)])
    return f
SEG = {'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'}
def nombre(L, t, x, y, f, a=0, h=16., mat=('acier_poli', .15), barre_=False):
    """chiffres venus de fonte, segments en relief, dessus poli ; centre (x, y), lus en regardant vers +Y après rotation a"""
    w, e, pas = h*.5, h*.15, h*.8; c, s = cos(a), sin(a)
    def q(u0, u1, v0, v1):
        P = [(x+c*u-s*v, y+s*u+c*v) for u, v in rect(u0,u1,v0,v1)]; L.add(mat, [(*p, f(*p, .45)) for p in P], [(0,1,2,3)])
    n = len(t)
    L.add(mat, [(x-1, y, f(x-1, y, h_)) for h_ in (.45, -.6)]+[(x+1, y, f(x+1, y, h_)) for h_ in (-.6, .45)], [(0,1,2,3)])      # la tige de coulée qui tient les chiffres
    for i, ch in enumerate(t):
        u = (i-(n-1)/2)*pas-w/2
        if ch == '1': q(u+w-e, u+w, -h/2, h/2); q(u+w*.3, u+w-e, h/2-e, h/2); continue
        m = dict(a=(u,u+w,h/2-e,h/2), b=(u+w-e,u+w,.3,h/2-e-.2), c=(u+w-e,u+w,-h/2+e+.2,-.3), d=(u,u+w,-h/2,-h/2+e), e=(u,u+e,-h/2+e+.2,-.3), f=(u,u+e,.3,h/2-e-.2), g=(u,u+w,-e/2,e/2))
        for k in SEG.get(ch, ''): q(*m[k])
    if barre_: q(-n*pas/2-2, n*pas/2+2, -1., 1.)

def dalle_striee(L, x0, x1, y0, y1, num=None, sens=1, casse=None, inc=(0,0), z=None, vieux=None, suie=None, style='stries'):
    """dalle de fonte de 1,5 m : cadre lisse, fond de cendre tassée, stries polies là où roulent les convois, numéro de pose, deux trous de levage"""
    z = A.uniform(-.55, 0) if z is None else z; P = rect(x0+1, x1-1, y0+1, y1-1)
    if casse == 'ne': P = P[:2]+[(x1-1, y1-30), (x1-36, y1-1)]+P[3:]
    f = dalle(L, P, z, ('fonte', float(A.choice([.1,.3,.5])) if suie is None else suie), inc=inc)
    if casse == 'ne': L.add(('cendre', .5), [(x1-37, y1, -1.6), (x1, y1-31, -1.7), (x1, y1, -.6)], [(0,1,2)])
    marge = 29 if num or casse else 8; a, b, c, d = x0+8, x1-8, y0+8, y1-marge
    if d-c < 40: c, d = y0+7, y1-7
    if style == 'losange':                        # dalle de remplacement, à larmes : fonte d'un autre creuset
        L.add(('plaque_sol', float(A.choice([.15,.5]))), [(x, y, f(x, y, h_)) for (x, y), h_ in zip(rect(a,b,c,d), (-.3, .2, .2, .2))], [(0,1,2,3)])
    else: L.add(('cendre', .95), [(x, y, f(x, y, .08)) for x, y in rect(a,b,c,d)], [(0,1,2,3)])
    W, H = ((d-c, b-a) if sens else (b-a, d-c)); n = max(3, round(W/(24 if x1-x0 < 70 else 18.5)))
    for k in range(n if style == 'stries' else 0):
        u = (k+.5)*W/n; w = min(4.4, W/n*.27)
        if style == 'stries' and num is None and A.random() < .07: continue      # strie cassée net
        X_ = abs(a+u) if not sens else abs((a+b)/2)
        roule = (150 < X_ < 215 or 285 < X_ < 350 or X_ > 480) if not sens else ((150 < X_ < 242 or X_ > 440) and A.random() < .55)
        base_ = [(u-w, 1.), (u+w, 1.), (u+w, H-1.), (u-w, H-1.), (u, 3.), (u, H-3.)]
        V = [(a+u_, c+v_) if not sens else (a+v_, c+u_) for u_, v_ in base_]
        F = [(1,2,5,4), (3,0,4,5)]
        L.add(('acier', float(A.choice([.45,.6]))) if roule else ('fonte', float(A.choice([.1,.45]))), [(*p, f(*p, h)) for p, h in zip(V, (.05,.05,.05,.05,1.1,1.1))], [t[::-1] for t in F] if sens else F)
    if style == 'stries' and A.random() < .3:                # la cendre tient encore entre les stries, là où aucune roue ne passe
        u0_ = A.uniform(0, .5); u1_ = u0_+A.uniform(.3, .5); v0_ = A.uniform(0, .6); v1_ = v0_+A.uniform(.25, .4)
        q = [(a+(b-a)*u_, c+(d-c)*v_) for u_, v_ in ((u0_, v0_+.05), (u1_, v0_), (u1_-.07, v1_), (u0_+.04, v1_-.06))]
        L.add(('cendre', float(A.choice([.6, .9]))), [(x, y, f(x, y, .8)) for x, y in q], [(0,1,2,3)])
    if num or casse:
        for x in ((x0+13, x1-13) if x1-x0 > 100 else ()):
            if casse == 'ne' and x > (x0+x1)/2: continue
            L.add('trou', [(*p, f(*p, .15)) for p in rect(x-4, x+4, y1-17, y1-13)], [(0,1,2,3)])
            L.add('trou', [(x+a_, y1-13, f(x+a_, y1-13, h_)) for a_, h_ in ((-4, .15), (-4, -2), (4, -2), (4, .15))], [(0,1,2,3)])   # paroi du trou
    if num:
        cx = (x0+x1)/2+(22 if vieux else 0); nombre(L, num, cx, y1-15, f, 0, 16.)
        if vieux: nombre(L, vieux, cx-62, y1-15, f, 0, 13., ('fonte', .1), True)
    return f



# ---------------- découpes : la bascule, le regard et la tringle prennent la place des dalles
H_BASC = (-160., 160., -210., 210.); H_REG = (-262., -160., -60., 60.)
H_CAN = (-704., -262., -13., 13.); H_CANN = (-704., -676., 13., 362.); H_PERS = (-755., -665., 265., 355.)
TROUS = [H_BASC, H_REG, H_CAN, H_CANN, H_PERS]
def soustraire(r, trous=TROUS):
    P = [tuple(r)]
    for a, b, c, d in trous:
        Q = []
        for x0, x1, y0, y1 in P:
            if x1 <= a or x0 >= b or y1 <= c or y0 >= d: Q.append((x0,x1,y0,y1)); continue
            if x0 < a: Q.append((x0, a, y0, y1))
            if x1 > b: Q.append((b, x1, y0, y1))
            u, v = max(x0, a), min(x1, b)
            if y0 < c: Q.append((u, v, y0, c))
            if y1 > d: Q.append((u, v, d, y1))
        P = Q
    return P
def libre(x, y, r=0.):
    return not any(a-r < x < b+r and c-r < y < d+r for a, b, c, d in TROUS+[(-800., -618., 355., 485.)])
def plan_troue(mat, x0, x1, z):
    x0, x1 = sorted((x0, x1))
    for a, b, c, d in soustraire((x0, x1, -Y, Y)): plat(G, mat, a, b, c, d, z)
def bm(mat, x0, z0, x1, z1, s):
    """bande en miroir interrompue là où passe la tringle"""
    u, v = sorted((s*x0, s*x1))
    iv = [(-Y, -13.), (13., Y)] if any(u < b and v > a and c < 13 and d > -13 for a, b, c, d in (H_CAN,)) else [(-Y, Y)]
    for y0, y1 in iv: miroir(G, mat, x0, z0, x1, z1, s, y0=y0, y1=y1)
def dalle_trouee(x0, x1, y0, y1, z, mat, inc):
    x0, x1 = sorted((x0, x1))
    for a, b, c, d in soustraire((x0, x1, y0, y1)):
        if min(b-a, d-c) > 5: dalle(G, rect(a, b, c, d), z, mat, ch=.8, prof=2.6, inc=inc)
def poser(x0, x1, y0, y1, num=None, sens=1, casse=None, style='stries', inc=(0,0), vieux=None):
    P = soustraire((x0, x1, y0, y1)); entier = P == [(x0, x1, y0, y1)]
    P = [p for p in P if p[1]-p[0] > 5 and p[3]-p[2] > 5]
    if not P: return
    grand = max(P, key=lambda p: (p[1]-p[0])*(p[3]-p[2]))
    for p in P:
        a, b, c, d = p
        if min(b-a, d-c) < 30: dalle(G, rect(a+1, b-1, c+1, d-1), -.3, ('fonte', .3), inc=inc)
        else: dalle_striee(G, a, b, c, d, num if p == grand and d-c > 60 else None, sens=sens, casse=casse if entier else None, style=style, inc=inc, vieux=vieux if p == grand else None)

# ================ 1. LA VOIE DU CONVOI : fixe au nord et au sud, portée par le tablier sur 4 m
P_T = pivot('tablier', (0, 0, -4.)); T = Lot('Tablier')
pas = 1200/191.
def voie(L, y0, y1):
    for s in (1, -1):
        bande(L, ('fer_noir', .4), s*6.5, -7 if s < 0 else -.3, s*6.5, -.3 if s < 0 else -7, y0, y1)
        miroir(L, ('fonte', .1), 65, -.3, 70.5, -.3, s, y0=y0, y1=y1)
        miroir(L, ('fer_noir', .55), 70.5, -.3, 70.5, -3.8, s, y0=y0, y1=y1); miroir(L, ('fer_noir', .7), 70.5, -3.8, 76.5, -3.8, s, y0=y0, y1=y1); miroir(L, ('acier', .2), 76.5, -3.8, 76.5, -.6, s, y0=y0, y1=y1)
        miroir(L, ('acier_poli', 0.), 76.5, -.6, 77.3, 0, s, y0=y0, y1=y1); miroir(L, ('acier_poli', 0.), 77.3, 0, 82.7, 0, s, y0=y0, y1=y1); miroir(L, ('acier', .2), 82.7, 0, 83.5, -.8, s, y0=y0, y1=y1); miroir(L, ('fer_noir', .5), 83.5, -.8, 83.5, -4.4, s, y0=y0, y1=y1)
        L.rivets([(s*67.8, y, -.3) for y in np.arange(-570, 600, 60) if y0+4 < y < y1-4], UZ, 1.7, 'fer_noir', True)
    pts = []
    for k in range(191):
        y = -Y+k*pas
        if y >= y0-.01 and y+pas <= y1+.01: pts += [(y+pas*.2, .7), (y+pas*.5, .7), (y+pas*.7, -4.2), (y+pas, -4.2)]
    pts = [(pts[0][0]-pas*.2, -4.2)]+pts; m = len(pts)
    L.add(('acier', .1), [(x, y, z) for x in (-5., 5.) for y, z in pts], [(i, m+i, m+i+1, i+1)[::-1] for i in range(m-1) if i % 4 != 3])
voie(G, -Y, -202.); voie(G, 202., Y); voie(T, -200., 200.)
for y0, y1 in ((-Y, -202), (202, Y)): plat(G, ('trou'), -6.5, 6.5, y0, y1, -7.)
for y in np.arange(-525, 600, 150):
    if abs(y) > 205: G.boite(-6.8, 6.8, y-3, y+3, -7.2, -3.9, ('fer_noir', .2), '-z')
for y in (-212, 212):
    for s in (1, -1):
        G.boite(*sorted((s*83.6, s*89)), y-34, y+34, -1.6, .35, ('fer_noir', .2), '-z'); G.rivets([(s*86.3, y+d, .35) for d in (-24, -9, 9, 24)], UZ, 2., 'acier', True)

# ================ 2. LE LIT DE BITUME, découpé autour de tout ce qui s'ouvre
PURG = (-520, -400, 190, 270)
for x0, x1 in ((6.5, 65), (-65, -6.5), (83.5, 542), (-542, -83.5)):
    for a, b, c, d in soustraire((x0, x1, -Y, Y), TROUS+[PURG]): plat(G, ('bitume', .6), a, b, c, d, -2.4)
def fosse(t, z, mat, fond='trou'):
    x0, x1, y0, y1 = t; plat(G, fond, x0, x1, y0, y1, z)
    G.add(mat, [(x, y, h) for x, y in rect(x0,x1,y0,y1) for h in (z, -2.15)], [(2*i, 2*i+1, (2*i+3) % 8, (2*i+2) % 8)[::-1] for i in range(4)], [((x+y)*.01, h*.01) for x, y in rect(x0,x1,y0,y1) for h in (z, -2.15)])

# ================ 3. LES DALLES (même appareil que le tronçon courant)
for s in (1, -1):
    x0, x1 = sorted((s*6.5, s*65))
    for j in range(8):
        y0 = -Y+150*j; poser(x0, x1, y0, y0+150, sens=1 if (j*3+s) % 7 else 0, style='losange' if (s, j) == (-1, 5) else 'stries')
COLS = [(83.5, 242), (242, 392), (392, 542)]
NUM = {(1,0,0):'1098', (1,0,2):'1099', (1,0,5):'1102', (1,0,7):'1104', (1,1,1):'1112', (1,1,4):'1115', (1,2,0):'1124', (1,2,3):'1127', (1,2,6):'1130',
       (-1,0,1):'1131', (-1,0,6):'1136', (-1,1,0):'1143', (-1,1,7):'1150', (-1,2,2):'1158', (-1,2,5):'1161'}
CASSE = {(1,2,6), (-1,0,7)}
REPRISE = {(1,1,3), (-1,1,5)}
for s in (1, -1):
    for c, (a, b) in enumerate(COLS):
        x0, x1 = sorted((s*a, s*b))
        dec_ = 75 if c == 1 else 0
        cuts = [-Y]+[y for y in np.arange(-Y+(150-dec_ if dec_ else 150), Y, 150)]+[Y]
        for j, (y0, y1) in enumerate(zip(cuts, cuts[1:])):
            if s < 0 and c == 2 and y0 == 150: continue
            if (s, c, j) in REPRISE: continue
            poser(x0, x1, float(y0), float(y1), NUM.get((s,c,j)), sens=0 if (s,c,j) in {(1,2,0),(-1,0,2),(-1,1,6),(1,0,3)} else 1, style='losange' if (s,c,j) in {(1,2,4),(-1,1,2),(-1,2,6),(1,0,6)} else 'stries', casse='ne' if (s,c,j) in CASSE else None, inc={(1,2,1):(.004,.012), (-1,1,2):(-.008,.006)}.get((s,c,j), (0,0)))
for q in ((-542+1, -521, 151, 299), (-399, -392-1, 151, 299), (-521, -399, 151, 189), (-521, -399, 271, 299)):
    dalle(G, rect(*q), -.1, ('fonte', .25), ch=.8, prof=3.5)
def reprise_paves(x0, x1, y0, y1):
    plat(G, ('cendre', .7), x0+1, x1-1, y0+1, y1-1, -1.7)
    for j in range(int((y1-y0-6)/21.7)):
        for i in range(int((x1-x0-4)/25)):
            x = x0+15+25*i+(12.5 if j % 2 else 0); y = y0+15+21.65*j
            if x > x1-14 or y > y1-14 or (A.random() < .07): continue
            z = -.4+A.normal(0, .25); S = [(x+12.6*cos(a), y+12.6*sin(a)) for a in np.radians(np.arange(30, 390, 60))]
            G.add(('pave', float(A.choice([.1,.3,.55]))), [(*p, z+A.normal(0,.1)) for p in S]+[(*p, -2.7) for p in S], [tuple(range(6))]+[(i+6, (i+1) % 6+6, (i+1) % 6, i) for i in range(6)])
reprise_paves(242, 392, -600+150*3-75, -600+150*4-75)
y0, y1 = -600+150*5-75, -600+150*6-75
plat(G, ('trou'), -392+1, -242-1, y0+1, y1-1, -2.2)
M_ = Matrix.Translation((-317, (y0+y1)/2, -.7))@Matrix.Rotation(math.radians(3.5), 4, 'Z')
G.boite(-76, 76, -72, 72, -3.2, 1.5, ('plaque_sol', .35), '-z', M_)
G.boite(-64, 30, -18, -8, 1.5, 2.2, ('tole_rouillee', .2), '-z', M_)
G.rivets([M_@V3((x, y, 1.5)) for x in (-68, -23, 23, 68) for y in (-64, 64)]+[M_@V3((x, 0, 1.5)) for x in (-68, 68)], UZ, 2.4, 'acier', True)

# ================ 4. LE TABLIER (mobile de 8 mm) ET SON CADRE FIXE
for s in (1, -1):
    x0, x1 = sorted((s*6.5, s*65))
    dalle_striee(T, x0, x1, -201., 0., sens=1, z=-.1, suie=.2); dalle_striee(T, x0, x1, 0., 201., sens=1, z=-.1, suie=.2)
    x0, x1 = sorted((s*83.5, s*151.5))
    dalle_striee(T, x0, x1, -201., -0., '20' if s > 0 else None, sens=0, z=-.05, suie=.1)
    dalle_striee(T, x0, x1, 0., 201., None, sens=0, z=-.05, suie=.15)
    # usure : deux bandes polies où passent les roues larges et les sabots des porteurs
    T.boite(*sorted((s*96, s*108)), -196, 196, -.6, .12, ('acier_poli', .25)) if s > 0 else T.boite(*sorted((s*112, s*118)), -160, 188, -.6, .12, ('acier', .4))
    for y in (-188, -8, 8, 188):
        T.boulon((s*140, y, .3), UZ, 2.6, 'acier'); T.rev([(4.6, -.2), (4.2, .5)], (s*140, y, 0), UZ, 'fer_noir', 8, False)
    for y in (-100, 100):
        T.rev([(5.5, -1.6), (5.5, .3), (4, .5)], (s*118, y, 0), UZ, 'fonte', 8, False); plat(T, 'trou', s*118-2.6, s*118+2.6, y-2.6, y+2.6, .52)
# nervures du dessous, vues quand on regarde par le regard
for y in (-150, -40, 70, 165): T.boite(-10, 10, y-3, y+3, -7.2, -3.9, ('fer_noir', .2), '-z')
for x in (-140, -90, 90, 140): T.boite(x-3, x+3, -192, 192, -11, -4, ('fonte', .15), '+z')
for y in (-192, -150, 0, 150, 192): T.boite(-143, 143, y-3, y+3, -10, -4, ('fonte', .15), '+z')
# cadre fixe de fonte : joint de 2 cm tout autour
for s in (1, -1):
    G.boite(*sorted((s*152, s*160)), -210, 210, -6, .4, ('fonte', .2), '-z')
    for y0_, y1_ in ((202, 210), (-210, -202)):
        G.boite(*sorted((s*6.5, s*65)), y0_, y1_, -6, .4, ('fonte', .2), '-z'); G.boite(*sorted((s*89, s*152)), y0_, y1_, -6, .4, ('fonte', .2), '-z')
        G.rivets([(s*x, (y0_+y1_)/2, .4) for x in (20, 50, 100, 140)], UZ, 1.7, 'acier', True)
    G.rivets([(s*156, y, .4) for y in (-190, -130, -65, 0, 65, 130, 190)], UZ, 1.7, 'acier', True)
for s_ in (1, -1):
    for t_ in (1, -1):
        for k_ in range(4):
            G.boite(*sorted((s_*(161+k_*9), s_*(167+k_*9))), *sorted((t_*(212-k_*9), t_*(202-k_*9))), -.8, .6, ('peinture_rouge', .3), '-z')
        G.boite(*sorted((s_*138, s_*172)), *sorted((t_*203, t_*211)), -.6, .95, ('laiton', .2), '-z')
    G.boite(*sorted((s_*154, s_*159)), -205, 205, .2, .75, ('acier_poli', .1), '-z')
for y_ in (-206, 206): G.boite(-160, -89, y_-3.5, y_+3.5, .2, .72, ('acier_poli', .15), '-z'); G.boite(89, 160, y_-3.5, y_+3.5, .2, .72, ('acier_poli', .15), '-z')
G.boite(178, 232, -240, -214, -1.6, .3, ('laiton_mat', .3), '-z'); texte('20 T', Matrix.Translation((205, -227, .35)), 15., 'encre')
# joint gelé : eau noire et givre dans la feuillure, sous le cadre
for s in (1, -1):
    for a, b in ((-190, -120), (-20, 45), (110, 170)): plat(G, ('bitume', 0.), *sorted((s*149.8, s*152.2)), a, b, -1.6)
for x_, y_, a_, b_ in ((-153, 90, 4, 34), (153, -150, 3.5, 22), (-60, 203, 30, 3.5), (100, -203, 22, 3)):
    n_ = 9; G.add(('zinc', .2), [(x_+a_*cos(t)*k, y_+b_*sin(t)*k, .5) for t, k in zip(np.linspace(0, 2*pi, n_, endpoint=False), A.uniform(.6, 1.2, n_))], [tuple(range(n_))])
T.fin(P_T)

# ================ 5. LA FOSSE : brique, chevalets, grand fléau, leviers transverses, couteaux, frein
FOS = (-154., 154., -204., 204.); EXT = (-258., -154., -56., 56.)
for x0, x1, y0, y1 in (FOS, EXT):
    plat(G, ('cendre', .9), x0, x1, y0, y1, -38.); G.boite(x0, x1, y0, y1, -40, -38.5, ('brique', .7), '+z')
def paroi(x0, x1, y0, y1): G.boite(x0, x1, y0, y1, -39, -3, ('brique', .75), '-z')
for a, b in ((-204, -56), (56, 204)): paroi(-160, -154, a, b)
paroi(154, 160, -204, 204); paroi(-160, 160, 204, 210); paroi(-160, 160, -210, -204)
paroi(-262, -258, -60, 60); paroi(-262, -154, 56, 60); paroi(-262, -154, -60, -56)
# assises de brique visibles (joints) sur les parois du regard
for z_ in (-30, -21, -12):
    for y_ in (-56.2, 55.4): G.boite(-258, -154, y_, y_+.8, z_-.35, z_+.35, ('cendre', .9))
def fleau(L):
    # poutre en I rivée de 3,6 m, dans l'axe est-ouest
    x0, x1 = -255., 105.
    for z0_, z1_, w in ((-22, -19, 5.5), (-34, -31, 5.5)): L.boite(x0, x1, -w, w, z0_, z1_, ('acier', .05))
    L.boite(x0, x1, -1.6, 1.6, -31, -22, ('fer_noir', .4))
    for x in np.arange(x0+12, x1, 34): L.boite(x-1.2, x+1.2, -7, 7, -31, -22, ('fer_noir', .3))
    for s in (1, -1): L.couture((x0+5, s*1.6, -26.5), (x1-5, s*1.6, -26.5), 11, 1.2, 'acier_poli', (0, s, 0), True)
    L.boite(62, 104, -13, 13, -36, -19, ('fonte', .4)); L.rivets([(x, y, -19) for x in (70, 84, 98) for y in (-8, 8)], UZ, 2., 'acier', True)   # la masse de tare
P_F = pivot('fleau', (-205, 0, -30), axe=UY); F = Lot('Fleau'); fleau(F); F.fin(P_F)
def couteau(L, x, y, zbas, ax='y'):
    """prisme d'acier de 20 cm, arête en bas, sur coussinet de bronze"""
    d = (0, 1) if ax == 'y' else (1, 0); n = (1, 0) if ax == 'y' else (0, 1)
    V = []
    for k in (-10, 10): V += [(x+d[0]*k, y+d[1]*k, zbas), (x+d[0]*k+n[0]*4, y+d[1]*k+n[1]*4, zbas+6), (x+d[0]*k-n[0]*4, y+d[1]*k-n[1]*4, zbas+6)]
    L.add(('acier', .1), V, [(0,1,4,3), (1,2,5,4), (2,0,3,5), (0,2,1), (3,4,5)])
    L.add(('acier_poli', 0.), [(x+d[0]*k+n[0]*s*.6, y+d[1]*k+n[1]*s*.6, zbas+.5) for k, s in ((-10, -1), (10, -1), (10, 1), (-10, 1))], [(0,3,2,1)])
# chevalets scellés et couteaux porteurs (un de chaque côté du fléau), dont un sous le regard
for x in (-205, 20):
    Q = Lot('Couteau'); Q.cyl((x, -30, -28), (x, 30, -28), 2.2, ('acier', .2), 10)
    for s_ in (-1, 1): couteau(Q, x, s_*19, -35.8)
    Q.fin(P_F)
    for s_ in (-1, 1):
        y_ = s_*19
        G.boite(x-6, x+6, y_-11, y_+11, -40, -36.6, ('bronze', .1)); G.boite(x-13, x+13, y_-12, y_+12, -40, -38, ('fonte', .4), '-z')
        for sx in (-1, 1): G.boite(x+sx*7-1.5, x+sx*7+1.5, y_-9, y_+9, -38, -33, ('fonte', .4), '-z')
        G.rivets([(x+a, y_+b, -38) for a in (-11, 11) for b in (-8, 8)], UZ, 1.6, 'acier', True)
# leviers transverses : ils reçoivent les quatre pieds du tablier
for x in (-104, 104):
    L_ = Lot('Levier'); L_.boite(x-5, x+5, -168, 168, -19, -13, ('acier', .5)); L_.boite(x-7, x+7, -10, 10, -22, -19, ('fer_noir', .3))
    L_.couture((x-5, -160, -16), (x-5, 160, -16), 24, 1.0, 'acier', (-1, 0, 0), True)
    for y in (-150, 150):
        couteau(L_, x, y, -13, 'x'); L_.boite(x-12, x+12, y-6, y+6, -7, -3.5, ('fonte', .2))
    L_.fin(P_F)
    G.boite(x-8, x+8, -176, -168, -38, -13, ('fonte', .4), '-z'); G.boite(x-8, x+8, 168, 176, -38, -13, ('fonte', .4), '-z')
# piston et pot à huile du fléau, limaille, balai oublié, burette, veilleuse
G.rev([(10, -38), (10, -28), (11.5, -27), (11.5, -25.5), (8.5, -25.5)], (-232, 30, 0), UZ, 'cuivre', 12, False); plat(G, ('bitume', 0.), -240, -224, 23, 37, -27)
Q = Lot('Piston_fosse'); Q.cyl((-232, 30, -27), (-232, 30, -17), 1.6, 'acier_poli', 8); Q.boite(-234, -230, 0, 32, -18.5, -16, ('acier', .3)); Q.fin(P_F)
for _ in range(26):
    x_, y_ = -205+A.normal(0, 24), A.uniform(-50, 50); plat(G, ('acier', .2), x_-.6, x_+.6, y_-.35, y_+.35, -37.8)
G.cyl((-250, -48, -37), (-172, -38, -28), 1.0, ('fer_noir', .2), 6); G.boite(-253, -244, -52, -43, -38, -34, ('cuivre', .5))      # balai à crins de fer
G.cyl((-185, 40, -38), (-185, 40, -28), 4.5, ('laiton_mat', .3), 10); G.cyl((-185, 40, -28), (-174, 36, -23), .7, 'laiton', 6)      # burette
G.rev([(3.2, 0), (2.2, 2.4), (0, 3.4)], (-164, -40, -21), UZ, ('lueur', 3.5), 8, False); G.cyl((-164, -40, -38), (-164, -40, -17.4), 1.4, 'laiton', 6)
lampe((-188, -38, -10), 160., (1., .62, .28), 3.); lampe((-30, 0, -15), 12., (1., .55, .2), 2.)

# regard vitré 80 x 60 : plaque de fonte fixe, verre armé, barreau de garde
RG = (-248, -168, -30, 30)
for a, b, c, d in soustraire((-262, -160, -60, 60), [RG]):
    G.boite(a, b, c, d, -3.5, .45, ('fonte', .25), '-z')
G.boite(RG[0], RG[1], RG[2], RG[3], -.9, -.3, 'verre')
for a, b, c, d in ((RG[0]-4, RG[1]+4, RG[2]-4, RG[2]), (RG[0]-4, RG[1]+4, RG[3], RG[3]+4), (RG[0]-4, RG[0], RG[2], RG[3]), (RG[1], RG[1]+4, RG[2], RG[3])):
    G.boite(a, b, c, d, .2, 1.0, ('laiton_mat', .1), '-z')
G.rivets([(x, y, 1.) for x in (-250, -208, -166) for y in (-32, 32)]+[(x, 0, 1.) for x in (-250, -166)], UZ, 1.5, 'laiton', True)
G.boite(-209.2, -206.8, RG[2], RG[3], -.3, .6, ('fer_noir', .2), '-z')
for x_, y_, a_, l_ in ((-225, -12, .5, 22), (-188, 10, -.3, 14)): G.boite(-l_/2, l_/2, -.12, .12, -.36, -.2, ('zinc', .1), '-z', Matrix.Translation((x_, y_, 0))@Matrix.Rotation(a_, 4, 'Z'))
for y_, t_ in ((48, ''), ): texte('REGARD DU FLÉAU', Matrix.Translation((-208, 45, .5)), 6., 'laiton_mat')

# ================ 6. LA TRINGLE SOUS GRILLE jusqu'au trottoir ouest
def canal(x0, x1, y0, y1, axe):
    plat(G, ('trou'), x0, x1, y0, y1, -24.)
    for a, b, c, d in (((x0, x1, y0, y0+1.6), (x0, x1, y1-1.6, y1)) if axe == 'x' else ((x0, x0+1.6, y0, y1), (x1-1.6, x1, y0, y1))):
        G.boite(a, b, c, d, -24, .5, ('fer_noir', .35), '-z')
canal(-704, -262, -13, 13, 'x'); canal(-704, -676, 13, 362, 'y')
G.boite(-706, -704, -13, 13, -24, .5, ('fer_noir', .35), '-z')
for x in np.arange(-700, -263, 7.6):
    over = -612 < x < -585
    if abs(x+372) < 4: continue                                             # un barreau parti
    z_ = .55+(.1 if over else 0); G.boite(x-1.4, x+1.4, -11.6, 11.6, z_-1.3, z_, ('acier', .15) if int(x) % 3 else ('fonte', .3), '-z-y+y')
for y in np.arange(16, 340, 7.6): G.boite(-702.6, -677.4, y-1.4, y+1.4, -.9, .45, ('acier', .15) if int(y) % 3 else ('fonte', .3), '-z-x+x')
Q = Lot('Tringle')
Q.cyl((-255, 0, -17), (-690, 0, -17), 2.0, 'acier_poli', 8)
for x in (-318, -470, -640): Q.boite(x-5, x+5, -3, 3, -19.5, -14.5, ('fer_noir', .2))
Q.boite(-259, -251, -6, 6, -22, -14, ('fonte', .2))
Q.fin()
for x in (-300, -450, -620):
    G.cyl((x, -12, -21), (x, 12, -21), 2.6, 'bronze', 8); G.boite(x-2, x+2, -12, -10, -24, -19, ('fer_noir', .2), '-z'); G.boite(x-2, x+2, 10, 12, -24, -19, ('fer_noir', .2), '-z')
# renvoi d'équerre
G.add(('laiton_mat', .2), [(-684, 0, -13.5), (-699, 0, -13.5), (-690, 12, -13.5), (-684, 0, -15.5), (-699, 0, -15.5), (-690, 12, -15.5)], [(0,2,1), (3,4,5), (0,1,4,3), (1,2,5,4), (2,0,3,5)])
G.cyl((-690, 3, -24), (-690, 3, -10), 2.2, 'acier', 8); G.rivets([(-690, 3, -10)], UZ, 3., 'laiton', True)
G.cyl((-690, 8, -17), (-690, 364, -17), 2.0, 'acier_poli', 8)
for y in (110, 230): G.cyl((-702, y, -21), (-678, y, -21), 2.6, 'bronze', 8)
G.cyl((-690, 370, -24), (-690, 370, 10), 2.6, 'acier', 8)

# ================ 7. PURGE DE LA VEINE (du tronçon courant)
# ================ 5. BOUCHE À PURGE DE LA VEINE : grille de fonte, purgeur à flotteur, vanne sous trappe, liseré de givre
x0, x1, y0, y1 = PURG
for k in range(15):
    x = x0+4+k*8.; h = -.1 if k != 9 else -1.4
    G.boite(x-1.5, x+1.5, y0-1, y1+1, -4., h, ('acier', .1) if k % 4 else ('fonte', .2), '-z-y+y')
for y in (y0+26, y1-26): G.boite(x0, x1, y-1.5, y+1.5, -6, -4, ('fonte', .4), '-z-x+x')
for q in (rect(x0-7, x1+7, y0-7, y0), rect(x0-7, x1+7, y1, y1+7), rect(x0-7, x0, y0, y1), rect(x1, x1+7, y0, y1)):
    G.boite(q[0][0], q[1][0], q[0][1], q[2][1], -2, .5, ('fonte', .1), '-z')
G.rivets([(x, y, .5) for x in (x0-3.5, x1+3.5) for y in (y0-3.5, (y0+y1)/2, y1+3.5)], UZ, 1.9, 'laiton', True)
def givre(cx, cy, a, b):
    """liseré de givre : anneau irrégulier autour de la bouche"""
    n = 22; V = []
    for i in range(n):
        t = 2*pi*i/n; c, s = cos(t), sin(t); k = 1/max(abs(c)/a, abs(s)/b); e = A.uniform(1., 6.5)
        V += [(cx+c*k, cy+s*k, .95), (cx+c*(k+e), cy+s*(k+e), .9)]
    G.add(('zinc', .2), V, [(2*i, 2*i+1, (2*i+3) % (2*n), (2*i+2) % (2*n)) for i in range(n)])
givre((x0+x1)/2, (y0+y1)/2, (x1-x0)/2+9, (y1-y0)/2+9)
cx, cy = (x0+x1)/2, (y0+y1)/2
G.cyl((x0, y0+18, -17), (x1, y0+18, -17), 5., ('laine_laitier', .3), 8, False)                      # la Veine, calorifugée
G.cyl((x0, y1-10, -23), (x1, y1-10, -23), 2.4, ('cuivre', .2), 6, False)                             # retour du condensat vers l'auge
G.rev([(0, -30), (10, -30), (12, -20), (13, -19), (9, -16), (3, -15)], (cx-22, cy+6, 0), UZ, 'bronze', 10, False)    # purgeur
G.cyl((cx-22, y0+18, -17), (cx-22, cy+6, -17), 2.6, 'cuivre', 8, False); G.cyl((cx-22, cy+6, -24), (cx-22, y1-10, -24), 2., 'cuivre', 6, False)
Q_fl = pivot('flotteur', (cx-12, cy+6, -16), axe=UY)
F = Lot('Flotteur'); F.cyl((cx-12, cy+6, -16), (cx+20, cy+6, -16), .9, 'acier_poli', 6); F.rev([(0, -5.2), (4.4, -3.4), (5.4, 0), (4.4, 3.4), (0, 5.2)], (cx+22, cy+6, -16), UZ, 'cuivre', 10, False); F.fin(Q_fl)
cycle('repos', 4., lambda t: tourner(Q_fl, z=9*math.sin(2*pi*t)*math.sin(pi*t)**2))     # le flotteur ouvre puis retombe
def volant_(c, r):
    G.tube([(c[0]+r*cos(a), c[1]+r*sin(a), c[2]) for a in np.linspace(0, 2*pi, 14, endpoint=False)], 1.1, 'peinture_rouge', 5, True)
    for a in (.3, .3+pi/2): G.boite(-r, r, -.6, .6, -.5, .5, 'peinture_rouge', '', Matrix.Translation(c)@Matrix.Rotation(a, 4, 'Z'))
    G.cyl((c[0], c[1], c[2]-9), (c[0], c[1], c[2]+1.5), 1.2, 'acier_poli', 6)
volant_((cx+30, cy-22, -5.), 9.)
G.cyl((cx+30, y0+18, -17), (cx+30, cy-22, -15), 2., 'cuivre', 6, False)
# veilleuse contre le gel, au fond de la fosse
G.rev([(3.2, 0), (2.2, 2.4), (0, 3.4)], (x0+10, y1-22, -25), UZ, ('lueur', 2.2), 8, False); G.cyl((x0+10, y1-22, -30), (x0+10, y1-22, -22), 1.6, 'laiton', 6)
lampe((x0+14, y1-30, -12), 22., (1., .58, .24), 2.6)
vapeur((cx-18, cy, -1), (0, 0, 1), 1.3, .4, .8, 'vapeur', .07); vapeur((cx+22, cy-12, -5), (.05, 0, 1), .25, .15, .4, 'vapeur', .4)
ancre('interaction', (cx+30, cy-52, 0), UY, action='tourner_la_vanne_de_purge')


# ================ 8. BORDS DE CHAUSSÉE
# ================ 6. BORDS DE CHAUSSÉE : accotement de cendre, auge à menuaille, bordure de fonte, trottoir
for s in (1, -1):
    bm(('cendre', .5), 542, -2.4, 584, -5.4, s)
    miroir(G, ('fonte', .25), 583, -4.55, 587, -4.6, s); miroir(G, ('fonte', .25), 587, -4.6, 587, -28, s)
    miroir(G, ('bitume', 0.), 587, -27.6, 610, -27.6, s)
    miroir(G, ('fonte', .25), 610, -28, 610, -1.1, s); miroir(G, ('acier', .1), 610, -1.1, 611.6, .45, s); miroir(G, ('fonte', .15), 611.6, .45, 623, .5, s); miroir(G, ('fonte', .4), 623, .5, 623.4, -1.8, s)
    plan_troue(('cendre', .6), s*623.4, s*800, -1.8)
    # eau de fonte et plaques de glace au fond de l'auge
    for a, b in ((-600, -430), (-120, 75), (300, 420)):
        G.add(('bitume', 0.), [(x, y, -27.5) for x, y in ((s*588, a+20), (s*609, a), (s*609, b), (s*588, b-30))], [(0,1,2,3) if s > 0 else (3,2,1,0)])
    # sillon brillant des rats
    miroir(G, ('acier_poli', .1), 596.5, -27.75, 599.5, -27.35, s)
    # brides des bordures, tous les 150 cm
    for y in np.arange(-525, 600, 150):
        y = float(y)+(9 if s < 0 else 0)
        G.boite(*sorted((s*611, s*622.5)), y-5, y+5, .1, 1.3, 'fer_noir', '-z'); G.rivets([(s*619, y-2.4, 1.3), (s*619, y+2.4, 1.3)], UZ, 1.5, 'acier', True)
# grilles : panneaux de barreaux dans la feuillure ; les vides laissent voir l'eau gelée ; un barreau manque, un autre est tordu
def grille(s, a, b, manque=(), tordu=None):
    n = int((b-a)/6.4)
    for k in range(n):
        if k in manque: continue
        y = a+k*(b-a)/n+1.6; q = 4. if k == tordu else 0
        G.add(('acier', .2) if k % 3 else ('fonte', .3), [(x, v, -4.7-(abs(q)*.3 if x != s*587 else 0)) for x, v in ((s*586.5, y), (s*610, y+q), (s*610, y+2.6+q), (s*586.5, y+2.6))], [(0,1,2,3) if s > 0 else (3,2,1,0)])
    for y in (a, b-1.4): G.boite(*sorted((s*586.5, s*610)), y, y+1.4, -6.2, -4.3, ('fer_noir', .2), '-z')
for a, b, mq, tr in ((-594, -470, (), None), (-390, -230, (9,), 14), (-60, 100, (), None), (170, 300, (), 7), (430, 594, (11, 12), None)): grille(1, a, b, mq, tr)
for a, b, mq, tr in ((-594, -500, (), None), (-330, -110, (), 20), (30, 170, (5,), None), (260, 380, (), None), (460, 594, (), None)): grille(-1, a, b, mq, tr)
# ponts de tôle larmée devant les portes, à cheval sur la bordure
def pont(s, a, b, mat):
    sec = [(579, -4.4), (582, -2.8), (608, 1.4), (624, 1.4), (634, -1.6)]
    for (x0_, z0_), (x1_, z1_) in zip(sec, sec[1:]): miroir(G, mat, x0_, z0_, x1_, z1_, s, y0=a, y1=b)
    for x_, z_ in ((590, -1.2), (620, 1.4)): G.rivets([(s*x_, y_, z_) for y_ in (a+7, (a+b)/2, b-7)], UZ, 1.8, 'acier', True)
pont(1, -180, -70, ('plaque_sol', .2)); pont(-1, -460, -350, ('plaque_sol', .55)); pont(-1, 505, 565, ('tole_rouillee', .3))
# trottoirs : dalles de laitier coulé, de tailles inégales ; côté mur, la bande de tôle des « à 4 » le long du Capillaire, liseré émaillé
for s in (1, -1):
    xm = 700 if s > 0 else 718
    for a, b in ((623.6, xm), (xm, 727)):
        cuts = [-Y]+sorted((float(v) for v in np.arange(-Y+100, Y-60, 138)+A.uniform(-28, 28, len(np.arange(-Y+100, Y-60, 138)))))+[Y]
        for j, (u, v) in enumerate(zip(cuts, cuts[1:])):
                        dalle_trouee(s*(a+.6), s*(b-.6), u+.6, v-.6, A.uniform(-.15, .2), ('beton', float(A.choice([.1,.35,.6,.6]))) if (j+int(a)) % 7 else ('pierre', .5), (0, A.normal(0, .004)) if j % 5 == 2 else (0,0))
    # bande des à 4
    miroir(G, ('email_blanc', .5), 728, .35, 732, .35, s)
    miroir(G, ('email_blanc', .5), 727.4, -1.8, 728, .35, s)
    miroir(G, ('plaque_sol', .1), 732, .4, 796, .4, s)
    miroir(G, ('fer_noir', .4), 796, .4, 800, -1., s)
    G.rivets([(s*x, float(y), .4) for x in (736, 792) for y in np.arange(-540, 600, 120)], UZ, 1.6, 'acier', True)
# plaque émaillée de consigne, noyée dans le trottoir droit
q = Matrix.Translation((667, -300, .7))
G.boite(-24, 24, -18, 18, -2.5, .9, ('tole', .3), '-z', q); panneau('cons_dalle_givre', (667, -300, 1.5), UZ, 40, UY)
# bouches à clé : chapeau de laiton, carré de manoeuvre
for x, y, m_ in ((-655, -40, 'laiton'), (665, 330, 'laiton_mat'), (-690, 505, 'laiton')):
    G.rev([(10.5, -.8), (10, .9), (7.6, 1.1)], (x, y, 0), UZ, 'fonte', 8, False); G.rev([(7.4, .3), (6.8, 1.5), (2.8, 1.6), (2.4, .9)], (x, y, 0), UZ, m_, 8, False); plat(G, 'trou', x-2.2, x+2.2, y-2.2, y+2.2, 1.2)
# feux de chaussée : verre ambré sur la limite de convoi
for x, y in ((515, 40), (-515, -300)):
    G.rev([(13.8, -2.4), (11.4, 2.2), (9.4, 2.4)], (x, y, 0), UZ, 'laiton_mat' if x > 0 else 'fonte', 8, False); G.rev([(9.6, -.5), (7.4, 2.2), (0, 2.9)], (x, y, 0), UZ, ('lueur', 1.9), 8, False)
    for a in (.4, .4+pi/2): G.boite(-11.5, 11.5, -.6, .6, 2.6, 3., 'fonte', '-z', Matrix.Translation((x, y, 0))@Matrix.Rotation(a, 4, 'Z'))
    lampe((x, y, 12), 22., portee=4., groupe='rue')


# ================ 7. CE QUE LA RUE LAISSE : huile, cendre poussée contre les bordures, gaillettes, glace
def tache(x, y, a, b, z, mat, r=0., n=10):
    if not libre(x, y, max(a, b)): return
    c, s = cos(r), sin(r); P = [(a*cos(t)*k, b*sin(t)*k) for t, k in zip(np.linspace(0, 2*pi, n, endpoint=False), A.uniform(.65, 1.25, n))]
    G.add(mat, [(x+c*u-s*v, y+s*u+c*v, z) for u, v in P], [tuple(range(n))])
for x, y, a, b, r in ((174, 330, 22, 46, .1), (-178, -30, 16, 30, -.2), (312, -520, 34, 22, .5), (38, -250, 9, 60, 0), (-36, 420, 12, 36, .05)):
    tache(x, y, a, b, 1.1, ('bitume', 0.), r)
for x_, y_, a in ((165, 60, 0), (-160, 340, 0), (320, -240, 0)):
    tache(x_, y_, 10, 52, 1.35, ('bitume', 0.), a, 12)                  # traînées d'huile dans la trace des roues
def morceau(x, y, r, z=0.):
    if not libre(x, y, r): return
    t = A.uniform(0, 6.3); V = [(x+r*k*cos(t+a), y+r*k*sin(t+a), z+h) for k, h, d in ((1, -.4, 0), (.6, r*.95, .7)) for a in np.array((0, 1.9, 4.1))+d]; G.add('charbon', V, [(0,1,4,3), (1,2,5,4), (2,0,3,5), (3,4,5)])
for x_, y_ in ((-28, -520), (-34, -430), (-22, -410), (-40, -300), (-30, -150), (24, 40), (31, 130), (27, 180), (40, 330), (36, 470)):   # égouttures des convois
    tache(x_, y_, A.uniform(3, 9), A.uniform(8, 20), 1.15, ('bitume', 0.), 0, 8)
for k in range(26): morceau(56+A.normal(0, 3)+k*.4, -560+k*14+A.normal(0, 6), A.uniform(1.2, 2.6), -.4)      # un wagonnet percé : traînée de gaillettes
def congere(pts, l, h, n, mat=('cendre', .2)):
    """bourrelet de cendre poussé par les roues"""
    P = [V3((*p, 0)) for p in pts]; T = [P[min(int(t*(len(P)-1)), len(P)-2)].lerp(P[min(int(t*(len(P)-1)), len(P)-2)+1], t*(len(P)-1)-min(int(t*(len(P)-1)), len(P)-2)) for t in np.linspace(0, 1, n+1)]; V = []
    for i, p in enumerate(T):
        d = (T[min(i+1, n)]-T[max(i-1, 0)]).normalized(); w = UZ.cross(d); k = sin(pi*i/n)**.6*A.uniform(.6, 1.1) if 0 < i < n else .05
        V += [tuple(p+w*l*(k*A.uniform(.7, 1)+.1)+UZ*-4), tuple(p+w*l*A.uniform(-.3, .3)*k+UZ*(h*k-1.5)), tuple(p-w*l*(k*A.uniform(.7, 1)+.1)+UZ*-4)]
    G.add(mat, V, [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1] for i in range(n) for j in (0, 1)])
for pts, l, h, n in ((((566, -600), (562, -380), (568, -250)), 17, 4.1, 8), (((563, 40), (558, 260), (565, 420)), 15, 4.1, 8), (((-562, -200), (-567, 90)), 16, 4.1, 6), (((-560, 300), (-566, 470), (-562, 600)), 14, 4.1, 6), (((-30, 150), (-36, 330)), 8, 3.4, 5), (((-665, -600), (-672, -470)), 12, 4, 4)): congere(pts, l, h, n)
for _ in range(34):
    s = A.choice((1, -1)); morceau(s*A.choice((A.uniform(10, 60), A.uniform(92, 140), A.uniform(540, 578))), A.uniform(-570, 570), A.uniform(1.6, 3.4), -1.2)
# un boulon et un bout de semelle de frein perdus
T = Matrix.Translation((205, -430, -4.))@Matrix.Rotation(.9, 4, 'Z')
G.boite(-19, 19, -4, 4, 0, 4, ('fonte', .1), '-z', T); G.boite(-9, -4, -5, 5, 4, 6.5, ('acier', .1), '-z', T)

def fente(pts, w=.9, z=.55):
    """fêlure de dalle : ruban noir qui s'amincit aux deux bouts"""
    if not all(libre(*p, 3) for p in pts): return
    V = []; n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = V3((*pts[max(i-1, 0)], 0)), V3((*pts[min(i+1, n-1)], 0)); d = (b-a).normalized(); o = V3((-d.y, d.x, 0))*w*(1. if 0 < i < n-1 else .15)
        V += [(x-o.x, y-o.y, z), (x+o.x, y+o.y, z)]
    G.add('trou', V, [(2*i, 2*i+2, 2*i+3, 2*i+1)[::-1] for i in range(n-1)])
for x0_, y0_ in ((640, -420), (672, -120), (700, 210), (-642, -250), (-690, 60), (-650, 450), (655, 560)):
    q = [(x0_, y0_)]
    for k in range(4): q.append((q[-1][0]+A.uniform(4, 16), q[-1][1]+A.uniform(-10, 10)))
    fente(q)
for x_, y_, a, b in ((-660, -170, 25, 40), (690, 420, 20, 55), (650, -260, 30, 20), (-710, 300, 15, 60), (665, 60, 28, 36)):
    tache(x_, y_, a, b, .5, ('bitume', 0.), A.uniform(-.5, .5), 11)        # égouttures du Capillaire et des porteurs
for _ in range(20): s_ = A.choice((1, -1)); morceau(s_*A.uniform(626, 640), A.uniform(-580, 580), A.uniform(.9, 2.2), -.6)



# ================ 9. DALLE À PERSONNE 80 x 80, au sud de la cabine
DP = (-750, -670, 270, 350)
for a, b, c, d in soustraire((-755, -665, 265, 355), [DP]): G.boite(a, b, c, d, -12, 1.0, ('fonte', .2), '-z')
plat(G, 'trou', *DP, -12)
G.rivets([(x, y, 1.) for x in (-752.5, -667.5) for y in (268, 310, 352)]+[(-710, 267.5, 1.), (-710, 352.5, 1.)], UZ, 1.6, 'laiton', True)
P_P = pivot('dalle_personne', (-710, 310, 0)); Q = Lot('Dalle_p')
Q.boite(DP[0]+1, DP[1]-1, DP[2]+1, DP[3]-1, -4, 1.3, ('plaque_sol', .15), '-z')
for k in range(9):
    x = -747+k*9.2; Q.boite(x, x+2.4, 272, 348, 1.3, 1.9, ('fonte', .1) if k % 4 != 1 else ('acier', .2), '-z')
def ovale(cx, cy, a_, b_, z_, mat, r_=0.):
    n_ = 14; c_, s_ = cos(r_), sin(r_); Q.add(mat, [(cx+c_*a_*cos(t)-s_*b_*sin(t), cy+s_*a_*cos(t)+c_*b_*sin(t), z_) for t in np.linspace(0, 2*pi, n_, endpoint=False)], [tuple(range(n_))])
ovale(-722, 318, 8, 15, 1.85, ('acier', .3), .15); ovale(-697, 320, 7.5, 14.5, 1.88, ('acier', .35), -.1)
ovale(-710, 308, 17, 21, 1.8, ('fonte', .1))               # le troisième, plus large : les porteurs
Q.fin(P_P)
ancre('interaction', (-710, 300, 2), (0, 1, 0), action='se_peser')

# ================ 10. LA CABINE DU PESEUR
C = Lot('Cabine'); K = Lot('Cabine_col')
CX0, CX1, CY0, CY1 = -796., -624., 364., 476.
C.boite(CX0-2, CX1+3, CY0-3, CY1+3, -3, 3, ('pierre', .5), '-z')                                    # massif
C.boite(CX0+4, CX1-4, CY0+4, CY1-4, 2.6, 3.6, ('plaque_sol', .5), '-z')
K.col(CX0, CX1, CY0, CY1, -3, 3.2)
def paroi_(x0, x1, y0, y1, z0, z1, mat=('tole', .4)): C.boite(x0, x1, y0, y1, z0, z1, mat); K.col(x0, x1, y0, y1, z0, z1)
# ouest : tôle pleine
paroi_(CX0, CX0+5, CY0, CY1, 3, 236)
# sud : hautes tôles, hublot sur le pendule de frein
paroi_(CX0+5, -784, CY0, CY0+5, 3, 236); paroi_(-744, CX1, CY0, CY0+5, 3, 236); paroi_(-784, -744, CY0, CY0+5, 3, 178); paroi_(-784, -744, CY0, CY0+5, 222, 236)
C.boite(-784, -744, CY0+1, CY0+2, 178, 222, 'verre')
for x_ in (-784, -764, -744): C.boite(x_-1.2, x_+1.2, CY0-1, CY0+2, 176, 224, 'fer_noir')
for z_ in (178, 222): C.boite(-786, -742, CY0-1.4, CY0+1, z_-1.4, z_+1.4, 'fer_noir')
# est : allège de tôle, guichet vitré en quatre carreaux, linteau
paroi_(CX1-5, CX1, CY0+5, CY1-5, 3, 104); paroi_(CX1-5, CX1, CY0+5, CY1-5, 204, 236)
C.boite(CX1-3.4, CX1-2.6, CY0+10, CY1-10, 124, 204, 'verre')
for y_ in (CY0+10, (CY0+CY1)/2, CY1-10): C.boite(CX1-5.5, CX1-1, y_-1.6, y_+1.6, 104, 206, 'fer_noir')
for z_ in (124, 164, 204): C.boite(CX1-5, CX1-1, CY0+8, CY1-8, z_-1.4, z_+1.4, 'fer_noir')
for y0_, y1_ in ((CY0+5, CY0+10), (CY1-10, CY1-5)): paroi_(CX1-5, CX1, y0_, y1_, 104, 204)
C.boite(CX1-8, CX1+3, CY0+8, CY1-8, 101, 107, ('laiton_mat', .2))                                   # tablette de guichet, polie par les coudes
C.boite(CX1+3, CX1+4, CY0+8, CY1-8, 100, 108, ('laiton', .1))
for y_ in (CY0+18, CY1-18): C.barreau((CX1, y_, 84), (CX1+3, y_, 101), 3, 2, ('fer_noir', .2))
# nord : porte de 104 entre deux jambages, linteau
paroi_(CX0+5, -772, CY1-5, CY1, 3, 236); paroi_(-664, CX1, CY1-5, CY1, 3, 236); paroi_(-772, -664, CY1-5, CY1, 228, 236)
for x_ in (-772, -664): C.boite(x_-3, x_+3, CY1-6, CY1+2.5, 3, 232, ('fonte', .2))
C.boite(-776, -660, CY1-6, CY1+3, 228, 236, ('fonte', .2))
C.boite(-769, -667, CY1-5, CY1+1.5, 2.6, 4.2, ('acier', .1))                                          # seuil poli
# vantail de tôle, ouvert vers le nord contre le jambage ouest, hublot et poignée
def vantail():
    M = Matrix.Translation((-769, CY1+1, 0))@Matrix.Rotation(math.radians(108), 4, 'Z')
    C.boite(1, 100, -2, 2, 6, 222, ('peinture_verte', .5), T=M)
    for z_ in (24, 100, 200): C.boite(-1, 62, -3.4, 3.4, z_-3, z_+3, ('fer_noir', .2), T=M)
    C.rivets([M@V3((x_, -3.4, z_)) for x_ in (8, 24, 40, 56) for z_ in (24, 100, 200)], M.to_3x3()@V3((0, -1, 0)), 1.5, 'acier', True)
    for r_ in (17,):
        C.rev([(r_, -2.6), (r_+4, -2.6), (r_+4, 2.6), (r_, 2.6), (r_, -2.6)], M@V3((50, 0, 165)), M.to_3x3()@UY, 'laiton_mat', 14, False); C.rev([(r_+1.2, -.3), (0, -.3)], M@V3((50, 0, 165)), M.to_3x3()@UY, 'verre_ambre', 14, False)
    for x_ in (33, 67): C.boite(x_-1.6, x_+1.6, -3.2, 2.6, 8, 144, ('peinture_verte', .9), T=M)
    C.rivets([M@V3((x_, -3.2, z_)) for x_ in (33, 67) for z_ in (16, 52, 76, 120, 138)], M.to_3x3()@V3((0, -1, 0)), 1.4, 'fer_noir', True)
    C.boite(86, 90, -6, -2, 105, 125, ('laiton', .1), T=M); C.boite(20, 66, -3, -1.8, 40, 70, ('tole_rouillee', .2), T=M)
    K.col(1, 100, -2, 2, 6, 222, M)
vantail()
# cornières rivetées aux quatre angles et ceinture
for x_ in (CX0, CX1):
    for y_ in (CY0, CY1):
        sx = 1 if x_ < -700 else -1; sy = 1 if y_ < 420 else -1
        C.boite(*sorted((x_-sx*1.6, x_+sx*7)), *sorted((y_-sy*1.6, y_+sy*.2)), 3, 236, ('fer_noir', .3)); C.boite(*sorted((x_-sx*1.6, x_+sx*.2)), *sorted((y_-sy*1.6, y_+sy*7)), 3, 236, ('fer_noir', .3))
        for z_ in (14, 62, 112, 160, 208): C.rivets([(x_+sx*4, y_-sy*1.6, z_)], (0, -sy, 0), 1.3, 'acier', True); C.rivets([(x_-sx*1.6, y_+sy*4, z_)], (-sx, 0, 0), 1.3, 'acier', True)
for z_ in (94, 230):
    C.boite(CX0-1.4, CX1+1.4, CY0-1.4, CY0+.2, z_-2.4, z_+2.4, ('fer_noir', .25)); C.boite(CX0-1.4, CX0+.2, CY0, CY1, z_-2.4, z_+2.4, ('fer_noir', .25))
    C.couture((CX0+14, CY0-1.4, z_), (CX1-14, CY0-1.4, z_), 14, 1.1, 'acier', (0, -1, 0), True); C.couture((CX0-1.4, CY0+14, z_), (CX0-1.4, CY1-14, z_), 14, 1.1, 'acier', (-1, 0, 0), True)
# rapiéçages
C.boite(CX0-2.2, CX0+.3, 388, 442, 34, 88, ('tole_rouillee', .25)); C.rivets([(CX0-2.2, y, z) for y in (393, 437) for z in (40, 82)], (-1, 0, 0), 1.6, 'acier', True)
C.boite(-668, -638, CY0-1.8, CY0+.3, 18, 76, ('plaque_sol', .5)); C.rivets([(x, CY0-1.8, z) for x in (-663, -643) for z in (24, 70)], (0, -1, 0), 1.6, 'laiton', True)
# toit à deux pentes de zinc, gouttière et descente jusqu'au caniveau
def toit_():
    V = [(CX0, CY0-10, 236), (CX1+4, CY0-10, 236), (CX1+4, 420, 246), (CX0, 420, 246), (CX0, CY1+8, 236), (CX1+4, CY1+8, 236)]
    C.add(('zinc', .5), V, [(0,1,2,3), (3,2,5,4)]); C.add(('zinc', .3), [(x, y, z-3) for x, y, z in V], [(3,2,1,0), (4,5,2,3)])
    for x_ in np.linspace(CX0, CX1+4, 6): C.barreau((x_, CY0-10, 236.4), (x_, 420, 246.4), 2.4, 1.6, ('zinc', .1)); C.barreau((x_, 420, 246.4), (x_, CY1+8, 236.4), 2.4, 1.6, ('zinc', .1))
    for y_ in (CY0-10, CY1+8): C.cyl((CX0, y_, 235), (CX1+4, y_, 235), 3.6, ('cuivre', .3), 8)
    for x_ in (CX0, CX1+4): C.add(('zinc', .4), [(x_, CY0-10, 236), (x_, 420, 246), (x_, CY1+8, 236), (x_, CY1+8, 233), (x_, CY0-10, 233)], [(0,1,2,3,4)])
toit_()
C.tube([(CX0, CY0-10, 235), (CX0, CY0-4, 220), (CX0-.8, CY0+4, 30), (CX0-.8, CY0+4, 8), (CX0-.8, CY0-8, 2)], 3.2, ('zinc', .4), 8)
for z_ in (60, 150): C.boite(CX0-4, CX0+.3, CY0+1, CY0+7, z_-1.5, z_+1.5, 'fer_noir')
# ---- face sud : joints de tôle, ardoise à craie, cloche, crochets à jetons, plaque de la Compagnie
for x_ in (-744, -700, -668): C.boite(x_-2, x_+2, CY0-.9, CY0+.3, 5, 92, ('tole', .7))
for x_ in (-744, -700, -668): C.couture((x_, CY0-.9, 10), (x_, CY0-.9, 88), 13, .8, 'fer_noir', (0, -1, 0), True)
C.boite(-746, -706, CY0-2, CY0+.3, 40, 82, ('peinture_noire', .2))
for a_, b_, c_, d_ in ((-747, -705, 38, 40), (-747, -705, 82, 84), (-748, -746, 38, 84), (-706, -704, 38, 84)): C.boite(a_, b_, CY0-3, CY0+.3, c_, d_, ('laiton_mat', .2))
for t_, z_ in (('GUEUSE 4 112', 72), ('PIERRE  6 804', 60), ('TARE    1 90', 48)): texte(t_, Matrix.Translation((-726, CY0-2.05, z_))@Matrix.Rotation(pi/2, 4, 'X'), 5.6, 'email_blanc')
C.cyl((-690, CY0-6, 204), (-690, CY0+.3, 204), 1.2, 'fer_noir', 6); C.rev([(0, 0), (4, 1), (6.5, 8), (8.5, 12), (9, 14)], (-690, CY0-6, 204), (0, 0, -1), 'bronze', 12, False); C.cyl((-690, CY0-6, 190), (-690, CY0-6, 196), 1.0, 'acier', 6)
C.boite(-700, -636, CY0-3, CY0+.3, 180, 184, ('fer_noir', .3))
for k_ in range(7):
    x_ = -696+k_*9.4; C.cyl((x_, CY0-3, 182), (x_, CY0-6, 178), .6, 'laiton', 5)
    if k_ not in (2, 5): C.rev([(3.6, 0), (0, 0)], (x_, CY0-6, 173), (0, -1, 0), 'laiton', 8, False); C.cyl((x_, CY0-6, 176), (x_, CY0-6, 178), .5, 'laiton', 5)
# ---- face ouest (côté mur) : coffret des plombs de tarage, gaine, avertisseur, ferrure à crochet
C.boite(CX0-3, CX0+.3, 396, 440, 132, 176, ('fonte', .3))
C.boite(CX0-3.8, CX0-3, 399, 437, 136, 172, ('peinture_rouge', .4)); C.rivets([(CX0-3.8, y_, z_) for y_ in (402, 434) for z_ in (140, 168)], (-1, 0, 0), 1.2, 'laiton', True)
C.cyl((CX0-1.4, 418, 3), (CX0-1.4, 418, 132), 2.4, ('cuivre', .3), 8); C.cyl((CX0-1.4, 418, 176), (CX0-1.4, 418, 236), 2.4, ('cuivre', .3), 8)
for y_ in (384, 456): C.boite(CX0-1.6, CX0+.3, y_-2, y_+2, 3, 236, ('fer_noir', .3)); C.couture((CX0-1.6, y_, 20), (CX0-1.6, y_, 220), 22, .9, 'acier', (-1, 0, 0), True)
C.rev([(3, 0), (4, 6), (9, 18), (10, 20)], (-646, CY1+4, 206), (.15, 1, .35), 'laiton_mat', 12, False); C.cyl((-646, CY1-1, 202), (-646, CY1+5, 206), 1.4, 'fer_noir', 6)
C.tube([(-792, CY0-1, 196), (-792, CY0-9, 196), (-792, CY0-9, 150), (-788, CY0-9, 144), (-794, CY0-9, 140)], 1.0, 'acier', 5)
# ---- intérieur, fond sud : ardoise des passages, étagère, seau à charbon, goupilles pendues, barre
C.boite(-760, -690, CY0+4.7, CY0+6, 130, 175, ('peinture_noire', .3))
for k_ in range(5):
    for j_ in range(4 if k_ % 2 else 5): C.boite(-754+k_*12+j_*1.8, -753.2+k_*12+j_*1.8, CY0+6, CY0+6.3, 148, 160, ('email_blanc', .2))
C.boite(-760, -640, CY0+4.7, CY0+22, 112, 115, ('fer_noir', .2))
for x_, r_, h_, m_ in ((-746, 5, 18, 'cuivre'), (-728, 4, 24, 'laiton_mat'), (-710, 6, 12, 'fonte'), (-660, 3, 20, 'laiton')): C.cyl((x_, CY0+13, 115), (x_, CY0+13, 115+h_), r_, m_, 8); C.cyl((x_, CY0+13, 115+h_), (x_, CY0+13, 115+h_+3), r_*.4, 'acier', 6)
C.rev([(9, 3.5), (12, 28), (13, 30)], (-650, 392, 0), UZ, ('tole', .7), 12, False)
for _ in range(9): C.boite(-654+A.uniform(-5, 5)-3, -654+A.uniform(-5, 5)+3, 392+A.uniform(-6, 6)-3, 392+A.uniform(-6, 6)+3, 27, 32+A.uniform(-2, 2), 'charbon') if False else None
for k_ in range(8): x_ = -655+A.uniform(-6, 6); y_ = 392+A.uniform(-6, 6); C.boite(x_-3.5, x_+3.5, y_-3, y_+3, 26, 30+A.uniform(0, 3), 'charbon')
# ---- intérieur : pupitre du peseur, tableau à craie, poinçonneuse à bande de cuivre, tube, tabouret, poêle
C.boite(-652, -629, 380, 460, 94, 98, ('laiton_mat', .4), T=None); C.boite(-650, -629, 382, 458, 3, 94, ('fonte', .4)); K.col(-652, -629, 380, 460, 3, 98)
C.boite(-652, -648, 390, 450, 98, 102, ('peinture_noire', .3))
for k_, (tx_, ty_) in enumerate((('8 410', 446), ('11 265', 422), ('2 070', 398))): texte(tx_, Matrix.Translation((-644, ty_, 98.4))@Matrix.Rotation(-pi/2, 4, 'Z'), 5.5, 'email_blanc')
C.boite(-642, -632, 386, 402, 98, 108, ('fonte', .2)); C.cyl((-637, 386, 108), (-637, 402, 108), 5, ('cuivre', .2), 10); C.boite(-646, -642, 388, 400, 98, 99.2, ('cuivre', .1))
C.boite(-648, -646, 388, 400, 60, 99, ('cuivre', .2))                                                     # la bande frappée qui pend
for y_ in (440, 452): C.cyl((-636, y_, 98), (-636, y_, 116), .8, ('acier', .1), 6); C.cyl((-636, y_, 116), (-636, y_, 119), 2.2, ('peinture_rouge', .2), 8)
C.cyl((-645, 470, 98), (-645, 470, 236), 4.6, ('cuivre', .2), 10); C.cyl((-645, 466, 110), (-645, 470, 110), 7, ('laiton_mat', .2), 10)
C.tube([(-645, 470, 236), (-645, 471, 254), (-700, 476, 258), (-784, 470, 256), (-796, 450, 236), (-796, 440, 10), (-792, 440, -8)], 4.2, ('cuivre', .25), 8)
for z_ in (60, 160): C.cyl((-796, 440, z_-3), (-796, 440, z_+3), 4.6, ('bronze', .2), 8); C.boite(-798, -794, 437, 443, z_-1.5, z_+1.5, 'fer_noir')
C.cyl((-752, 392, 3), (-752, 392, 48), 2.4, 'fer_noir', 8); C.rev([(0, 46), (15, 46), (17, 49), (15, 52), (0, 52)], (-752, 392, 0), UZ, 'fonte', 12, False); C.rev([(12, 3), (13, 5), (3, 6)], (-752, 392, 0), UZ, 'fonte', 10, False); K.col(-767, -737, 377, 407, 3, 52)
C.rev([(0, 3), (9, 4), (11, 10), (11, 62), (12.5, 64), (9, 70), (0, 72)], (-783, 456, 0), UZ, 'fonte', 12, False); K.col(-794, -772, 445, 468, 3, 72)
C.boite(-773.5, -771.5, 450, 462, 20, 36, ('lueur', 1.6))
C.tube([(-783, 456, 70), (-783, 456, 214), (-788, 462, 232), (-788, 462, 392)], 5.5, ('tole', .7), 8)
for z_ in (150, 262, 330): C.cyl((-788 if z_ > 232 else -783, 462 if z_ > 232 else 456, z_-2), (-788 if z_ > 232 else -783, 462 if z_ > 232 else 456, z_+2), 7, ('fer_noir', .4), 8)
C.rev([(5, 386), (11, 388), (13, 392), (6, 401), (0, 404)], (-788, 462, 0), UZ, 'tole', 10, False); C.cyl((-788, 462, 384), (-788, 462, 392), 3, 'fer_noir', 6)
C.barreau((-788, 462, 300), (-788, 430, 246), 1.2, 1.2, 'fer_noir')
vapeur((-788, 462, 394), (0, 0, 1), .5, .22, .6, 'fumee', 0)
# graisseur, burette et goupille pendue
C.cyl((-774, 368, 80), (-774, 362, 80), .5, 'acier', 6); C.boite(-780, -768, 361, 364, 76, 84, ('fer_noir', .2))
C.tube([(-640, CY1+2, 150), (-640, CY1+4, 120), (-640, CY1+4, 96)], .3, 'acier', 4); C.cyl((-640, CY1+4, 96), (-640, CY1+4, 80), 1.0, 'laiton', 6)
ancre('poste', (-700, 420, 3.6), (1, 0, 0), metier='peseur')
ancre('porte', (-718, CY1, 3), (0, 1, 0), classe='P3', largeur=104, vers='interieur')
# lumières : applique du guichet, ampoule intérieure
C.tube([(CX1, 452, 222), (CX1+14, 452, 230), (CX1+22, 452, 222)], 1.4, 'fer_noir', 6)
C.rev([(3, 222), (11, 211), (12.5, 210)], (CX1+22, 452, 0), UZ, 'peinture_verte', 10, False); C.rev([(11.8, 210.6), (0, 204)], (CX1+22, 452, 0), UZ, ('lueur', 2.6), 8, False)
lampe((CX1+24, 452, 203), 45., portee=5., groupe='rue')
C.cyl((-700, 420, 228), (-700, 420, 246), .6, 'fer_noir', 5); C.rev([(2, 228), (8, 218)], (-700, 420, 0), UZ, 'peinture_verte', 10, False); C.rev([(7.6, 218.4), (0, 212)], (-700, 420, 0), UZ, ('lueur', 2.4), 8, False)
lampe((-700, 420, 208), 34., portee=4., groupe='atelier')
# auvent de tôle ondulée sur le guichet
for k_ in range(7):
    y0_ = CY0+6+k_*14.6; C.add(('tole_rouillee' if k_ in (2, 5) else 'zinc', .3), [(CX1-1, y0_, 228), (CX1+24, y0_+1, 215), (CX1+24, y0_+13.6, 215.8), (CX1-1, y0_+13.8, 228.8), (CX1+24, y0_+7, 218)], [(0,1,4,3), (1,2,4), (4,2,3)])
for y_ in (CY0+10, CY1-12): C.barreau((CX1, y_, 198), (CX1+21, y_, 216), 2, 1.4, 'fer_noir')

# ================ 11. PETIT CADRAN À BOULON (300 kg), tronc à boulons, plaque
def dial_frame(c, n):
    n = V3(n).normalized(); u = UZ.cross(n).normalized(); return base3(c, u, n)
def disque(L, M, r0, r1, w, mat, n=24):
    V = [M@V3((r0*cos(t), r0*sin(t), w)) for t in np.linspace(0, 2*pi, n, endpoint=False)]
    if r1 <= 0: L.add(mat, V, [tuple(range(n))]); return
    V += [M@V3((r1*cos(t), r1*sin(t), w)) for t in np.linspace(0, 2*pi, n, endpoint=False)]
    L.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)])
def graduer(L, M, r, maxi, n_, pas_gros, rouge, w):
    for k in range(n_+1):
        v = maxi*k/n_; a = math.radians(225-270*v/maxi); g = k % pas_gros == 0; r0, r1_, t_ = r*(.72 if g else .81), r*.89, r*(.02 if g else .009); c, s = cos(a), sin(a)
        L.add('encre_rouge' if v > rouge+1e-6 else 'encre', [M@V3((r0*c-t_*s, r0*s+t_*c, w)), M@V3((r0*c+t_*s, r0*s-t_*c, w)), M@V3((r1_*c+t_*s, r1_*s-t_*c, w)), M@V3((r1_*c-t_*s, r1_*s+t_*c, w))], [(0,1,2,3)])
def chiffre(txt, M, r, v, maxi, h, mat='encre', w=.0, rr=.6):
    a = math.radians(225-270*v/maxi); texte(txt, M@Matrix.Translation((r*rr*cos(a), r*rr*sin(a), w)), h, mat)
def aiguille(L, M, l, w, mat, lw):
    a = math.radians(225)
    R_ = M@Matrix.Rotation(a, 4, 'Z')
    L.add(mat, [R_@V3(p) for p in ((-.28*l, -lw*1.6, w), (0, -lw*1.8, w), (l, 0, w), (0, lw*1.8, w), (-.28*l, lw*1.6, w))], [(0,1,2,3,4)])
    L.rev([(lw*3.4, 0), (lw*3.4, 1.4), (0, 2.4)], M@V3((0,0,w)), M.to_3x3()@UZ, 'laiton', 10, False)
    L.boite(-.34*l, -.2*l, -lw*3, lw*3, w-.8, w+.8, (mat if isinstance(mat, str) else mat[0], .1), T=R_)
# petit cadran, sur la face sud, à 1,4 m
Ms = dial_frame((-712, CY0-4, 140), (0, -1, 0))
C.rev([(27.5, -4), (27.5, 2.6), (25, 3)], (-712, CY0-4, 140), (0, -1, 0), 'laiton', 24, False)
disque(C, Ms, 25.2, 0, .8, 'email_blanc'); C.cyl(Ms@V3((0,0,-3)), Ms@V3((0,0,2.6)), .7, 'acier', 6); graduer(C, Ms, 25, 300, 30, 5, 300, .9)
for v_ in (0, 100, 200, 300): chiffre(str(v_), Ms, 25, v_, 300, 4.6, w=.85, rr=.54)
texte('KG', Ms@Matrix.Translation((0, -9, .85)), 5., 'encre')
disque(C, Ms, 25.5, 0, 4.0, 'verre', 20)
P_p = pivot('aiguille_p', Ms@V3((0, 0, 2.2)), axe=(0, -1, 0)); Q = Lot('Aig_p'); aiguille(Q, Ms, 21, 2.2, 'encre', .55); Q.fin(P_p)
# tronc à boulons, deux fentes, la seconde bouchée au plomb
C.boite(-676, -648, CY0-10, CY0, 98, 126, ('laiton_mat', .2))
C.boite(-674, -650, CY0-10.6, CY0-9.6, 103, 108, ('fonte', .1))
C.boite(-672, -664, CY0-10.9, CY0-10, 117, 119.4, 'trou'); C.boite(-660, -652, CY0-10.9, CY0-10, 117, 119.4, ('zinc', .1))
C.rivets([(x, CY0-10, z) for x in (-674, -650) for z in (101, 123)], (0, -1, 0), 1.2, 'laiton', True)
C.cyl((-662, CY0-7, 98), (-690, CY0, 44), 1.4, ('cuivre', .2), 6)
plaque_id((-670, CY0-1.6, 150), (0, -1, 0), [('PESÉE : 1 BOULON.', 3.4), ('AUCUNE RÉCLAMATION APRÈS.', 2.1)], 46, 14)

# ================ 12. FREIN À HUILE : pot au pied du mur sud, niveau à verre, tige jusqu'au pendule
C.rev([(9, 3), (10.5, 5), (10.5, 62), (12, 63), (12, 67), (8, 68)], (-777, 354, 0), UZ, 'cuivre', 14, False); K.col(-790, -764, 342, 364, 3, 68)
for z_ in (14, 52): C.cyl((-777, 354, z_-1.6), (-777, 354, z_+1.6), 11.6, ('bronze', .2), 14, False)
C.cyl((-767, 350, 18), (-767, 350, 48), 1.6, 'verre', 8); C.cyl((-767, 350, 18), (-767, 350, 31), .9, ('lueur', .5), 6)
for z_ in (18, 48): C.cyl((-771, 351, z_), (-765, 350, z_), 1.4, 'laiton', 8)
plat(C, ('bitume', 0.), -790, -764, 334, 346, 1.6)
P_h = pivot('piston_frein', (-777, 354, 70), axe=UZ); Q = Lot('Piston'); Q.cyl((-777, 354, 56), (-777, 354, 118), 1.6, 'acier_poli', 8); Q.cyl((-777, 354, 112), (-777, 354, 118), 3.4, 'laiton', 8); Q.fin(P_h)
C.cyl((-777, 354, 64), (-777, 354, 70), 4, 'laiton', 8)
C.boite(-780, -774, 354, CY0, 126, 132, ('fer_noir', .3)); C.cyl((-777, 357, 110), (-777, 357, 150), 1.4, 'acier', 6); C.boite(-780, -774, 352, CY0, 146, 150, ('fer_noir', .3))

# ================ 13. GRAND CADRAN : encorbellement, tambour de tôle, émail de 1,6 m, pendule à deux masses, secteur denté
HC = V3((-710, 420, 331.)); N_ = V3((.866, -.5, 0)); M = dial_frame(HC, N_)
def octo(r, w0, w1, mat, sans_dos=False, r2=None):
    n_ = 14; V = [M@V3((r*cos(t), r*sin(t), w0)) for t in np.linspace(0, 2*pi, n_, endpoint=False)]+[M@V3(((r2 or r)*cos(t), (r2 or r)*sin(t), w1)) for t in np.linspace(0, 2*pi, n_, endpoint=False)]
    C.add(mat, V, [(i, (i+1) % n_, n_+(i+1) % n_, n_+i) for i in range(n_)]+([] if sans_dos else [tuple(range(n_-1, -1, -1))]))
# col : poteaux et consoles qui portent la tête au-dessus du toit
for dx_, dy_ in ((-16, -14), (16, -14), (-16, 14), (16, 14)):
    p_ = HC+V3((dx_, dy_, 0)); C.boite(p_.x-3, p_.x+3, p_.y-3, p_.y+3, 240, 280, ('fer_noir', .3))
C.boite(HC.x-22, HC.x+22, HC.y-20, HC.y+20, 248, 256, ('fonte', .2))
for s_ in (1, -1):
    for w_ in (-10, 12):
        a_ = M@V3((s_*52, -58, w_)); b_ = V3((HC.x+s_*N_.y*-14, HC.y+s_*N_.x*14, 243))
        C.barreau(a_, b_, 4, 3, ('fer_noir', .25))
C.boite(HC.x-26, HC.x+26, HC.y-26, HC.y+26, 241, 244, ('laiton_mat', .3))
# tambour
octo(85, -18, 14, ('tole', .4), True)
disque(C, M, 85, 0, -18, ('tole', .5), 14)
for w_ in (-18, 14): C.rev([(84, -2), (87.4, -2), (87.4, 2), (84, 2)], M@V3((0,0,w_)), N_, 'fonte', 14, False)
C.rev([(79, 12), (85.5, 12), (86.2, 19), (82, 22), (78.6, 18)], HC, N_, 'laiton', 32, False)
for t_ in np.linspace(0, 2*pi, 16, endpoint=False): C.rivets([M@V3((82*cos(t_), 82*sin(t_), 21.6))], N_, 1.7, 'laiton_mat', True)
disque(C, M, 80.5, 0, 14.6, 'email_blanc', 32); C.cyl(M@V3((0,0,-18)), M@V3((0,0,19)), 2.2, 'acier', 8)
graduer(C, M, 79, 20, 40, 4, 18, 14.75)
for v_ in (0, 2, 4, 6, 8, 12, 14, 16, 18, 20): chiffre(str(v_), M, 79, v_, 20, 12.5, w=14.72, rr=.57, mat='encre_rouge' if v_ > 17 else 'encre')
disque(C, M, 13, 0, 14.7, ('laiton_mat', .6), 14); chiffre('10', M, 79, 10, 20, 12.5, 'laiton_mat', 14.75, .56)      # le 10 jauni
texte('TONNES', M@Matrix.Translation((0, -35, 14.72)), 9., 'encre')
texte('TARE DE LA COMPAGNIE', M@Matrix.Translation((0, -48, 14.72)), 4.2, 'encre')
for x_, y_, a_, l_ in ((-30, -52, .3, 28), (8, -60, -.15, 36), (34, -44, .7, 18)): C.boite(-l_/2, l_/2, -.18, .18, 20.3, 20.4, ('zinc', .2), T=M@Matrix.Translation((x_, y_, 0))@Matrix.Rotation(a_, 4, 'Z'))
disque(C, M, 81.5, 0, 20.5, 'verre', 32)
P_a = pivot('aiguille', M@V3((0, 0, 18.4)), axe=N_); Q = Lot('Aiguille_G'); aiguille(Q, M, 75, 18.0, ('encre'), 1.25); Q.fin(P_a)
# visière au sommet et bec de jet d'eau de pluie
for i_ in range(6):
    t0_, t1_ = math.radians(40+i_*16.7), math.radians(40+(i_+1)*16.7)
    C.add(('zinc', .3), [M@V3((86*cos(t_), 86*sin(t_), w_)) for t_, w_ in ((t0_, -20), (t1_, -20), (t1_, 30), (t0_, 30))], [(0,1,2,3)])
C.rev([(7, 0), (8, 2), (3, 6), (0, 7)], HC+V3((0, 0, 82)), UZ, 'laiton_mat', 10, False)
# deux cols-de-cygne qui éclairent l'émail
for s_ in (1, -1):
    p0 = M@V3((s_*80, 30, 8)); p1 = M@V3((s_*92, 48, 40)); p2 = M@V3((s_*66, 56, 46))
    C.tube([p0, p1, p2], 1.6, 'fer_noir', 6)
    d_ = (M@V3((s_*24, 10, 16))-p2).normalized()
    C.rev([(0, -3), (3, -3), (11, 9)], p2, d_, 'peinture_verte', 10, False); C.rev([(8.6, 6), (0, 12)], p2, d_, ('lueur', 2.6), 8, False)
    lampe(p2+d_*16, 30., (1., .66, .3), 4., d=d_, angle=110.)
# dos : boîtier du pendule et train secteur/pignon sous verre, deux masses pendues sur l'arbre de l'aiguille
W_B = -22.
def gm(u, v, w): return M@V3((u, v, w))
C.boite(-46, 46, -34, 34, -26, -18, ('fonte', .3), T=M)
C.boite(-44, 44, -32, 32, -36.6, -35.8, 'verre', T=M)
for u0, u1, v0, v1 in ((-46, 46, -34, -31), (-46, 46, 31, 34), (-46, -43, -31, 31), (43, 46, -31, 31)): C.boite(u0, u1, v0, v1, -38, -26, ('laiton_mat', .2), T=M)
C.rivets([gm(u, v, -38) for u in (-44, 0, 44) for v in (-32, 32)], -N_, 1.4, 'laiton', True)
m_ = .8; z1, z2 = 20, 40; R1, R2 = m_*z1/2, m_*z2/2; ct = R1+R2
ang = math.radians(-70); c2 = (ct*cos(ang), ct*sin(ang))
Back = dial_frame(gm(0, 0, -29), -N_)
P_g = pivot('pignon', gm(0, 0, -29), axe=-N_); P_s = pivot('secteur', Back@V3((c2[0], c2[1], 0)), axe=-N_)
Mz = Matrix(Back); Mz2, ph2 = engrener(Mz, m_, z1, z2, ang)
ro1 = roue('Pignon_aig', m_, z1, 3., Mz, ('laiton'), parent=P_g, trou=1.6, moyeu=2.6, bras=0)
ro2 = roue('Secteur_cr', m_, z2, 2.4, Mz2, ('laiton_mat'), parent=P_s, trou=1.6, moyeu=3., bras=5)
C.cyl(gm(0, 0, -20), gm(0, 0, -34), 1.8, 'acier', 8); C.cyl(gm(c2[0]*-1, c2[1], -20), gm(c2[0]*-1, c2[1], -31), 1.8, 'acier', 8)
# pendule : deux bras et deux masses, à l'ouest de la tête, tenus sur l'arbre
P_m = pivot('pendule', gm(0, -8, -44), axe=N_); Q = Lot('Pendule')
Q.cyl(gm(0, -8, -36), gm(0, -8, -47), 3.4, 'laiton', 10)
for s_ in (1, -1):
    Q.barreau(gm(0, -8, -44), gm(s_*52, -52, -44), 3.4, 2.4, ('acier', .2))
    Q.rev([(0, -12), (9, -9), (12, 0), (9, 9), (0, 12)], gm(s_*56, -55, -44), UZ, 'fonte', 14, False)
    Q.cyl(gm(s_*56, -55, -30), gm(s_*56, -55, -58), 2.4, 'laiton_mat', 8)
Q.fin(P_m)
C.cyl(gm(0, -8, -18), gm(0, -8, -46), 2.4, 'acier_poli', 8)
# la tringle remonte du sol jusqu'au dos de la tête
C.tube([(-690, 370, 10), (-690, 380, 232), (-700, 396, 252), (HC.x-30, HC.y+10, 290), tuple(gm(30, -26, -30))], 1.8, ('acier', .2), 6)
# réclame et affiches
from archi import affiche, pan
C.fin()
affiche(pan((-624, 420, 0), (1, 0, 0)), 0., 28., 'ref_tare', 60, graine=3)
affiche(pan((-642, 476, 0), (0, 1, 0)), 0., 95., 'graf_porte', 30, cadre=None, graine=5, y=-1.)
K.fin()
ancre('interaction', (-712, 346, 1), (0, 1, 0), action='lire_le_cadran_a_boulons')
ancre('regard', (-208, 0, 2), UZ)

# ---------------- cycles
def pose_aiguille(t, fin=8.):
    a = -270*fin/20
    if t < .72: x = a*lisse01(0, .72, t)
    else: u = (t-.72)/.28; x = a-1.*sin(pi*u)*(1-u*.4)
    x = float(x); tourner(P_a, z=x); tourner(P_g, z=-x); tourner(P_s, z=x*z1/z2); tourner(P_m, z=x*.35); placer(P_h, dz=-7*float(lisse01(0, .72, t)))
cycle('aiguille', 4., pose_aiguille, boucle=False)
def pose_tablier(t):
    d = float(lisse01(0, .08, t)*(1-lisse01(.3, .45, t))+.8*lisse01(.45, .53, t)*(1-lisse01(.72, 1., t)))
    placer(P_T, dz=-.8*d); tourner(P_F, z=-.25*d)
cycle('tablier', 2., pose_tablier, boucle=False)
def pose_personne(t):
    d = float(lisse01(0, .2, t)); placer(P_P, dz=-.6*d); x = -270*145/300*float(lisse01(.05, .7, t)); tourner(P_p, z=x); placer(P_h, dz=-3*d)
cycle('dalle_personne', 3., pose_personne, boucle=False)

# ================ 14. APPUIS
S_ = Lot('Appuis'); S_.col(-800, 800, -Y, Y, -30, 0); S_.col(-800, -610, -Y, 360, -2, .9); S_.col(-800, -610, 480, Y, -2, .9); S_.col(610, 800, -Y, Y, -2, .9); S_.fin()
ancre('chemin', (-680, -520, 1), id='o_sud', liens='o_nord'); ancre('chemin', (-640, 520, 1), id='o_nord', liens='o_sud')
ancre('chemin', (680, -520, 1), id='e_sud', liens='e_nord'); ancre('chemin', (680, 520, 1), id='e_nord', liens='e_sud')
G.fin()
exporter(dict(titre='La bascule publique', resume='Tablier de pesée dans la chaussée de la Gueuse, fosse à fléau sous regard vitré, cabine du peseur et cadran en tonnes',
              fiche='docs/ville/interieurs/bascule-publique.md', metier='peseur'), taille=(1600, 1200, 460), au_sol=False, ao_dist=70,
         tolerer=('Texte', 'Cabine_encre', 'Cabine_encre_rouge', 'Cabine_bitume'))      # peintures et flaques posées à plat sur leur support
