# La Plaque sans visage (CRO-MOULE-01) sur son chevalet.
# Plaque-modèle de bronze 30 x 38 x 4, Ancien du Moule Long-Col, rapportée de la Grande Casse par un ferrailleur.
# Énergie : le bras du fidèle (manivelle) ; l'huile de la lampe basse. Transformation : pignon de 14 dents sur roue de 48,
# cliquet de retenue. Mouvement : la plaque se couche à plat sous le compas de retrait, puis se relève.
# Chaleur perdue : la cheminée de la lampe et ses évents. Entretien : graisseurs des tourillons, bouchon d'huile,
# garnitures d'amiante des griffes, jambe arrière cassée et éclissée.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
import meca
from mathutils.geometry import tessellate_polygon
demarrer('plaque_sans_visage', 'objet')
def arrondir(P, b=0.0): return P      # petites pièces : arêtes vives, le budget va à la sculpture et aux dents

ZC = 115.0      # centre de la plaque et axe de bascule
Y0 = -0.6       # fond de la face ; le dos est à y = +2
YB = 2.0
AXE = V3((0, 3.0, ZC))

_plaque = plaque
def plaque(nom, C, ep, Mx, mat, biseau=0.0): return _plaque(nom, C, ep, Mx, mat, 0.0)
_boite = boite
def boite(nom, c, d, mat, biseau=.1, Mx=None):          # petites cales à 12 triangles, chanfrein gardé aux grandes
    if max(d) > 12: return _boite(nom, c, d, mat, biseau, Mx=Mx)
    h = V3(d)/2; V = [V3((i*h.x, j*h.y, k*h.z)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = maillage(nom, V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=20)
    o.matrix_world = (Mx if Mx is not None else Matrix.Identity(4))@Matrix.Translation(V3(c)); return o
def vis(p, n, r=.5, mat='acier'):      # tête carrée chanfreinée, 14 triangles
    return tour('Vis', [(r*1.25, -.1), (r*1.05, r*.7), (0.01, r*.8)], repere(p, n, .5), mat, n=4)
def roue_vive(nom, m, z, ep, Mx, mat, trou, bras=0, moyeu=None):
    """roue à développante de l'atelier, sans chanfrein (moitié moins de triangles), inscrite au registre des engrenages"""
    C = meca._developpante(m, z, trou=trou, bras=bras, moyeu=moyeu); n = sum(len(c) for c in C)
    P = [V3((p[0], p[1], 0)) for c in C for p in c]; T = tessellate_polygon([[V3((p[0], p[1], 0)) for p in c] for c in C])
    V = [p+V3((0, 0, ep/2)) for p in P]+[p-V3((0, 0, ep/2)) for p in P]; F = []
    for a, b, c in T:
        if (P[b]-P[a]).cross(P[c]-P[a]).z < 0: b, c = c, b
        F += [(a, b, c), (n+a, n+c, n+b)]
    k = 0
    for i, c in enumerate(C):
        aire = sum(c[j][0]*c[(j+1) % len(c)][1]-c[(j+1) % len(c)][0]*c[j][1] for j in range(len(c)))
        for j in range(len(c)):
            a, b = k+j, k+(j+1) % len(c)
            if (aire > 0) != (i == 0): a, b = b, a
            F.append((a, n+a, n+b, b))
        k += len(c)
    o = maillage(nom, V, F, mat, lisse=25); o.matrix_world = Mx; meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0.0, M=Mx.copy())); return o
