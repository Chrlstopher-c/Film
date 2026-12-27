"""Carcasse de rouleur : un fiacre à ressort mort, démonté sur le quai. 360 x 180 x 170 cm, épaves comprises.
Un corps vendu avant d'être vidé : ce qui est pesé porte une languette de cuivre rivée et attend au sol.
Énergie : retirée (bonbonne déposée, barillet débandé : la lame s'est déroulée seule). Transformation : le train resté au flanc
(roue de 72, pignon de 12, module 4), graisse figée. Mouvement : aucun. Chaleur perdue : la crosse d'échappement, froide.
Entretien : plus personne ; les démonteurs, à la scie et à la clé. En haut, ce qui dit le fiacre : siège du cocher, pavillon à demi
dépouillé, lanterne morte, garde-boue. Six lots masquables, un pivot chacun : roue, ressort, capot,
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
    n = {3: 3, 5: 4, 6: 5, 7: 5, 8: 6, 10: 7, 12: 8, 14: 9, 18: 12}.get(n, n); a = V(a); b = V(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); r1 = r if r1 is None else r1
    R_ = lambda p, q: [p+u*(q*math.cos(t))+v*(q*math.sin(t)) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    F = [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    if c0: F.append(list(range(n))[::-1])
    if c1: F.append(list(range(n, 2*n)))
    verser(mat, R_(a, r)+R_(b, r1), F)
def fil(pts, r, mat, n=4, bouts=True):
    n = 3 if r <= 1.2 and n <= 5 else n
    for i, (a, b) in enumerate(zip(pts, pts[1:])): cyl(a, b, r, mat, n, None, bouts and r >= 1.2 and i == 0, bouts and r >= 1.2 and i == len(pts)-2)
def anneau(M, r0, r1, z0, z1, mat, n=16):
    """anneau plat (section rectangulaire) autour de Z local de M"""
    n = max(6, int(n*.72+.5))
    P = [M@V((r*math.cos(t), r*math.sin(t), z)) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1)) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    verser(mat, P, [[j*n+i, j*n+(i+1) % n, ((j+1) % 4)*n+(i+1) % n, ((j+1) % 4)*n+i] for j in range(4) for i in range(n)])
def pave(c, dims, mat, M=None, b=0.0):
    x, y, z = (d/2 for d in dims); T = Matrix.Translation(V(c)) if M is None else M@Matrix.Translation(V(c))
    if b >= 1.0:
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
def languette(p, n, txt, haut=UZ, w=21.0, h=9.0):
    """languette de cuivre rivée : poids poinçonné"""
    M = base3(p, V(haut).cross(V(n)), n)
    tole_(M, [(-w/2, -h/2), (w/2-1.8, -h/2), (w/2, 0), (w/2-1.8, h/2), (-w/2, h/2)], .4, 'cuivre')
    for x in (-w/2+1.2, w/2-2): tete_(M@V((x, 0, .25)), V(n), .75, 'laiton')
    texte_(txt, M@Matrix.Translation((-.6, 0, .22)), h*.68)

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
    for x in (-80, -30, 20, 72, 142): tete_((x, s*32.1, ZL+(2 if x > 100 else 0)), (0, s, 0), 1.3)
for x, z in ((-96, 47), (-60, ZL), (50, ZL), (128, ZL+2), (165, ZL+7.5)): cyl((x, -30, z), (x, 30, z), 2.2, 'fer_noir', 6, None, False, False)
# essieu nu : les deux fusées sans roue, filetage et trou de clavette
cyl((100, -44, 33), (100, 58, 33), 2.8, 'acier', 10)
for s, y in ((-1, -44), (1, 58)):
    cyl((100, y, 33), (100, y+s*9, 33), 2.0, 'acier_poli', 10, None, False); cyl((100, y-s*2, 33), (100, y+s*.8, 33), 4.0, 'bronze', 10)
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
    for x, z in ((-82, 49), (-66, 49), (-50, 49), (-34, 49), (-18, 49), (-82, 66), (-82, 82), (-82, 95), (38, 49), (53, 49), (67, 49), (67, 70), (67, 92), (67, 110))[::1 if s < 0 else 20]:
        tete_((x, y+s*.7, z), (0, s, 0), .9, 'laiton_mat')
tole_(base3((-85.6, 0, 0), (0, -1, 0), (-1, 0, 0)), [(-34, 45), (34, 45), (34, 99), (22, 106), (-22, 106), (-34, 99)], 1.2, 'peinture_verte')
tole_(base3((71.6, 0, 0), (0, 1, 0), (1, 0, 0)), [(-34, 45), (34, 45), (34, 114), (18, 121), (-18, 121), (-34, 114)], 1.2, 'peinture_verte')
pave((-7, 0, 45.5), (158, 68, 1.4), 'plaque_sol')
# plancher vidé : quatre trous de boulons à la place du siège, et ses deux équerres arrachées
for x in (26, 62):
    for y in (-22, 22): verser('trou', [(x+.95*math.cos(t), y+.95*math.sin(t), 46.3) for t in np.arange(6)*1.047], [list(range(6))])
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

# le haut de la caisse, ce qui dit « fiacre » : quatre montants, les baies des vitres, le pavillon à demi dépouillé
for s in (1, -1):
    y = s*33.4
    pave((35, y, 118), (4.6, 3.4, 80), 'peinture_noire', b=.6)              # pied avant (z 78 à 158)
    pave((69.5, y, 135.5), (4.6, 3.4, 45), 'peinture_noire', b=.6)          # pied arrière, posé sur le dossier
    pave((52, y, 112), (34, 2.6, 4.2), 'peinture_verte', b=.5)             # appui de la baie
    pave((52, y, 148), (34, 2.6, 4.2), 'peinture_noire', b=.5)
    fil([(35, y+s*1.9, 80), (35, y+s*1.9, 156)], .7, 'laiton_mat', 4)
    pave((52.5, y, 156.5), (52, 4.4, 5.0), 'peinture_noire', b=.8)          # brancard de pavillon
    fil([(27, y+s*2.3, 154.6), (78, y+s*2.3, 154.6)], .8, 'laiton', 4)     # gouttière
def voute(x0, x1, dz, mat, ep=1.0, k=7):
    ys = np.linspace(-35.6, 35.6, k); h = lambda y: 158.4+dz+7.0*(1-(y/35.6)**2)**.7 if abs(y) < 35.5 else 158.4+dz
    P = [V((x, y, h(y)+e)) for e in (0, ep) for x in (x0, x1) for y in ys]; F = []
    for i in range(k-1):
        F += [[i, i+1, k+i+1, k+i], [2*k+i, 3*k+i, 3*k+i+1, 2*k+i+1], [i, 2*k+i, 2*k+i+1, i+1], [k+i, k+i+1, 3*k+i+1, 3*k+i]]
    F += [[0, k, 3*k, 2*k], [k-1, 3*k-1, 4*k-1, 2*k-1]]
    verser(mat, P, F)
voute(52, 79, 0, 'peinture_noire')                       # la moitié arrière garde sa peau
for x in (28, 40): voute(x-1.3, x+1.3, -.4, 'fer_noir', 1.6, 6)   # la moitié avant est dépecée : les cintres seuls
voute(50.6, 53.4, .5, 'laiton_mat', 1.2)
fil([(27, 0, 165.6), (52, 0, 165.8)], .9, 'fer_noir', 4)
# un éclat de vitre resté dans la feuillure, et un lambeau de store en toile d'amiante
verser('verre', [(37.4, -33.4, 146), (48, -33.4, 146), (37.4, -33.4, 128)], [[0, 1, 2], [2, 1, 0]])
def loque(pts, mat='toile'):
    verser(mat, pts, [list(range(len(pts)))]); verser(mat, [V(p)+V((0, .3, 0)) for p in pts], [list(range(len(pts)))[::-1]])
loque([(54, -35.2, 147), (68, -35.2, 147), (68, -35.6, 122), (64, -35.8, 130), (59, -35.6, 117), (55, -35.4, 134)])
# lanterne morte au pied avant : la chose qu'un fiacre a et qu'une barque n'a pas
LX, LY = 31.0, -41.0
fil([(35, -34.5, 108), (LX, -38, 108), (LX, LY, 111)], 1.0, 'fer_noir', 4)
cyl((LX, LY, 110), (LX, LY, 113), 3.4, 'laiton', 10, 5.0)
for a in range(4):
    c_, s_ = math.cos(a*math.pi/2+math.pi/4), math.sin(a*math.pi/2+math.pi/4); fil([(LX+4.8*c_, LY+4.8*s_, 113), (LX+6.4*c_, LY+6.4*s_, 128)], .7, 'laiton', 4, False)
cyl((LX, LY, 113), (LX, LY, 128), 4.2, 'verre', 4, 5.6, False, False)
cyl((LX, LY, 127.6), (LX, LY, 132), 8.2, 'peinture_noire', 10, 3.0); cyl((LX, LY, 132), (LX, LY, 136), 2.0, 'laiton', 8, 1.4)
# siège du cocher, haut perché à l'avant, et son garde-crotte roulé
for s in (1, -1):
    fil([(-86, s*26, 96), (-78, s*26, 109)], 1.3, 'fer_noir', 4)
    fil([(-94, s*27, 110), (-94, s*27, 121), (-70, s*27, 123), (-68, s*27, 111)], 1.1, 'laiton_mat', 5)
    fil([(-70, s*27, 111), (-84, s*26, 90)], 1.1, 'fer_noir', 4)
pave((-81, 0, 111), (28, 60, 4.0), 'peinture_noire', b=1.0)
pave((-69, 0, 122), (4, 56, 17), 'peinture_verte', b=1.2)
for s in (1, -1): pave((-69, s*22, 113), (3, 3, 6), 'fer_noir')
GC = [V((-85, 0, 46)), V((-97, 0, 50)), V((-105, 0, 60)), V((-108, 0, 74)), V((-112, 0, 80))]
for a, b in zip(GC, GC[1:]):
    verser('peinture_noire', [a+V((0, -30, 0)), a+V((0, 30, 0)), b+V((0, 30, 0)), b+V((0, -30, 0))], [[0,1,2,3],[3,2,1,0]])
for s in (1, -1): fil([p+V((0, s*30, 0)) for p in GC], 1.1, 'laiton_mat', 5)
# garde-boue restés au-dessus des roues parties, côté canal
def garde_boue(cx, y, r, a0, a1, k=9):
    A = np.linspace(math.radians(a0), math.radians(a1), k)
    P = [V((cx+q*math.cos(a), y+w, 33+q*math.sin(a))) for a in A for q, w in ((r, -7), (r+1.4, -7), (r+1.4, 7), (r, 7))]
    verser('peinture_noire', P, [[4*i+j, 4*i+4+j, 4*i+4+(j+1) % 4, 4*i+(j+1) % 4] for i in range(k-1) for j in range(4)]+[[0,1,2,3],[4*k-1,4*k-2,4*k-3,4*k-4]])
    fil([V((cx+(r+1.2)*math.cos(a), y+7, 33+(r+1.2)*math.sin(a))) for a in A[::4]], .9, 'laiton_mat', 4)
    m = A[k//2]; fil([(cx+r*math.cos(m), y, 33+r*math.sin(m)), (cx-6, y-10, 46)], 1.2, 'fer_noir', 4)
garde_boue(100, 43, 36, 20, 168); garde_boue(-66, 43, 34, 28, 165)

# crosse d'échappement, froide : la plus haute chose du tas
fil([(128, 14, 44), (146, 14, 52), (158, 14, 74), (160, 14, 150), (163, 14, 163), (172, 14, 165), (176, 14, 158)], 3.4, 'fer_noir', 8)
for z in (76, 112, 146): cyl((159.2, 14, z), (159.3, 14, z+3), 4.3, 'laiton_mat', 8, None, False, False)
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
for a, b, r0, r1 in (((8, 74, 15), (14, 74, 15), 9, 15), ((14, 74, 15), (62, 74, 15), 15, 15), ((62, 74, 15), (68, 74, 15), 15, 9)): cyl(a, b, r0, 'tole', 12, r1, r0 < 15, r1 < 15)
for x in (19, 56): anneau(repere((x, 74, 15), (1, 0, 0)), 14.6, 15.4, -1.2, 1.2, 'fer_noir', 9)
for x in (14.5, 61.5):
    for k in range(4): a = k*math.pi/3; tete_((x, 74-15*math.cos(a), 15+15*math.sin(a)), (0, -math.cos(a), math.sin(a)), 1.0)
cyl((68, 74, 15), (73, 74, 15), 2.4, 'cuivre', 8); cyl((38, 74, 29), (38, 74, 34), 2.6, 'laiton', 8); cyl((38, 74, 34), (38, 74, 35), 1.6, 'trou', 8)
languette((38, 58.8, 16), (0, -1, 0), '31 KG', w=24, h=10)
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
        L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 3)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    return L
_dev = _m._developpante; _m._developpante = _dents
r72 = roue('Roue_72', M4, 72, 2.6, F72, 'laiton_mat', trou=2.4, bras=5, moyeu=4.4)
_m._developpante = _dev
F12, p12 = engrener(F72, M4, 72, 12, math.radians(32), 0.)
r12 = roue('Pignon_12', M4, 12, 3.6, F12@Matrix.Rotation(p12, 4, 'Z'), 'acier', trou=.7, k=2)
for o, e in ((r72, 2.6), (r12, 3.6)): o.data.bevel_depth = 0; o.data.extrude = e/2; o.data.fill_mode = 'FRONT'      # le dos, contre la platine, ne se voit pas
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
for i in range(5): a = math.radians(208+i*26+U(-4, 4)); grumeau(C72+V((14.3*math.cos(a), -.9, 14.3*math.sin(a))), U(.8, 1.7))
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
    anneau(Mt, 3.0, 24, -8.6, -7.0, 'laiton_mat', 25)      # fond du tambour ; le couvercle est déposé
    anneau(Mt, 21.8, 24, -7.0, 3.4, 'laiton', 25)
    anneau(Mt, 22.6, 24.8, 3.4, 5.2, 'acier_poli', 25)
    anneau(Mt, 3.0, 6.6, -7.0, 4.8, 'fer_noir', 12)
    for k in range(8):
        a = k*math.pi/4+.2; tete_(Mt@V((23.7*math.cos(a), 23.7*math.sin(a), 5.3)), (0, -1, 0), 1.0, 'acier')
    # la lame : 60 mm, bleuie, grasse, les deux chants usés clairs. Serrée dans le tambour, puis avachie : spires
    # affaissées, posées l'une sur l'autre sur le quai, et la dernière tombée à plat devant la roue.
    pts = []; TH = []
    for i in range(15):
        t = i/14; a = -math.pi/2-2*math.pi*1.5*(1-t); r = 8.0+12.0*t
        pts.append(V((105+r*math.cos(a), -51-4*t, 62+r*math.sin(a)))); TH.append(0.)
    K = [(x, y, z, th) for x, z, y, th in (
        (124, 40, -56, 25), (139, 57, -57, 58), (132, 80, -58, 74), (106, 88, -58, 78), (83, 73, -59, 66), (71, 44, -59, 48), (75, 19, -60, 22), (98, 9, -60, 4), (126, 9, -61, 6),
        (151, 20, -62, 34), (163, 47, -63, 64), (153, 71, -65, 76), (132, 80, -68, 66),                  # le pli : la lame a marqué en tombant
        (118, 104, -70, 80), (90, 108, -70, 84), (64, 88, -68, 72), (49, 54, -66, 58), (47, 24, -64, 36), (62, 5, -63, 8), (94, 1, -63, 0), (132, 1, -64, 0),
        (160, 5, -66, 14), (173, 27, -69, 55), (162, 47, -75, 68), (138, 50, -79, 58), (119, 34, -78, 42), (116, 12, -75, 16),
        (134, 1.5, -74, 0), (160, 1, -76, 0), (162, 1, -86, 0), (140, 1, -88, 0), (121, 1.5, -82, 0), (128, 3, -69, 0), (148, 3.4, -61, 0), (164, 3, -57, 20), (173, 10, -57, 55))]
    Q = [pts[-1].copy()]+[V(k[:3]) for k in K]; Q = [Q[0]*2-Q[1]]+Q+[Q[-1]*2-Q[-2]]; T_ = [0.]+[k[3] for k in K]
    for i in range(1, len(Q)-2):
        p0, p1, p2, p3 = Q[i-1:i+3]; m = 2 if (p2-p1).length > 19 else 1
        for j in range(1, m+1):
            t = j/m; pts.append((p1*2+(p2-p0)*t+(p0*2-p1*5+p2*4-p3)*t*t+(p1*3-p0-p2*3+p3)*t**3)*.5); TH.append(T_[i-1]+(T_[i]-T_[i-1])*t)
    PT = []
    for i, p in enumerate(pts):
        d = (pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]).normalized(); n = V((d.z, 0, -d.x)).normalized(); th = math.radians(TH[i])
        w = (UY*math.cos(th)+n*math.sin(th)); w = (w-d*w.dot(d)).normalized(); e = d.cross(w).normalized()
        q = p.copy(); q.z = max(q.z, 3.1*abs(w.z)+.6*abs(e.z))
        PT += [q+w*u+e*v for u, v in ((-3.1, -.6), (3.1, -.6), (3.1, .6), (-3.1, .6))]
    for i in range(len(pts)-1):
        B = PT[4*i:4*i+8]
        verser('tole' if 20 < i < 25 or 44 < i < 48 else 'fer_noir', B, [[0, 1, 5, 4], [2, 3, 7, 6]])
        verser('acier_poli', B, [[3, 0, 4, 7]]+([[1, 2, 6, 5]] if TH[i] > 45 else []))      # le chant du fond, seulement là où il se voit
    verser('acier', PT[-4:], [[0,1,2,3]])
    cyl((173, -60.6, 10), (173, -53.4, 10), 1.9, 'acier', 10)    # l'œil d'accroche, au bout
    cyl((173, -61, 10), (173, -53, 10), .9, 'trou', 6)
    languette((146, -90, 5.4), (0, -1, .25), '61 KG', w=24, h=10)
    pave((146, -88, 1.2), (8, 5, 1.6), 'cuivre')

# ================================================================ LOT roue : la troisième, couchée sous le châssis
with dans('roue'):
    M = Matrix.Translation((25, -41, 11.6))@Matrix.Rotation(math.radians(16), 4, 'X'); W = lambda x, y, z: M@V((x, y, z))
    anneau(M, 27.6, 30.25, -3.3, 3.0, 'acier', 29)
    anneau(M, 24.4, 27.7, -2.4, 2.4, 'peinture_noire', 29)
    cyl(W(0, 0, -4.8), W(0, 0, 4.8), 6.6, 'laiton', 15); cyl(W(0, 0, 4.8), W(0, 0, 7.4), 3.8, 'bronze', 13, 2.2); cyl(W(0, 0, 7.4), W(0, 0, 7.6), 1.4, 'trou', 8)
    for i in range(10):
        a = 2*math.pi*i/10; P = lambda r, q: W(r*math.cos(q), r*math.sin(q), 0)
        if i == 3:   # rai refait en laiton mat, puis rompu : deux moignons
            fil([P(5.6, a), P(13, a+.2)], 1.3, 'laiton_mat', 4); fil([P(19, a+.27), P(24.8, a+.18)], 1.3, 'laiton_mat', 4)
        else: fil([P(5.6, a), P(14, a+.24), P(24.8, a+.18)], 1.3, 'peinture_rouge', 3)
    for k in range(6): a = k*math.pi/3; tete_(W(5*math.cos(a), 5*math.sin(a), 4.9), M.to_3x3()@UZ, 1.0, 'acier')
    for k in range(8): a = k*math.pi/4+.2; tete_(W(28.9*math.cos(a), 28.9*math.sin(a), 3.0), M.to_3x3()@UZ, .9, 'fer_noir')
pave((26, -13.5, 7.9), (15, 10, 15.8), 'brique', b=.7)

# ================================================================ LOT capot : dressé contre le flanc, près du train qu'il couvrait
with dans('capot'):
    T = Matrix.Translation((-30, -52, 1.9))@Matrix.Rotation(math.radians(-7), 4, 'Z')@Matrix.Rotation(math.radians(-13), 4, 'X')
    # plan local : X largeur, Z hauteur, -Y vers la rue ; le haut bombé s'appuie au flanc
    M = T@base3((0, 0, 0), (1, 0, 0), (0, -1, 0))
    XS = [-28, -20, -8, 8, 20, 28]; bom = lambda x: 9.0*(1-(x/28.0)**2)      # tôle roulée : le dos d'un capot, pas une porte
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
    for i in range(4):   # ouïes d'aération embouties
        y = 14+i*8.5
        for x0, x1 in ((-17, -5), (-5, 8)):
            fil([M@V((x0, y+1.6, bom(x0)+.9)), M@V((x1, y+1.6, bom(x1)+.9))], 1.3, 'peinture_verte', 5)
            fil([M@V((x0, y-.6, bom(x0)+.6)), M@V((x1, y-.6, bom(x1)+.6))], .9, 'trou', 4)
    for x in (-15, 13): cyl(R_@V((x-4.5, 17.6, bom(x))), R_@V((x+4.5, 17.6, bom(x))), 1.8, 'fer_noir', 8); cyl(R_@V((x-5.2, 17.6, bom(x))), R_@V((x+5.2, 17.6, bom(x))), .8, 'acier_poli', 6)
    tole_(M@Matrix.Translation((18, 50, bom(18)+.6))@Matrix.Rotation(math.radians(23), 4, 'Y'), [(-6, -7), (7, -8), (6, 8), (-7, 6)], .5, 'tole_rouillee')   # pièce rapportée
    for x, y in ((13, 44), (23, 44), (23, 56), (13, 55)): tete_(M@V((x, y, bom(x)+1.2)), M.to_3x3()@UZ, 1.0, 'acier')
    for x, y in ((-24, 4), (24, 4), (-24, 36), (24, 36), (-24, 62), (24, 62)): tete_(M@V((x, y, bom(x)+.6)), M.to_3x3()@UZ, 1.0, 'bronze')
    fil([M@V((-8, 53, bom(-8))), M@V((-8, 53, 13.5)), M@V((8, 53, 13.5)), M@V((8, 53, bom(8)))], .9, 'laiton', 6)   # poignée, polie par les courses
    languette(M@V((0, 60, 9.8)), M.to_3x3()@UZ, '8 KG', haut=M.to_3x3()@UY)

# ================================================================ LOT moyeu : les deux moyeux des roues parties, rais sciés
with dans('moyeu'):
    for j, (x, y) in enumerate(((-30, -76), (-6, -73))):
        c = V((x, y, 9.4)); M = Matrix.Translation(c)
        cyl((x, y, 0), (x, y, 2.4), 8.6, 'bronze', 13, None, False); cyl((x, y, 2.4), (x, y, 15), 6.4, 'laiton', 13, None, False, False)
        anneau(Matrix.Translation((x, y, 0)), 1.8, 4.6, 15, 17.4, 'bronze', 14); cyl((x, y, 15), (x, y, 15.4), 1.8, 'trou', 8)
        for k in range(6): a = k*math.pi/3+.2; tete_((x+3.4*math.cos(a), y+3.4*math.sin(a), 17.5), UZ, .8, 'acier')
        for i in range(6):
            a = 2*math.pi*i/6+j*.4; L = U(9, 13.5); d = V((math.cos(a), math.sin(a), 0)); p = c+d*5.8; q = c+d*L
            cyl(p, q, 1.2, 'peinture_rouge', 5, None, False, False); cyl(q-d*.2, q+d*.15, 1.2, 'acier_poli', 5, None, False, True)
    languette((-30, -82.4, 9), (0, -1, 0), '5 KG', w=15, h=8); languette((-6, -79.4, 9), (0, -1, 0), '6 KG', w=15, h=8)
    sciure((-18, -72), 24, 13, 12)

# ================================================================ LOT siège : banquette déposée, capitonnée, creusée au milieu
with dans('siege'):
    T = Matrix.Translation((-86, -70, 0))@Matrix.Rotation(math.radians(5), 4, 'Z')
    for x in (-22, 22):
        for y in (-11, 11): cyl(T@V((x, y, 0)), T@V((x, y, 11)), 1.6, 'fer_noir', 6, 1.2, False, False)
    for y in (-11, 11): fil([T@V((-22, y, 6)), T@V((22, y, 6))], 1.0, 'fer_noir', 4)
    pave((0, 0, 12), (52, 28, 2.6), 'laiton_mat', T, b=.6)
    # banquette à six boudins piqués ; les deux places usées sont creusées
    def boudin(Mb, x, larg, y0, y1, z, h, creux=0.0):
        ys = [y0, y0+2.6, y1-2.6, y1]; hs = [.35, 1.0, 1.0, .35]; A = np.linspace(0, math.pi, 4); P = []
        for j, (y, k) in enumerate(zip(ys, hs)):
            P += [Mb@V((x-larg/2*math.cos(a), y, z+math.sin(a)**.6*(h*k-(creux if 0 < j < 3 else creux*.3)))) for a in A]
        F = [[j*4+i, j*4+i+1, j*4+i+5, j*4+i+4] for j in range(3) for i in range(3)]+[[3, 2, 1, 0], [12, 13, 14, 15]]
        verser('toile', P, F)
    for i, x in enumerate((-20.8, -12.5, -4.2, 4.2, 12.5, 20.8)):
        boudin(T, x, 8.6, -13.6, 13.6, 13.1, 7.4, 2.8 if i in (1, 4) else .4 if i in (2, 3) else 1.2)
    fil([T@V((-25.4, -13.6, 13.6)), T@V((25.4, -13.6, 13.6))], .8, 'laiton_mat', 4)
    # dossier rabattu en arrière, resté sur ses deux charnières : mêmes boudins, debout
    D = T@Matrix.Translation((0, 14.5, 13))@Matrix.Rotation(math.radians(-18), 4, 'X')
    pave((0, .6, 12), (52, 3.0, 24), 'fer_noir', D, b=.6)
    DB = D@Matrix.Rotation(math.radians(90), 4, 'X')
    for x in (-19.8, -9.9, 0, 9.9, 19.8): boudin(DB, x, 10.2, 1.0, 26.0 if not x else 24.0, .6, 4.6)
    for x in (-27.5, 27.5): fil([D@V((x, 0, 0)), D@V((x, 0, 23)), D@V((x*.7, 0, 26))], 1.1, 'laiton_mat', 5)
    for x in (-20, 20): cyl(T@V((x-3, 14.5, 12.4)), T@V((x+3, 14.5, 12.4)), 1.7, 'fer_noir', 6)
    languette(T@V((8, -14.2, 12)), T.to_3x3()@V((0, -1, 0)), '14 KG', w=23, h=9)

# ================================================================ LOT tête : compte-rues ; une optique manque, l'autre regarde le canal
with dans('tete'):
    T = Matrix.Translation((-156, -62, 0))@Matrix.Rotation(math.radians(9), 4, 'Z')
    pave((0, 3, 1.6), (22, 18, 3.2), 'fonte', T, b=.8)                       # bride de cou, posée à plat
    cyl(T@V((0, 3, 3)), T@V((0, 3, 13)), 5.0, 'fer_noir', 10, None, False, False)
    for k in range(3): cyl(T@V((0, 3, 4.4+k*2.8)), T@V((0, 3, 5.8+k*2.8)), 6.8, 'laiton_mat', 13)
    av = T.to_3x3()@V((0, -1, 0))
    def crane(profil, mat, n=13):
        A = np.linspace(0, 2*math.pi, n, endpoint=False); P = [T@V((r*math.cos(a), 3+r*.88*math.sin(a), z)) for r, z in profil for a in A]
        verser(mat, P, [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(len(profil)-1) for i in range(n)]+[list(range(n))[::-1], list(range((len(profil)-1)*n, len(profil)*n))])
    crane(((10.5, 12), (17.0, 20), (17.2, 31), (13.0, 41), (4.0, 46)), 'laiton')
    crane(((17.9, 31.6), (18.1, 34.4)), 'fer_noir')                           # frette
    fil([T@V((0, 3-.9*r, z)) for r, z in ((18, 34), (13, 42), (4, 47))]+[T@V((0, 3+.9*r, z)) for r, z in ((4, 47), (13, 42), (18, 34))], 1.4, 'bronze', 4)
    # visière : un sourcil de tôle qui ombre les optiques
    A = np.linspace(math.radians(208), math.radians(332), 6)
    P = [T@V((r*math.cos(a), 3+r*.95*math.sin(a), z)) for r, z in ((16.5, 36.4), (22.0, 33.0)) for a in A]
    F = [[i, i+1, 7+i, 6+i] for i in range(5)]; verser('fer_noir', P, F); verser('laiton_mat', [p+V((0, 0, -.5)) for p in P], [f[::-1] for f in F])
    # mandibule : porte-voix à lames
    pave((0, -11.4, 17.6), (17, 4.0, 9.4), 'bronze', T, b=1.2)
    for k in range(4): pave((0, -13.6, 14.6+k*2.0), (12.6, .8, .9), 'trou', T)
    for s_ in (-1, 1):
        o = T@V((s_*7.0, -10.0, 28.0)); K2 = repere(o, av)
        anneau(K2, 4.6, 6.8, 0, 5.6, 'bronze', 15)                             # lunette
        if s_ < 0:   # celle qui reste, tournée vers le canal
            cyl(o, o+av*9.6, 4.8, 'laiton_mat', 11, 5.0, False, False); anneau(K2, 3.8, 6.0, 8.6, 10.8, 'laiton', 15)
            cyl(o+av*8.0, o+av*9.6, 3.9, 'verre_ambre', 11, None, False); cyl(o+av*9.6, o+av*10.8, 2.4, 'verre', 10, .9, False, True)
        else:        # orbite vide : trou, griffes tordues, le nerf qui pend
            cyl(o+av*3.0, o+av*3.4, 4.7, 'trou', 11, None, False)
            for k in range(3): a = k*2.1+.5; fil([K2@V((5.6*math.cos(a), 5.6*math.sin(a), 5.2)), K2@V((3.4*math.cos(a+.3), 3.4*math.sin(a+.3), 7.0+k))], .5, 'acier_poli', 4)
            fil([K2@V((0, 0, 3.4)), o+av*8+V((1, 0, -3)), o+av*7+V((2.5, 0, -10))], .55, 'cuivre', 4)
    # compteur au front : trois roues chiffrées derrière une fente d'émail
    pave((0, -12.0, 39.6), (10, 2.4, 4.6), 'email_blanc', T)
    for k in range(4): pave((-3.6+k*2.4, -13.3, 39.6), (.5, .3, 3.0), 'encre', T)
    # disques d'itinéraire empilés aux tempes, le préféré poli
    for s_ in (-1, 1):
        for k, (m, q) in enumerate((('laiton', 8.0), ('cuivre', 5.6))):
            cyl(T@V((s_*(16.6+k*1.8), 3, 25)), T@V((s_*(18.2+k*1.8), 3, 25)), q, m, 11, None, False)
        cyl(T@V((s_*19.6, 3, 25)), T@V((s_*21.6, 3, 25)), 1.4, 'acier', 6)
    # flexibles sciés net
    for k, x in enumerate((-5, 0, 5)):
        e = T@V((x*2.6, -15+k*1.5, 1.2)); fil([T@V((x, -6, 14)), T@V((x*1.8, -12, 9)), e], 1.1, 'fer_noir', 5); cyl(e, e+(e-T@V((x*1.8, -12, 9))).normalized()*.3, 1.15, 'acier_poli', 5)
    languette(T@V((1, -19.5, 4.6)), av+V((0, 0, .35)), '7 KG', w=18, h=8.5)
    pave((1, -18.4, 1.2), (7, 3, 2.4), 'cuivre', T)
    sciure((-155, -82), 16, 6, 7)

# ================================================================ outils laissés : la clé des démonteurs, deux écrous
COURANT[0] = 'outils'
fil([(46, -80, 1.4), (76, -84, 1.4)], 1.4, 'acier', 5)
for p, a in (((43.6, -79.7, 1.4), 2.9), ((78.6, -84.4, 1.4), -.2)):
    anneau(Matrix.Translation((p[0], p[1], 1.4)), 1.9, 3.8, -1.4, 1.2, 'acier', 6)
fil([(56, -81.3, 2.3), (68, -82.9, 2.3)], .7, 'acier_poli', 3)
for x, y in ((86, -74), (91, -81)):
    anneau(Matrix.Translation((x, y, 0)), .8, 2.0, 0, 1.6, 'laiton_mat', 6)

# ---------------- montage des pièces
NOMS = []
for (n, mat), (P, F, _) in LOTS.items():
    o = maillage(f'{n}_{mat}', P, F, mat, lisse=47.); NOMS.append(o.name)
    if n in PIV: attacher(o, PIV[n])
    o['suie'] = .1 if mat == 'toile' else .25 if n == 'ressort' else .5 if n in ('chassis', 'capot') else .35; o['huile'] = .35 if mat in ('fer_noir', 'fonte', 'acier') else .1

# ancres de prise par lot, interaction, poste
for n, p, d in (('roue', (8, -54, 6), (0, -1, .5)), ('ressort', (105, -63, 62), (0, -1, 0)), ('capot', (-30, -70, 52), (0, -1, .2)),
                ('moyeu', (-18, -76, 17), (0, 0, 1)), ('siege', (-86, -84, 18), (0, -1, .3)), ('tete', (-156, -76, 28), (0, -1, 0))):
    ancre('prise', p, d, parent=PIV[n], lot=n)
ancre('interaction', (12, -46, 66), (0, -1, 0), action='demonter')
ancre('poste', (44, -105, 0), (-.3, 1, 0), metier='demonteur')
for c, d in (((-8, 0, 40), (190, 68, 80)), ((135, 0, 40), (66, 66, 30)), ((105, -52, 61), (118, 16, 122)), ((-30, -52, 40), (56, 24, 80)),
             ((-86, -70, 18), (56, 34, 36)), ((-156, -63, 24), (46, 30, 48)), ((-18, -74, 9), (46, 24, 18)), ((38, 74, 15), (66, 30, 30)), ((160, 14, 105), (10, 10, 122))):
    boite_col(c, d)
# seuls les lots posés à part sur le quai échappent au contrôle de contact : ils reposent au sol, loin du châssis
tol = tuple(x for x in NOMS if x.split('_')[0] in ('tete', 'siege', 'moyeu', 'bonbonne', 'outils')) + ('tete_texte', 'capot_texte', 'ressort_texte', 'siege_texte', 'bonbonne_texte', 'moyeu_texte', 'moyeu_texte.001', 'chassis_texte')     # et les poinçons, posés à fleur
exporter(dict(titre='Carcasse de rouleur', resume='Un fiacre à ressort mort, démonté sur le quai : la lame déroulée, les pièces pesées alignées au sol.',
              fiche='docs/ville/chantiers/fosse-aux-ferrailles.md', lots=['roue', 'ressort', 'capot', 'moyeu', 'siege', 'tete']), taille=(360, 180, 170), tolerer=tol)
