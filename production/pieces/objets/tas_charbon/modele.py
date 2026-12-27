"""Tas de houille au pied d'un mur, derrière sa tôle de retenue. 260 x 180 x 90 cm.
La tôle garde la brique, porte la toise à seaux et le curseur plombé du dernier relevé : le charbon est plus bas que le curseur.
Une pelletée est entamée : la saignée montre des cassures fraîches, la pelle y reste plantée, manche poli en deux places.
Énergie : la houille elle-même. Transformation : au foyer, ailleurs. Mouvement : la pelle. Chaleur perdue : aucune, le tas est
froid et humide à gauche. Entretien : le soutier repousse les blocs, recolle le compte, rapièce la tôle que les blocs crèvent."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import bmesh
demarrer('tas_charbon', 'objet')
rg = np.random.default_rng(1417)
U = lambda a, b: float(rg.uniform(a, b))

# ---------------------------------------------------------------- relief du tas
BX = 40.                                                       # axe de la saignée
PICS = ((-54., 58., 85., .80), (28., 48., 54., .95), (-66., 10., 34., 1.0))   # x, y, hauteur, étirement en x
def pente(x, y):
    h = max(H-.64*math.hypot((x-px)/ax, y-py) for px, py, H, ax in PICS)
    h += 5.0*math.sin(x*.071+1.3)*math.sin(y*.093+.4)+2.6*math.sin(x*.19+y*.11)+1.6*math.sin(y*.27-x*.13+2.)
    # le pied du tas ondule : des coulées et des rentrées, jamais un bord tiré au cordeau
    return min(h, (x+117+7*math.sin(y*.11+2.)+4*math.sin(y*.29))*.95, (106-x+6*math.sin(y*.13)+3*math.sin(y*.37+1.))*.85, (y+55+11*math.sin(x*.064+2.4)+6*math.sin(x*.17))*.9)
def saignee(x, y):
    """plancher de la pelletée : plat devant, taillé raide au fond et sur les bords"""
    return 3.5+max(0., y-6)*1.55+max(0., abs(x-BX-(y-6)*.08)-20)*1.5
def haut(x, y):
    h = pente(x, y)
    if y < 40: h = min(h, saignee(x, y))
    if x > -4: h = min(h, 43.+max(0., 64-y)*.6)          # le soutier dégage le pied de la plaque et de la toise
    return max(0., h)
def fraiche(x, y): return y < 40 and pente(x, y) > saignee(x, y)+2 and y > -6

# ---------------------------------------------------------------- morceaux : polyèdres cassés, facettes franches
LOTS = {}
def verser(mat, V, F):
    L = LOTS.setdefault(mat, [[], [], 0]); L[0].extend(V); L[1].extend([[i+L[2] for i in f] for f in F]); L[2] += len(V)
def gabarit(pts):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; r = bmesh.ops.convex_hull(bm, input=vs)
    bmesh.ops.delete(bm, geom=[v for v in vs if not v.link_faces], context='VERTS'); bm.normal_update(); bm.verts.index_update()
    V = [np.array(v.co) for v in bm.verts]; F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
    c = sum(V)/len(V)
    for f in F:
        n = np.cross(V[f[1]]-V[f[0]], V[f[2]]-V[f[0]])
        if n@(V[f[0]]-c) < 0: f.reverse()
    return np.array(V), F
def boitu(n_sup):
    """bloc de clivage : la houille casse en pavés de travers, à coins sautés, jamais en pointes"""
    P = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): P.append((sx*U(.74, 1.04), sy*U(.66, .94), sz*U(.56, .8)))
    for _ in range(n_sup):                       # un coin sauté : le sommet devient une facette
        k = int(rg.integers(8)); c = np.array(P[k]); P[k] = tuple(c*np.array((U(.3, .55), 1, 1))); P.append(tuple(c*np.array((1, U(.3, .55), 1)))); P.append(tuple(c*np.array((1, 1, U(.2, .5)))))
    return gabarit(P)
def coin(): 
    """petit éclat en biseau : un prisme de travers"""
    P = [(sx*U(.75, 1.1), y, z) for sx in (-1, 1) for y, z in ((U(-.9, -.6), U(-.55, -.4)), (U(.6, .9), U(-.55, -.4)), (U(-.4, .4), U(.45, .8)))]
    return gabarit(P)
GROS = [boitu(1+k % 2) for k in range(7)]; MOYENS = [boitu(int(k % 3 == 0)) for k in range(9)]+[coin() for _ in range(2)]
PETITS = [coin() for _ in range(6)]
MIETTE = [gabarit([(1, 0, 0), (-.6, .8, 0), (-.5, -.8, 0), (U(-.2, .2), U(-.2, .2), U(.6, 1.0))]) for _ in range(3)]
def morceau(gab, p, r, n=UZ, brillant=.02, tilt=.6):
    V, F = gab[int(rg.integers(len(gab)))]
    n = (V3(n)+V3((U(-tilt, tilt), U(-tilt, tilt), U(-tilt, tilt)))).normalized()
    M = np.array(repere(p, n, U(0, 6.28)))
    S_ = np.array(((1., U(-.28, .28), U(-.2, .2)), (0., 1., U(-.2, .2)), (0., 0., 1.)))     # clivage oblique : aucun cube d'équerre
    Q = V@S_.T*np.array((r*U(.9, 1.34), r*U(.72, 1.08), r*U(.55, 1.05)))@M[:3,:3].T+M[:3,3]
    Q[:,2] = np.maximum(Q[:,2], 0.); Q[:,1] = np.minimum(Q[:,1], 87.6)
    lisse = [f for f in F if rg.random() < brillant]; mate = [f for f in F if f not in lisse]
    for mat, G in (('charbon', mate), ('fer_noir', lisse)):
        if G:
            u = sorted({i for f in G for i in f}); m = {v: j for j, v in enumerate(u)}
            verser(mat, list(Q[u]), [[m[i] for i in f] for f in G])

BOUT = V3((BX-24., 2., 8.)); D = V3((.69, -.24, .645)).normalized()
P = base3(BOUT, D, V3((-.45, -.65, .6)))    # la pelle. X : depuis le tranchant ; Z : face de la lame, vers la rue
PI = P.inverted()
def degage(x, y, z, r):
    q = PI@V3((x, y, z)); return not (5-r*.5 < q.x < 42+r*.5 and abs(q.y) < 16+r*.5 and -1-r*.4 < q.z < 45)
# nappe de fond (ce que les blocs laissent voir entre eux)
def nappe():
    xs = np.linspace(-124, 108, 21); ys = np.linspace(-68, 87.5, 15); V = []; idx = {}; F = []
    PT = {}
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            jx = U(-2.6, 2.6) if 0 < i < len(xs)-1 else 0; jy = U(-2.6, 2.6) if 0 < j < len(ys)-1 else 0; jz = U(-4.5, 1.8)
            X, Y = x+jx, y+jy; h = haut(X, Y); z = h+jz if h > 4 else h
            q = PI@V3((X, Y, z))
            if -3 < q.x < 42 and abs(q.y) < 21 and q.z > -3:
                n_ = P.to_3x3()@UZ; k = P@V3((q.x, q.y, -3.)); z = max(2., min(z, k.z-((X-k.x)*n_.x+(Y-k.y)*n_.y)/n_.z))
            PT[i, j] = (X, Y, z)
    def s(i, j):
        if (i, j) not in idx: idx[i, j] = len(V); x, y, z = PT[i, j]; V.append((x, y, max(0., z-1.2) if z > .5 else .1))
        return idx[i, j]
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            q = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]
            if max(PT[k][2] for k in q) > 1.5: F.append([s(*k) for k in q])
    maillage('Fond_houille', V, F, 'charbon', lisse=1.)['suie'] = 1.
nappe()

def normale(x, y):
    d = 4.; return V3((-(haut(x+d, y)-haut(x-d, y))/(2*d), -(haut(x, y+d)-haut(x, y-d))/(2*d), 1)).normalized()
def semer(n, rmin, rmax, gab, ok, ecart, brillant, leve=.28):
    poses = []; essais = 0
    while len(poses) < n and essais < n*60:
        essais += 1; x, y = U(-122, 108), U(-68, 87); h = haut(x, y)
        if h < 2.5 or not ok(x, y, h): continue
        r = U(rmin, rmax)
        if y > 86-r*.8: y = 86-r*.8; h = haut(x, y)
        if any((x-a)**2+(y-b)**2 < (ecart*(r+c))**2 for a, b, c in poses): continue
        if not degage(x, y, h+r*leve, r): continue
        if x > -4 and y > 56 and h+r*(leve+.85) > 57: continue
        poses.append((x, y, r)); b = brillant
        if fraiche(x, y): b = .07                      # cassures fraîches de la saignée
        elif x < -70: b = .05                           # flanc humide
        morceau(gab, (x, y, h+r*leve), r, normale(x, y), b)
    return poses
# les gros ont roulé au pied, les moyens couvrent, le menu reste en haut
semer(22, 9., 13.5, GROS, lambda x, y, h: h < 22 and not (abs(x-BX) < 30 and y < 8), .82, .02, .34)
semer(8, 8., 10.5, GROS, lambda x, y, h: 22 < h < 55 and not fraiche(x, y), 1.1, .02, .1)
semer(116, 6., 9.4, MOYENS, lambda x, y, h: not (abs(x-BX) < 22 and y < 14), .66, .03)
semer(82, 3.8, 5.8, PETITS, lambda x, y, h: not (abs(x-BX) < 19 and y < 8), .52, .04, .6)
semer(26, 3.2, 5.4, MOYENS, lambda x, y, h: fraiche(x, y) and not (abs(x-BX+4) < 13 and y < 14), .55, .05, .25)
semer(14, 4.5, 6.5, MOYENS, lambda x, y, h: h > 50 and y < 68, .62, .03, .45)      # la crête, que la nappe ne montre pas lisse
# blocs chus de la saignée, devant la pelle, et trois échappés loin du tas
for x, y, r in ((BX-27, -38, 7.4), (BX+27, -30, 6.2), (BX+31, -50, 4.3), (BX-19, -55, 3.4), (-96, -48, 8.2), (-24, -62, 5.6), (96, -20, 6.8), (112, 30, 5.0)):
    morceau(GROS if r > 7 else MOYENS, (x, y, r*.55), r, UZ, .04, .25)

# ---------------------------------------------------------------- tôle de retenue contre le mur, fers plats derrière
def rivet(p, n, r=1.25, mat='fer_noir'):
    M = repere(p, n); a = np.linspace(0, 2*np.pi, 6, endpoint=False)+U(0, 1)
    verser(mat, [np.array(M@V3((r*math.cos(t), r*math.sin(t), -.1))) for t in a]+[np.array(M@V3((0, 0, r*.6)))], [[i, (i+1) % 6, 6] for i in range(6)])
def boulon(p, n, r, mat='acier', fendu=False):
    """tête carrée ou fendue, à l'économie"""
    M = repere(p, n, U(0, 1.5))
    verser(mat, [np.array(M@V3((x*r*k, y*r*k, z*r))) for k, z in ((1.25, -.2), (.9, .75)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))], [[k, (k+1) % 4, 4+(k+1) % 4, 4+k] for k in range(4)]+[[4, 5, 6, 7]])
    if fendu: verser('trou', [np.array(M@V3((x*r*.85, y*r*.16, r*(.77-.08*y)))) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[0, 1, 2, 3]])
