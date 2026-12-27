"""Chaussée de la Gueuse, tronçon répétable de 16 x 12 m (VIL-STRATE-CEN-01 et -03, VIL-TRANS-RUE-02 et -03). Voie de convoi au centre (x = 0), trottoirs en |x| > 623.
Coupe aux deux bouts : celle du bras de la Gueuse de sol_carrefour (à y = ±480), symétrique en x, car le plan pose les tronçons à 0 et 180 degrés.
  fosse de crémaillère |x| < 6,5 (module 20) ; dalles 6,5 à 65 ; lèvre 65 à 70,5 ; ornière de boudin à -3,8 ; champignon 76,5 à 83,5, dessus z = 0 ;
  dalles 83,5 - 242 - 392 - 542 ; accotement de cendre jusqu'à 584 ; auge à menuaille 587 à 610 ; bordure de fonte 610 à 623 ; trottoir de cendre et de dalles jusqu'à 800.
bascule_publique, variante de ce tronçon, reprend cette coupe.
Effort : roues -> champignon -> longrine -> lit de mâchefer ; les dalles répartissent les colosses. Eau : avaloirs -> auge -> égout.
Vapeur : purge de la Veine sous grille, flotteur de bronze, condensat renvoyé à l'auge. Entretien : vanne sous trappe, dalle vide calée d'une tôle pliée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('sol_chaussee', 'structure')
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
def nombre(L, t, x, y, f, a=0, h=11., mat=('fonte', 0.), barre_=False):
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
        cx = (x0+x1)/2+(22 if vieux else 0); nombre(L, num, cx, y1-15, f, 0, 11.)
        if vieux: nombre(L, vieux, cx-62, y1-15, f, 0, 13., ('fonte', .1), True)
    return f

# ================ 1. LA VOIE DU CONVOI : fosse et crémaillère, lèvres, ornières de boudin, champignons polis
plat(G, ('trou'), -6.5, 6.5, -Y, Y, -7.)
for s in (1, -1):
    bande(G, ('fer_noir', .4), s*6.5, -7 if s < 0 else -.3, s*6.5, -.3 if s < 0 else -7)
    miroir(G, ('fonte', .1), 65, -.3, 70.5, -.3, s)
    miroir(G, ('fer_noir', .55), 70.5, -.3, 70.5, -3.8, s); miroir(G, ('fer_noir', .7), 70.5, -3.8, 76.5, -3.8, s); miroir(G, ('acier', .2), 76.5, -3.8, 76.5, -.6, s)
    miroir(G, ('acier_poli', 0.), 76.5, -.6, 77.3, 0, s); miroir(G, ('acier_poli', 0.), 77.3, 0, 82.7, 0, s); miroir(G, ('acier', .2), 82.7, 0, 83.5, -.8, s); miroir(G, ('fer_noir', .5), 83.5, -.8, 83.5, -4.4, s)
    G.rivets([(s*67.8, y, -.3) for y in np.arange(-570, 600, 60)], UZ, 1.7, 'fer_noir', True)
    # étrier boulonné de joint de rail : deux éclisses, quatre boulons
    for y in (s*212,):
        G.boite(*sorted((s*83.6, s*89)), y-34, y+34, -1.6, .35, ('fer_noir', .2), '-z'); G.rivets([(s*86.3, y+d, .35) for d in (-24, -9, 9, 24)], UZ, 2., 'acier', True)
        G.add('trou', [(x, y+d, .03) for x, d in ((s*76.6, -.5), (s*83.4, -.5), (s*83.4, .5), (s*76.6, .5))], [(0,1,2,3) if s > 0 else (3,2,1,0)])
# crémaillère de module 20 : dents à sommet poli par le pignon du convoi ; pas ajusté pour se raccorder au joint
pas = 1200/191.
pts = [(-Y, -4.2)]
for k in range(191):
    y = -Y+k*pas; pts += [(y+pas*.2, .7), (y+pas*.5, .7), (y+pas*.7, -4.2), (y+pas, -4.2)]
m = len(pts)
G.add(('acier', .1), [(x, y, z) for x in (-5., 5.) for y, z in pts], [(i, m+i, m+i+1, i+1)[::-1] for i in range(m-1) if i % 4 != 3])
for y in np.arange(-525, 600, 150): G.boite(-6.8, 6.8, y-3, y+3, -7.2, -3.9, ('fer_noir', .2), '-z')      # traverses de la crémaillère, vissées dans la fosse

# ================ 2. LE LIT DE BITUME (les joints) : découpé autour de la dalle vide et de la bouche à purge
BASC = (83.5, 242, -150, 0)                    # la dalle qui bascule, voie de droite, sur la trace des roues
PURG = (-520, -400, 190, 270)                  # grille de 1 200 x 800
def lit(x0, x1, trous):
    ys = sorted({-Y, Y, *[v for t in trous for v in t[2:]]})
    for y0, y1 in zip(ys, ys[1:]):
        xs = [x0, x1]; cache = [t for t in trous if t[2] < (y0+y1)/2 < t[3] and t[0] < x1 and t[1] > x0]
        if cache:
            t = cache[0]
            for a, b in ((x0, t[0]), (t[1], x1)):
                if b-a > 1: plat(G, ('bitume', .6), a, b, y0, y1, -2.4)
        else: plat(G, ('bitume', .6), x0, x1, y0, y1, -2.4)
for x0, x1 in ((6.5, 65), (-65, -6.5)): lit(x0, x1, [])
lit(83.5, 542, [BASC]); lit(-542, -83.5, [PURG])
def fosse(t, z, mat, fond='trou'):
    x0, x1, y0, y1 = t; plat(G, fond, x0, x1, y0, y1, z)
    G.add(mat, [(x, y, h) for x, y in rect(x0,x1,y0,y1) for h in (z, -2.15)], [(2*i, 2*i+1, (2*i+3) % 8, (2*i+2) % 8)[::-1] for i in range(4)], [((x+y)*.01, h*.01) for x, y in rect(x0,x1,y0,y1) for h in (z, -2.15)])
fosse((BASC[0], BASC[1], BASC[2], BASC[3]), -13., ('brique', .7), ('cendre', .9)); plat(G, ('cendre', .9), BASC[0]-.4, BASC[1]+.4, BASC[2]-.4, BASC[3]+.4, -12.9)
G.boite((BASC[0]+BASC[1])/2-9, (BASC[0]+BASC[1])/2+9, BASC[2]+14, BASC[3]-14, -13.2, -4.6, ('pierre', .8), '-z')     # le reste du lit : une arête dure sur laquelle elle pivote; fosse(PURG, -30., ('brique', .6))

# ================ 3. LES DALLES
# voies centrales : étroites entre crémaillère et rail, une rangée décalée
for s in (1, -1):
    x0, x1 = sorted((s*6.5, s*65))
    for j in range(8):
        y0 = -Y+150*j; dalle_striee(G, x0, x1, y0, y0+150, sens=1 if (j*3+s) % 7 else 0, style='losange' if (s, j) == (-1, 5) else 'stries')
COLS = [(83.5, 242), (242, 392), (392, 542)]
NUM = {(1,0,2):'1099', (-1,1,3):'1146'}          # les autres sont rabotés par les roues
VIEUX = {}
CASSE = {(1,2,6), (-1,0,4)}
REPRISE = {(1,1,3), (-1,1,5)}                  # une dalle remplacée par des pavés, une autre par une tôle
for s in (1, -1):
    for c, (a, b) in enumerate(COLS):
        x0, x1 = sorted((s*a, s*b))
        dec_ = 75 if c == 1 else 0
        cuts = [-Y]+[y for y in np.arange(-Y+(150-dec_ if dec_ else 150), Y, 150)]+[Y]
        for j, (y0, y1) in enumerate(zip(cuts, cuts[1:])):
            if s > 0 and c == 0 and (y0, y1) == (-150, 0): continue           # la dalle qui bascule
            if s < 0 and c == 2 and y0 == 150: continue                        # la bouche à purge
            if (s, c, j) in REPRISE: continue
            dalle_striee(G, x0, x1, float(y0), float(y1), NUM.get((s,c,j)), sens=0 if (s,c,j) in {(1,2,0),(-1,0,2),(-1,1,6),(1,0,3)} else 1, style='losange' if (s,c,j) in {(1,2,4),(-1,1,2),(-1,2,6),(1,0,6)} else 'stries', casse='ne' if (s,c,j) in CASSE else None, vieux=VIEUX.get((s,c,j)),
                         inc={(1,2,1):(.004,.012), (-1,1,2):(-.008,.006)}.get((s,c,j), (0,0)))
# la bouche à purge prend la place d'une dalle : son cadre remplit le trou de 150 x 150
for q in ((-542+1, -521, 151, 299), (-399, -392-1, 151, 299), (-521, -399, 151, 189), (-521, -399, 271, 299)):
    dalle(G, rect(*q), -.1, ('fonte', .25), ch=.8, prof=3.5)

# ---------------- reprise en pavés de basalte à six pans (dalle enlevée, lit rebouché)
def reprise_paves(x0, x1, y0, y1):
    plat(G, ('cendre', .7), x0+1, x1-1, y0+1, y1-1, -1.7)
    for j in range(int((y1-y0-6)/21.7)):
        for i in range(int((x1-x0-4)/25)):
            x = x0+15+25*i+(12.5 if j % 2 else 0); y = y0+15+21.65*j
            if x > x1-14 or y > y1-14 or (A.random() < .07): continue
            z = -.4+A.normal(0, .25); S = [(x+12.6*cos(a), y+12.6*sin(a)) for a in np.radians(np.arange(30, 390, 60))]
            G.add(('pave', float(A.choice([.1,.3,.55]))), [(*p, z+A.normal(0,.1)) for p in S]+[(*p, -2.7) for p in S], [tuple(range(6))]+[(i+6, (i+1) % 6+6, (i+1) % 6, i) for i in range(6)])
reprise_paves(242, 392, -600+150*3-75, -600+150*4-75)
# ---------------- rapiéçage : tôle larmée boulonnée, de travers, sur une dalle crevée
y0, y1 = -600+150*5-75, -600+150*6-75
plat(G, ('trou'), -392+1, -242-1, y0+1, y1-1, -2.2)
T = Matrix.Translation((-317, (y0+y1)/2, -.7))@Matrix.Rotation(math.radians(3.5), 4, 'Z')
G.boite(-76, 76, -72, 72, -3.2, 1.5, ('plaque_sol', .75), '-z', T)
G.boite(-64, 30, -18, -8, 1.5, 2.2, ('tole_rouillee', .7), '-z', T)
G.rivets([T@V3((x, y, 1.5)) for x in (-68, -23, 23, 68) for y in (-64, 64)]+[T@V3((x, 0, 1.5)) for x in (-68, 68)], UZ, 2.4, 'acier', True)

# ================ 4. LA DALLE QUI BASCULE : lit vidé ; elle plonge sous la roue, se cale d'une tôle pliée
bx = (BASC[0]+BASC[1])/2; by = (BASC[2]+BASC[3])/2
P = pivot('dalle_bascule', (bx, by, -3.), axe=UY)
D = Lot('Dalle_bascule'); dalle_striee(D, BASC[0], BASC[1], BASC[2], BASC[3], '1107', sens=0, z=-.4, suie=.15)
D.boite(BASC[0]+6, BASC[1]-6, BASC[2]+8, BASC[3]-8, -10.5, -2., ('fonte', .15), '+z')          # nervure du dessous, vue quand elle se lève
D.fin(P)
# repos : versée de 1,3 degré (le bord droit enfoncé de 2 cm). axe UY : la rotation locale z du pivot tourne autour de Y
def pose_dalle(a): tourner(P, z=a)
def choc(t):
    a = 1.3+2.9*lisse01(0, .12, t)*(1-lisse01(.35, .55, t))-1.6*lisse01(.55, .66, t)*(1-lisse01(.66, 1., t))*(1+.3*math.sin(34*t))
    pose_dalle(float(a) if t < 1 else 1.3)
cycle('bascule', 1.6, choc, boucle=False)
# la tôle pliée qui la cale, posée sur le bord haut, et la boue qui gicle au bord bas
T = Matrix.Translation((BASC[0]+2, by-22, .2))@Matrix.Rotation(math.radians(-4), 4, 'Z')
G.boite(-9, 14, -14, 14, 0, 1.2, ('tole_rouillee', .3), '-z', T); G.boite(-9, -6, -14, 14, -4, 0, ('tole_rouillee', .3), '+z', T)
for k in range(11):
    x = BASC[1]+A.uniform(-2, 20); y = A.uniform(BASC[2]+10, BASC[3]-10); r = A.uniform(2, 7)
    G.add(('bitume', 0.), [(x+r*cos(a)*A.uniform(.6,1.3), y+r*sin(a)*A.uniform(.6,1.3), 1.15) for a in np.linspace(0, 2*pi, 6, endpoint=False)], [tuple(range(6))])
vapeur((BASC[1]-2, by+30, -2), (.15, 0, 1), .25, .14, .35, 'vapeur', .25)
ancre('interaction', (bx, by-95, 0), UZ, action='caler_la_dalle'); ancre('poste', (bx+120, by, 0), -UX, metier='paveur')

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
Q = pivot('flotteur', (cx-12, cy+6, -16), axe=UY)
F = Lot('Flotteur'); F.cyl((cx-12, cy+6, -16), (cx+20, cy+6, -16), .9, 'acier_poli', 6); F.rev([(0, -5.2), (4.4, -3.4), (5.4, 0), (4.4, 3.4), (0, 5.2)], (cx+22, cy+6, -16), UZ, 'cuivre', 10, False); F.fin(Q)
cycle('repos', 4., lambda t: (pose_dalle(1.3+.12*math.sin(2*pi*t)+.06*math.sin(6*pi*t)), tourner(Q, z=9*math.sin(2*pi*t)*math.sin(pi*t)**2)))     # le flotteur ouvre puis retombe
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

# ================ 6. BORDS DE CHAUSSÉE : accotement de cendre, auge à menuaille, bordure de fonte, trottoir
for s in (1, -1):
    miroir(G, ('cendre', .5), 542, -2.4, 584, -5.4, s)
    miroir(G, ('fonte', .25), 583, -4.55, 587, -4.6, s); miroir(G, ('fonte', .25), 587, -4.6, 587, -28, s)
    miroir(G, ('bitume', 0.), 587, -27.6, 610, -27.6, s)
    miroir(G, ('fonte', .25), 610, -28, 610, -1.1, s); miroir(G, ('acier', .1), 610, -1.1, 611.6, .45, s); miroir(G, ('fonte', .15), 611.6, .45, 623, .5, s); miroir(G, ('fonte', .4), 623, .5, 623.4, -1.8, s)
    miroir(G, ('cendre', .6), 623.4, -1.8, 800, -1.8, s)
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
pont(1, -180, -70, ('plaque_sol', .2)); pont(-1, -460, -350, ('plaque_sol', .55)); pont(-1, 400, 440, ('tole_rouillee', .3))
# trottoirs : dalles de laitier coulé, de tailles inégales ; côté mur, la bande de tôle des « à 4 » le long du Capillaire, liseré émaillé
for s in (1, -1):
    xm = 700 if s > 0 else 718
    for a, b in ((623.6, xm), (xm, 727)):
        cuts = [-Y]+sorted((float(v) for v in np.arange(-Y+100, Y-60, 138)+A.uniform(-28, 28, len(np.arange(-Y+100, Y-60, 138)))))+[Y]
        for j, (u, v) in enumerate(zip(cuts, cuts[1:])):
            q = [(s*x, y) for x, y in rect(a+.6, b-.6, u+.6, v-.6)]; q = q if s > 0 else q[::-1]
            dalle(G, q, A.uniform(-.15, .2), ('beton', float(A.choice([.1,.35,.6,.6]))) if (j+int(a)) % 7 else ('pierre', .5), ch=.8, prof=2.6, inc=(0, A.normal(0, .004)) if j % 5 == 2 else (0,0))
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
    c, s = cos(r), sin(r); P = [(a*cos(t)*k, b*sin(t)*k) for t, k in zip(np.linspace(0, 2*pi, n, endpoint=False), A.uniform(.65, 1.25, n))]
    G.add(mat, [(x+c*u-s*v, y+s*u+c*v, z) for u, v in P], [tuple(range(n))])
for x, y, a, b, r in ((174, 330, 22, 46, .1), (-178, -30, 16, 30, -.2), (312, -520, 34, 22, .5), (38, -250, 9, 60, 0), (-36, 420, 12, 36, .05)):
    tache(x, y, a, b, 1.1, ('bitume', 0.), r)
for x_, y_, a in ((165, 60, 0), (-160, 340, 0), (320, -240, 0)):
    tache(x_, y_, 10, 52, 1.35, ('bitume', 0.), a, 12)                  # traînées d'huile dans la trace des roues
def morceau(x, y, r, z=0.):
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
# cendre que ni les roues ni les semelles n'emportent : nappes déchiquetées à cheval sur les joints
def nappe_(x, y, a, b, su):
    n = 13; P = [(x+a*k*cos(t), y+b*k*sin(t)) for t, k in zip(np.linspace(0, 2*pi, n, endpoint=False), A.uniform(.45, 1.3, n))]
    G.add(('cendre', su), [(u, v, .7) for u, v in P], [tuple(range(n))])
for x, y, a, b in ((112, -455, 24, 62), (262, 118, 17, 85), (-262, -205, 20, 70), (-115, 505, 30, 40), (492, -60, 34, 75), (-505, -430, 30, 90), (-45, 75, 14, 55), (44, -330, 13, 48), (525, 430, 22, 66), (-530, 60, 24, 58)):
    nappe_(x, y, a, b, float(A.choice((.75, .9))))
    for _ in range(3): nappe_(x+A.uniform(-1.6, 1.6)*a, y+A.uniform(-1.3, 1.3)*b, A.uniform(3, 9), A.uniform(4, 14), .8)
# un boulon et un bout de semelle de frein perdus
T = Matrix.Translation((205, -430, -4.))@Matrix.Rotation(.9, 4, 'Z')
G.boite(-19, 19, -4, 4, 0, 4, ('fonte', .1), '-z', T); G.boite(-9, -4, -5, 5, 4, 6.5, ('acier', .1), '-z', T)

def fente(pts, w=.9, z=.55):
    """fêlure de dalle : ruban noir qui s'amincit aux deux bouts"""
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

# ================ 8. APPUIS ET REPÈRES DU JEU
C = Lot('Appuis'); C.col(-800, 800, -Y, Y, -30, 0); C.col(-800, -610, -Y, Y, -2, .9); C.col(610, 800, -Y, Y, -2, .9); C.fin()
ancre('chemin', (-680, -520, 1), id='o_sud', liens='o_nord'); ancre('chemin', (-680, 520, 1), id='o_nord', liens='o_sud')
ancre('chemin', (680, -520, 1), id='e_sud', liens='e_nord'); ancre('chemin', (680, 520, 1), id='e_nord', liens='e_sud')
G.fin()
exporter(dict(titre='Chaussée de la Gueuse, tronçon de 12 m', resume='Dalles de fonte numérotées autour de la voie de convoi à crémaillère, dalle qui bascule, bouche à purge, auge à menuaille',
              fiche='docs/ville/strates/etage-de-cendre.md'), taille=(1600, 1200, 30), ao_dist=70)
