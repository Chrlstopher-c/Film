"""Pilier à quatre pieux (VIL-STRATE-CEN-02) : 260 x 260 x 2520, porte le premier plancher. Quatre tubes de fonte Ø 600 battus au roc, d'aplomb, axes à (±94, ±94).
Effort : sellettes -> chapeau riveté -> quatre vis de calage -> têtes de pieux -> roc. Chaque pieu s'est arrêté à son refus : les têtes ne sont pas au même niveau, les vis rattrapent.
Eau et vapeur : crapaudine du chapeau -> bâche de détente (évent) -> descente -> purgeur à flotteur du pied -> caniveau.
Mesure : une tige pendue au chapeau descend jusqu'au coffret du pied ; crémaillère, pignon, roue, aiguille : on y lit le raccourcissement du pilier en millimètres.
Couloir réservé à l'Artère (axe x = 20, z = 540, calorifuge compris r = 41, le long de Y) : rien n'y entre, ses berceaux sont prêts sur les deux moises de 408. La passerelle de visite de l'Artère (dessus 436, x de -80 à -26) passe au-dessus de ces mêmes moises.
Passage à hauteur d'homme-machine : le long de X, 130 cm entre les pieux ; faces avant et arrière occupées par le coffret et par la purge."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from machines import _roue_dentee, _volant, _bride; from export import exporter
demarrer('pilier_quatre_pieux', 'structure')
sin, cos, pi = math.sin, math.cos, math.pi; A = np.random.default_rng(417)
C, RP, N = 94., 30., 20
PX = [(-C, -C), (C, -C), (C, C), (-C, C)]; DIAG = [math.radians(a) for a in (225, 315, 45, 135)]       # avant gauche, avant droit, arrière droit, arrière gauche
TETE = [2262., 2238., 2286., 2204.]; JOINT = [(368., 1568.), (948., 2148.), (612., 1812.), (1236.,)]    # tronçons de 12 m, joints jamais alignés
Z1, Z2, Z3, Z4, Z5, Z6, Z7, ZC = 226., 408., 642., 1010., 1440., 1760., 2110., 2342.
Pz = lambda k, az, r, z: V3((PX[k][0]+r*cos(az), PX[k][1]+r*sin(az), z)); rad = lambda az: V3((cos(az), sin(az), 0)); deg = math.radians
F4 = [pan((0, -C, 0), (0,-1,0)), pan((C, 0, 0), (1,0,0)), pan((0, C, 0), (0,1,0)), pan((-C, 0, 0), (-1,0,0))]   # plans des quatre faces : avant, droite, arrière, gauche
S = Lot('Ossature')

# ---------------- outils : peaux et coques cylindriques
def peau(L, k, az, larg, z0, z1, mat, r=.3, dent=0., pointe=(0., 0.), pas=11):
    """pellicule collée au pieu k : rouille, poli, peinture. dent : bord déchiré ; pointe : amincissement haut et bas"""
    n = max(2, int(math.ceil(math.degrees(larg)/pas))); V = []; F = []
    for i in range(n+1):
        t = 2*i/n-1; a = az+larg*t/2; h = z1-z0; cr = 1-math.sqrt(max(0, 1-abs(t)**2.4)); b0 = h*pointe[1]*cr+A.uniform(0, dent); b1 = h*pointe[0]*cr+A.uniform(0, dent); V += [tuple(Pz(k, a, RP+r, z)) for z in (z0+b0, z1-b1)]
        if i: F.append((2*i-2, 2*i, 2*i+1, 2*i-1))
    L.add(mat, V, F)
def coque(L, k, az, larg, z0, z1, r0, r1, mat, n=6):
    """demi-collier épais autour du pieu k"""
    V = []; F = []
    for i in range(n+1): a = az+larg*(i/n-.5); V += [tuple(Pz(k, a, r, z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))]
    for i in range(n): F += [(4*i+j, 4*i+4+j, 4*i+4+(j+1) % 4, 4*i+(j+1) % 4) for j in range(3)]
    L.add(mat, V, F+[(0,1,2,3), (4*n+3, 4*n+2, 4*n+1, 4*n)])
def trait(L, k, P, w, mat, r=.42):
    """trait de craie de métal ou fissure sur le pieu : P = [(azimut, z)], largeur w ou liste"""
    V = []; F = []; W = w if isinstance(w, (list, tuple)) else [w*A.uniform(.8, 1.2) for _ in P]
    for i, (a, z) in enumerate(P):
        q, p = P[min(i+1, len(P)-1)], P[max(i-1, 0)]; d = V3(((q[0]-p[0])*RP, q[1]-p[1], 0)).normalized(); n = V3((-d.y, d.x, 0))*W[i]/2; V += [tuple(Pz(k, a+s*n.x/RP, RP+r, z+s*n.y)) for s in (-1, 1)]
        if i: F.append((2*i-2, 2*i-1, 2*i+1, 2*i))
    a, b, c = (V3(V[j]) for j in F[0][:3]); L.add(mat, V, F if (b-a).cross(c-b).dot(a-V3((*PX[k], a.z))) > 0 else [f[::-1] for f in F])
def fleche(k, az, z, s, l=34., mat='email_blanc', L=None):
    """flèche tracée au bâton de zinc, en deux gestes ; s : sens"""
    L = L or CR; a = lambda x: az-s*x/RP; trait(L, k, [(a(-l/2), z-1.5), (a(-l*.15), z-.2), (a(l*.2), z+.3), (a(l/2), z)], 1.5, (mat, .55)); trait(L, k, [(a(l/2-11), z+8.5), (a(l/2-4), z+3.4), (a(l/2+1), z-.4)], 1.4, (mat, .55)); trait(L, k, [(a(l/2+1), z+.6), (a(l/2-5), z-4.6), (a(l/2-9), z-9)], 1.3, (mat, .55))
def craie(k, az, z, txt, h, mat='email_blanc'):
    """mot tracé sur la fonte, enroulé sur le pieu"""
    o = texte(txt, Matrix(), h, mat); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [tuple(Pz(k, az+v.co.x/RP, RP+.45, z+v.co.y+v.co.x*.05)) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons if p.normal.z > .5]; bpy.data.objects.remove(o); maillage('Craie', V, F, mat)['suie'] = .5

# ================= 1. PIEUX
for k, (x, y) in enumerate(PX):
    pr = [(RP, -8)]; T_ = Matrix.Translation((x, y, 0))@Matrix.Rotation(k*.7, 4, 'Z')      # vingt côtés à portée de main, quatorze au-dessus du collier de 408
    tour('Pieu', [(RP, -8)]+([(RP, 353), (36, 356), (36, 380), (RP, 383)] if k == 0 else [])+[(RP, Z2)], T_, 'fonte', N)['suie'] = .5
    pr = [(RP, Z2)]
    for z in [q for q in JOINT[k] if q > Z2]: pr += [(RP, z-15), (36, z-12), (36, z+12), (RP, z+15)]
    tour('Pieu', pr+[(RP, TETE[k]-16), (35.5, TETE[k]-12), (35.5, TETE[k]), (0, TETE[k])], T_, 'fonte', 14)['suie'] = .45
    for z in JOINT[k]:
        if z < 1300: S.rivets([Pz(k, a, 33, z+12) for a in np.arange(8)*pi/4+.2], UZ, 1.9, 'fer_noir', True); z < 800 and S.rivets([Pz(k, a, 33, z-12) for a in np.arange(8)*pi/4+.2], -UZ, 1.9, 'fer_noir', True)
    S.rev([(36, -4), (36, 8), (RP-.5, 12.5)], (x, y, 0), UZ, ('fonte', .7), 13, False); S.rivets([Pz(k, a, 33.5, 9.6) for a in np.arange(5)*pi/2.5+.3], UZ, 1.8, 'fer_noir', True)
    boite_col((x, y, TETE[k]/2), (54, 54, TETE[k]))

# ================= 2. ENTRETOISES : moises en U, colliers, diagonales
def collier_(z, k, h=16.): 
    S.rev([(RP-.5, -h/2), (33, -h/2), (33, h/2), (RP-.5, h/2)], (PX[k][0], PX[k][1], z), UZ, 'fer_noir', 12 if z < 300 else 10 if z < 700 else 7, False)
    if z > 700: return
    a = DIAG[k]+pi; S.boite(-7, 7, -34.5, -29, -h/2+1, h/2-1, 'fer_noir', '+y', Matrix.Translation(Pz(k, 0, 0, z))@Matrix.Rotation(a+pi/2, 4, 'Z')); S.rivets([Pz(k, a, 34.4, z)+rad(a+pi/2)*q for q in (-4, 4)], rad(a), 1.6, 'acier', True)
def moise(z, f, h=20., mat='fer_noir', x0=-66., x1=66.):
    """fer en U d'un pieu à l'autre sur la face f, âme vers l'intérieur"""
    s = [(-3, -h/2), (5, -h/2), (5, -h/2+1.6), (-1.4, -h/2+1.6), (-1.4, h/2-1.6), (5, h/2-1.6), (5, h/2), (-3, h/2)]; V = [(x, -o, z+q) for x in (x0, x1) for o, q in s]; S.add(mat, V, [(j, 8+j, 8+(j+1) % 8, (j+1) % 8) for j in range(8)], T=F4[f])
    if z < 700: S.rivets([F4[f]@V3((t*58, 1.2, z+g)) for t in (-1, 1) for g in ((-5, 5) if z == Z2 else (0,))], F4[f].to_3x3()@V3((0,-1,0)), 1.5, 'fer_noir', True)