def pave(nom, x0, x1, y0, y1, z0, z1, mat, b=.3): return boite(nom, ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (x1-x0, y1-y0, z1-z0), mat, b)
# feuille d'origine (rouillée) et feuille remplacée (tôle grise), à clin ; la seconde est plus basse
pave('Tole_gauche', -129, 8, 87.2, 88.4, .2, 71.5, 'tole_rouillee')
pave('Tole_droite', 4, 129, 86.6, 87.5, .2, 79., 'tole')
for x0, x1, y, z in ((-129, 8, 87.8, 71.5), (4, 129, 87.0, 79.)):
    tuyau('Ourlet', [(x0, y, z), (x1, y, z)], 1.5, 'fer_noir', lisse=False, n=6)
for x, z1 in ((-126.5, 80.), (-63., 75.), (6., 83.), (68., 82.), (126.5, 90.)):
    pave('Montant', x-3.2, x+3.2, 88., 90., 0, z1, 'fer_noir', .35)
    f = 86.55 if x > 6 else 87.15
    for z in (10, 32, 54, 67):
        if not (x > 0 and x < 100 and z > 45): rivet((x, f, z), -UY)
for z in np.linspace(6, 66, 6): rivet((6, 86.6, float(z)), -UY, 1.0, 'bronze')
for x in (-126.5, 126.5):                                  # pieds : équerre boulonnée au sol
    pave('Platine', x-3.4, x+3.4, 74, 87.6, 0, 1.4, 'fer_noir', .25)
    boulon((x, 77.5, 1.4), UZ, 1.5)
    plaque('Jambette', [[(73, .8), (87, .8), (87, 24)]], .9, base3((x+(2.9 if x < 0 else -2.9), 0, 0), UY, UX), 'fer_noir', .1)