def tige(nom, P, r, mat, n=6, bouts=True): return tuyau(nom, [V3(p) for p in P], r, mat, lisse=False, n=n, bouts=bouts)
def tore(nom, c, axe, R_, r, mat, k=10, n=5, ry=1.0, roulis=0.0):
    F = repere(c, axe, roulis); return tige(nom, [F@V3((R_*math.cos(a), ry*R_*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, k+1)], r, mat, n, False)

# ====================================================================== la plaque : contour, relief, faces
def chaikin(P, k=2):
    for _ in range(k):
        Q = []
        for i in range(len(P)):
            a, b = np.array(P[i]), np.array(P[(i+1) % len(P)]); Q += [tuple(.75*a+.25*b), tuple(.25*a+.75*b)]
        P = Q
    return P
def reech(P, pas):
    P = [np.array(p, float) for p in P]; P.append(P[0]); d = np.r_[0, np.cumsum([np.linalg.norm(b-a) for a, b in zip(P, P[1:])])]; n = int(d[-1]/pas); t = np.arange(n)*d[-1]/n
    X = np.array(P); return np.c_[np.interp(t, d, X[:, 0]), np.interp(t, d, X[:, 1])]

# l'empreinte : tête, long col, amorce d'épaules (sens direct)
droite = [(4.2, 16.3), (7.0, 14.0), (8.3, 10.4), (8.0, 6.8), (6.4, 3.4), (4.2, 1.0), (3.5, -2.2), (3.7, -5.8), (5.2, -8.0), (8.8, -9.0), (11.2, -10.8), (11.0, -12.6), (6.0, -13.0)]
forme = [(0, 17.0)]+[(-x*(1.03 if 2 < z < 12 else 1), z) for x, z in droite]+[(0, -12.6)]+[(x, z) for x, z in droite[::-1]]
FORME = reech(chaikin(forme, 2), 1.17)
def sdist(p):
    a = FORME; b = np.roll(FORME, -1, 0); ab = b-a; t = np.clip(((p-a)*ab).sum(1)/(ab*ab).sum(1), 0, 1); d = np.linalg.norm(p-a-ab*t[:, None], axis=1).min()
    c = (a[:, 1] > p[1]) != (b[:, 1] > p[1]); x = a[:, 0]+(p[1]-a[:, 1])*ab[:, 0]/np.where(ab[:, 1] == 0, 1e-9, ab[:, 1])
    return d if (c & (p[0] < x)).sum() % 2 else -d

TROUS = [(-11.4, 3.6), (11.4, 3.6)]                      # boulons de centrage : les pointes du compas s'y posent
POINTS = [(0, -14.3), (-1.9, -17.0), (1.9, -17.0)]       # les trois points
RT, RP = .95, .95

# contour de la plaque, coins cassés, entaille du ferrailleur au bord gauche, petit éclat en bas à droite
bord = [(15, -17.6), (15, 17.6), (13.6, 19), (-13.6, 19), (-15, 17.6),
        (-15, -1.6), (-14.2, -2.3), (-12.1, -4.6), (-12.9, -4.8), (-15, -5.4), (-15, -8.2), (-14.1, -8.8), (-15, -9.4),
        (-15, -17.6), (-13.6, -19), (10.8, -19), (11.9, -18.2), (12.6, -19), (13.6, -19)]
def densifie(P, pas):
    Q = []
    for i in range(len(P)):
        a, b = np.array(P[i], float), np.array(P[(i+1) % len(P)], float); n = max(1, int(np.linalg.norm(b-a)/pas))
        Q += [tuple(a+(b-a)*k/n) for k in range(n)]
    return Q
BORD = densifie(bord, 2.6)

def bruit_(x, z): return .035*math.sin(x*1.7+z*.6)+.03*math.sin(x*.5-z*2.3)
def hauteur(x, z):
    """relief de la face, en cm, au-dessus du fond Y0"""
    d = sdist(np.array((x, z)))
    if d <= -.95: h = 0.0 if (x > 3 and z < -13) or (x > 8 and abs(z-.6) < 2) else bruit_(x, z)
    elif d <= -.3: h = -.62*lisse01(-.95, -.3, d)
    elif d <= 1.0: h = -.62+1.95*lisse01(-.3, 1.0, d)
    else:
        # le haut est effacé par les mains : la face redescend ; les épaules gardent leur bombé
        use = lisse01(-9.0, 1.0, z); h = 1.33-(.82*use)*lisse01(1.0, 2.6, d)+.12*(1-use)*lisse01(1, 3, d)
        h -= .34*math.exp(-((x+.6)/3.4)**2-((z-9.4)/4.0)**2)          # le creux des pouces
    for px, pz in POINTS:
        r = math.hypot(x-px, z-pz)
        if r < RP*1.02: h = min(h, h-(.95)*(1-lisse01(RP*.45, RP, r)))
    return h

pts, roles = [], []
def ajoute(x, z): pts.append(Vector((x, z))); return len(pts)-1
def anneau_pts(cx, cz, r, n): return [ajoute(cx+r*math.cos(a), cz+r*math.sin(a)) for a in np.linspace(0, 2*np.pi, n, endpoint=False)]
ext = [ajoute(*p) for p in BORD]
trous_i = [anneau_pts(cx, cz, RT, 12) for cx, cz in TROUS]
for cx, cz in TROUS: anneau_pts(cx, cz, RT*1.5, 14)
for cx, cz in POINTS: anneau_pts(cx, cz, RP*1.08, 10); anneau_pts(cx, cz, RP*.55, 7); ajoute(cx, cz)
def dans_plaque(x, z, m): return abs(x) < 15-m and abs(z) < 19-m and not (x < -11.3+m and -10 < z < -1)
def libre(x, z, r=1.0): return all(math.hypot(x-cx, z-cz) > RT*1.5+r for cx, cz in TROUS) and all(math.hypot(x-cx, z-cz) > RP*1.08+r for cx, cz in POINTS)
aretes = []
nF = len(FORME); tang = np.roll(FORME, -1, 0)-np.roll(FORME, 1, 0); tang /= np.linalg.norm(tang, axis=1)[:, None]; nint = np.c_[-tang[:, 1], tang[:, 0]]
if sdist(FORME[0]+nint[0]*.5) < 0: nint = -nint
for off in (-.95, -.55, -.25, .35, 1.0, 1.9):
    der = None; rang = []
    for i in range(0, nF, 1 if off < 1.5 else 2):
        p = FORME[i]+nint[i]*off
        if abs(sdist(p)-off) > .12 or not dans_plaque(p[0], p[1], .4) or not libre(p[0], p[1], .2): continue
        if der is not None and np.linalg.norm(p-der) < .5: continue
        rang.append(ajoute(*p)); der = p
    if off < 1.5:
        for i, j in zip(rang, rang[1:]+rang[:1]):
            if (pts[i]-pts[j]).length < 2.0: aretes.append((i, j))
for z in np.arange(-17.6, 18, 2.1):
    for x in np.arange(-13.6, 14, 2.1):
        x2 = x+(1.05 if int(round((z+17.6)/2.1)) % 2 else 0); d = sdist(np.array((x2, z)))
        if (d > 3.3 or (d < -1.7 and int(round(x/2.1+z/2.1)) % 2 == 0)) and dans_plaque(x2, z, .9) and libre(x2, z, .5): ajoute(x2, z)
# listel : un filet de coulée à 0,8 du bord
for p in BORD[::2]:
    q = (p[0]*(1-.8/15), p[1]*(1-.8/19))
    if dans_plaque(q[0], q[1], .5) and libre(q[0], q[1], .2): ajoute(*q)
faces_c = [ext]+[t[::-1] for t in trous_i]
res = delaunay_2d_cdt(pts, aretes, faces_c, 2, 1e-5)
V2 = [(v.x, v.y) for v in res[0]]; T2 = [f for f in res[2] if len(f) == 3]
def dans_trou(x, z): return any(math.hypot(x-cx, z-cz) < RT*.93 for cx, cz in TROUS)
H = []
for x, z in V2:
    h = hauteur(x, z)
    for cx, cz in TROUS:
        r = math.hypot(x-cx, z-cz)
        if r < RT*1.05: h -= .55
    H.append(h)

def face3(x, z, h): return V3((x, Y0-h, ZC+z))
def piece(nom, V, F, mat, lisse=40, suie=.08):
    u, inv = np.unique(np.array(F).ravel(), return_inverse=True)
    o = maillage(nom, [V[i] for i in u], inv.reshape(np.array(F).shape), mat, lisse=lisse); o['suie'] = suie; return o

plaque_p = pivot('bascule', AXE, None, x=(0, 1, 0), axe=(1, 0, 0))
with pris(plaque_p):
    Vf = [face3(x, z, h) for (x, z), h in zip(V2, H)]
    groupes = {}
    for f in T2:
        x = sum(V2[i][0] for i in f)/3; z = sum(V2[i][1] for i in f)/3; h = sum(H[i] for i in f)/3; hm = min(H[i] for i in f)
        if dans_trou(x, z): continue
        d = sdist(np.array((x, z)))
        if -.95 < d < -.25 or h < -.45: m = 'fer_noir'
        elif d > .35: m = 'laiton' if d < 1.0 else 'bronze'
        elif d > -.25: m = 'bronze'
        else: m = 'patine'
        a, b, c = f
        if (Vf[b]-Vf[a]).cross(Vf[c]-Vf[a]).y > 0: f = (a, c, b)
        groupes.setdefault(m, []).append(f)
    for m, F in groupes.items(): piece('Face_'+m, Vf, F, 'laiton_mat' if m == 'patine' else m, lisse=55, suie=.55 if m == 'patine' else (.3 if m == 'fer_noir' else 0.0))
    # chant : suit le contour, chanfrein au dos ; la coupe fraîche de l'entaille reste claire
    n = len(BORD); chants = {'bronze': ([], []), 'laiton': ([], [])}
    for i in range(n):
        a, b = BORD[i], BORD[(i+1) % n]; ha, hb = hauteur(*a), hauteur(*b)
        coupe = a[0] < -12 and b[0] < -12 and -9.5 < (a[1]+b[1])/2 < -1.5 and (a[0] > -14.9 or b[0] > -14.9)
        def r(p): return (p[0]*(1-.45/15), p[1]*(1-.45/19))
        V = [face3(a[0], a[1], ha), face3(b[0], b[1], hb), V3((b[0], YB-.45, ZC+b[1])), V3((a[0], YB-.45, ZC+a[1])), V3((r(b)[0], YB, ZC+r(b)[1])), V3((r(a)[0], YB, ZC+r(a)[1]))]
        W, G = chants['laiton' if coupe else 'bronze']; k = len(W); W += V; G += [(k, k+3, k+2, k+1), (k+3, k+5, k+4, k+2)]
    for m, (W, G) in chants.items():
        o = maillage('Chant_'+m, W, G, m, lisse=25); o['suie'] = .1
    # dos
    dos = [Vector((p[0]*(1-.45/15), p[1]*(1-.45/19))) for p in BORD]; dp = list(dos); boucles = [list(range(n))]
    for cx, cz in TROUS:
        k = len(dp); dp += [Vector((cx+RT*math.cos(a), cz+RT*math.sin(a))) for a in np.linspace(0, 2*np.pi, 12, endpoint=False)]; boucles.append(list(range(k+11, k-1, -1)))
    rd = delaunay_2d_cdt(dp, [], boucles, 2, 1e-5)
    Vd = [V3((v.x, YB, ZC+v.y)) for v in rd[0]]; Fd = []
    for f in rd[2]:
        x = sum(rd[0][i].x for i in f)/3; z = sum(rd[0][i].y for i in f)/3
        if dans_trou(x, z): continue
        a, b, c = f
        Fd.append((a, c, b) if (Vd[b]-Vd[a]).cross(Vd[c]-Vd[a]).y < 0 else (a, b, c))
    piece('Dos', Vd, Fd, 'laiton_mat', lisse=20, suie=.4)
    for cx, cz in TROUS:     # alésages noirs
        r = RT*1.012; V = []
        for a in np.linspace(0, 2*np.pi, 12, endpoint=False):
            x, z = cx+r*math.cos(a), cz+r*math.sin(a); V += [face3(x, z, hauteur(x, z)-.5), V3((x, YB+.03, ZC+z))]
        maillage('Alesage', V, [(2*k, 2*k+1, (2*k+3) % 24, (2*k+2) % 24) for k in range(12)], 'trou')
    # gravures : le lot du ferrailleur (frappé de travers) et le verdict du fondeur des Presses
    def frappe(t, x, z, h, ang=0.0):
        Mx = base3(face3(x, z, hauteur(x, z)+.02), (math.cos(ang), 0, math.sin(ang)), (0, -1, 0))
        o = texte(t, Mx, h, mat='encre'); o.data.resolution_u = 1
    frappe('CASSE 212', 8.6, -15.4, 1.45, .07)
    frappe('- 4 %', 11.3, .6, 1.5, -.04)

    # ---------------- le berceau : montant, traverse-tourillon, trois griffes de bronze garnies d'amiante
    boite('Montant', (0, 2.9, 115.6), (3.2, 2.0, 40.4), 'fonte', .35)
    boite('Traverse_bas', (0, 2.7, 98.2), (21, 1.8, 2.4), 'fonte', .3)
    barre('Tourillon', (-19.9, 3, ZC), (21.6, 3, ZC), 1.05, 'acier', 0, n=8)
    for s in (-1, 1): boite('Patte', (s*13.2, 2.8, ZC), (4.4, 2.0, 3.2), 'fonte', .4); vis((s*13.6, 3.8, ZC), UY, .55)
    def griffe(x, z, s, mat='bronze'):
        # profil (y, dz) : dos, passage sous la tranche, bec rabattu sur le listel ; s = +1 en bas, -1 en haut
        prof = [(3.4, -1.7), (3.4, 1.8), (2.0, 1.8), (2.0, -.12), (-.75, -.12), (-.75, 2.1), (-1.25, 2.5), (-1.95, 2.0), (-1.95, -.7), (-1.0, -1.7)]
        P = [(a, s*b) for a, b in prof]
        if s < 0: P = P[::-1]
        plaque('Griffe', [P], 3.2, base3((x, 0, z), UY, UX), mat, .18)
        boite('Amiante', (x, .5, z+s*.02), (2.9, 3.0, .34), 'toile', .1)
        boite('Amiante_bec', (x, -.78, z+s*1.0), (2.9, .36, 2.0), 'toile', .1)
    griffe(-9, 96.1, 1); griffe(9, 96.1, 1); griffe(0, 133.9, -1)
    for x in (-9, 9): vis((x, 3.35, 97.4), UY, .5)
    vis((0, 3.9, 132.6), UY, .55, mat='laiton')
    # anneau de levage pour le palan de la fosse
    barre('Queue_anneau', (0, 2.9, 135.4), (0, 2.9, 137), .75, 'acier', .1, n=8)
    tour('Ecrou_anneau', [(0.01, 0), (1.35, 0), (1.35, .7), (0.01, .7)], repere((0, 2.9, 135.6), UZ), 'acier', n=6)
    tore('Anneau_levage', (0, 2.9, 138.6), UY, 1.75, .5, 'acier', 10, 5)
    # roue de bascule, clavetée sur le tourillon
    A = base3((19.6, 3, ZC), (0, 1, 0), (1, 0, 0))
    roue_vive('Roue_bascule', .4, 30, .9, A, 'laiton', 1.05, 5, 1.9)
    tour('Ecrou_roue', [(0.01, 0), (1.5, 0), (1.5, .8), (.7, 1.0), (0.01, 1.0)], repere((20.0, 3, ZC), UX), 'acier', n=6)

chaine_p = pivot('chainette', (-1.75, 2.9, 138.6), plaque_p, x=(0, 1, 0), axe=(1, 0, 0))
with pris(chaine_p):
    trace = [(-1.75, 3.3, 137.8), (-1.85, 4.1, 136.2), (-1.9, 4.5, 134.4), (-1.9, 4.5, 132.56), (-1.9, 4.5, 130.72), (-1.9, 4.5, 128.88), (-1.9, 4.5, 127.04)]
    for i, p in enumerate(trace):
        u = UX if i % 2 else UY
        tige('Maillon', [V3(p)+u*(.6*math.cos(a))+UZ*(1.12*math.sin(a)) for a in np.linspace(0, 2*np.pi, 7)+np.pi/6], .2, 'acier', 3, False)
    tige('Crochet', [(-1.9, 4.5, 126.4), (-1.9, 4.5, 124.3), (-1.9, 5.0, 123.2), (-1.9, 5.9, 123.3), (-1.9, 6.3, 124.5)], .34, 'acier', 6)

# ====================================================================== le chevalet de fonte : trois jambes, colonne, fourche
NOEUD = V3((0, 3.0, 40))
def jambe(pied, mat='fonte'):
    p = V3(pied); d = p-V3((0, 3, 0)); d.z = 0; d.normalize()
    P = [V3((0, 3, 46))+d*1.5, V3((0, 3, 33))+d*7, p+UZ*13-d*3.5, p+UZ*3.2]
    balayage('Jambe', lissage(P, 7), [(-1.7, -1.2), (1.7, -1.2), (.7, 1.5), (-.7, 1.5)], mat, haut=d)
    tour('Patin', [(0.01, 0), (4.0, 0), (4.0, 1.1), (1.6, 4.6)], repere(p, UZ), 'fonte', n=8)
    vis(p+d*2.9+UZ*2.65, UZ, .55)
    return P
jambe((-21, -12, 0)); jambe((21, -12, 0)); R_ = jambe((0, 29, 0))
# éclisse sur la jambe arrière, cassée puis reprise : deux plats et quatre boulons
a, b = R_[1].lerp(R_[2], .25), R_[1].lerp(R_[2], .75); ax = (b-a).normalized(); c = (a+b)/2
Me = base3(c, UX, ax)
for s in (-1, 1):
    boite('Eclisse', (s*1.65, 0, 0), (.7, 2.6, (b-a).length), 'tole_rouillee', .15, Mx=Me)
    for k in (-.34, -.12, .14, .36): vis(Me@V3((s*2.0, 0, k*(b-a).length)), Me.to_3x3()@V3((s, 0, 0)), .5, mat='acier' if k < 0 else 'laiton_mat')
tour('Colonne', arrondir([(0, 31), (2.4, 31), (2.4, 34), (4.6, 36), (4.6, 46), (3.2, 48), (2.7, 52), (2.3, 74), (2.9, 76), (2.3, 78), (2.3, 86), (3.8, 88), (3.8, 92), (0, 92)], .35), repere((0, 3, 0), UZ), 'fonte', n=8)
boite('Sommier', (0, 3, 92.3), (37, 4.2, 3.0), 'fonte', .8)
for s in (-1, 1):
    plaque('Gousset', [[(2.4, 82), (15.5, 91.2), (2.4, 91.2)] if s > 0 else [(-15.5, 91.2), (-2.4, 82), (-2.4, 91.2)], [(3.8, 85), (3.8, 89.5), (10.2, 89.5)] if s > 0 else [(-10.2, 89.5), (-3.8, 89.5), (-3.8, 85)]], 1.0, base3((0, 3, 0), UX, -UY), 'fonte', .15)
    x = s*17.4
    plaque('Fourche', [[(-2.6, 92), (2.6, 92), (1.7, ZC-1), (2.1, ZC+.6), (1.2, ZC+2.2), (-1.2, ZC+2.2), (-2.1, ZC+.6), (-1.7, ZC-1)], [(-.6, 97), (.6, 97), (.45, 104), (-.45, 104)]], 2.0, base3((x, 3, 0), UY, UX), 'fonte', .3)
    tour('Palier', arrondir([(1.05, -1.3), (2.1, -1.3), (2.1, 1.3), (1.05, 1.3)], .2), repere((x, 3, ZC), UX), 'bronze', n=10)
    if s < 0: barre('Graisseur', (x, 3, ZC+1.9), (x, 3, ZC+3.1), .35, 'laiton', 0, n=6); barre('Capuchon', (x, 3, ZC+2.9), (x, 3, ZC+3.3), .55, 'laiton', 0, n=6)
    for dy in (-1.3, 1.3): vis((x+s*1.0, 3+dy, 93.4), UX*s, .45)
# serrage à gauche : écrou à oreilles sur le bout du tourillon
tour('Moleté', arrondir([(0, 0), (2.2, 0), (2.2, 1.4), (1.0, 1.9), (0, 1.9)], .2), repere((-18.7, 3, ZC), -UX), 'laiton', n=14, mod=lambda a, k: .16*(np.cos(a*7) > 0)*((k > 1) & (k < 5)))

# pignon de manœuvre, manivelle et cliquet
Mp, ph = engrener(base3((19.6, 3, ZC), (0, 1, 0), (1, 0, 0)), .4, 30, 12, math.radians(-90))
ZP = Mp.translation.z
pignon_p = pivot('manivelle', (19.6, 3, ZP), None, x=(0, 1, 0), axe=(1, 0, 0))
barre('Axe_pignon', (16.6, 3, ZP), (21.2, 3, ZP), .5, 'acier', .08, n=8)
tour('Bossage', arrondir([(.5, -1.1), (1.25, -1.1), (1.25, 1.1), (.5, 1.1)], .15), repere((17.6, 3, ZP), UX), 'fonte', n=10)
with pris(pignon_p):
    roue_vive('Pignon_bascule', .4, 12, 1.0, Mp, 'acier', .5)
    boite('Bras_manivelle', (21.1, 3, ZP-1.7), (.8, 1.5, 5.0), 'fer_noir', .25)
    vis((21.5, 3, ZP), UX, .55)
    barre('Poignee', (21.0, 3, ZP-3.6), (24.6, 3, ZP-3.6), .75, 'laiton', .3, n=8)
tige('Cliquet', [(19.6, 8.4, ZP-1.6), (19.6, 6.6, ZP-.3), (19.6, 5.7, ZP+.1)], .3, 'acier', 6)
barre('Axe_cliquet', (17.8, 8.4, ZP-1.6), (20.1, 8.4, ZP-1.6), .35, 'acier', .05, n=6)
boite('Patte_cliquet', (17.8, 6.4, ZP-1.6), (1.2, 4.8, 1.6), 'fonte', .3)

# ====================================================================== à gauche : la lampe basse, à ras du métal
LX, LY = -24.0, -6.5
tige('Bras_lampe', [(-2, 2, 86), (-10, 0, 86.5), (-19, -5, 90), (LX, LY, 95), (LX, LY, 98)], .85, 'fer_noir', 8)
tour('Bague_lampe', arrondir([(2.2, 84.6), (3.1, 84.6), (3.1, 87.4), (2.2, 87.4)], .2), repere((0, 3, 0), UZ), 'fer_noir', n=8); vis((0, -.1, 86), -UY, .5, mat='laiton')
_av = set(bpy.data.objects)
F = repere((LX, LY, 0), UZ)
tour('Coupelle_lampe', arrondir([(0, 97.4), (2.0, 97.4), (4.9, 98.4), (4.9, 99.0), (0, 98.8)], .15), F, 'fer_noir', n=10)
tour('Reservoir', arrondir([(0, 98.7), (3.4, 98.7), (4.3, 100.0), (4.3, 101.4), (2.9, 102.8), (1.5, 103.1), (1.5, 104.0), (0, 104.0)], .25), F, 'laiton', n=10)
tour('Bouchon_huile', [(0.01, .9), (.6, .9), (.6, 0)], repere((LX-2.6, LY-1.0, 102.0), (-.5, -.2, 1)), 'laiton_mat', n=6)
tour('Galerie', arrondir([(1.3, 103.8), (2.5, 104.2), (2.5, 105.2), (2.1, 105.2)], .12), F, 'laiton_mat', n=10)
tour('Meche', [(.75, 103.9), (.7, 105.4), (0.01, 105.5)], F, 'toile', n=6)
tour('Flamme', [(0.01, 105.3), (.75, 106.1), (.55, 107.2), (0.01, 108.6)], F, 'lampe', n=8)
tour('Verre_lampe', [(2.15, 105.0), (2.6, 106.6), (1.65, 109.4), (1.6, 112.2)], F, 'verre', n=14)
for k, a in enumerate((2.4, -2.1, .3)):
    q = lambda r, z: (LX+r*math.cos(a), LY+r*math.sin(a), z)
    tige('Montant_verre', [q(2.4, 104.8), q(2.9, 107), q(1.95, 112.0)], .16, 'laiton_mat', 4)
tour('Chapeau', arrondir([(1.5, 111.8), (2.3, 112.0), (2.3, 112.6), (1.2, 113.6)], .1), F, 'laiton_mat', n=10); tour('Event', [(1.25, 113.5), (0.01, 113.5)], F, 'trou', n=14)
tour('Calotte', [(1.9, 114.2), (1.0, 115.0), (0.01, 115.1)], F, 'laiton_mat', n=12); tour('Calotte_dessous', [(0.01, 114.3), (1.9, 114.2)], F, 'trou', n=12)
for a in (0, 2.1, 4.2): tige('Patte_calotte', [(LX+1.6*math.cos(a), LY+1.6*math.sin(a), 112.6), (LX+1.6*math.cos(a), LY+1.6*math.sin(a), 114.35)], .15, 'laiton_mat', 4)
# écran : la flamme ne regarde que la plaque, pas le fidèle
V, Fq = [], []
for i, a in enumerate(np.linspace(math.radians(140), math.radians(290), 9)):
    for r in (3.55, 3.75):
        for z in (103.6, 111.4): V.append((LX+r*math.cos(a), LY+r*math.sin(a), z))
for i in range(8):
    k = i*4; Fq += [(k, k+4, k+5, k+1), (k+2, k+3, k+7, k+6), (k+1, k+5, k+7, k+3), (k, k+2, k+6, k+4)]
Fq += [(0, 1, 3, 2), (32, 34, 35, 33)]
maillage('Ecran', V, Fq, 'tole', lisse=30)
for a in (math.radians(170), math.radians(260)):
    tige('Patte_ecran', [(LX+2.2*math.cos(a), LY+2.2*math.sin(a), 102.9), (LX+3.65*math.cos(a), LY+3.65*math.sin(a), 104.0)], .3, 'fer_noir', 4)
    rivets([V3((LX+3.75*math.cos(a), LY+3.75*math.sin(a), 104.4))], [V3((math.cos(a), math.sin(a), 0))], .35)
# lampe grandie d'un quart autour de l'assise de sa coupelle
_S = Matrix.Translation((LX, LY, 97.4))@Matrix.Scale(1.3, 4)@Matrix.Translation((-LX, -LY, -97.4))
bpy.context.view_layer.update()
for o in set(bpy.data.objects)-_av: o.matrix_world = _S@o.matrix_world
lampe((LX+1.6, LY, 109.6), 25.0, (1.0, 0.6, 0.24), 3.0, ombre=True, groupe='logis')
vapeur((LX, LY, 120.6), genre='chaleur', debit=.2, taille=.03, vitesse=.3)

# ====================================================================== à droite : la coupelle et la carotte limée
CX, CY = 23.0, -8.0
tige('Bras_coupelle', [(2, 2, 81), (10, -1, 82), (18, -6, 88), (CX, CY, 93), (CX, CY, 96.2)], .85, 'fer_noir', 8)
tour('Bague_coupelle', arrondir([(2.2, 79.8), (3.1, 79.8), (3.1, 82.4), (2.2, 82.4)], .2), repere((0, 3, 0), UZ), 'fer_noir', n=8); vis((0, -.1, 81), -UY, .5)
G_ = repere((CX, CY, 0), UZ)
tour('Coupelle', arrondir([(0, 95.8), (2.2, 95.8), (5.0, 97.0), (5.6, 98.6), (5.0, 98.8), (4.5, 97.6), (0, 96.9)], .18), G_, 'laiton', n=10)
# la carotte : un jet scié, conique, dont le bout est limé en biais à la taille d'un ongle
a, b = V3((CX-3.0, CY+1.0, 98.0)), V3((CX+2.6, CY-1.2, 98.1)); d = (b-a).normalized()
tour('Carotte', arrondir([(0, 0), (1.35, 0), (1.55, .6), (1.1, 4.6), (.95, 5.6), (0, 5.6)], .15), repere(a, d), 'bronze', n=10)
tour('Trait_scie', [(0.01, -.03), (1.25, -.03)], repere(a, d), 'laiton', n=10)
boite('Ongle', (0, 0, 0), (1.5, 1.15, .16), 'laiton', .05, Mx=base3(a+d*4.6+UZ*1.05, d, (.12, 0, 1)))
# la limaille : un petit tas sous le bout limé, des copeaux pris dedans
tour('Limaille', [(1.7, 96.7), (1.0, 97.45), (0.01, 97.8)], repere((CX+1.9, CY-1.3, 0), UZ), 'laiton', n=9, mod=lambda a, k: .3*np.sin(a*4+1)*(k == 0))

# ====================================================================== le compas de retrait, pendu à son clou
tige('Clou', [(1.8, 1.2, 75), (4.6, -1.6, 74.6), (4.9, -2.4, 75.8)], .38, 'fer_noir', 6)
O = V3((4.6, -1.9, 72.6))
tore('Boucle_compas', O+V3((0, 0, 1.9)), UY, 1.1, .24, 'bronze', 10, 4)
for s, ang in ((-1, -10.0), (1, 9.0)):
    t = math.radians(ang); d = V3((math.sin(t), 0, -math.cos(t))); n_ = V3((math.cos(t), 0, math.sin(t))); q = O+V3((0, s*.22, 0))
    plaque('Branche', [[(-.75, .6), (.75, .6), (.5, -16), (.05, -20.5), (-.45, -16)]], .34, base3(q, n_, -UY), 'bronze', .08)
    tige('Pointe', [q+d*19.6, q+d*23.4], .2, 'acier', 4)
tour('Rivet_compas', [(0.01, .55), (.8, .4), (.8, -.4), (0.01, -.55)], repere(O, -UY), 'laiton', n=8)
arc = [O+V3((9.6*math.sin(t), -.46, -9.6*math.cos(t))) for t in np.linspace(math.radians(-15), math.radians(14), 9)]
balayage('Secteur', arc, [(-.75, -.14), (.75, -.14), (.75, .14), (-.75, .14)], 'laiton', haut=-UY)
for i, t in enumerate(np.linspace(math.radians(-13), math.radians(12), 9)):
    d = V3((math.sin(t), 0, -math.cos(t))); w = V3((math.cos(t), 0, math.sin(t)))*.08; L = 1.0 if i % 4 == 0 else .6
    q4 = [d*8.85-w, d*8.85+w, d*(8.85+L)+w, d*(8.85+L)-w]
    maillage('Cran', [O+v+V3((0, y, 0)) for y in (-.61, -.55) for v in q4], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'encre')

# ====================================================================== jeu
ancre('interaction', (0, -2.4, 122), (0, -1, 0), action='toucher', parent=plaque_p)
for x, y in ((-48, -52), (0, -66), (48, -52)): ancre('assise', (x, y, 0), V3((-x, -y, 0)).normalized())
ancre('accroche', (0, 2.9, 140.3), (0, 0, 1), sorte='palan', parent=plaque_p)

def pose(t):
    # la coucher : départ lourd, arrivée amortie, temps de mesure, puis relevage cran par cran
    if t < .35: k = lisse01(0, .35, t)
    elif t < .65: k = 1.0
    else: k = 1-lisse01(.65, 1.0, t)
    a = -90*float(k)
    tourner(plaque_p, z=a); tourner(chaine_p, z=-a); tourner(pignon_p, z=-a*2.5)
cycle('repos', .1, lambda t: None)
cycle('travail', 7.0, pose)

exporter(dict(titre='La Plaque sans visage', resume='une plaque-modèle polie par les mains, que le culte du Premier Moule couche sous le compas pour compter ses générations',
              fiche='docs/croyances/culte-du-premier-moule.md'), taille=(0, 0, 140))