def fer(f, a, b, w=9., y=0., mat='fer_noir'):
    """cornière diagonale dans le plan de la face f"""
    a, b = V3((a[0], y, a[1])), V3((b[0], y, b[1])); d = b-a; s = [(-w/2, 0), (w/2, 0), (w/2, -w*.75), (w/2-1.3, -w*.75), (w/2-1.3, -1.3), (-w/2, -1.3)]; T = F4[f]@base3(a, d, V3((0,-1,0))); S.add(mat, [(x, u, v) for x in (0, d.length) for u, v in s], [(j, 6+j, 6+(j+1) % 6, (j+1) % 6)[::1] for j in range(6)], T=T)
def gousset(f, sx, z, sz, l=17., mat='fer_noir'):
    c = [(sx*66, z+sz*9), (sx*66, z+sz*(l+22)), (sx*56, z+sz*(l+22)), (sx*36, z+sz*9)]; c = c if sx*sz > 0 else c[::-1]; T = F4[f]@Matrix.Rotation(pi/2, 4, 'X')@Matrix.Translation((0, 0, -.8)); S.prisme(c, 1.6, mat, T, True); z < 700 and S.rivets([F4[f]@V3((sx*q, -.8, z+sz*g)) for q, g in ((58, 26), (57, 15), (45, 14))], F4[f].to_3x3()@V3((0,-1,0)), 1.4, 'fer_noir', True)
def croix(f, za, zb, genre='X', w=9.):
    a, b = za+14, zb-14; n = F4[f].to_3x3()@V3((0,-1,0))
    if genre in 'X/': fer(f, (-60, a), (60, b), w, 0)
    if genre in 'X\\': fer(f, (-60, b), (60, a), w, 1.4)
    if genre == 'T':                                      # tirants ronds à tendeur de laiton
        for s in (-1, 1): S.cyl(F4[f]@V3((-s*62, s, a)), F4[f]@V3((s*62, s, b)), 1.7, 'acier', 6, False); u = F4[f]@(V3((-s*62, s, a)).lerp(V3((s*62, s, b)), .27)); v = F4[f]@(V3((-s*62, s, a)).lerp(V3((s*62, s, b)), .33)); S.cyl(u, v, 3, 'laiton_mat', 6)
        S.rev([(9, -1.8), (9, 1.8)], F4[f]@V3((0, 0, (a+b)/2)), n, 'fer_noir', 10); return
    if genre == 'X': S.boite(-11, 11, -1.2, 1.6, (a+b)/2-11, (a+b)/2+11, 'fer_noir', '+y', F4[f]); za < 700 and S.rivets([F4[f]@V3((x, -1.2, (a+b)/2+z)) for x in (-7, 7) for z in (-7, 7)], n, 1.5, 'fer_noir', True)
    for sx in (-1, 1):
        for z, sz in ((za, 1), (zb, -1)):
            if za < 1100 and genre == 'X' or za < 1100 and (genre == '/') == (sx*sz < 0): gousset(f, sx, z, sz)
for z in (Z1, Z2, Z3, Z4, Z5, Z6, Z7):
    for k in range(4): collier_(z, k); moise(z, k, 26. if z == Z2 else 20.)
for k in (0, 1): collier_(98, k, 12)
for k in (2, 3): collier_(46, k, 12)
moise(98, 0, 14); moise(46, 2, 14)
croix(0, 0, 98, 'X', 7)                                     # avant, sous le coffret : fermé au passage
for f, zs in {0: ((Z1, Z2, 'X'), (Z3, Z4, 'X'), (Z4, Z5, '\\')), 1: ((Z1, Z2, '/'), (Z2, Z3, 'X'), (Z3, Z4, 'X'), (Z4, Z5, 'X'), (Z5, Z6, 'T')), 2: ((Z1, Z2, 'X'), (Z3, Z4, '/'), (Z4, Z5, 'X')), 3: ((Z2, Z3, 'X'), (Z3, Z4, 'T'), (Z4, Z5, 'X'), (Z5, Z6, 'X'), (Z6, Z7, 'X'))}.items():
    for za, zb, g in zs: croix(f, za, zb, g)
for f, z in ((0, Z3), (2, Z3), (0, Z6), (2, Z6), (3, Z1), (1, Z1)):                        # portiques ouverts : consoles de fonte en quart de cercle aux coins
    for s in (-1, 1): R_ = 38. if z > 300 else 26.; c = [(s*66, z-9), (s*66, z-9-R_-6)]+[(s*(66-R_*(1-cos(t))-1), z-9-R_+R_*sin(t)) for t in np.linspace(.0, pi/2, 5 if z < 700 else 4)]; T = F4[f]@Matrix.Rotation(pi/2, 4, 'X')@Matrix.Translation((0, 0, -1.5)); S.prisme(c if s < 0 else c[::-1], 3, 'fonte', T, True)

# ================= 3. BERCEAUX de l'Artère sur les deux moises de 408 : flasques et rouleau, dessus à 499
for y in (-C, C):
    for s in (-1, 1): S.boite(20+s*26-2, 20+s*26+2, y-5, y+5, Z2+11, 505, 'fonte'); S.rev([(3.4, 0), (3, 3)], (20+s*28, y, 491), (s,0,0), 'laiton_mat', 6)
    S.boite(-6, 46, y-1, y+1, 426, 456, 'fonte', '-z')
    S.rev([(8.6, -23), (5.2, -9), (5.2, 9), (8.6, 23)], (20, y, 491), UX, 'acier', 10, False)