# ---------------- face de la tôle : repère u = X, v = Z, w = vers l'avant
FD = base3((0, 86.55, 0), UX, -UY); FG = base3((0, 87.15, 0), UX, -UY)
def plat(F, quads, mat, w=.2):
    for q in quads: verser(mat, [np.array(F@V3((p[0], p[1], w))) for p in q], [[0, 1, 2, 3]])
    a = quads[0][0]                                         # la peinture mord la tôle
    verser(mat, [np.array(F@V3((a[0]+u, a[1], v))) for u, v in ((0, w), (.3, w), (.15, -.3))], [[0, 1, 2]])
def _arc(g=True): return [(1.75,6),(1,6),(0,5),(0,1),(1,0),(1.75,0)] if g else [(2.25,6),(3,6),(4,5),(4,1),(3,0),(2.25,0)]
G = {
 'A': [[(0,0),(1.7,6)], [(2.3,6),(4,0)], [(1,2),(3,2)]], 'C': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1)]],
 'E': [[(0,0),(0,6)], [(0,6),(4,6)], [(0,3),(3,3)], [(0,0),(4,0)]], 'I': [[(2,0),(2,6)]], 'L': [[(0,6),(0,0),(4,0)]],
 'O': [_arc(), _arc(False)], 'P': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)]], 'R': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)], [(2,2.8),(4,0)]],
 'S': [[(4,5),(3,6),(1,6),(0,5),(0,4),(1,3),(3,3),(4,2),(4,1),(3,0),(1,0),(0,1)]], 'T': [[(0,6),(4,6)], [(2,0),(2,6)]],
 'U': [[(0,6),(0,1),(1,0),(3,0),(4,1),(4,6)]], 'V': [[(0,6),(2,0),(4,6)]], 'X': [[(0,0),(4,6)], [(0,6),(4,0)]],
 '0': [_arc(), _arc(False)], '1': [[(.8,4.6),(2.2,6),(2.2,0)]], '3': [[(0,6),(3,6),(4,5),(4,4),(3,3),(1.4,3)], [(3,3),(4,2),(4,1),(3,0),(0,0)]],
 '4': [[(3,0),(3,6),(0,1.8),(4,1.8)]], '5': [[(4,6),(0,6),(0,3.4),(3,3.4),(4,2.4),(4,1),(3,0),(0,0)]], '7': [[(0,6),(4,6),(1.4,0)]],
 '8': [[(1,6),(3,6),(4,5),(4,4),(3,3),(1,3),(0,4),(0,5),(1,6)], [(1,3),(0,2),(0,1),(1,0),(3,0),(4,1),(4,2),(3,3)]],
 '9': [[(.4,0),(3,1),(4,3),(4,5),(3,6),(1,6),(0,5),(0,3.6),(1,2.6),(3.4,2.6)]], '-': [[(.6,3),(3.4,3)]],
}
G['É'] = G['E']+[[(1.4,6.8),(3,8)]]
def ruban(pts, e):
    P = [np.array(p, float) for p in pts]; A = []; B = []
    for i, p in enumerate(P):
        d0 = p-P[i-1] if i else P[1]-p; d1 = P[i+1]-p if i < len(P)-1 else d0; d0 = d0/np.linalg.norm(d0); d1 = d1/np.linalg.norm(d1); n0 = np.array([-d0[1], d0[0]]); n1 = np.array([-d1[1], d1[0]]); m = n0+n1; m = m/np.linalg.norm(m); k = e/2/max(.45, m@n1)
        A.append(p-m*k); B.append(p+m*k)
    return [(A[i], A[i+1], B[i+1], B[i]) for i in range(len(P)-1)]
