"""Carcasse de rouleur : un fiacre à ressort mort, démonté sur le quai. 360 x 180 x 170 cm, épaves comprises.
Un corps vendu avant d'être vidé : ce qui est pesé porte une languette de cuivre rivée et attend au sol.
Énergie : retirée (bonbonne déposée, barillet débandé : la lame s'est déroulée seule). Transformation : le train resté au flanc
(roue de 72, pignon de 12, module 4), graisse figée. Mouvement : aucun. Chaleur perdue : la crosse d'échappement, froide.
Entretien : plus personne ; les démonteurs, à la scie et à la clé. Six lots masquables, un pivot chacun : roue, ressort, capot,
moyeu, siege, tete."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('carcasse_rouleur', 'objet')
V = V3; rg = np.random.default_rng(72)
U = lambda a, b: float(rg.uniform(a, b))

PIV = {n: pivot(n, p) for n, p in (('roue', (10, -22, 5)), ('ressort', (105, -52, 62)), ('capot', (-52, -52, 50)),
                                   ('moyeu', (-18, -74, 8)), ('siege', (-92, -72, 15)), ('tete', (-156, -66, 18)))}
def lot(n): return pris(PIV[n])

# ---------------------------------------------------------------- fabrique légère : une pièce par (lot, matière)
LOTS = {}; COURANT = ['chassis']
class dans:
    def __init__(s, n): s.n = n
    def __enter__(s): s.a = COURANT[0]; COURANT[0] = s.n
    def __exit__(s, *a): COURANT[0] = s.a
def verser(mat, P, F):
    L = LOTS.setdefault((COURANT[0], mat), [[], [], 0]); L[0].extend(tuple(v) for v in P); L[1].extend([[i+L[2] for i in f] for f in F]); L[2] += len(P)
def cyl(a, b, r, mat, n=8, r1=None, c0=True, c1=True):
    n = {5: 4, 6: 5, 7: 5, 8: 6, 10: 7, 12: 8, 14: 9, 18: 12}.get(n, n); a = V(a); b = V(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); r1 = r if r1 is None else r1
    R_ = lambda p, q: [p+u*(q*math.cos(t))+v*(q*math.sin(t)) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    F = [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    if c0: F.append(list(range(n))[::-1])
    if c1: F.append(list(range(n, 2*n)))
    verser(mat, R_(a, r)+R_(b, r1), F)
def fil(pts, r, mat, n=4, bouts=True):
    for i, (a, b) in enumerate(zip(pts, pts[1:])): cyl(a, b, r, mat, n, None, bouts and i == 0, bouts and i == len(pts)-2)
def anneau(M, r0, r1, z0, z1, mat, n=16):
    """anneau plat (section rectangulaire) autour de Z local de M"""
    n = max(6, int(n*.72+.5))
    P = [M@V((r*math.cos(t), r*math.sin(t), z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1)) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    verser(mat, P, [[j*n+i, j*n+(i+1) % n, ((j+1) % 4)*n+(i+1) % n, ((j+1) % 4)*n+i] for j in range(4) for i in range(n)])
def pave(c, dims, mat, M=None, b=0.0):
    x, y, z = (d/2 for d in dims); T = Matrix.Translation(V(c)) if M is None else M@Matrix.Translation(V(c))
    if b:
        P = [T@V((sx*(x-(b if k in (0, 3) else 0)), sy*(y-(b if k in (0, 3) else 0)), zz)) for k, zz in enumerate((-z, -z+b, z-b, z)) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
        F = [[3,2,1,0]]+[[k*4+i, k*4+(i+1) % 4, k*4+4+(i+1) % 4, k*4+4+i] for k in range(3) for i in range(4)]+[[12,13,14,15]]
    else:
        P = [T@V((sx*x, sy*y, sz*z)) for sz in (-1, 1) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
        F = [[3,2,1,0]]+[[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]+[[4,5,6,7]]
    verser(mat, P, F)
def tole_(M, contour, ep, mat):
    """plaque découpée convexe ou simple, dans le plan XY de M, épaisseur ep centrée"""
    n = len(contour); P = [M@V((x, y, s*ep/2)) for s in (-1, 1) for x, y in contour]
    verser(mat, P, [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]+[list(range(n))[::-1], list(range(n, 2*n))])
def tete_(p, n, r, mat='bronze'):
    M = repere(p, n, U(0, 2)); verser(mat, [M@V((1.15*r*math.cos(k*2.094), 1.15*r*math.sin(k*2.094), -.1)) for k in range(3)]+[M@V((0, 0, r*.75))], [[0,1,3],[1,2,3],[2,0,3]])
def sciure(c, rx, ry, k):
    """limaille fraîche : éclats brillants posés au sol"""
    for _ in range(k):
        p = V((c[0]+U(-rx, rx), c[1]+U(-ry, ry), 0)); a = U(0, 6.3); s = U(.5, 1.5)
        verser('acier_poli', [p+V((s*math.cos(a+j*2.1), s*math.sin(a+j*2.1), 0)) for j in range(3)]+[p+V((0, 0, s*.35))], [[0,1,3],[1,2,3],[2,0,3]])
def texte_(t, M, h, mat='encre'):
    o = texte(t, M, h, mat, .03); o.data.resolution_u = 1; o.data.extrude = 0; o.name = f'{COURANT[0]}_texte'
    if COURANT[0] in PIV: attacher(o, PIV[COURANT[0]])
    return o
def languette(p, n, txt, haut=UZ, w=13.0, h=5.2):
    """languette de cuivre rivée : poids poinçonné"""
    M = base3(p, V(haut).cross(V(n)), n)
    tole_(M, [(-w/2, -h/2), (w/2-1.8, -h/2), (w/2, 0), (w/2-1.8, h/2), (-w/2, h/2)], .4, 'cuivre')
    for x in (-w/2+1.2, w/2-2): tete_(M@V((x, 0, .25)), V(n), .75, 'laiton')
    texte_(txt, M@Matrix.Translation((-.4, 0, .22)), h*.56)

# ================================================================ cales : brique et gueuse de fonte, aucune n'est pareille
def cales(x, y, h, mats):
    n = len(mats); dz = h/n
    for i, m in enumerate(mats):
        pave((x+U(-1.5, 1.5), y+U(-1.5, 1.5), dz*(i+.5)), (22-i*1.5, 14 if i % 2 else 16, dz+.04), m, b=.7 if i == n-1 else 0)
cales(-88, -28, 37, ('brique', 'brique', 'refractaire', 'fonte'))
cales(-88, 28, 37, ('fonte', 'brique', 'brique'))
cales(100, 40, 30.5, ('refractaire', 'brique', 'fonte'))

# ================================================================ châssis : longerons, traverses, essieu nu
ZL = 41.0
for s in (1, -1):
    pts = [V((-102, s*27, 52)), V((-88, s*29, ZL)), V((-30, s*30, ZL)), V((60, s*30, ZL)), V((130, s*30, ZL+2)), V((168, s*28, ZL+8))]
    balayage(f'Longeron{s}', pts, [(-2.2,-4), (2.2,-4), (2.2,4), (-2.2,4)], 'fer_noir')
    for x in (-80, -56, -30, -4, 20, 46, 72, 120, 142): tete_((x, s*32.1, ZL+(2 if x > 100 else 0)), (0, s, 0), 1.3)
for x, z in ((-96, 47), (-60, ZL), (50, ZL), (128, ZL+2), (165, ZL+7.5)): cyl((x, -30, z), (x, 30, z), 2.2, 'fer_noir', 6)
# essieu nu : les deux fusées sans roue, filetage et trou de clavette
cyl((100, -44, 33), (100, 58, 33), 2.8, 'acier', 10)
for s, y in ((-1, -44), (1, 58)):
    cyl((100, y, 33), (100, y+s*9, 33), 2.0, 'acier_poli', 10); cyl((100, y-s*2, 33), (100, y+s*.8, 33), 4.0, 'bronze', 10)
    cyl((100, y+s*7, 30.6), (100, y+s*7, 35.4), .55, 'trou', 6)
for s in (1, -1): pave((100, s*30, 35.5), (9, 6.5, 6), 'bronze', b=.8)

# caisse : flancs de tôle verte échancrés, tablier avant, dossier ; vidée
def flanc(y, pts, mat='peinture_verte'):
    M = base3((0, y, 0), (1, 0, 0), (0, -1, 0)); tole_(M, pts, 1.2, mat)
P_AV = [(-86, 45), (-6, 45), (-6, 56), (-24, 60), (-42, 62), (-58, 70), (-66, 88), (-86, 100)]
P_AR = [(32, 45), (72, 45), (72, 116), (58, 118), (46, 104), (38, 80), (32, 72)]
for s in (1, -1):
    y = s*34
    flanc(y, P_AV); flanc(y, P_AR)
    if s > 0: flanc(y, [(-6.5, 45), (32.5, 45), (32.5, 72), (12, 62), (-6.5, 56)])
    fil([(x, y+s*.4, z) for x, z in P_AV[3:]], 1.1, 'laiton_mat', 4); fil([(x, y+s*.4, z) for x, z in P_AR[2:]], 1.1, 'laiton_mat', 4)
    for x, z in ((-82, 49), (-66, 49), (-50, 49), (-34, 49), (-18, 49), (-82, 66), (-82, 82), (-82, 95), (38, 49), (53, 49), (67, 49), (67, 70), (67, 92), (67, 110))[::1 if s < 0 else 2]:
        tete_((x, y+s*.7, z), (0, s, 0), .9, 'laiton_mat')
tole_(base3((-85.6, 0, 0), (0, -1, 0), (-1, 0, 0)), [(-34, 45), (34, 45), (34, 99), (22, 106), (-22, 106), (-34, 99)], 1.2, 'peinture_verte')
tole_(base3((71.6, 0, 0), (0, 1, 0), (1, 0, 0)), [(-34, 45), (34, 45), (34, 114), (18, 121), (-18, 121), (-34, 114)], 1.2, 'peinture_verte')
pave((-7, 0, 45.5), (158, 68, 1.4), 'plaque_sol')
# plancher vidé : quatre trous de boulons à la place du siège, et ses deux équerres arrachées
for x in (26, 62):
    for y in (-22, 22): anneau(Matrix.Translation((x, y, 46.2)), .9, 2.2, -.2, .25, 'acier_poli', 8); verser('trou', [(x+.95*math.cos(t), y+.95*math.sin(t), 46.3) for t in np.arange(8)*.785], [list(range(8))])
for y in (-22, 22): pave((62, y, 50), (3, 5, 8), 'fer_noir', b=.4)
# rapiéçage ancien du flanc avant : tôle brune à six vis dépareillées
flanc(-34.9, [(-84, 70), (-70, 72), (-71, 86), (-84, 84)], 'tole_rouillee')
for i, (x, z) in enumerate(((-82, 72), (-72, 74), (-73, 84), (-82, 82), (-77, 73), (-77.5, 83))): tete_((x, -35.6, z), (0, -1, 0), 1.1 if i != 4 else 1.6, 'acier' if i != 4 else 'laiton')
# la portière est partie à la pesée : deux gonds restés au montant, leurs axes chassés, et le loquet forcé
for z in (52, 66): pave((32.4, -35.2, z), (4.4, 1.6, 7), 'fer_noir', b=.4); cyl((30.6, -36, z-3.6), (30.6, -36, z+1.0), 1.2, 'fer_noir', 6); cyl((30.6, -36, z+1.0), (30.6, -36, z+1.2), .6, 'trou', 6)
fil([(-6.6, -35.2, 53), (-3, -36.6, 52.4), (-2, -38.5, 49)], .9, 'laiton', 5)
# numéro de fiacre, limé à moitié
M_N2 = base3((-72, -35.2, 58), (1, 0, 0), (0, -1, 0))
tole_(M_N2, [(-13, -6), (13, -6), (13, 6), (-13, 6)], .5, 'email_blanc')
texte_('263', M_N2@Matrix.Translation((-1.5, 0, .3)), 9.6)
tole_(M_N2@Matrix.Translation((5.6, 0, .34)), [(-8.5, -5.4), (1, -5.6), (7, -3), (6.6, 4.6), (.5, 5.4), (-2, -.4)], .12, 'acier_poli')   # le dernier chiffre : passé à la lime
for i in range(5): fil([M_N2@V((1+i*2, -4.4, .45)), M_N2@V((3.6+i*2, 3.6, .45))], .14, 'acier', 3, False)
for x in (-11.5, 11.5):
    for y in (-4.6, 4.6): tete_(M_N2@V((x, y, .3)), (0, -1, 0), .7, 'laiton')

# arceaux de capote restés au dossier : un droit, un plié, une loque de toile d'amiante
for s in (1, -1): cyl((66, s*33, 100), (66, s*38, 100), 3.2, 'bronze', 8)
A1 = [(66, -36, 100), (80, -36, 138), (86, -26, 156), (87, 0, 161), (86, 26, 156), (80, 36, 138), (66, 36, 100)]
A2 = [(66, -37, 100), (56, -37, 130), (44, -30, 148), (36, -6, 152), (40, 16, 146), (52, 30, 134), (66, 37, 100)]
fil(A1, 1.4, 'fer_noir', 4); fil(A2, 1.4, 'fer_noir', 4)
def loque(a, b, c, d, mat='toile', k=4):
    P = []; F = []
    for i in range(k+1):
        t = i/k; h = V(a).lerp(V(b), t); l = V(c).lerp(V(d), t); l.z += U(-7, 5) if 0 < i < k else 0; m = h.lerp(l, .5)+V((U(1, 4), 0, U(-2, 2))); P += [h, m, l]
    for i in range(k): F += [[3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j] for j in (0, 1)]
    verser(mat, P, F); verser(mat, [p-V((.5, 0, 0)) for p in P], [f[::-1] for f in F])
loque((87, -2, 161), (86.3, 26, 156), (72, -4, 132), (74, 30, 118))
loque((86.3, 26, 156), (80, 36, 138), (76, 30, 126), (73, 37, 112), k=2)
# crosse d'échappement, froide : la plus haute chose du tas
fil([(128, 14, 44), (146, 14, 52), (158, 14, 74), (160, 14, 150), (163, 14, 163), (172, 14, 165), (176, 14, 158)], 3.4, 'fer_noir', 8)
for z in (76, 112, 146): cyl((159.2, 14, z), (159.3, 14, z+3), 4.3, 'laiton_mat', 8)
cyl((176, 14, 158), (177.2, 14, 154), 4.6, 'tole_rouillee', 8, 4.2)
fil([(159.5, 14, 100), (130, 30, 62), (128, 30, 46)], 1.1, 'fer_noir', 5)
# berceau de la bonbonne : lames à nu, sangles coupées net
for x in (132, 154):
    fil([(x, -31, ZL+6), (x, -14, ZL+1), (x, 0, ZL), (x, 14, ZL+1), (x, 31, ZL+6)], 1.3, 'acier', 4)
    for y in (-31, 31): cyl((x, y, ZL+2), (x, y, ZL+7.5), 1.8, 'fer_noir', 6)
    fil([(x, -31, ZL+7), (x, -30, ZL+15), (x, -24, ZL+19)], .9, 'laiton_mat', 4); cyl((x, -24, ZL+19), (x, -22.6, ZL+20), 1.0, 'acier_poli', 6)
sciure((140, -20), 18, 14, 7)
# la bonbonne, déposée derrière et déjà pesée
COURANT[0] = 'bonbonne'
for a, b, r0, r1 in (((8, 74, 15), (14, 74, 15), 9, 15), ((14, 74, 15), (62, 74, 15), 15, 15), ((62, 74, 15), (68, 74, 15), 15, 9)): cyl(a, b, r0, 'tole', 14, r1, r0 < 15, r1 < 15)
for x in (19, 56): anneau(repere((x, 74, 15), (1, 0, 0)), 14.6, 15.4, -1.2, 1.2, 'fer_noir', 9)
for x in (14.5, 61.5):
    for k in range(4): a = k*math.pi/3; tete_((x, 74-15*math.cos(a), 15+15*math.sin(a)), (0, -math.cos(a), math.sin(a)), 1.0)
cyl((68, 74, 15), (73, 74, 15), 2.4, 'cuivre', 8); cyl((38, 74, 29), (38, 74, 34), 2.6, 'laiton', 8); cyl((38, 74, 34), (38, 74, 35), 1.6, 'trou', 8)
languette((38, 58.8, 16), (0, -1, 0), '31 KG', w=15, h=6)
cyl((38, 58.6, 15.5), (38, 59.5, 15.5), 2.0, 'tole', 6)

COURANT[0] = 'chassis'

# ================================================================ train du flanc : roue 72, pignon 12, module 4 (graisse figée)
M4 = .4; C72 = V((12, -39.2, 66)); F72 = base3(C72, (1, 0, 0), (0, -1, 0))
def sans_chanfrein(o): o.data.bevel_depth = 0; o.data.extrude = o.dims_ep/2 if hasattr(o, 'dims_ep') else o.data.extrude
import meca as _m
def _dents(m, z, pa=14.5, trou=0., bras=0, moyeu=0., jante=0., k=None):
    rp = m*z/2; g = math.pi/z; P = []
    for i in range(z):
        c = 2*g*i; P += [((rp-1.16*m)*math.cos(c-g), (rp-1.16*m)*math.sin(c-g)), ((rp+m)*math.cos(c-g*.36), (rp+m)*math.sin(c-g*.36)), ((rp+m)*math.cos(c+g*.36), (rp+m)*math.sin(c+g*.36))]
    L = [P, cercle(0, 0, trou, 8)]; ro = rp-3.4*m; ri = moyeu
    for i in range(bras):
        a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; w = 1.3
        L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    return L
_dev = _m._developpante; _m._developpante = _dents
r72 = roue('Roue_72', M4, 72, 2.6, F72, 'laiton_mat', trou=2.4, bras=5, moyeu=4.4)
_m._developpante = _dev
F12, p12 = engrener(F72, M4, 72, 12, math.radians(32), 0.)
r12 = roue('Pignon_12', M4, 12, 3.6, F12@Matrix.Rotation(p12, 4, 'Z'), 'acier', trou=.7, k=2)
for o, e in ((r72, 2.6), (r12, 3.6)): o.data.bevel_depth = 0; o.data.extrude = e/2
c12 = F12.translation
# platine portée par le longeron et deux montants
tole_(base3((0, -35, 0), (1, 0, 0), (0, -1, 0)), [(-6.6, 44), (32.6, 44), (32.6, 76), (26, 84), (14, 80), (-6.6, 68)], 1.4, 'fer_noir')
for x, z in ((-4, 48), (30, 48), (30, 73), (-4, 65), (13, 48)): tete_((x, -35.8, z), (0, -1, 0), 1.1)
for c, r in ((C72, 3.4), (c12, 1.6)):
    cyl((c.x, -34.5, c.z), (c.x, -42.6, c.z), r*.5, 'acier_poli', 8); cyl((c.x, -41, c.z), (c.x, -43, c.z), r, 'bronze', 6)
cyl((C72.x, -34.5, C72.z), (C72.x, -38, C72.z), 4.2, 'bronze', 10)
# graisse figée : bourrelets à la prise, coulure et goutte sous la roue
def grumeau(p, r, mat='bitume'):
    p = V(p); P = [p+V(d)*r*U(.6, 1.3) for d in ((1,0,0),(-1,0,0),(0,.6,0),(0,-.6,0),(0,0,1),(0,0,-1))]
    verser(mat, P, [[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
prise = C72.lerp(c12, 72/84)
for d in ((0, 0), (-1.6, 1.8), (1.4, -1.9), (-2.8, 3)): grumeau(prise+V((d[0], -.6, d[1])), 2.0)
for i in range(7): a = math.radians(205+i*18+U(-4, 4)); grumeau(C72+V((14.3*math.cos(a), -.9, 14.3*math.sin(a))), U(.8, 1.7))
fil([(C72.x+1, -40.4, C72.z-14.6), (C72.x+1, -40.4, C72.z-20)], .55, 'bitume', 4); grumeau((C72.x+1, -40.4, C72.z-20.5), 1.2)
cyl((C72.x+1, -40, 0), (C72.x+1, -40, .5), 3.6, 'bitume', 7, 2.6, False, True)

# ================================================================ LOT ressort : tambour ouvert, lame déroulée en spirale de 1,2 m
CS = V((105, -52, 62))
# arbre resté au châssis, deux flasques de palier sur les longerons
cyl((105, -58, 62), (105, 34, 62), 3.0, 'acier_poli', 10)
for s in (1, -1):
    tole_(base3((0, s*31, 0), (1, 0, 0), (0, -1, 0)), [(88, 40), (122, 40), (112, 64), (108, 68), (102, 68), (98, 64)], 2.4, 'fonte')
    cyl((105, s*28.5, 62), (105, s*34, 62), 6.2, 'bronze', 10)
    for x in (92, 118): tete_((x, s*32.4, 43), (0, s, 0), 1.2)
with dans('ressort'):
    Mt = base3((105, -52, 62), (1, 0, 0), (0, -1, 0))      # Z local vers l'avant
    anneau(Mt, 3.0, 24, -8.6, -7.0, 'laiton_mat', 24)      # fond du tambour ; le couvercle est déposé
    anneau(Mt, 21.8, 24, -7.0, 3.4, 'laiton', 24)
    anneau(Mt, 22.6, 24.8, 3.4, 5.2, 'acier_poli', 24)
    anneau(Mt, 3.0, 6.6, -7.0, 4.8, 'fer_noir', 10)
    for k in range(8):
        a = k*math.pi/4+.2; tete_(Mt@V((23.7*math.cos(a), 23.7*math.sin(a), 5.3)), (0, -1, 0), 1.0, 'acier')
    # la lame : 60 mm de large, sortie du tambour, avachie par son poids : les spires se tassent en bas et s'écartent à droite
    N = 67; pts = []
    for i in range(N):
        t = i/(N-1); a = -math.pi/2-2*math.pi*3.5*(1-t); r = 9.0+50.0*t**1.1; s_, c_ = math.sin(a), math.cos(a)
        r *= 1+.05*math.sin(2.3*a+1.3)*t
        cx = 105+9.0*t*math.sin(5.6*t+.6)
        z = max(.3, 62+r*s_*(1-.2*t if s_ > 0 else 1.04))
        y = -52-9.0*t**2+2.2*math.sin(2*a)*t
        pts.append(V((cx+r*c_*(1+.05*t), y, z)))
    pts[-1].z = .3
    pts += [V((122, -57, .3)), V((142, -59, .3)), V((160, -58, .6)), V((170, -57, 4)), V((174, -57, 10))]
    PT = []
    for i, p in enumerate(pts):
        d = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); n = V((d.z, 0, -d.x)).normalized()
        th = math.radians(44)*min(1, max(0, (i-20)/40)); w = UY*math.cos(th)+n*math.sin(th); e = d.cross(w).normalized()
        q = p.copy(); q.z = max(q.z, 3.0*abs(w.z)+.4*abs(e.z))
        PT += [q+w*u+e*v for u, v in ((-3.0, -.4), (3.0, -.4), (3.0, .4), (-3.0, .4))]
    for i in range(len(pts)-1):
        verser('acier' if (i//10) % 3 == 1 else 'acier_poli', PT[4*i:4*i+8], [[j, (j+1) % 4, 4+(j+1) % 4, 4+j] for j in range(4)])
    verser('acier', PT[-4:], [[0,1,2,3]])
    cyl((174, -60.6, 10), (174, -53.4, 10), 1.7, 'acier', 8)    # l'œil d'accroche, au bout
    cyl((174, -61, 10), (174, -53, 10), .8, 'trou', 6)
    languette((143, -62.4, 3.4), (0, -1, 0), '61 KG', w=15, h=6)
    pave((143, -60.6, 1.0), (6, 4, 1.2), 'cuivre')

# ================================================================ LOT roue : la troisième, couchée sous le châssis
with dans('roue'):
    c = V((8, -24, 4.8)); M = Matrix.Translation(c)
    anneau(M, 27.6, 30.25, -3.3, 3.0, 'acier', 24)
    anneau(M, 24.4, 27.7, -2.4, 2.4, 'peinture_noire', 24)
    cyl(c-UZ*4.8, c+UZ*4.8, 6.2, 'laiton', 12); cyl(c+UZ*4.8, c+UZ*7.4, 3.6, 'bronze', 10, 2.0); cyl(c+UZ*7.4, c+UZ*7.6, 1.3, 'trou', 8)
    for i in range(10):
        a = 2*math.pi*i/10; P = lambda r, q: c+V((r*math.cos(q), r*math.sin(q), 0))
        if i == 3:   # rai refait en laiton mat, puis rompu : deux moignons
            fil([P(5.6, a), P(13, a+.2)], 1.2, 'laiton_mat', 4); fil([P(19, a+.27), P(24.8, a+.18)], 1.2, 'laiton_mat', 4)
        else: fil([P(5.6, a), P(14, a+.24), P(24.8, a+.18)], 1.2, 'peinture_rouge', 4)
    for k in range(6): a = k*math.pi/3; tete_(c+V((4.6*math.cos(a), 4.6*math.sin(a), 4.9)), UZ, 1.0, 'acier')
    for k in range(8): a = k*math.pi/4+.2; tete_(c+V((28.9*math.cos(a), 28.9*math.sin(a), 3.0)), UZ, .9, 'fer_noir')

# ================================================================ LOT capot : dressé contre le flanc, près du train qu'il couvrait
with dans('capot'):
    T = Matrix.Translation((-30, -52, 1.9))@Matrix.Rotation(math.radians(-7), 4, 'Z')@Matrix.Rotation(math.radians(-13), 4, 'X')
    # plan local : X largeur, Z hauteur, -Y vers la rue ; le haut bombé s'appuie au flanc
    M = T@base3((0, 0, 0), (1, 0, 0), (0, -1, 0))
    XS = [-28, -22, -12, 0, 12, 22, 28]; bom = lambda x: 9.0*(1-(x/28.0)**2)      # tôle roulée : le dos d'un capot, pas une porte
    def coque(Mc, z0, z1, k0=1.0, k1=1.0):
        P = [Mc@V((x*k, z, bom(x)+dz)) for dz in (-.5, .5) for z, k in ((z0, k0), (z1, k1)) for x in XS]; m = len(XS); F = []
        for i in range(m-1):
            F += [[i, m+i, m+i+1, i+1], [2*m+i, 2*m+i+1, 3*m+i+1, 3*m+i], [i, i+1, 2*m+i+1, 2*m+i], [m+i, 3*m+i, 3*m+i+1, m+i+1]]
        F += [[0, 2*m, 3*m, m], [m-1, 2*m-1, 4*m-1, 3*m-1]]
        verser('peinture_verte', P, F)
    coque(M, 0, 66)
    # retour plié : le dessus du capot, qui couvrait le train
    R_ = M@Matrix.Translation((0, 66, 0))@Matrix.Rotation(math.radians(-58), 4, 'X')
    coque(R_, 0, 17, 1.0, .88)
    for Mc, z, k, q, mat in ((M, 66, 1.0, 1.5, 'fer_noir'), (M, 0, 1.0, 1.3, 'fer_noir'), (R_, 17, .88, 1.2, 'laiton_mat')):
        fil([Mc@V((x*k, z, bom(x)+.5)) for x in XS], q, mat, 4)
    for x in (-28, 28): fil([M@V((x, 0, .5)), M@V((x, 66, .5)), R_@V((x*.88, 17, .5))], 1.2, 'laiton_mat', 4)
    for i in range(5):   # ouïes d'aération embouties
        y = 13+i*7.0
        for x0, x1 in ((-17, -5), (-5, 8)):
            fil([M@V((x0, y+1.6, bom(x0)+.9)), M@V((x1, y+1.6, bom(x1)+.9))], 1.3, 'peinture_verte', 6)
            fil([M@V((x0, y-.6, bom(x0)+.6)), M@V((x1, y-.6, bom(x1)+.6))], .9, 'trou', 4)
    for x in (-15, 13): cyl(R_@V((x-4.5, 17.6, bom(x))), R_@V((x+4.5, 17.6, bom(x))), 1.8, 'fer_noir', 8); cyl(R_@V((x-5.2, 17.6, bom(x))), R_@V((x+5.2, 17.6, bom(x))), .8, 'acier_poli', 6)
    tole_(M@Matrix.Translation((18, 50, bom(18)+.9))@Matrix.Rotation(math.radians(23), 4, 'Y'), [(-6, -7), (7, -8), (6, 8), (-7, 6)], .5, 'tole_rouillee')   # pièce rapportée
    for x, y in ((13, 44), (23, 44), (23, 56), (13, 55)): tete_(M@V((x, y, bom(x)+1.2)), M.to_3x3()@UZ, 1.0, 'acier')
    for x, y in ((-24, 4), (24, 4), (-24, 36), (24, 36), (-24, 62), (24, 62)): tete_(M@V((x, y, bom(x)+.6)), M.to_3x3()@UZ, 1.0, 'bronze')
    fil([M@V((-8, 53, bom(-8))), M@V((-8, 53, 13.5)), M@V((8, 53, 13.5)), M@V((8, 53, bom(8)))], .9, 'laiton', 6)   # poignée, polie par les courses
    languette(M@V((0, 60, 9.8)), M.to_3x3()@UZ, '8 KG', haut=M.to_3x3()@UY)

# ================================================================ LOT moyeu : les deux moyeux des roues parties, rais sciés
with dans('moyeu'):
    for j, (x, y) in enumerate(((-30, -76), (-6, -73))):
        c = V((x, y, 9.4)); M = Matrix.Translation(c)
        cyl((x, y, 0), (x, y, 2.4), 8.6, 'bronze', 12); cyl((x, y, 2.4), (x, y, 15), 6.4, 'laiton', 12)
        anneau(Matrix.Translation((x, y, 0)), 1.8, 4.6, 15, 17.4, 'bronze', 12); cyl((x, y, 15), (x, y, 15.4), 1.8, 'trou', 8)
        for k in range(6): a = k*math.pi/3+.2; tete_((x+3.4*math.cos(a), y+3.4*math.sin(a), 17.5), UZ, .8, 'acier')
        for i in range(6):
            a = 2*math.pi*i/6+j*.4; L = U(9, 13.5); d = V((math.cos(a), math.sin(a), 0)); p = c+d*5.8; q = c+d*L
            cyl(p, q, 1.2, 'peinture_rouge', 5, None, False, False); cyl(q-d*.2, q+d*.15, 1.2, 'acier_poli', 5, None, False, True)
    languette((-30, -82.4, 9), (0, -1, 0), '5 KG', w=11); languette((-6, -79.4, 9), (0, -1, 0), '6 KG', w=11)
    sciure((-18, -72), 24, 13, 12)

# ================================================================ LOT siège : banquette déposée, capitonnée, creusée au milieu
with dans('siege'):
    T = Matrix.Translation((-86, -70, 0))@Matrix.Rotation(math.radians(5), 4, 'Z')
    for x in (-22, 22):
        for y in (-11, 11): cyl(T@V((x, y, 0)), T@V((x, y, 11)), 1.5, 'fer_noir', 6); cyl(T@V((x, y, 0)), T@V((x, y, .8)), 2.6, 'fer_noir', 6)
    for y in (-11, 11): fil([T@V((-22, y, 6)), T@V((22, y, 6))], 1.0, 'fer_noir', 4)
    pave((0, 0, 12), (52, 28, 2.6), 'laiton_mat', T, b=.6)
    # coussin de toile d'amiante : deux creux laissés par les clients
    nx, ny = 11, 5; P = []
    for j in range(ny):
        for i in range(nx):
            u = i/(nx-1); v = j/(ny-1); x = -25+50*u; y = -13+26*v; bord = min(1, min(u, 1-u)*7)*min(1, min(v, 1-v)*4)
            creux = sum(math.exp(-((x-s*11.5)**2/45+(y-1)**2/55)) for s in (-1, 1)); P.append(T@V((x, y, 13.1+7*bord**.5-3.0*creux)))
    verser('toile', P, [[j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i] for j in range(ny-1) for i in range(nx-1)])
    for x in (-15, -8, 0, 8, 15):
        for y in (-5, 6):
            creux = sum(math.exp(-((x-s*11.5)**2/45+(y-1)**2/55)) for s in (-1, 1)); tete_(T@V((x, y, 20.2-3.0*creux)), UZ, 1.0, 'laiton')
    # dossier rabattu en arrière, resté sur ses deux charnières
    D = T@Matrix.Translation((0, 14.5, 13))@Matrix.Rotation(math.radians(-18), 4, 'X')
    for x in (-20, 0, 20): pave((x, 0, 11), (16 if x else 18, 4.6, 20 if x else 23), 'toile', D, b=2.0 if not x else 0)
    for x in (-27.5, 27.5): fil([D@V((x, 0, 0)), D@V((x, 0, 23)), D@V((x*.7, 0, 26))], 1.1, 'laiton_mat', 5)
    for x in (-20, 20): cyl(T@V((x-3, 14.5, 12.4)), T@V((x+3, 14.5, 12.4)), 1.7, 'fer_noir', 6)
    languette(T@V((8, -14.2, 12)), T.to_3x3()@V((0, -1, 0)), '14 KG', w=15, h=5.6)

# ================================================================ LOT tête : compte-rues ; une optique manque, l'autre regarde le canal
with dans('tete'):
    T = Matrix.Translation((-156, -62, 0))@Matrix.Rotation(math.radians(9), 4, 'Z')
    pave((0, 3, 1.6), (22, 18, 3.2), 'fonte', T, b=.8)                       # bride de cou, posée à plat
    cyl(T@V((0, 3, 3)), T@V((0, 3, 12)), 5.0, 'fer_noir', 10)
    for k in range(3): cyl(T@V((0, 3, 4.5+k*2.4)), T@V((0, 3, 5.5+k*2.4)), 6.2, 'laiton_mat', 10)
    av = T.to_3x3()@V((0, -1, 0))
    pave((0, 2, 24), (38, 17, 24), 'laiton', T, b=3.0)
    for x in (-12, 12): pave((x, 2, 24), (2.4, 17.8, 24.6), 'fer_noir', T)
    for x in (-12, 12):
        for z in (15, 24, 33): tete_(T@V((x, -6.9, z)), av, 1.1, 'acier')
    for s_ in (-1, 1):
        o = T@V((s_*5.2 if s_ < 0 else 5.6, -6.5, 27)); K2 = repere(o, av)
        if s_ < 0:   # celle qui reste, tournée vers le canal
            o = T@V((-6, -6.5, 27)); K2 = repere(o, av)
            cyl(o, o+av*9, 5.2, 'laiton_mat', 14, 6.4, False, False); anneau(K2, 4.8, 7.2, 8.6, 11, 'bronze', 14)
            cyl(o+av*8.6, o+av*9.4, 5.0, 'verre_ambre', 14); cyl(o+av*9.4, o+av*11.4, 3.4, 'verre', 12, 1.2, False, True)
        else:        # orbite vide : trou, griffes tordues, un éclat
            o = T@V((8, -6.5, 27)); K2 = repere(o, av)
            anneau(K2, 4.6, 6.2, 0, 1.6, 'bronze', 14); cyl(o-av*.2, o+av*.25, 4.7, 'trou', 14)
            for k in range(3): a = k*2.1+.5; fil([K2@V((5.4*math.cos(a), 5.4*math.sin(a), 1.2)), K2@V((3.4*math.cos(a+.3), 3.4*math.sin(a+.3), 3.0+k))], .5, 'acier_poli', 4)
            verser('verre', [K2@V((-4.4, -2, 1.7)), K2@V((-1, -4.2, 1.7)), K2@V((-1.8, -1, 1.9))], [[0, 1, 2], [2, 1, 0]])
    # compte-rues : une fenêtre d'émail à graduations, sous les optiques
    pave((0, -6.8, 17.5), (18, .8, 5.6), 'email_blanc', T)
    for k in range(7): pave((-7.5+k*2.5, -7.3, 17.5), (.5, .3, 4 if k % 3 == 0 else 2.6), 'encre', T)
    # disques d'itinéraire sur leur axe, le préféré poli
    cyl(T@V((-15, 3, 40)), T@V((15, 3, 40)), .9, 'acier', 6)
    for x in (-14, 14): pave((x, 3, 37.6), (2, 3, 5.6), 'fer_noir', T)
    for x, m, q in ((-8, 'laiton_mat', 5.5), (-4, 'laiton_mat', 5.5), (0, 'laiton', 6.4), (4, 'cuivre', 5.5)): cyl(T@V((x, 3, 40)), T@V((x+1.2, 3, 40)), q, m, 12)
    # flexibles sciés net
    for k, x in enumerate((-5, 0, 5)):
        e = T@V((x*2.6, -15+k*1.5, 1.2)); fil([T@V((x, -6, 14)), T@V((x*1.8, -12, 9)), e], 1.1, 'fer_noir', 5); cyl(e, e+(e-T@V((x*1.8, -12, 9))).normalized()*.3, 1.15, 'acier_poli', 5)
    languette(T@V((0, -6.4, 3.0))+V((0, -.6, 0)), av, '7 KG', w=12, h=4.6)
    sciure((-155, -82), 16, 6, 7)

# ================================================================ outils laissés : la clé des démonteurs, deux écrous
COURANT[0] = 'outils'
fil([(46, -80, 1.4), (76, -84, 1.4)], 1.4, 'acier', 5)
for p, a in (((43.6, -79.7, 1.4), 2.9), ((78.6, -84.4, 1.4), -.2)):
    anneau(Matrix.Translation((p[0], p[1], 1.4)), 1.9, 3.8, -1.4, 1.2, 'acier', 8)
fil([(56, -81.3, 2.3), (68, -82.9, 2.3)], .7, 'acier_poli', 3)
for x, y in ((86, -74), (91, -81)):
    anneau(Matrix.Translation((x, y, 0)), .8, 2.0, 0, 1.6, 'laiton_mat', 6)

# ---------------- montage des pièces
NOMS = []
for (n, mat), (P, F, _) in LOTS.items():
    o = maillage(f'{n}_{mat}', P, F, mat, lisse=42.); NOMS.append(o.name)
    if n in PIV: attacher(o, PIV[n])
    o['suie'] = .5 if n in ('chassis', 'capot') else .35; o['huile'] = .35 if mat in ('fer_noir', 'fonte', 'acier') else .1

# ancres de prise par lot, interaction, poste
for n, p, d in (('roue', (8, -54, 6), (0, -1, .5)), ('ressort', (105, -63, 62), (0, -1, 0)), ('capot', (-30, -70, 52), (0, -1, .2)),
                ('moyeu', (-18, -76, 17), (0, 0, 1)), ('siege', (-86, -84, 18), (0, -1, .3)), ('tete', (-156, -76, 28), (0, -1, 0))):
    ancre('prise', p, d, parent=PIV[n], lot=n)
ancre('interaction', (12, -46, 66), (0, -1, 0), action='demonter')
ancre('poste', (44, -105, 0), (-.3, 1, 0), metier='demonteur')
for c, d in (((-8, 0, 40), (190, 68, 80)), ((135, 0, 40), (66, 66, 30)), ((105, -52, 61), (118, 16, 122)), ((-30, -52, 40), (56, 24, 80)),
             ((-86, -70, 18), (56, 34, 36)), ((-156, -63, 24), (46, 30, 48)), ((-18, -74, 9), (46, 24, 18)), ((38, 74, 15), (66, 30, 30)), ((160, 14, 105), (10, 10, 122))):
    boite_col(c, d)
tol = tuple(x for x in NOMS+['tete_texte', 'siege_texte', 'moyeu_texte', 'capot_texte', 'bonbonne_texte'] if x.split('_')[0] in ('tete', 'siege', 'moyeu', 'roue', 'capot', 'bonbonne', 'outils')) + ('ressort_texte', 'chassis_texte')
exporter(dict(titre='Carcasse de rouleur', resume='Un fiacre à ressort mort, démonté sur le quai : la lame déroulée, les pièces pesées alignées au sol.',
              fiche='docs/ville/chantiers/fosse-aux-ferrailles.md', lots=['roue', 'ressort', 'capot', 'moyeu', 'siege', 'tete']), taille=(360, 180, 170), tolerer=tol)