# ================= 4. MANCHON et CERCES : les réparations
for z0, z1 in ((1076, 1190), (1190, 1318)): coque(S, 2, 0, 2*pi, z0+1.5, z1-1.5, RP-1, 34, ('tole_rouillee', .5), 16)
for z in (1082, 1190, 1312): S.rev([(33.5, -6), (37.5, -5), (37.5, 5), (33.5, 6)], (C, C, z), UZ, 'fer_noir', 13, False)
for a in (DIAG[2]+pi/2, DIAG[2]-pi/2): S.boite(33, 41, -2.6, 2.6, 1078, 1316, 'fer_noir', '-x', Matrix.Translation((C, C, 0))@Matrix.Rotation(a, 4, 'Z')); S.rivets([Pz(2, a, 38, z)+rad(a+pi/2)*2.6 for z in np.arange(1096, 1310, 26)], rad(a+pi/2), 1.8, 'acier', True)
FISS = deg(292)                                             # pieu avant droit, fendu par un essieu : il sonne mat
Zf = [108, 121, 133, 150, 163, 181, 196, 214, 232, 251, 268, 287, 303, 322, 341]; trait(S, 1, [(FISS+(.05 if i % 2 else -.03)+i*.012, z) for i, z in enumerate(Zf)], [.3, .7, 1.1, .9, 1.5, 1.2, 1.7, 1.3, 1.5, 1., 1.2, .8, .7, .4, .15], 'trou', .5)
def cerce(k, z, a, mat='fer_noir', h=9.):
    for s in (0, pi): coque(S, k, a+pi/2+s, pi-.14, z-h/2, z+h/2, RP-.3, RP+2.2, mat, 6)
    for s in (0, pi):
        T = Matrix.Translation(Pz(k, 0, 0, z))@Matrix.Rotation(a+s, 4, 'Z')
        for t in (-1, 1): S.boite(RP-1, RP+9, t*2.1-.9, t*2.1+.9, -h/2, h/2, mat, '-x', T)
        for q in ((-2.2, 2.2) if h > 7 else (0,)): S.cyl(T@V3((RP+5.4, -5.2, q)), T@V3((RP+5.4, 5.2, q)), .75, 'acier', 5, False); S.rev([(1.7, 0), (1.6, 1.7)], T@V3((RP+5.4, 3, q)), T.to_3x3()@UY, 'acier', 4); S.rev([(1.7, 0), (1.6, 1.5)], T@V3((RP+5.4, -3, q)), T.to_3x3()@V3((0,-1,0)), 'acier', 4)
for z, a, m, h in ((122, 342, 'fer_noir', 9), (164, 338, 'acier', 6), (205, 346, 'fer_noir', 6), (268, 344, 'tole_rouillee', 9), (318, 352, 'fer_noir', 6)): cerce(1, z, deg(a), m, h)

# ================= 5. TÊTE : vis de calage, chapeau, sellettes
for k, (x, y) in enumerate(PX):
    z = TETE[k]; S.rev([(25, -1), (25, 5), (18, 10), (17, 20)], (x, y, z), UZ, 'fonte', 10); S.rev([(9.5, 18), (9.5, ZC-z+2)], (x, y, z), UZ, 'acier', 8, False)
    for q in np.arange(z+27, ZC-32, 16): S.rev([(9.4, -2), (11.4, 0), (9.4, 2)], (x, y, q), UZ, 'acier', 8, False)      # filet
    e = ZC-24; S.rev([(20, -7), (20, 5), (17, 7)], (x, y, e), UZ, 'bronze', 10)                                     # écrou à trous de barre
    for t in np.arange(4)*pi/2+.35*k: S.cyl(V3((x, y, e))+rad(t)*19, V3((x, y, e))+rad(t)*27, 3, 'bronze', 4)
    S.rev([(13, -15), (24, 1)], (x, y, ZC), UZ, 'fonte', 10, False)
    S.rivets([V3((x, y, z+5))+rad(t)*22 for t in np.arange(6)*pi/3], UZ, 1.8, 'acier', True)
S.cyl((-C+22, C-20, ZC-21), (-C+72, C-52, ZC-17), 2.2, 'acier', 6)                                                             # la barre du caleur est restée dans l'écrou
z = TETE[3]+5; r_ = V3((-C, C, 0))+rad(DIAG[3]+pi)*36                                                                         # pieu le plus court : la vis est au bout, on a empilé des chutes
while z < ZC-3: h = min(A.uniform(6, 15), ZC+1-z); w = A.uniform(15, 19); S.boite(-w, w, -13, 13, z, z+h-.6, ('tole_rouillee' if A.random() < .5 else 'acier'), T=Matrix.Translation(r_)@Matrix.Rotation(DIAG[3]+pi/2+A.uniform(-.13, .13), 4, 'Z')); z += h
S.boite(-20, 20, -15, 15, TETE[3]-12, TETE[3]+5.5, 'fonte', T=Matrix.Translation(r_)@Matrix.Rotation(DIAG[3]+pi/2, 4, 'Z'))
def poutre(L, a, b, h, l, mat, fuite=0., raid=(), e=3.):
    """poutre en I rivetée de a à b (axe du dessous) ; fuite : bouts coupés en biseau, plus courts dessous ; raid : abscisses des raidisseurs"""
    a, b = V3(a), V3(b); D = (b-a).length; T = base3(a, b-a, UZ); s = [(-l/2, 0), (l/2, 0), (l/2, e), (e/2, e), (e/2, h-e), (l/2, h-e), (l/2, h), (-l/2, h), (-l/2, h-e), (-e/2, h-e), (-e/2, e), (-l/2, e)]; f = lambda z: fuite*(1-min(1, max(0, (z-e)/(h-2*e))))
    L.add(mat, [(x+(f(z) if x == 0 else -f(z)), y, z) for x in (0, D) for y, z in s], [(j, (j+1) % 12, 12+(j+1) % 12, 12+j) for j in range(12)]+[(11, 10, 3, 2, 1, 0), (10, 9, 4, 3), (9, 8, 7, 6, 5, 4), (12, 13, 14, 15, 22, 23), (15, 16, 21, 22), (16, 17, 18, 19, 20, 21)], T=T)
    for x in raid: [L.boite(x-1.2, x+1.2, (e/2 if q > 0 else -l/2+1), (l/2-1 if q > 0 else -e/2), e, h-e, mat, '-z+z'+('-y' if q > 0 else '+y'), T) for q in (-1, 1)]