def pochoir(txt, F, u, v, h, mat, w=.2, gras=.14):
    k = h/6.; av = [2.2 if c in ' ' else (2.4 if c in 'I1' else 4.) for c in txt]; total = sum(av)*k+1.6*k*(len(txt)-1); x = u-total/2; Q = []
    for c, a in zip(txt, av):
        for ligne in G.get(c, []): Q += ruban([(x+a*k/2+(p[0]-2)*k, v+(p[1]-3)*k) for p in ligne], h*gras)
        x += (a+1.6)*k
    plat(F, Q, mat, w)

# laisse du charbon : la tôle est noircie jusqu'au niveau d'avant, le tas est descendu depuis
def laisse(F, x0, x1, w, ancien):
    xs = np.linspace(x0, x1, int((x1-x0)/6.5)+1); bas = [max(1., haut(x, 82)-5) for x in xs]
    top = [min(68.5 if x < 6 else 72., max(haut(x, 82)+2.5, ancien(x))+U(-1.8, 1.8)) for x in xs]
    for i in range(len(xs)-1):
        plat(F, [[(xs[i], bas[i]), (xs[i+1], bas[i+1]), (xs[i+1], top[i+1]), (xs[i], top[i])]], 'charbon', w)
        if i % 3 == 1: plat(F, [[(xs[i]+1, top[i]-.5), (xs[i]+2.2, top[i]-.5), (xs[i]+1.9, top[i]+U(2, 5)), (xs[i]+1.4, top[i]+U(2, 5))]], 'charbon', w)
