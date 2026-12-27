# Hampe aux trois points, étendard du Premier Moule.
# Socle : un godet de coulée fêlé, retourné, agrafé. Hampe : tube de bronze dans une douille boulonnée, goupillée.
# Tête : triangle de fer plat, trois disques sur tourillons qui claquent contre leurs taquets.
# Nappe de mailles 50 x 90 sur tringle, lestée de douze gueusets, un par lignée.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('hampe_trois_points', 'objet')

_vis = vis
def vis(p, n, r=.6, mat='acier', tete='carree', rond=False): return _vis(p, n, r, mat, tete, rondelle=rond)
def rivets(P, N, r, mat='acier'):
    for p, n in zip(P, N): tour('Rivet', [(0.01, r*.6), (r, -.15)], repere(p, n), mat, n=5)
_texte = texte
def texte(*a, **k):
    o = _texte(*a, **k); o.data.resolution_u = 1; return o
_boite = boite
def boite(nom, c, d, mat, biseau=.1, Mx=None):
    if max(d) > 13: return _boite(nom, c, d, mat, biseau, Mx=Mx)
    h = V3(d)/2; V = [(sx*h.x, sy*h.y, sz*h.z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=20)
    o.matrix_world = (Mx if Mx is not None else Matrix.Identity(4))@Matrix.Translation(V3(c)); return o
_barre = barre
def barre(nom, a, b, r, mat, bv=0.04, n=None):
    if bv: return _barre(nom, a, b, r, mat, bv, n=n)
    return tuyau(nom, [V3(a), V3(b)], r, mat, lisse=False, n=n)
def pol(r, a, z): return V3((r*math.cos(a), r*math.sin(a), z))
def tige(nom, P, r, mat, n=6, bouts=True): return tuyau(nom, [V3(p) for p in P], r, mat, lisse=False, n=n, bouts=bouts)
def anneau(c, axe, R_, r, mat, k=7, n=3):
    F = repere(c, axe); return tige('Anneau', [F@V3((R_*math.cos(a), R_*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, k+1)], r, mat, n, False)
def bague(z, r, h, mat, n=7, mod=None):
    return tour('Bague', [(2.3, -h/2), (r, -h/2+.3), (r, h/2-.3), (2.3, h/2)], repere((0, 0, z), UZ), mat, n=n)

# ================= SOCLE : godet de coulée retourné (bouche Ø 56 au sol, fond en haut)
ZF = 34.0
def rg_(z): return 27.0-(27.0-20.5)*(z/ZF)          # rayon extérieur de la panse
tour('Godet', [(26.0, 0), (28.2, 0), (28.4, 1.6), (27.2, 3.0), (rg_(3.4), 3.4), (rg_(ZF-1.5), ZF-1.5), (19.6, ZF), (17.0, ZF+.6), (16.4, ZF-.2), (0.01, ZF+.4)],
     repere((0,0,0), UZ), 'fonte', n=20)
# cercles de renfort et leurs rivets
for z, mat in ((9.0, 'fer_noir'), (28.5, 'fer_noir')):
    tour('Cercle', [(rg_(z)-.3, -1.5), (rg_(z)+.8, -1.2), (rg_(z)+.6, 1.2), (rg_(z)-.6, 1.5)], repere((0,0,z), UZ), mat, n=18)
    A = [math.radians(a) for a in range(8, 368, 45)]
    rivets([pol(rg_(z)+.45, a, z) for a in A], [pol(1, a, .0) for a in A], .75, 'acier')
# tourillons de basculement du godet (ils servaient au palan)
for s in (-1, 1):
    z = 20.0; r = rg_(z)
    boite('Gousset', (s*(r+.2), 0, z), (2.4, 11, 11), 'fonte', .8)
    barre('Tourillon_godet', (s*(r), 0, z), (s*29.6, 0, z), 3.0, 'acier', .35, n=8)
    for dz in (-4, 4):
        if dz > 0: vis((s*(r+1.4), 3.6, z+dz*0.9), (s, 0, 0), 1.0)
# bec de coulée (à l'avant gauche), garni de réfractaire cuit et d'une langue de métal figé
ab = math.radians(-128); ex, ey = V3((math.cos(ab), math.sin(ab), 0)), V3((-math.sin(ab), math.cos(ab), 0))
def Pb(r, c, z): return ex*r+ey*c+V3((0, 0, z))
V = [Pb(25.0, -6, 8), Pb(25.0, 6, 8), Pb(29.8, 2.2, 1.0), Pb(29.8, -2.2, 1.0), Pb(25.0, -7, 0), Pb(25.0, 7, 0), Pb(30.0, 2.4, 0), Pb(30.0, -2.4, 0)]
maillage('Bec', V, [(0,3,2,1), (4,5,6,7), (0,1,5,4), (2,3,7,6), (0,4,7,3), (1,2,6,5)], 'fonte', lisse=25)
tige('Levre', [Pb(26.2, -3.4, 7.3), Pb(29.4, -1.2, 2.2), Pb(29.4, 1.2, 2.2), Pb(26.2, 3.4, 7.3)], 1.0, 'refractaire', 6)
tige('Langue', [Pb(27.5, .2, 5.6), Pb(29.0, .4, 3.4), Pb(29.9, .8, 1.2), Pb(31.0, 1.4, .25)], .55, 'bronze', 5)
# coulures figées le long de la panse
def coulure(a, z0, z1, r, mat):
    P = [pol(rg_(z)+.15, a+.02*math.sin(z), z) for z in np.linspace(z0, z1, 4)]
    tuyau('Coulure', P, r, mat, rayons=[r*.25, r*.55, r*.9, r*1.35], n=4)
# la fêlure qui l'a réformé : trait noir, trois agrafes à chaud
af = math.radians(-78)
F_ = [(33.4, 0), (29, .7), (25, -.3), (21, .9), (16, .2), (12, 1.4), (7, .8), (3.4, 1.8)]
tige('Felure', [pol(rg_(z)+.04, af+math.radians(d*1.6), z) for z, d in F_], .28, 'trou', 4)
for z, d in ((24.0, .0), (17.0, .5), (13.0, 1.2)):
    a = af+math.radians(d*1.6); da = math.radians(7.5)
    tige('Agrafe', [pol(rg_(z)-.3, a-da, z), pol(rg_(z)+1.0, a-da, z), pol(rg_(z)+1.3, a, z-.3), pol(rg_(z)+1.0, a+da, z-.6), pol(rg_(z)-.3, a+da, z-.6)], .6, 'acier', 5)
# pièce rapportée boulonnée sur le flanc arrière (ancien trou de coulée)
aa = math.radians(62); n_ = pol(1, aa, (27.0-20.5)/ZF).normalized(); c_ = pol(rg_(18), aa, 18)
M = base3(c_+n_*.02, V3((-math.sin(aa), math.cos(aa), 0)), n_)
plaque('Piece', [[(-6.5,-5), (5.6,-5.8), (6.8,4.4), (-5.8,5.6)]], 1.0, M, 'tole_rouillee', .2)
for x, y in ((-4.8,-3.4), (4.2,-4.0), (5.1,2.9), (-4.2,3.9)): vis(M@V3((x, y, .5)), n_, .75, 'laiton')
# plaque de fonderie à l'avant, sur un bossage
av = math.radians(-102); n_ = pol(1, av, (27.0-20.5)/ZF).normalized(); c_ = pol(rg_(18.5), av, 18.5)
tg = V3((-math.sin(av), math.cos(av), 0)); haut = n_.cross(tg)
if haut.z < 0: haut = -haut
boite('Bossage', (0,0,0), (15.5, 8.4, 1.6), 'fonte', .3, Mx=base3(c_+n_*.25, tg, n_))
plaque_id(c_+n_*1.11, n_, [('GODET 7', 2.6), ('FÊLÉ', 2.0)], 13.6, 7.0, mat='laiton', haut=haut)
# douille de bronze sur le fond, boulonnée, et sa clavette retenue par une chaînette
tour('Bride', [(0.01, 0), (9.4, 0), (9.4, 1.4), (8.4, 2.0), (4.8, 2.2), (4.4, 3.2), (4.0, 14.0), (4.6, 14.6), (4.6, 16.0), (2.6, 16.2)], repere((0,0,ZF), UZ), 'bronze', n=12)
for k in range(4): vis(pol(7.0, .35+k*math.pi/2+math.pi/4, ZF+1.9), UZ, 1.0)
for a in (0, 1, 2, 3):
    an = a*math.pi/2+.35
    plaque('Nervure', [[(3.8, 3.0), (7.2, 2.0), (3.8, 11.0)]], .9, base3((0,0,ZF), pol(1, an, 0), V3((math.sin(an), -math.cos(an), 0))), 'bronze', .15)
tour('Vert_pied', [(4.45, 0), (4.85, .3), (4.45, .7)], repere((0,0,ZF+2.2), UZ), 'peinture_verte', n=8)
ZC_ = ZF+11.5
boite('Clavette', (1.0, 0, ZC_), (12.4, 1.1, 2.2), 'acier', .25)
boite('Talon', (-5.4, 0, ZC_+.5), (1.6, 1.8, 3.6), 'acier', .3)
anneau((-6.4, 0, ZC_+1.2), UY, 1.0, .25, 'acier', 7, 4)
ch = [V3((-7.0, -.2, ZC_+.8)), V3((-9.0, -2.0, ZC_-4)), V3((-8.6, -3.4, ZF+5.0)), V3((-6.2, -3.6, ZF+2.6))]
P = lissage(ch, 6)
for i in range(len(P)-1):
    d = V3(P[i+1])-V3(P[i]); m = (V3(P[i+1])+V3(P[i]))/2
    anneau(m, (UY if i % 2 else d.orthogonal()), max(.55, d.length*.58), .22, 'acier', 6, 3)
vis((-6.2, -3.6, ZF+2.2), UZ, .6, 'laiton')

# ================= HAMPE : deux tronçons de tube, manchon de réparation, deux poignées polies
tige('Tube_bas', [(0,0,ZF+2), (0,0,183)], 2.5, 'bronze', 12)
tige('Tube_haut', [(0,0,183), (0,0,250)], 2.35, 'laiton_mat', 12)
# manchon : deux demi-coquilles de fer-blanc rivetées, pas de la même teinte
tour('Manchon', [(2.4, -10), (3.15, -9.4), (3.15, 9.4), (2.4, 10)], repere((0,0,183), UZ), 'cuivre', n=12)
for s in (-1, 1): boite('Joue_manchon', (s*3.3, 0, 183), (1.2, 1.4, 16), 'fer_noir', .25)
for z in (177.0, 189.0):
    for s in (-1, 1): vis((s*3.9, 0, z), (s, 0, 0), .65, 'acier', 'carree')
for z in (172.6, 193.4): bague(z, 3.4, 1.4, 'bronze')
for z in (171.6,): tour('Vert', [(2.45, -.35), (2.85, 0), (2.45, .35)], repere((0,0,z), UZ), 'peinture_verte', n=8)
# poignées : laiton jaune poli, gorge creusée par les doigts, butées
for zc in (95.0, 140.0):
    tour('Poignee', [(2.4, -11), (3.05, -10), (2.72, -4.6), (3.0, -2.2), (2.7, .2), (3.0, 2.6), (2.74, 5.0), (3.05, 10), (2.4, 11)], repere((0,0,zc), UZ), 'laiton', n=10)
    for s in (-1, 1):
        bague(zc+s*11.6, 3.6, 1.6, 'bronze')
        if s < 0: tour('Vert', [(2.45, -.4), (2.95, 0), (2.45, .4)], repere((0,0,zc+s*13.0), UZ), 'peinture_verte', n=8)
        if zc > 100: vis((0, -3.5, zc+s*11.6), -UY, .55)
# mesures au compas : crans gravés dans le métal, un par venue (de plus en plus serrés vers le haut)
for i, z in enumerate((58, 64, 69.5, 74.5)):
    tige('Cran', [pol(2.53, math.radians(a), z) for a in np.linspace(-118, -62, 5)], .2, 'trou', 3)
# les trois coups d'ongle : trois points usés en triangle
for x, z in ((-.9, 113.2), (.9, 113.2), (0, 115.0)):
    tour('Point', [(0.01, .08), (.5, .04), (.62, -.2)], repere((x, -math.sqrt(2.5**2-x*x), z), -UY), 'laiton', n=8)

# ================= TÊTE : triangle de fer plat
ZB, ZH = 252.0, 282.0       # axes des tourillons bas et haut
DX = 16.0
tri = [(-DX, ZB), (DX, ZB), (0, ZH)]
a_, b_, c_ = math.hypot(DX, ZH-ZB), math.hypot(DX, ZH-ZB), 2*DX
ri = DX*(ZH-ZB)/((a_+b_+c_)/2); cz = ZB+ri
def ech(d): k = (ri+d)/ri; return [(x*k, cz+(z-cz)*k) for x, z in tri]
MT = base3((0,0,0), UX, -UY)
plaque('Triangle', [ech(2.4), ech(-2.2)], 1.4, MT, 'fer_noir', .3)
tige('Ame', [(0, .2, ZB-1), (0, .2, ZH-3)], 1.0, 'fer_noir', 8)
# douille en T reliant la hampe au plat du bas
tour('Tete_tube', [(2.2, 0), (3.6, .6), (3.6, 5.6), (3.0, 6.4)], repere((0,0,244.0), UZ), 'bronze', n=12)
boite('Semelle', (0, -.1, ZB-1.4), (12, 3.0, 3.6), 'bronze', .5)
for x in (-4.4, 4.4): vis((x, -1.6, ZB-1.4), -UY, .75, 'acier', 'carree')
# rivets du triangle (assemblage des trois plats) et une soudure reprise
for x, z in ((-12.5, ZB), (12.5, ZB), (-9, ZB+12.3), (9, ZB+12.3), (0, ZH-7)):
    rivets([V3((x, -.75, z))], [-UY], .7, 'acier')
boite('Eclisse', (0,0,0), (9, .8, 3.6), 'tole_rouillee', .25, Mx=base3((7.6, -.9, ZB+14.8), (-DX, 0, ZH-ZB), UZ))

# ---------------- les trois disques
disques = [(-DX, ZB, 14.0, 'G'), (DX, ZB, 13.79, 'R'), (0, ZH, 14.0, 'H')]
piv_d = []
for x, za, R_, nom in disques:
    zc = za-6.0; yd = -4.6
    refondu = nom == 'R'
    face = 'bronze' if refondu else 'laiton'
    p = pivot('disque_'+nom, (x, yd, za), None); piv_d.append(p)
    # chapes fixes au triangle, goupille
    for s in (-1, 1):
        boite('Chape', (x+s*3.6, -2.4, za), (1.3, 4.8, 3.4), 'laiton_mat', .45)
    barre('Tourillon', (x-5.2, yd, za), (x+5.2, yd, za), .8, 'laiton', 0, n=6)
    barre('Tete_axe', (x-5.7, yd, za), (x-4.8, yd, za), 1.3, 'laiton', 0, n=6)
    # taquet : le disque claque dessus
    zt = zc-8.0
    if nom != 'H':
        tige('Bras_taquet', [(x, .1, ZB-1), (x, .1, zt)], .75, 'fer_noir', 6)
    barre('Taquet', (x, .1, zt), (x, -2.2, zt), .85, 'acier', 0, n=6)
    with pris(p):
        M = repere((x, yd-.6, zc), -UY)
        tour('Disque', [(0.01, -.55), (R_-.7, -.55), (R_, -.15), (R_, .35), (R_-.9, .95), (R_-2.2, .55), (R_-3.0, .3)], M, 'bronze', n=16)
        tour('Face', [(R_-2.6, .15), (R_-3.4, .8), (7.2, 1.15), (6.6, .95), (6.0, 1.3), (2.6, 1.8), (0.01, 1.9)], M, face, n=16)
        barre('Noix', (x-2.9, yd, za), (x+2.9, yd, za), 1.5, 'laiton_mat', 0, n=6)
        boite('Patte', (x, yd, za-1.8), (3.4, 1.2, 5.6), 'laiton_mat', .35)
        for dz in (-3.6,):
            vis((x, yd-.55, za+dz), -UY, .6)
        vis((x, yd-2.6, zc), -UY, 1.0, 'bronze', 'carree')
        # coups de poinçon : trois points de lignée, en triangle, au bas du disque
        for dx, dz in ((-1.0, 0), (1.0, 0), (0, 1.6)):
            tour('Poincon', [(0.01, .08), (.6, -.18)], repere((x+dx, yd-.6-(1.1 if dz else .93), zc-9.2+dz), -UY), 'trou', n=7)
        if refondu:
            # soufflures du refondu, retassure : 1,5 % plus petit, et la marque
            for dx, dz, r in ((5.0, 3.2, .7), (6.1, 1.9, .38), (-3.6, 6.4, .45), (7.6, -3.6, .5)):
                d = math.hypot(dx, dz)
                tour('Soufflure', [(0.01, .02), (r+.12, -.2)], repere((x+dx, yd-.6-{5.9: 1.3, 6.4: 1.06, 7.3: 1.13, 8.4: 1.02}[round(d, 1)], zc+dz), -UY), 'trou', n=7)
            texte('-1,5', repere((x-3.6, yd-.6-1.75, zc-4.2), -UY), 3.2, 'encre', ep=.12)
        elif nom == 'G':
            # fente reprise par une plaquette rivetée
            boite('Reprise', (x-8.6, yd-1.75, zc+2.4), (5.6, .7, 3.0), 'cuivre', .25)
            for s in (-1, 1): rivets([V3((x-8.6+s*1.9, yd-2.1, zc+2.4))], [-UY], .55, 'acier')
        else:
            tige('Entaille', [(x+7.6, yd-1.75, zc+7.2), (x+9.6, yd-1.55, zc+4.2)], .25, 'trou', 3)

# ================= TRINGLE et NAPPE de mailles 50 x 90
YN, ZT = -9.0, 229.0
barre('Tringle', (-27.0, YN, ZT), (27.0, YN, ZT), 1.0, 'fer_noir', .25, n=8)
for s in (-1, 1):
    tour('Embout', [(0.01, -1.6), (1.4, -1.2), (1.9, 0), (1.2, 1.2), (0.01, 1.6)], repere((s*28.0, YN, ZT), UX), 'laiton', n=8)
bague(ZT, 3.6, 3.0, 'laiton_mat')
tige('Potence', [(0, -2.6, ZT), (0, YN, ZT)], 1.2, 'laiton_mat', 8)
tige('Jambe', [(0, -2.6, ZT-9), (0, YN+.6, ZT-.8)], .7, 'fer_noir', 6)
bague(ZT-9, 3.1, 1.8, 'laiton_mat')
vis((0, 3.6, ZT), UY, .7, 'acier', 'carree')

HN, LN = 90.0, 50.0
ZM = ZT-2.0                        # haut de la nappe
piv_h = pivot('nappe', (0, YN, ZT), None)
piv_b = pivot('nappe_bas', (0, YN, ZM-46.0), piv_h)
def yn(x, d):   # plis verticaux, qui s'ouvrent vers le bas
    k = .25+.75*d/HN
    return YN+2.8*k*math.sin(x*.34+.6)+.8*k*math.sin(x*.8+d*.05)-.3
def zn(x, d): return ZM-d-(1.3*math.cos(x*.34+.6)**2)*(d/HN)**2
def ys(x, d):
    d0, d1 = (0, 46.8) if d <= 46 else (45.2, HN)
    gx, gd = np.linspace(-LN/2, LN/2, 17), np.linspace(d0, d1, 5)
    return float(np.interp(d, gd, [np.interp(x, gx, [yn(a, b) for a in gx]) for b in gd]))
def pan_mailles(d0, d1, nx, nz):
    xs = np.linspace(-LN/2, LN/2, nx); ds = np.linspace(d0, d1, nz)
    for s in (-1, 1):
        V, UV, F = [], [], []
        for d in ds:
            for x in xs:
                V.append((x, yn(x, d)+s*.25, zn(x, d))); UV.append((x/100.0, d/100.0))
        for j in range(nz-1):
            for i in range(nx-1):
                q = (j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i)
                F.append(q if s > 0 else q[::-1])
        maillage('Nappe', V, F, 'mailles', uv=UV, lisse=80)
def bords(d0, d1):
    for x in (-LN/2, LN/2):
        tige('Lisiere', [(x, yn(x, d), zn(x, d)) for d in np.linspace(d0, d1, 4)], .55, 'acier', 5)
def rang(d, mat, r=.3):
    tige('Rang', [(x, yn(x, d), zn(x, d)) for x in np.linspace(-LN/2, LN/2, 17)], r, mat, 3)
with pris(piv_h):
    pan_mailles(0, 46.8, 17, 5); bords(0, 46.5)
    rang(.2, 'acier', .65)
    for x in np.linspace(-22.5, 22.5, 7):
        anneau((x, YN, ZT-.9), UX, 1.85, .36, 'acier', 8, 3)
    for (x0, d0), (x1, d1) in (((-7, 33), (7, 33)), ((7, 33), (0, 20)), ((0, 20), (-7, 33))):
        tige('Fil_laiton', [(x0+(x1-x0)*t, ys(x0+(x1-x0)*t, d0+(d1-d0)*t)-.35, zn(x0+(x1-x0)*t, d0+(d1-d0)*t)) for t in (0, .25, .5, .75, 1)], .5, 'laiton_mat', 3, False)
    # les trois points de la confrérie, cousus au fil de laiton, en triangle
    for x, d in ((-7.0, 33.0), (7.0, 33.0), (0, 20.0)):
        y = ys(x, d)-.3
        tour('Pastille', [(0.01, .9), (3.2, .55), (4.1, 0), (3.2, -.4)], repere((x, y, zn(x, d)), -UY), 'laiton', n=8)
with pris(piv_b):
    pan_mailles(45.2, HN, 17, 5); bords(45.6, HN)
    rang(HN-.2, 'acier', .65)
    # accroc repris au fil de cuivre : un pan rapporté de mailles plus neuves
    P = [(9.0, 61), (19.5, 59), (21, 73), (11.5, 76), (9.0, 61)]
    tige('Couture', [(x, ys(x, d)-.3, zn(x, d)) for x, d in P], .48, 'cuivre', 4)
    for k in range(4):
        (x0, d0), (x1, d1) = P[k], P[k+1]
        for t in (.25, .65):
            x, d = x0+(x1-x0)*t, d0+(d1-d0)*t
            tx, td = -(d1-d0), (x1-x0); L = math.hypot(tx, td); tx, td = tx/L*1.3, td/L*1.3
            tige('Point_couture', [(x-tx, ys(x-tx, d-td)-.3, zn(x-tx, d-td)), (x+tx, ys(x+tx, d+td)-.3, zn(x+tx, d+td))], .36, 'cuivre', 3)

# ---------------- douze gueusets, un par lignée, tous de taille différente
tailles = [(2.9, 5.2), (2.2, 3.6), (3.3, 6.4), (2.5, 4.4), (3.6, 7.4), (2.0, 3.0), (3.1, 5.8), (2.4, 6.8), (3.4, 4.8), (2.7, 4.0), (2.1, 5.5), (3.0, 7.0)]
romains = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
piv_g = []
for i, (w, h) in enumerate(tailles):
    x = -LN/2+2.1+i*(LN-4.2)/11; z = zn(x, HN)-.3; y = yn(x, HN)
    pg = pivot('gueuset_%d' % i, (x, y, z), piv_b); piv_g.append(pg)
    with pris(pg):
        tige('Crochet', [(x, y, z+.9), (x, y-.9, z-.6), (x, y, z-1.8)], .28, 'acier', 3, False)
        z0 = z-1.6; wb = w*1.18; e = w*.62
        V = [(x+sx*w/2*.8, y+sy*e/2*.8, z0) for sx, sy in ((-1,-1), (1,-1), (1,1), (-1,1))]+[(x+sx*wb/2, y+sy*e/2, z0-h) for sx, sy in ((-1,-1), (1,-1), (1,1), (-1,1))]
        o = maillage('Gueuset', V, [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)], 'bronze', lisse=20)
        if i % 2 == 0:
            for k in range(1+i % 4):
                tour('Frappe', [(0.01, .03), (.4, -.15)], repere((x+(k-(i % 4)/2)*.75, y-e/2*.94-.1, z0-h*.5), -UY), 'trou', n=4)

# ================= ancres
ancre('main', (0, -2.8, 95), (0,-1,0), cote='droite')
ancre('main', (0, -2.8, 140), (0,-1,0), cote='gauche')
ancre('interaction', (0, -36, 110), (0,-1,0), action='saluer')

# ================= cycles : la bise
def bise(t, a_nappe, a_bas, a_disque, a_gueuse, y_nappe=0.0):
    # la hampe est derriere : la nappe ne peut gonfler que vers l'avant, elle retombe et la frole
    tourner(piv_h, x=-a_nappe*(.55+.45*onde(t))-a_nappe*.12*(1+onde(t, 3, .2)), y=y_nappe*onde(t, 1, .25))
    tourner(piv_b, x=-a_bas*(.5+.5*onde(t, 1, -.18))-a_bas*.1*(1+onde(t, 3, .05)))
    for i, p in enumerate(piv_d):
        s = math.sin(2*math.pi*(2*t+i*.31))
        # montée lente, claquement sec contre le taquet
        tourner(p, x=a_disque*(abs(s)**.5*(1 if s > 0 else -.55)))
    for i, p in enumerate(piv_g):
        tourner(p, x=-a_gueuse*.5*(1+onde(t, 2, i*.083)), y=a_gueuse*.5*onde(t, 1, i*.17))
cycle('repos', 4.0, lambda t: bise(t, 2.2, 2.6, 9.0, 4.0))
cycle('porte', 1.6, lambda t: bise(t, 6.0, 5.0, 7.0, 9.0, 3.5))

exporter(dict(titre='Hampe aux trois points', resume='l’étendard du Premier Moule : trois disques qui claquent à la bise sur un godet de coulée retourné',
              fiche='docs/societe/factions/culte-du-premier-moule.md'), taille=(60, 60, 290))