Zg, Zh = ZC+70, ZC+122
for y in (-C, C): poutre(S, (-126, y, ZC), (126, y, ZC), 70, 36, ('fer_noir', .5), 10, (20, 32, 44, 100, 126, 152, 208, 220, 232)); n = V3((0, 1 if y > 0 else -1, 0)); S.rivets([V3((x, y, z))+n*2 for x in (-88, -47, -13, 13, 47, 88) for z in (ZC+11, ZC+59)], n, 1.9, 'fer_noir', True)
for x in (-C, -31, 31, C): poutre(S, (x, -128, Zg), (x, 128, Zg), 52, 30 if abs(x) > 50 else 20, 'fer_noir', 26, (34, 128, 222) if abs(x) > 50 else (34, 222), 2.6)
S.boite(-108, 108, -76, 76, Zg-3, Zg, ('tole', .7)); S.boite(-114, -40, -C-20, -C-18, ZC+14, ZC+56, 'tole_rouillee', '+y', Matrix()); S.rivets([(x, -C-20, z) for x in (-109, -77, -45) for z in (ZC+18, ZC+52)], (0,-1,0), 1.9, 'acier', True)          # bac à pluie ; éclisse d'une âme voilée
S.boite(-114, -40, -C-18, -C-1, ZC+30, ZC+34, 'fer_noir', '-y+y')
for k, (x, y) in enumerate(PX):                             # sellettes : rouleaux d'un côté, point fixe de l'autre
    S.boite(x-26, x+26, y-26, y+26, Zh-1, 2482, 'fer_noir', '-z'); S.boite(x-22, x+22, y-22, y+22, 2482, 2494, 'fonte', '-z')
    if x > 0: [S.cyl((x+q, y-19, 2501), (x+q, y+19, 2501), 7.2, 'acier_poli', 8) for q in (-15, 0, 15)]
    else: S.boite(x-9, x+9, y-19, y+19, 2494, 2508, 'acier')
    S.boite(x-28, x+28, y-24, y+24, 2508, 2520, 'fonte')
S.rev([(14, Zg-1), (14, Zg+3), (10, Zg+7), (0, Zg+8)], (20, 34, 0), UZ, 'fonte', 10, False)                                      # crapaudine : la pluie et l'égout de la passerelle
boite_col((0, 0, (ZC+2476)/2), (252, 252, 2476-ZC))
S.fin()

def manometre(L, T, r, angle=None, n=12):
    """cadran léger : boîtier de laiton, émail, traits. angle : aiguille fixe"""
    o, d = T.translation, T.to_3x3()@UZ; L.rev([(r*1.05, 0), (r*1.1, r*.45), (r*.95, r*.5), (r*.93, r*.3)], o, d, 'laiton', n, False); L.add(('email_blanc', .5), [(r*.97*cos(t), r*.97*sin(t), r*.3) for t in np.arange(n)*2*pi/n], [tuple(range(n))], T=T); V = []; h = T.to_3x3().inverted()@UZ; au = math.atan2(h.y, h.x)
    for i in range(17): t = au+deg(135-270*i/16); a, b, w = r*(.62 if i % 4 == 0 else .74), r*.86, r*(.03 if i % 4 == 0 else .018); V += [(q*cos(t)-g*sin(t), q*sin(t)+g*cos(t), r*.33) for q, g in ((a, -w), (b, -w), (b, w), (a, w))]
    L.add('encre', V[:52], np.arange(52).reshape(-1, 4).tolist(), T=T); L.add('encre_rouge', V[52:], np.arange(16).reshape(-1, 4).tolist(), T=T)
    aig = lambda t: ([(x*cos(t)-y*sin(t), x*sin(t)+y*cos(t), r*.38) for x, y in ((-.28*r, -.06*r), (.8*r, -.012*r), (.8*r, .012*r), (-.28*r, .06*r))], [(0, 1, 2, 3)])
    if angle is not None: L.add('encre', *aig(au+angle), T=T)
    return au, aig
# ================= 6. BÂCHE DE DÉTENTE et descente
B = Lot('Bache'); bx = 27.; RB = 55.
for y in (-26, 26): B.boite(-92, 92, y-4, y+4, Z5+9, Z5+19, 'fer_noir', '-x+x')
B.rev([(14, 1450), (40, 1457), (RB, 1472), (RB, 1562), (RB+1, 1562), (RB+1, 1652), (RB-1, 1654), (RB-1, 1684), (40, 1699), (13, 1705)], (bx, 0, 0), UZ, ('tole', .5), 14)
for z in (1476, 1652): B.rev([(RB, z-4), (RB+1.9, z-3.5), (RB+1.9, z+3.5), (RB, z+4)], (bx, 0, 0), UZ, 'fer_noir', 14, False)
B.rev([(12, 1700), (12, 1712), (9, 1716)], (bx, 0, 0), UZ, 'laiton_mat', 10); D1 = coudes([(20, 34, ZC+68), (20, 34, ZC-40), (bx+22, 20, ZC-90), (bx+22, 20, 1690)], 16); B.tube(D1, 6.5, 'cuivre', 8)
for z in (2280, 2010, 1790): B.rev([(6, -2), (9.5, -2), (9.5, 2), (6, 2)], (bx+22, 20, z) if z < 2240 else (20, 34, 2318), UZ, 'fonte', 8, False)
B.tube(coudes([(bx, 0, 1712), (bx, 0, 1752), (-6, -66, 1742), (-6, -112, 1742), (-6, -122, 1752)], 11), 5, 'cuivre', 6); B.rev([(5, 0), (8.5, 8), (8.5, 10), (4.6, 9)], (-6, -117, 1747), (0, -.7, .7), 'laiton_mat', 8, False); vapeur((-6, -124, 1755), (0, -.55, .8), .8, .16, 1.1, rythme=.12)
manometre(B, repere((bx-RB-1, -8, 1610), (-1, 0, .1)), 9, -.6, 9); B.cyl((bx-RB+2, -8, 1609), (bx-RB-4, -8, 1610), 2.4, 'laiton', 6)
DX, DY = 76., 55.
D2 = coudes([(bx, 0, 1456), (bx, 0, 1424), (DX, DY, 1400), (DX, DY, 270), (46, 81, 250), (46, 81, 40)], 14); B.tube(D2, 5.5, 'cuivre', 7)
for z in (1300, 1030, 860, 660, 425): (B.rev([(5.4, -2.4), (6.8, -2), (6.8, 2), (5.4, 2.4)], (DX, DY, z), UZ, 'fer_noir', 8, False), B.boite(DX+5, C-2, DY-1, DY+1, z-1.5, z+1.5, 'fer_noir', '-x+x'))
B.tube([(DX, DY, 760), (DX, DY, 846)], 6.3, 'tole', 8, False, True)                                                                             # tronçon refait
B.fin()

# ================= 7. PIED ARRIÈRE : purgeur à flotteur, banc tiède
def volant_leger(L, p, n, r):
    T = repere(p, n, .4); L.tube([T@V3((r*cos(t), r*sin(t), 0)) for t in np.arange(12)*pi/6], 1.15, 'laiton', 4, True); [L.boite(-r, r, -.9, .9, -.7, .7, 'laiton', '-x+x', T@Matrix.Rotation(t, 4, 'Z')) for t in (0, pi/2)]; L.cyl(T@V3((0, 0, -16)), T@V3((0, 0, 1.6)), 1.3, 'acier_poli', 6); L.rev([(4.6, -14), (4.6, -9), (2.4, -7)], T.translation, n, 'bronze', 7)