laisse(FG, -122, 4, .1, lambda x: 66.-max(0, -x-84)*.5)
laisse(FD, 9, 118, .1, lambda x: 57.-max(0, x-96)*1.1)

# toise à seaux : traits frappés tous les dix centimètres, chiffres au pochoir
for i, z in enumerate((15, 22.5, 30, 37.5, 45, 52.5, 60)):
    long_ = 9. if z in (30, 45, 60) else 4.5
    plat(FD, [[(109-long_, z-.6), (109, z-.6), (109, z+.6), (109-long_, z+.6)]], 'peinture_creme', .3)
for z, t in ((30, '40'), (45, '90'), (60, '150')): pochoir(t, FD, 91.5 if t != '150' else 89.5, z, 6.2, 'peinture_creme', .3, .17)
pochoir('SEAUX', FD, 94, 68., 4.0, 'peinture_creme', .3, .16)
# réglette, curseur de laiton resté au dernier relevé (150 seaux), vis à ailettes et plomb
pave('Reglette', 110.5, 114.5, 85.4, 86.8, 12, 69, 'acier', .2)
for z in (14.5, 66.5): boulon((112.5, 85.4, z), -UY, .9, 'fer_noir', True)
pave('Curseur', 108.8, 116.2, 83.8, 87., 57., 63.2, 'laiton', .5)
plaque('Index', [[(109.2, 58.3), (109.2, 61.7), (104.6, 60.)]], .9, base3((0, 84.6, 0), UX, -UY), 'laiton', .1)
tuyau('Vis_curseur', [(112.5, 84., 60.), (112.5, 81.2, 60.)], .7, 'laiton_mat', lisse=False, n=5)
plaque('Ailettes', [[(-3.2, -1.6), (-.7, -.8), (.7, -.8), (3.2, -1.6), (3.0, 1.6), (.6, .8), (-.6, .8), (-3.0, 1.6)]], .8, base3((112.5, 81., 60.), V3((1, 0, .25)), -UY), 'laiton_mat', .12)
tuyau('Fil_plomb', [(115.4, 83.6, 57.7), (117.8, 82.6, 54.2), (117.6, 83.2, 49.2), (114.6, 85.6, 51.7), (115.2, 84.2, 57.3)], .22, 'acier', lisse=False, n=3)
tour('Plomb', [(0, 0), (1.9, 0), (2.1, .5), (1.7, 1.1), (0, 1.1)], repere((117.6, 83.6, 48.3), -UY), 'zinc', 8)