P = Lot('Purge'); K2 = pan((0, C, 0), (0, 1, 0)); py = 81.
P.rev([(9, 20), (15, 23), (15, 50), (17, 51), (17, 55), (11, 60), (6, 62)], (46, py, 0), UZ, 'fonte', 12); P.rivets([V3((46, py, 55))+rad(a)*15.6 for a in np.arange(6)*pi/3], UZ, 1.5, 'laiton', True)
for a in (0, 2.1, 4.2): P.boite(6, 12, -1.5, 1.5, -2, 24, 'fonte', '-z', Matrix.Translation((46, py, 0))@Matrix.Rotation(a, 4, 'Z'))
P.rev([(5.6, -8), (8, -6), (8, 6), (5.6, 8)], (46, py, 132), UZ, 'laiton', 10); volant_leger(P, (46, py+19, 132), UY, 11); _bride(P, (46, py, 96), UZ, 5.5)
P.tube(coudes([(46, py, 28), (46, 104, 28), (46, 119.5, 12.5)], 7), 3.4, 'fonte', 7); P.rev([(4.4, 0), (5.4, 1), (5.4, 5), (3, 5.4)], (46, 115, 17), (0, .7, -.7), 'bronze', 8, False); vapeur((46, 121, 12), (0, .8, .35), 1., .14, 1.6, rythme=.05); vapeur((46, 119, 12), (0, .2, -1), .5, .02, .4, genre='goutte', rythme=.8)
P.tube(coudes([(46, py-2, 78), (12, py-2, 78), (12, py-2, 60), (-56, py-6, 60), (-56, py-6, 34), (30, py-6, 34), (38, py, 34)], 7), 2.6, 'cuivre', 5)     # serpentin repris sur la purge : il tiédit le banc
P.boite(-62, 26, 58, 88, 64, 66.5, ('plaque_sol', .3)); P.boite(-58, 14, 57.6, 72, 66.4, 66.8, ('acier_poli', .2), '-z')
for x in (-54, 18): P.boite(x-1.4, x+1.4, 61, 63.8, -2, 64, 'fer_noir', '-z'); P.boite(x-1.4, x+1.4, 61, 91, 60.6, 64, 'fer_noir', '+z')
P.boite(-62, 26, 87, 89, 66, 74, 'fer_noir', '-z')
P.fin(); ancre('assise', (-36, 74, 66.8), (0,-1,0)); ancre('assise', (2, 74, 66.8), (0,-1,0)); ancre('interaction', (46, 96, 132), (0,1,0), action='purger'); ancre('prise_vapeur', (46, 96, 96), (0,1,0))
Lv = Lot('Levier'); q0 = V3((46, py+16.5, 57)); Lv.boite(-1, 28, -.8, .8, -1, 1, 'acier', T=Matrix.Translation(q0)@Matrix.Rotation(pi, 4, 'Z')); Lv.rev([(0, -5), (4.4, -2.4), (4.4, 2.4), (0, 5)], q0+V3((-27, 0, 0)), UZ, 'laiton', 8, False); Lv.rev([(2.2, -2.4), (2.2, 2.4)], q0, UY, 'bronze', 8)
Bq = Lot('Chape'); Bq.boite(43.6, 48.4, py+10, py+14.4, 50, 60, 'fonte'); Bq.fin(); anime(Lv.fin(), Matrix(), q0, UY, 'bat', .05, .16)
cote = lambda id, w, p, n, haut=UZ: panneau(id, p, n, w, haut)
STYLE = {'coup_lampes': 'peinture_noire', 'aff_nuit': 'peinture_noire', 'coup_veine': 'fer_blanc', 'ref_vii_1187': 'fer_blanc', 'cons_je_monte': 'email_bleu'}
def tolep(p, n, id, w, roul=0., dessous=()):
    """affiche de tôle émaillée boulonnée ; dessous : vieilles tôles qui dépassent [(dx, dz, l, h, roulis, matière)]"""
    pw, ph = dim_panneau(id); h = ph*w/pw; T = base3(p, V3((0,0,1)).cross(V3(n)), n)@Matrix.Rotation(deg(roul), 4, 'Z'); L = Lot('Affiche', T)
    for i, (dx, dz, l, g, ro, m) in enumerate(dessous): L.boite(-l/2, l/2, -g/2, g/2, -2.2+i*.55, -1.7+i*.55, m, '-z', Matrix.Translation((dx, dz, 0))@Matrix.Rotation(deg(ro), 4, 'Z'))
    L.boite(-w/2-1, w/2+1, -h/2-1, h/2+1, -.7, 0, (STYLE.get(id, 'email_blanc'), .5), '-z'); L.rivets([(s*(w/2-.4), t*(h/2-.4), 0) for s in (-1, 1) for t in (-1, 1)], UZ, 1.1, 'laiton', True); L.fin(); panneau(id, T@V3((0, 0, .12)), n, w, T.to_3x3()@UY); return T
tolep((-8, C+6.2, 176), (0,1,0), 'cons_purge_voisin', 54, -2); Tq = Lot('Tasseau'); [Tq.boite(x-2, x+2, C-3, C+5.6, 158, Z1-8, 'fer_noir') for x in (-28, 12)]; Tq.fin()

# ================= 8. COFFRET DE TASSEMENT, face avant
K = Lot('Coffret'); y0 = -C; xt = -44.; zt = 158.
K.boite(-64, 12, -77.6, -76, 105, 217, ('peinture_verte', .5)); 
for x0, x1, a, b in ((-64, -61.6, 105, 217), (9.6, 12, 105, 217), (-61.6, 9.6, 105, 108), (-61.6, 9.6, 213, 217)): K.boite(x0, x1, -98, -77, a, b, ('peinture_verte', .45), '+y')
for z in (132, 201): K.cyl((-62, -97, z), (10, -97, z), 1.1, 'laiton', 6, False)                                               # barres : la main essuie le cadran entre elles
m = .8; N1, N2 = 12, 40; ax = xt+2.2+m*N1/2; an = deg(32); a2 = m*(N2+N1)/2; px, pz = ax+a2*cos(an), zt+a2*sin(an)
for x, z, y1 in ((ax, zt, -94), (px, pz, -93)): K.rev([(4.6, 0), (4.6, 3), (3, 4.5)], (x, -77.4, z), (0,-1,0), 'bronze', 10); K.cyl((x, -78, z), (x, y1, z), 1.1, 'acier_poli', 8)
K.boite(px-3, px+3, -90.5, -77, pz-22, pz-17, 'fonte'); K.boite(px-9, px+9, -91.6, -90.4, pz-22, pz-12, 'fonte')
for z in (124, 200): K.boite(xt-5, xt+2, -88, -77, z-2.5, z+2.5, 'bronze')                                                            # guides de la tige
K.fin()
v = .045; am = .42; tg = Lot('Tige'); tg.boite(xt-2.2, xt+1.2, -86, -82, 132, 186, 'acier'); tg.cyl((xt-.5, -84, 184), (xt-.5, -84, ZC+3), 1.3, 'acier', 6, False)
for z in (940, 1500, 2040): tg.rev([(1.2, -7), (2.8, -5), (2.8, 5), (1.2, 7)], (xt-.5, -84, z), UZ, 'laiton_mat', 6, False)
Cr = Lot('Cremaillere', base3((xt+2.2, -84, zt), -UZ, UY)); c = [(-math.pi*m*6, -2.4)]
for i in range(12): x = math.pi*m*(i-6); c += [(x+m*.35, -1.16*m), (x+m*1.05, m), (x+m*2.05, m), (x+m*2.75, -1.16*m)]
Cr.prisme((c+[(math.pi*m*6, -2.4)])[::-1], 2.6, 'acier', Matrix.Translation((0, 0, -1.3)), True); anime(tg.fin()+Cr.fin(), Matrix(), (xt, -84, zt), (0,0,-1), 'glisse', v, am)
def roue_(nom, x, z, y, nd, ep, mat, amp, ph):
    """roue dentée qui bat avec la tige : une seule cinématique, amplitudes en raison inverse des dents"""
    e = _roue_dentee(nom, Matrix(), (x, y, z), (0,-1,0), m, nd, ep, mat, 0., ph, UX); e['libre'] = [3., v, float(amp), 0.]; b_ = [o for o in e.children if o.type == 'MESH']
    import bmesh
    for o in b_: b = bmesh.new(); b.from_mesh(o.data); q = o.matrix_world.to_3x3(); bmesh.ops.delete(b, geom=[f for f in b.faces if (q@f.normal).y > .9], context='FACES_ONLY'); b.to_mesh(o.data); b.free()      # dos contre la platine
    return e