# plaque émaillée : la règle du tas. Un coin a sauté sous un coup de pelle
PL = base3((40., 85.9, 67.), V3((1, 0, -.025)), -UY)
plaque('Plaque_email', [[(-32, -9), (32, -9), (32, 6.2), (29, 9), (-32, 9)]], 1.1, PL, 'email_blanc', .25)
pochoir('TOUTE PELLETÉE', PL, 0, 3.3, 5.0, 'encre', .62, .17)
pochoir('PORTÉE AU LIVRET', PL, -.3, -4.4, 4.1, 'encre_rouge', .62, .18)
for su, sv in ((-30.4, 6.6), (-30.4, -6.9), (30.4, -6.9), (28.6, 6.4)): boulon(PL@V3((su, sv, .55)), -UY, .95, 'laiton_mat', True)
plat(PL, [[(25.6, 9), (29, 9), (31.4, 6.7), (28.6, 7.2)], [(29.5, 8.4), (32, 6.2), (32, 3.4), (30.6, 6.0)]], 'tole_rouillee', .6)

# compte à la craie de métal sur la vieille feuille : des cinq barrés, et un onzième en trop
for g, (u0, v0) in enumerate(((-121, 54.5), (-109, 55), (-97, 54))):
    for i in range(4 if g < 2 else 3): a = u0+i*2.3+U(-.3, .3); plat(FG, ruban([(a, v0+U(-.5, .5)), (a+.9, v0+8)], .6), 'email_blanc', .25)
    if g < 2: plat(FG, ruban([(u0-1.6, v0+1.8), (u0+9, v0+6)], .6), 'email_blanc', .3)
pochoir('11 - 10', FG, -109, 67, 4.2, 'email_blanc', .25, .13)
# pièce rapportée sur la feuille grise : un bloc l'avait crevée
PR = base3((117., 86.3, 24.), V3((1, 0, .09)), -UY)
plaque('Rapiece', [[(-10, -12), (9, -12), (10, 11), (-9, 12)]], .8, PR, 'tole_rouillee', .15)
for i, (u, v) in enumerate(((-7.4, -9.4), (7, -9), (7.8, 8.4), (-6.6, 9.4))):
    boulon(PR@V3((u, v, .4)), -UY, (1.4, .95, 1.2, 1.0)[i], ('acier', 'fer_noir', 'bronze', 'acier')[i], bool(i % 2))

# ---------------------------------------------------------------- la pelle, plantée dans la saignée
                      # X : le long de la pelle, depuis le tranchant ; Z : dessus de la lame
def loc(x, y, z): return P@V3((x, y, z))
def coque(nom, V, F, mat, lisse=30., suie=.75):
    o = maillage(nom, [tuple(loc(*v)) for v in V], F, mat, lisse=lisse); o['suie'] = suie; return o
# lame : fond embouti, joues relevées, dosseret. Le coin droit est mangé : on attaque toujours du même côté
C = [(3.5, -13.5), (0, -6), (.4, 3), (4.5, 9), (10.5, 14.6), (38, 16), (38, -16), (10, -15.6)]
def lame(z0, nom, mat, inv):
    V = [(x, y, z0+(.0 if x > 3 else -.1)) for x, y in C]; coque(nom, V, [list(range(len(C)))[::-1] if not inv else list(range(len(C)))], mat, suie=.55)
lame(.45, 'Lame_dessus', 'tole', True); lame(-.45, 'Lame_dessous', 'tole', False)
coque('Lame_chant', [(x, y, z) for x, y in C for z in (-.45, .45)], [[2*i, 2*((i+1) % len(C)), 2*((i+1) % len(C))+1, 2*i+1] for i in range(len(C))], 'acier', suie=.3)
# tranchant poli par la houille
coque('Tranchant', [(3.7, -13.3, .52), (.25, -6, .52), (.65, 3, .52), (4.7, 8.8, .52), (10.4, 14.2, .52), (11.6, 12.8, .52), (7.0, 7.6, .52), (3.0, 2.2, .52), (2.6, -5.4, .52), (5.4, -12.2, .52)],
      [[0, 1, 8, 9], [1, 2, 7, 8], [2, 3, 6, 7], [3, 4, 5, 6]], 'acier_poli', suie=.1)
for s in (1, -1):                            # joues
    prof = [(11, 0), (18, 4.6), (28, 7.4), (38, 8.2)]
    V = []
    for x, h in prof: V += [(x, s*(15.6+(x-11)*.015), 0), (x, s*(17.4+(x-11)*.015), h), (x, s*(16.4+(x-11)*.015), h), (x, s*(14.8+(x-11)*.015), .2)]
    F = [[i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j] for i in range(3) for j in range(4)]+[[0, 3, 2, 1], [12, 13, 14, 15]]
    coque('Joue', V, F, 'tole', suie=.5)
coque('Dosseret', [(x, y, z) for x, z in ((37.2, -.45), (39, -.45), (39.4, 8.2), (37.8, 8.2)) for y in (-17, 17)], [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 7, 6], [6, 7, 1, 0], [0, 2, 4, 6], [1, 7, 5, 3]], 'tole')
# douille rivée, manche de tube, deux places polies, manchon de réparation, poignée en D
def axe(x): return (x, 0., 3.6+(x-38)*.085)
tube_ = lambda nom, a, b, r, mat, n=8: tuyau(nom, [loc(*a), loc(*b)], r, mat, lisse=False, n=n)
tube_('Douille', (27, 0, 1.6), axe(47), 2.9, 'fer_noir')
for x, z in ((31, 4.4), (43, 6.6)): rivet(loc(x, 0, z), P.to_3x3()@UZ, 1.1, 'acier')
tube_('Manche', axe(45), axe(101), 2.05, 'tole')
tuyau('Poli_bas', [loc(*axe(50)), loc(*axe(52)), loc(*axe(61)), loc(*axe(63))], 1.0, 'acier_poli', lisse=False, rayons=[1.96, 2.12, 2.12, 1.96], n=8)
tube_('Manchon', axe(72), axe(81), 2.5, 'acier')
for x in (74, 79): rivet(loc(x, 0, axe(x)[2]+2.45), P.to_3x3()@UZ, .9, 'laiton_mat')
tube_('Fourche_col', axe(99), axe(104), 2.5, 'fer_noir')
za, zb = axe(102)[2], axe(113)[2]
for s in (1, -1): tuyau('Branche', [loc(102, s*.8, za), loc(106, s*4.6, axe(106)[2]), loc(113.5, s*6.4, zb)], 1.35, 'fer_noir', lisse=False, n=6)
tube_('Poignee', (113.5, -7.6, zb), (113.5, 7.6, zb), 1.5, 'fer_noir')
tube_('Poli_haut', (113.5, -4.6, zb), (113.5, 4.6, zb), 1.85, 'acier_poli')
# matricule frappé sur la lame, lisible de qui se penche
Xb, Zb = P.to_3x3()@UX, P.to_3x3()@UZ
MT = base3(loc(29, 9.3, .5), Xb.cross(Zb), Zb)     # u vers la droite, v vers le haut de la lame vu de devant
pochoir('5-0388', MT, 0, 0, 2.8, 'encre', .1, .17)
# la pelletée commencée : quelques blocs sur la lame
for x, y, r in ((5, -8, 5.6), (7, 4, 5.0), (11, -2, 3.4), (5, 11, 4.0), (16, -11, 4.4), (23, -12, 3.6), (31, -12.5, 2.6)):
    morceau(MOYENS if r > 4 else PETITS, loc(x, y, r*.6), r, Zb, .35, .5)

# ---------------------------------------------------------------- poussière : nappe noire au bord en doigts, serrée contre le tas
def bord():
    pts = []
    for k in range(60):
        a = 2*math.pi*k/60; c, s = math.cos(a), math.sin(a)
        r = .9+.08*math.sin(a*5+1.)+.06*math.sin(a*11+2.)+(U(0, .13) if k % 2 else U(-.12, .0))
        x = -10+c*112*r; y = 14+s*70*r
        y -= 12*max(0, 1-abs(a-math.radians(302))/.45)          # traînée de la pelle
        pts.append((max(-129.6, min(129.6, x)), max(-89.8, min(86.5, y))))
    return pts
from mathutils.geometry import tessellate_polygon
Q = [V3((x, y, .35)) for x, y in bord()]; F = [list(t) for t in tessellate_polygon([Q])]
for f in F:
    if (Q[f[1]]-Q[f[0]]).cross(Q[f[2]]-Q[f[0]]).z < 0: f.reverse()