w1 = am/(m*N1/2); p2 = an+pi+pi/N1+an*N2/N1; roue_('Pignon_tige', ax, zt, -84, N1, 2.6, 'acier', w1, pi/N1); ENGRENAGES.pop()                  # son partenaire est la crémaillère, que le registre ne connaît pas
roue_('Roue_mesure', ax, zt, -88.5, N2, 1.6, 'laiton', w1, 0.); roue_('Pignon_aiguille', px, pz, -88.5, N1, 2.2, 'acier', -w1*N2/N1, p2)
Cd = Lot('Cadran'); TC = base3((px, -91.4, pz), UX, (0,-1,0)); au, aig = manometre(Cd, TC, 12, None, 18); Cd.rev([(1.4, 3.6), (1, 6)], TC.translation, (0,-1,0), 'laiton', 6); Cd.fin()
Ag = Lot('Aiguille', TC); Ag.add('encre', *aig(au-.35)); anime(Ag.fin(), TC, (0, 0, 0), UZ, 'bat', v, -w1*N2/N1)
def gravure(p, n, lignes, w, h):
    T = base3(p, V3((0,0,1)).cross(V3(n)), n); L = Lot('Plaque', T); L.boite(-w/2, w/2, -h/2, h/2, -.8, 0, 'laiton_mat', '-z'); L.rivets([(q*(w/2-1), 0, 0) for q in (-1, 1)], UZ, .7, 'acier', True); L.fin()
    for i, (t, g) in enumerate(lignes): o = texte(t, T@Matrix.Translation((0, h*(.5-(i+.5)/len(lignes))*.82, .03)), g, 'encre', .01); o.data.resolution_u = 1; o.data.extrude = 0; o.data.bevel_depth = 0
gravure((-26, -98.6, 214.6), (0,-1,0), [('TASSEMENT EN MM', 2.8)], 40, 4.6); gravure((38, -99.4, 98), (0,-1,0), [('103 T PAR PIEU', 3.6)], 42, 14.8)
ancre('interaction', (px, -100, pz), (0,-1,0), action='lire_tassement')
G = Lot('Guides')
for z in (Z1, Z2, Z3, Z4, Z5, Z6, Z7): G.boite(xt-3, xt+2, -92, -81, z-2, z+2, 'bronze')
G.fin()

# ================= 9. ÉCHELLE dans le fût, bas coulissant à contrepoids, palier du caleur
E_ = Lot('Echelle'); xe = -86.5
for y in (-20, 20): E_.boite(xe-1, xe+1, y-2.4, y+2.4, 440, 2214, 'fer_noir'); E_.boite(xe+3, xe+5, y-2, y+2, 236, 474, 'acier')
for z in np.arange(454, 2200, 39): E_.cyl((xe, -20, z), (xe, 20, z), 1.3, 'acier', 3, False)
for z in np.arange(246, 474, 30): E_.cyl((xe+4, -20, z), (xe+4, 20, z), 1.2, 'acier_poli', 5, False)
for z in (Z2, Z3, Z4, Z5, Z6, Z7): [E_.boite(-92, xe+.5, y-1.2, y+1.2, z-3, z+3, 'fer_noir', '-x+x') for y in (-20, 20)]
E_.boite(-91, xe+6, 30, 33, 484, 489, 'fer_noir'); E_.rev([(7, -1.6), (5.6, 0), (7, 1.6)], (xe+3, 29, 478), UY, 'laiton_mat', 12); E_.tube([(xe+4, 21, 470), (xe+4, 24, 484), (xe+4, 29, 485.5), (xe+4, 35, 478), (xe+4, 36, 330)], .7, 'acier', 4); E_.boite(xe-3, xe+11, 30, 42, 288, 330, 'fonte'); E_.tube([(xe+4, 0, 246), (xe+4, 0, 203)], .8, 'laiton', 5); E_.rev([(2.6, -1), (2.6, 1)], (xe+4, 0, 201), UX, 'laiton', 8)
caillebotis(-62, 64, -64, 64, Z7+13, 9, col=True); [E_.boite(-90, 90, y-2.5, y+2.5, Z7+1, Z7+11, 'fer_noir', '-x+x') for y in (-50, 0, 50)]
E_.fin()
for f in range(4):                                          # garde-corps entre les pieux, main courante usée au laiton
    if f == 3: continue
    Gc = Lot('Garde_corps', F4[f]); Gc.cyl((-66, 0, Z7+68), (66, 0, Z7+68), 1.8, 'fer_noir', 6, False); Gc.cyl((-66, 0, 2224 if f != 1 else 2221), (66, 0, 2224), 2.1, 'laiton_mat', 6, False); Gc.cyl((0, 0, Z7+8), (0, 0, 2224), 1.7, 'fer_noir', 6, False); Gc.fin(); boite_col((0, 0, Z7+66), (130, 6, 110), F4[f])
ancre('interaction', (xe+30, 0, 0), (-1,0,0), action='echelle', sens='monter'); ancre('interaction', (xe+30, 0, Z7+13), (-1,0,0), action='echelle', sens='descendre'); ancre('chemin', (20, 0, Z7+13), id='palier'); ancre('poste', (-30, 40, Z7+13), (-1,1,0), metier='caleur')

# ================= 9 bis. GUÉRITE DU CALEUR : trois tôles entre les pieux, un poêle ; la tôle contrevente la travée à la place des croix
H = Lot('Guerite'); zs = Z6+11
H.boite(-60, 92, -92, 92, zs, zs+2, ('plaque_sol', .5)); [H.boite(-90, 90, y-3, y+3, zs-10, zs, 'fer_noir', '-x+x') for y in (-60, 60)]
def paroi(f, h0, h1, nerv, mat, trous=()):
    """tôle nervurée sur la face f, haute de h0 à gauche et h1 à droite"""
    q = F4[f]; H.prisme([(-66, zs), (66, zs), (66, zs+h1), (-66, zs+h0)], 1.4, mat, q@Matrix.Rotation(pi/2, 4, 'X'), True)
    for x in nerv: z1 = zs+h0+(h1-h0)*(x+66)/132; H.boite(x-1.6, x+1.6, -5.4, -1.2, zs, z1, mat, '+y-z+z', q)