maillage('Poussiere', [tuple(v) for v in Q], F, 'bitume', lisse=8.)['suie'] = 1.
def semelle(x, y, a):
    """trois patins d'un porteur, un talon et deux doigts : il a marché dans la poussière et l'emporte"""
    R_ = lambda u, v: (x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a), .5)
    for q in ([(-3, -9), (3, -9), (5, -6), (3.6, -2.4), (-3.6, -2.4), (-5, -6)], [(-4.6, 0), (-2.6, .6), (-2.8, 8), (-4.6, 10.5), (-6, 7.5), (-6.2, 2)], [(4.6, 0), (6.2, 2), (6, 7.5), (4.6, 10.5), (2.8, 8), (2.6, .6)]):
        verser('charbon', [(*R_(u+U(-.5, .5), v+U(-.5, .5)),) for u, v in q], [list(range(6))])
semelle(74, -58, -1.9); semelle(100, -73, -2.05); semelle(117, -50, -1.75)
# grains et éclats : serrés au pied du tas et sous le chemin de la pelle, rares au loin
def grain(x, y, r):
    V, F = MIETTE[int(rg.integers(3))]; a = U(0, 6.28); c, s = math.cos(a), math.sin(a)
    Q = V*np.array((r, r, r*.75)); Q = np.stack([x+Q[:,0]*c-Q[:,1]*s, y+Q[:,0]*s+Q[:,1]*c, Q[:,2]], 1); verser('charbon', list(Q), F)
def libre(x, y): return haut(x, y) < 1 and not any((x-a)**2+(y-b)**2 < 130 for a, b in ((74, -58), (100, -73), (117, -50)))
n = 0
while n < 36:
    x, y = U(-126, 118), U(-76, 30)
    if libre(x, y) and (haut(x, y+16) > 2 or haut(x-14, y) > 2 or haut(x+14, y) > 2): grain(x, y, U(1.3, 3.2)); n += 1
for _ in range(28):
    t = U(0, 1); grain(BX+14+t*52+U(-9, 9)*(1-t*.5), -34-t*50+U(-7, 7), U(.8, 2.8)*(1-t*.6))
n = 0                                       # paillettes à plat : un triangle chacune, elles mouchettent la nappe et débordent
while n < 225:
    t = U(0, 6.28); d = U(.82, 1.0)**1 if rg.random() < .6 else U(.9, 1.2)      # serrées sur le bord de la nappe, puis en semis
    x, y = -10+math.cos(t)*112*d, 14+math.sin(t)*70*d
    if libre(x, y) and -129 < x < 129 and -89 < y < 30:
        a = U(0, 6.28); r = U(.8, 2.6); verser('charbon', [(x+r*math.cos(a+k*2.1+U(-.5, .5)), y+r*math.sin(a+k*2.1), .5) for k in range(3)], [[0, 1, 2]]); n += 1

for i, (mat, (V, F, _)) in enumerate(LOTS.items()):
    maillage('Houille_'+mat if mat in ('charbon',) else 'Lot_'+mat, [tuple(v) for v in V], F, mat, lisse=12.)

# ---------------------------------------------------------------- jeu
grip = loc(113.5, 0, zb)
ancre('interaction', grip, (0, -1, 0), action='pelleter')
ancre('poignee', grip, -D, cote='droite')
ancre('poste', (BX+30, -80, 0), (-.45, .9, 0), metier='soutier')
ancre('accroche', (-126.5, 88, 90), (0, -1, 0), sorte='lanterne')
for c, d in (((-6, 87.5, 41), (260, 5, 82)), ((-52, 56, 30), (84, 58, 60)), ((-52, 12, 13), (104, 44, 26)), ((40, 54, 24), (68, 54, 48))):
    collision(boite_col(c, d), seul=True)
if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); T = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'):
            m = o.evaluated_get(dg).to_mesh(); k = o.name.split('.')[0]; T[k] = T.get(k, 0)+sum(len(p.vertices)-2 for p in m.polygons)
    print('COMPTE', sorted(T.items(), key=lambda q: -q[1]))
exporter(dict(titre='Tas de houille', resume="Houille au pied du mur, pelletée entamée, pelle plantée, toise à seaux et curseur plombé du dernier relevé"), taille=(260, 180, 90))