def zr(x): return zs+268-(x+66)*.62                          # pente du toit : de l'échelle vers le large
paroi(0, zr(-66)-zs, zr(66)-zs, (-62, -36, -13, 33, 62), ('tole_rouillee', .55)); paroi(1, zr(94)-zs, zr(94)-zs, (-62, -30, 30, 62), ('tole', .6)); paroi(2, zr(66)-zs, zr(-66)-zs, (-62, -20, 14, 40, 62), ('tole', .6))
H.boite(-60, -12, -7, -4, zs+30, zs+96, ('tole', .5), '+y', F4[0]); H.boite(-34, 26, -7, -4, zs+42, zs+94, 'tole_rouillee', '+y', F4[1])
T0 = F4[0]@V3((10, -1, zs+148)); H.rev([(20, 0), (20, 5), (15.5, 6), (15.5, 2)], T0, (0,-1,0), 'laiton_mat', 12, False); H.rev([(16, 2.4), (.1, 2.5)], T0, (0,-1,0), ('lueur', .9), 12, False); [H.boite(10+a-b, 10+a+b, -5.6, -4.2, zs+148+c-d, zs+148+c+d, 'fer_noir', '+y', F4[0]) for a, b, c, d in ((0, .8, 0, 16), (0, 16, 0, .8))]
H.boite(-22, 22, -3, .6, zs+104, zs+162, ('lueur', .55), '+y', F4[1]); [H.boite(x-1, x+1, -4.6, -3, zs+103, zs+163, 'fer_noir', '+y', F4[1]) for x in (-22, -7, 8, 22)]; [H.boite(-23, 23, -4.6, -3, z-1, z+1, 'fer_noir', '+y', F4[1]) for z in (zs+104, zs+133, zs+162)]; H.boite(-28, 28, -13, -2, zs+165, zs+167.4, 'zinc', T=F4[1])
for x0, x1, y1, dz in ((-72, 130, 63, 2.4), (-61, 61, 127, 0)): H.add(('zinc', .6), [(x, y, zr(x)+dz+t) for t in (0, 2) for x, y in ((x0, -y1), (x1, -y1), (x1, y1), (x0, y1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
for y in (-60, -20, 20, 60): H.barreau((-72, y, zr(-72)+6), (130, y, zr(130)+6), 1.6, 4, ('zinc', .6))
H.rev([(15, 0), (13, 54), (8, 62)], (62, -38, zs+2), UZ, 'fonte', 7, False); H.tube(coudes([(62, -38, zs+60), (62, -38, zs+112), (112, -38, zs+118), (112, -38, 2196)], 10), 6, ('tole', .9), 7); H.rev([(6, 0), (12, 3), (.5, 13)], (112, -38, 2203), UZ, ('tole_rouillee', .8), 8); [H.cyl((112+a, -38+b, 2190), (112+a, -38+b, 2206), .7, 'fer_noir', 3, False) for a, b in ((5.6, 0), (-3, 5), (-3, -5))]; vapeur((112, -38, 2212), (.5, 0, .8), .7, .12, .8, genre='fumee')
H.boite(62-6, 62+6, -51.6, -50.8, zs+14, zs+26, ('braise', .6), '+y')
H.fin(); lampe((8, -112, zs+148), 40, (1., .58, .24), 7, groupe='logis'); ancre('poste', (0, -30, zs+2), (1,0,0), metier='caleur'); ancre('chemin', (-20, 0, zs+2), id='guerite', liens='palier')

# ================= 10. COURANT : coffret de jonction et trois câbles sur porcelaine, angle arrière gauche
aj = DIAG[3]; Tj = pan(Pz(3, aj, RP, 0), rad(aj)); 
J2 = Lot('Coffret_110', Tj); J2.boite(-13, 13, -13, 4, 112, 158, 'fonte'); J2.bosse(-11, 11, 115, 155, 1.6, ('peinture_verte', .5), .6, -13); J2.boite(-15, 15, -16, 4, 158, 160.5, 'zinc'); J2.boulon((8.4, -14.6, 135), (0,-1,0), 1.7, 'laiton'); [J2.cyl((-11.8, -14.4, z-3), (-11.8, -14.4, z+3), 1, 'fer_noir', 6) for z in (122, 148)]; J2.cyl((0, -5, -4), (0, -5, 113), 3.4, 'fer_noir', 8, False); [J2.boite(-6, 6, -9.4, 2, z-1.5, z+1.5, 'fer_noir') for z in (30, 84)]
J2.fin(); J = Lot('Cables', Tj)
Zi = [262, 520, 860, 1130, 1500, 1690, 1990, 2150]
for i, u in enumerate((-8, 0, 8)):
    pts = [(u*.6, -6, 159), (u, -11, 200)]
    for j, z in enumerate(Zi):
        lache = i == 2 and j == 3                            # un isolateur manque : le câble bat
        pts += [(u, -12, z)] if not lache else []
        if j < len(Zi)-1: pts += [(u+(5 if i == 2 and j in (2, 3) else A.uniform(-2, 2)), -12-A.uniform(1, 4)-(9 if i == 2 and j in (2, 3) else 0), (z+Zi[j+1])/2)]
        if not lache: J.rev([(2.6, -5), (4.4, 0), (2.6, 5)], (u, -9.6, z), UZ, 'porcelaine', 4)
    J.tube(pts+[(u, -10, 2270), (u*.8, 12, 2336), (u*.8, 14, 2345)], 1.4, 'toile', 3)
for j, z in enumerate(Zi): J.boite(-12, 12, -7.6, 1, z-2, z+2, 'fer_noir', '+y')
J.fin(); tolep(Tj@V3((0, -15.4, 182)), rad(aj), 'cons_cable_110', 25, 1); Tq = Lot('Patte', Tj); Tq.boite(-3, 3, -16, -11, 160, 200, 'fer_noir'); Tq.fin(); ancre('prise_courant', Tj@V3((0, -16, 135)), rad(aj)); ancre('accroche', Tj@V3((0, -14, 262)), rad(aj), sorte='cable')

# ================= 11. LAMPES
l1 = lanterne((34, -30, Z2-12), 44, 95, 10); Lm = Lot('Potences'); Lm.boite(31.5, 36.5, -92, 92, Z2-13, Z2-9, 'fer_noir', '-y+y')
T = F4[0]; Lm.boite(-7, 7, -9, -2, Z4-6, Z4+6, 'fonte', T=T); Lm.rev([(6, 0), (6.4, 3), (4.4, 8), (0, 9.4)], T@V3((0, -9, Z4)), (0,-1,0), 'lampe', 9, False); [Lm.boite(-1+u, 1+u, -19, -9, Z4-7.4, Z4+7.4, 'fer_noir', '+y', T) for u in (-4, 4)]; Lm.fin(); lampe(T@V3((0, -22, Z4)), 45, (1., .5, .18), 9, groupe='signal')

# ================= 12. HAUTEUR D'OEIL : sabots, ceinture lustrée, craie, affiches, rouille
U = Lot('Usure'); CR = Lot('Craie')
for k in range(4):
    a = DIAG[k]; coque(U, k, a+(.12 if k % 2 else -.1), deg(168), -3, (58, 64, 52, 61)[k], RP-.4, RP+2.4, ('acier' if k % 2 else 'fer_noir', .55), 9);
    ex = 0. if PX[k][0] > 0 else pi                             # côté du passage des essieux : les deux faces x servent, selon le bord de la chaussée
    ec = (a-ex+pi) % (2*pi)-pi; peau(U, k, ex+ec*.35, deg(238), 65, 99, ('acier', .7), .3, 1.6, (.34, .3), 12); peau(U, k, ex+ec*.2, deg(176), 73, 92, ('acier', .25), .42, 1., (.4, .4), 12)      # ceinture lustrée par les bouts d'essieu
    for q in range(4): c0 = ex+ec*.3+A.uniform(-.9, .5); zq = 69+q*7.5+A.uniform(-2, 2); trait(U, k, [(c0+t*.28, zq+A.uniform(-.4, .4)) for t in range(5)], [.15, .9, 1.1, .7, .1], ('acier_poli', .1), .52)
    U.rivets([Pz(k, a+t, RP+2.3, z) for t in (-1.2, 1.2) for z in (12, 46)], rad(a), 1.9, 'acier', True)
    peau(U, k, a+pi+.2, deg(74), 108, 163, ('acier', .6), .3, .6, (.5, .5), 12)                                                      # dos des dormeurs, côté intérieur
    for az, l, z1, h in [(A.uniform(0, 6.28), A.uniform(.25, .7), JOINT[k][0]-14, A.uniform(60, 200)) for _ in range(2)]+[(A.uniform(0, 6.28), A.uniform(.3, .6), Z4-9 if k % 2 else Z3-9, A.uniform(80, 240)) for _ in range(2)]+[(a+A.uniform(-1, 1), A.uniform(.3, .6), Z1-9, A.uniform(50, 90)), (a+.4, .5, TETE[k]-20, 160)]: peau(U, k, az, l, max(z1-h, 16), z1, ('tole_rouillee', .3), .34, 6, (0, .55), 14)
    peau(U, k, a+1.3, deg(130), 11, 30, ('tole_rouillee', .7), .36, 7, (.3, 0), 16)
    z0 = (246, 262, 240, 252)[k]; peau(U, k, a, deg(300), z0+4, z0+38, ('peinture_creme', .7), .3, 2.2, pas=15); [peau(U, k, a+q, A.uniform(.3, .7), z0+A.uniform(2, 14), z0+A.uniform(24, 40), ('fonte', .5), .5, 1.6, (.45, .45), 9) for q in A.uniform(-2.2, 2.2, 3)]
fleche(0, deg(196), 161, 1); fleche(0, deg(335), 143, 1, 25); fleche(3, deg(178), 158, -1); fleche(2, deg(-14), 163, 1, 30); fleche(1, deg(62), 156, -1); fleche(2, deg(230), 152, 1, 26)
trait(CR, 3, [(deg(178)+t, 158+(t*30)) for t in (-.42, 0, .42)], 1.6, ('email_blanc', .5)); trait(CR, 3, [(deg(178)+t, 158-(t*32)) for t in (-.4, 0, .4)], 1.6, ('email_blanc', .5))         # fausse direction, rayée par un suivant
for i in range(9): trait(CR, 3, [(deg(318)+.05*i+(.05 if i > 4 else 0), 118), (deg(318)+.05*i+.012+(.05 if i > 4 else 0), 125)], .7, ('email_blanc', .5))                                                 # nuits comptées près du banc
CR.fin(); craie(1, deg(254), 222, 'SONNE MAT', 6.5)
for k, az, z, id, w, ro, des in ((0, 268, 176, 'ref_vii_1187', 42, 1.5, ((-3, -4, 50, 60, -4, 'tole_rouillee'), (4, 5, 46, 52, 3, 'fer_blanc'))), (1, 14, 180, 'coup_lampes', 48, -2, ((2, -9, 44, 40, 5, 'fer_blanc'), (-4, 6, 50, 30, -3, 'email_bleu'))), (3, 232, 178, 'coup_veine', 46, 2, ((3, 8, 40, 38, -6, 'tole_rouillee'), (-2, -8, 48, 32, 3, 'email_blanc'))), (2, 100, 182, 'aff_nuit', 38, -1.5, ((-3, -7, 40, 34, 4, 'tole_rouillee'),))):
    n = rad(deg(az)); tolep(Pz(k, deg(az), RP+3.6, z), n, id, w, ro, des); ancre('accroche', Pz(k, deg(az)+(1.1 if k in (0, 3) else -1.1), RP+1, 190), rad(deg(az)+(1.1 if k in (0, 3) else -1.1)), sorte='affiche')
    t = n.cross(UZ); [U.boite(-w*.36, w*.36, -.5, .5, -1.6, 1.6, 'fer_noir', T=base3(Pz(k, deg(az), RP+.6, z+q), t, UZ)) for q in (-11, 11)]; [U.cyl(Pz(k, deg(az), RP-9, z+q)+t*s*w*.34, Pz(k, deg(az), RP+4, z+q)+t*s*w*.34, .9, 'acier', 4, True) for q in (-11, 11) for s in (-1, 1)]
tolep((-C-5.5, 0, 243), (-1,0,0), 'cons_je_monte', 50, 0); tolep((C+5.5, 0, 243), (1,0,0), 'cons_essieu', 58, -1)
U.fin()
for x, y, e, l in ((-60, -118, 7, 46), (62, 116, 6, 50), (-118, 66, 5, 40), (30, 96, 4, 40)): depot(x-l/2, x+l/2, y-14, y+16, -.5, e, 'cendre', int(l+x), n=None)

# ================= 13. collisions du pied, chemins
boite_col((-16, -88, 110), (94, 24, 220)); boite_col((0, -94, 50), (130, 12, 100)); boite_col((-18, 75, 33), (90, 34, 67)); boite_col((8, 90, 60), (112, 12, 120)); boite_col((46, 81, 110), (32, 30, 220))
ancre('chemin', (150, -8, 0), id='est', liens='fut'); ancre('chemin', (0, -8, 0), id='fut', liens='est,ouest'); ancre('chemin', (-150, -8, 0), id='ouest', liens='fut')
def elaguer(portee=140., nd=26):
    """supprime les faces fixes que personne ne peut voir : tous les rayons partis de la face butent à moins de portee cm"""
    from mathutils.bvhtree import BVHTree; bpy.context.view_layer.update(); O = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.get('col') != 2 and os_de(o) is None and not o.name.startswith('Lanterne')]; V = []; F = []
    for o in O: b = len(V); V += [o.matrix_world@v.co for v in o.data.vertices]; F += [[b+i for i in p.vertices] for p in o.data.polygons]
    T = BVHTree.FromPolygons(V, F, epsilon=0.); i = np.arange(nd)+.5; ph = np.arccos(1-i/nd); th = pi*(1+5**.5)*i; Dn = [V3((cos(t)*sin(f), sin(t)*sin(f), cos(f))) for t, f in zip(th, ph)]; k = 0; n = 0; import bmesh
    for o in O:
        m = []
        for p in o.data.polygons:
            P = [V[i] for i in F[k]]; k += 1; q = (P[1]-P[0]).cross(P[2]-P[0]); q = q.normalized() if q.length > 1e-9 else UZ; q = -q if (o.matrix_world.to_3x3()@p.normal).dot(q) < 0 else q; c = sum(P, V3())/len(P); R_ = q.to_track_quat('Z', 'Y'); vu = False
            for s in [c]+[c.lerp(x, .93) for x in P]:
                if any(T.ray_cast(s+q*.12, R_@d, portee)[0] is None for d in Dn): vu = True; break
            if not vu: m.append(p.index); n += len(P)-2
        if m: b = bmesh.new(); b.from_mesh(o.data); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[j] for j in m], context='FACES_ONLY'); b.to_mesh(o.data); b.free()
    print('faces cachées supprimées :', n, 'triangles')
elaguer()
exporter(dict(titre='Pilier à quatre pieux', resume='Quatre tubes de fonte battus au roc portent le premier plancher ; les têtes sont recalées à la vis, le tassement se lit au pied', fiche='docs/ville/strates/etage-de-cendre.md'), taille=(260, 260, 2520), tolerer=('Bache_encre', 'Bache_encre_rouge', 'Cadran_encre', 'Cadran_encre_rouge', 'Lanterne_lampe', 'Texte'))      # traits peints sur l'émail, flamme sous verre
