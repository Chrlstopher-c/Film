"""Fût d'huile de membres (K-H09 : minérale, teintée brun) : tôle roulée et rivée, deux fonds, deux cercles de roulage serrés par vis.
Ø 58 x 88 cm, 180 L, soit 1 800 burettes de 100 mL à 0,4 th (K-A09). Tare 34 kg.
Gestes : on le roule sur ses cercles, on perce l'évent, on tourne le boisseau d'un quart de tour ; le godet pendu au bec reprend la goutte,
parce que l'huilier doit les 1 800 burettes à la Fonderie, versées ou perdues. La tige de jauge (80 cm, la hauteur intérieure) dit ce qui reste.
Avant : -Y (robinet). z = 0 sous le jable du bas."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('fut_huile', 'objet')

rg = np.random.default_rng(417)
NT = 32
ZS = [2.5, 9, 14, 20, 27.5, 33, 39, 45, 52, 58, 64.5, 68, 71.5, 76, 83.2]

def marque(o, suie=.3, huile=0.):
    o['suie'] = suie; o['huile'] = huile; return o
def cyl(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n)
def bloc(nom, d, Mx, mat):
    V = [Mx@V3((x*d[0]/2, y*d[1]/2, z*d[2]/2)) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    return maillage(nom, [tuple(v) for v in V], [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30.)
def boulon(p, n, r, mat='acier', tete='carree'):
    """tête carrée ou fendue (K-M05), sans rondelle"""
    F = repere(p, n, float(p[0]*7+p[2]*13) % 3.1)
    if tete == 'carree': return tour('Boulon', [(r*1.3,-r*.3), (r*1.25,r), (0,r*1.15)], F, mat, 4)
    tour('Boulon', [(r*1.2,-r*.3), (r*1.05,r*.65), (0,r*.8)], F, mat, 7)
    a, b = r*1.0, r*.17
    maillage('Fente', [(-a,-b,r*.76), (a,-b,r*.76), (a,b,r*.76), (-a,b,r*.76)], [(0,1,2,3)], 'trou').matrix_world = F

# ---------------- la tôle : un bouge léger, un coup reçu en haut à gauche, un pli près du fond
def rayon(th, z):
    r = 24.7+2.75*math.sin(math.pi*min(1., max(0., (z-2.)/82.)))
    d = math.atan2(math.sin(th+.70), math.cos(th+.70))*26.5
    r -= 1.7*math.exp(-((d/5.5)**2+((z-72.-d*.35)/3.6)**2))
    d = math.atan2(math.sin(th-2.45), math.cos(th-2.45))*26.5
    r -= 1.2*math.exp(-((d/9.)**2+((z-14.)/3.)**2))
    return r
TH = [2*math.pi*i/NT for i in range(NT)]
GR = [[rayon(t, z) for t in TH] for z in ZS]
V = [(GR[j][i]*math.sin(t), -GR[j][i]*math.cos(t), z) for j, z in enumerate(ZS) for i, t in enumerate(TH+[2*math.pi]) for i in [i % NT]]
UV = [(2*math.pi*i/NT*.27, z*.01) for z in ZS for i in range(NT+1)]
F = [[j*(NT+1)+i, j*(NT+1)+i+1, (j+1)*(NT+1)+i+1, (j+1)*(NT+1)+i] for j in range(len(ZS)-1) for i in range(NT)]
# trois zones : le bas traîne dans la crasse, le ventre est frotté par les mains
# triangulée ici, pour que S() connaisse exactement la surface, creux compris
Fa = np.array(F)[:, [0,1,2,0,2,3]].reshape(len(ZS)-1, NT*2, 3)
for nom_, a_, b_, su in (('Virole_bas', 0, 4, .62), ('Virole', 4, 10, .36), ('Virole_haut', 10, len(ZS)-1, .48)):
    idx = np.unique(Fa[a_:b_]); mp = np.zeros(len(V), int); mp[idx] = np.arange(len(idx))
    marque(maillage(nom_, [V[i] for i in idx], mp[Fa[a_:b_].reshape(-1, 3)], 'peinture_rouge', uv=[UV[i] for i in idx], lisse=45.), su)

def S(th, z, w=0.):
    """point posé à w au-dessus de la tôle telle qu'elle est maillée (th en radians, 0 = devant, positif vers +X)"""
    t = (th % (2*math.pi))/(2*math.pi)*NT; i = int(t) % NT; a = t-int(t)
    j = max(0, min(len(ZS)-2, int(np.searchsorted(ZS, z))-1)); b = (z-ZS[j])/(ZS[j+1]-ZS[j]); b = max(0., min(1., b))
    def p(jj, ii): r = GR[jj][ii % NT]; t_ = TH[ii % NT]; return np.array((r*math.sin(t_), -r*math.cos(t_)))
    q = p(j, i)+a*(p(j, i+1)-p(j, i))+b*(p(j+1, i+1)-p(j, i+1)) if a >= b else p(j, i)+b*(p(j+1, i)-p(j, i))+a*(p(j+1, i+1)-p(j+1, i))
    q = q+w*np.array((math.sin(th), -math.cos(th)))
    return (float(q[0]), float(q[1]), float(z))
def N(th): return V3((math.sin(th), -math.cos(th), 0))
def C(th, r, z): return V3((r*math.sin(th), -r*math.cos(th), z))
def D(deg): return math.radians(deg)

# ---------------- peinture et pièces posées sur la courbe : (u en cm d'arc depuis th0, z)
def bande(nom, th0, quads, mat, w=.12, pas=3.4, suie=.2, huile=0.):
    V = []; T = []
    for q in quads:
        A, B, C_, D_ = [np.array(p, float) for p in q]
        n = max(1, int(math.ceil(max(np.linalg.norm(B-A), np.linalg.norm(C_-D_))/pas))); k = len(V)
        for i in range(n+1):
            t = i/n
            for p in (A+(B-A)*t, D_+(C_-D_)*t): V.append(S(th0+p[0]/27., p[1], w))
        for i in range(n): T.append([k+2*i, k+2*i+2, k+2*i+3, k+2*i+1])
    # sens des faces : vers le dehors
    a0 = V3(V[0]); k = len(V); V += [tuple(a0+V3((0,0,.12))), S(th0+quads[0][0][0]/27., quads[0][0][1], -.15)]; T.append([0, k, k+1])
    T2 = []
    for f in T:
        a, b, c = [V3(V[i]) for i in f[:3]]; n_ = (b-a).cross(c-a); m = (a+c)/2
        T2.append(f if n_.x*m.x+n_.y*m.y >= 0 else f[::-1])
    return marque(maillage(nom, V, T2, mat, lisse=40.), suie, huile)

def _arc(g=True):
    return [(1.75,6),(1,6),(0,5),(0,1),(1,0),(1.75,0)] if g else [(2.25,6),(3,6),(4,5),(4,1),(3,0),(2.25,0)]
G = {
 'A': [[(0,0),(1.7,6)], [(2.3,6),(4,0)], [(1,2),(3,2)]],
 'B': [[(0,0),(0,6)], [(.5,6),(3,6),(4,5),(4,4),(3,3.1),(.5,3.1)], [(3,2.9),(4,2),(4,1),(3,0),(.5,0)]],
 'D': [[(0,0),(0,6)], [(.5,6),(2.5,6),(4,4.5),(4,1.5),(2.5,0),(.5,0)]],
 'E': [[(0,0),(0,6)], [(.5,6),(4,6)], [(.5,3),(3,3)], [(.5,0),(4,0)]],
 'F': [[(0,0),(0,6)], [(.5,6),(4,6)], [(.5,3),(3,3)]],
 'H': [[(0,0),(0,6)], [(4,0),(4,6)], [(.5,3),(3.5,3)]],
 'I': [[(2,0),(2,6)]],
 'L': [[(0,6),(0,0)], [(.5,0),(4,0)]],
 'M': [[(0,0),(0,6)], [(.35,5.6),(2,3),(3.65,5.6)], [(4,6),(4,0)]],
 'N': [[(0,0),(0,6)], [(.4,5.6),(3.6,.4)], [(4,0),(4,6)]],
 'O': [[(2,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1),(4,5),(3,6),(2,6)]],
 'R': [[(0,0),(0,6)], [(.5,6),(3,6),(4,5),(4,3.8),(3,2.8),(.5,2.8)], [(2,2.6),(4,0)]],
 'S': [[(4,5),(3,6),(1,6),(0,5),(0,4),(1,3.1),(1.7,3)], [(2.3,3),(3,2.9),(4,2),(4,1),(3,0),(1,0),(0,1)]],
 'T': [[(0,6),(4,6)], [(2,0),(2,5.5)]],
 'U': [[(0,6),(0,1),(1,0),(1.7,0)], [(2.3,0),(3,0),(4,1),(4,6)]],
 'V': [[(0,6),(1.75,0)], [(2.25,0),(4,6)]],
 '0': [_arc(), _arc(False)],
 '1': [[(.8,4.6),(2.2,6),(2.2,0)]],
 '3': [[(0,6),(3,6),(4,5),(4,4),(3,3.1),(1.4,3.1)], [(3,2.9),(4,2),(4,1),(3,0),(0,0)]],
 '4': [[(3,0),(3,6),(0,1.8),(4,1.8)]],
 '7': [[(0,6),(4,6),(1.4,0)]],
 '8': [[(1.75,6),(1,6),(0,5),(0,4),(1,3),(0,2),(0,1),(1,0),(1.75,0)], [(2.25,6),(3,6),(4,5),(4,4),(3,3),(4,2),(4,1),(3,0),(2.25,0)], [(.9,3),(3.1,3)]],
 '9': [[(.4,0),(3,1),(4,3),(4,5),(3,6),(1,6),(0,5),(0,3.6),(1,2.6),(3.4,2.6)]],
 '-': [[(.6,3),(3.4,3)]],
 ':': [[(2,4.4),(2,3.6)], [(2,1.4),(2,.6)]],
}
G['É'] = G['E']+[[(1.4,6.9),(2.8,7.8)]]; G['Û'] = G['U']+[[(.9,6.7),(2,7.6),(3.1,6.7)]]
ETROIT = {'I': .35, ':': .35, ' ': .55, '1': .75, '-': .8}
def _ruban(pts, e):
    P = [np.array(p, float) for p in pts]; A = []; B = []
    for i, p in enumerate(P):
        d0 = p-P[i-1] if i else P[1]-p; d1 = P[i+1]-p if i < len(P)-1 else d0; d0 = d0/np.linalg.norm(d0); d1 = d1/np.linalg.norm(d1)
        n0 = np.array([-d0[1], d0[0]]); n1 = np.array([-d1[1], d1[0]]); m = n0+n1; m = m/np.linalg.norm(m); k = e/2/max(.45, m@n1)
        A.append(p-m*k); B.append(p+m*k)
    return [(A[i], A[i+1], B[i+1], B[i]) for i in range(len(P)-1)]
def lettres(txt, u, v, h, gras=.16):
    """quadrilatères d'un texte centré en (u, v)"""
    k = h/6.; av = [ETROIT.get(c, 1.) for c in txt]; larg = [4*a*k for a in av]; esp = 1.5*k; x = u-(sum(larg)+esp*(len(txt)-1))/2; Q = []
    for c, a, l in zip(txt, av, larg):
        for ligne in G.get(c, []):
            Q += _ruban([(x+l/2+(p[0]-2)*k*(a if (c not in ETROIT or c in '1-') else 1.), v+(p[1]-3)*k) for p in ligne], h*gras)
        x += l+esp
    return Q

def tetes(liste, r, mat='fer_noir', nom='Rivets'):
    """têtes de rivet en dôme à cinq pans : liste de (point, normale)"""
    V = []; T = []
    for p, n in liste:
        p = V3(p); n = V3(n).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); j = float(rg.uniform(0, 1)); k = len(V)
        V += [p+(u*math.cos(t+j)+v*math.sin(t+j))*r-n*r*.1 for t in np.linspace(0, 2*math.pi, 6)[:5]]+[p+n*r*.55]
        T += [[k+i, k+(i+1) % 5, k+5] for i in range(5)]
    return marque(maillage(nom, [tuple(q) for q in V], T, mat, lisse=75.), .4)

I = Matrix.Identity(4)
# ---------------- jables : bourrelets de fer qui sertissent les fonds. Celui du haut a pris des chocs au déchargement
def cabosse(a, k):
    return -.9*np.exp(-((np.angle(np.exp(1j*(a-2.3))))/.13)**2)-.55*np.exp(-((np.angle(np.exp(1j*(a-5.3))))/.09)**2)+0*k
marque(tour('Jable_bas', [(24.0,0), (26.2,0), (27.1,.8), (27.1,3.3), (26.2,4.2), (24.6,4.4)], I, 'fer_noir', 30), .7)
marque(tour('Jable_haut', [(24.9,80.6), (26.3,80.9), (27.1,81.9), (27.1,84.6), (26.4,85.5), (25.1,85.5), (24.4,84.4), (24.2,82.9)], I, 'fer_noir', 30, mod=cabosse), .35, .1)
tetes([(C(t, 27.05, 2.1), N(t)) for t in (2*math.pi*(i+.3)/18 for i in range(18))], 1.0)
tetes([(C(t, 27.05+float(cabosse(t % (2*math.pi), 0)), 83.3), N(t)) for t in (2*math.pi*(i+.6)/18 for i in range(18))], 1.0)

# ---------------- couvercle : fond embouti d'un jonc qui le raidit
ZL = 83.0
def zl(x, y): return ZL+.4-.3*min(16., math.hypot(x, y))/16.
marque(tour('Couvercle', [(24.6,ZL), (20,ZL), (18.8,ZL+.8), (17.2,ZL+.8), (16,ZL+.1), (0,ZL+.4)], I, 'tole', 20), .5, .35)

# ---------------- cercles de roulage : fer demi-rond, fendu, serré par une vis entre deux oreilles
for z, th in ((30.0, D(-108)), (58.0, D(138))):
    r = rayon(0, z)
    def forge(a, k, th=th):
        d = np.angle(np.exp(1j*(a-(th-math.pi/2))))        # fente du cercle à l'endroit des oreilles
        return .09*np.sin(a*5+z)*(k > 0)*(k < 4)-.7*np.exp(-(d/.03)**2)
    marque(tour('Cercle', [(r-.45,z-2.4), (r+1.55,z-1.7), (r+2.1,z), (r+1.55,z+1.7), (r-.45,z+2.4)], I, 'fer_noir', 30, mod=forge), .45, .1)
    t = V3((math.cos(th), math.sin(th), 0)); n = N(th)
    for s in (-1, 1):
        bloc('Oreille', (.9, 3.0, 3.4), base3(C(th, r+2.55, z)+t*s*1.55, t, UZ), 'fer_noir')
    a = C(th, r+3.0, z)-t*3.1; b = C(th, r+3.0, z)+t*3.1
    cyl('Vis_serrage', a, b, .48, 'acier', 5)
    for p, s, m in ((a+t*.7, -1, 'acier'), (b-t*.7, 1, 'laiton_mat' if z > 40 else 'acier')):
        tour('Ecrou', [(0,0), (1.2,0), (1.2,.9), (0,.9)], repere(p-t*s*.15, t*s), m, 4)

# ---------------- agrafe verticale : les deux bords de la virole se recouvrent, rivés au pas de 3 diamètres
TA = D(-61)
for z0, z1 in ((4.2, 28.0), (32.0, 56.0), (60.0, 81.0)):
    bande('Recouvrement', TA, [[(-1.6, z0), (1.6, z0), (1.6, z0+(z1-z0)/2), (-1.6, z0+(z1-z0)/2)], [(-1.6, z0+(z1-z0)/2), (1.6, z0+(z1-z0)/2), (1.6, z1), (-1.6, z1)]], 'peinture_rouge', .38, suie=.35)
    for s in (-1, 1):
        x = TA+s*1.6/27.
        V = [S(x, z, w) for z in np.linspace(z0, z1, 4) for w in (.38, -.05)]
        T = [[2*i, 2*i+1, 2*i+3, 2*i+2] if s < 0 else [2*i, 2*i+2, 2*i+3, 2*i+1] for i in range(3)]
        maillage('Chant_recouvrement', V, T, 'peinture_rouge')
tetes([(S(TA, z, .4), N(TA)) for z0, z1 in ((6.2, 27.0), (33.8, 55.0), (62.0, 80.0)) for z in np.arange(z0, z1, 3.0)], .72, 'fer_noir')

# ---------------- peinture au pochoir : la créance, la maison, le numéro
bande('Pochoir_dette', 0, lettres('1800', 0, 48.4, 9.6, .18), 'peinture_creme', suie=.15)
bande('Pochoir_burettes', 0, lettres('BURETTES', 0, 39.7, 4.6, .17), 'peinture_creme', suie=.2)
bande('Pochoir_dues', 0, lettres('DUES', 0, 35.0, 3.3, .18), 'peinture_creme', suie=.25)
bande('Pochoir_maison', 0, lettres('FONDERIE', 0, 64.6, 4.0, .17), 'peinture_creme', suie=.15)
# poinçon de la maison : le Moule fermé (deux coquilles, quatre évents, point de braise)
Q = []
for s in (1, -1): Q.append([(s*.3, 68.6), (s*3.2, 69.3), (s*3.2, 75.0), (s*.3, 75.6)][::s])
for u in (-2.9, -1.4, .55, 2.05): Q.append([(u, 75.9), (u+.85, 75.9), (u+.85, 77.6), (u, 77.6)])
bande('Moule_ferme', 0, Q, 'peinture_creme', suie=.15)
bande('Point_braise', 0, [[(-.85,71.2), (.85,71.2), (.85,72.9), (-.85,72.9)]], 'encre_rouge', .24)
# éclats : la peinture est partie jusqu'à la rouille là où le fût a heurté
def eclat(th, z, a, b, mat='tole_rouillee', w=.07, nom='Eclat'):
    n = 7; pts = []
    for i in range(n):
        t = 2*math.pi*i/n; q = float(rg.uniform(.45, 1.3)); pts.append((a*q*math.cos(t), z+b*q*math.sin(t)))
    V = [S(th+p[0]/27., p[1], -.06) for p in pts]+[S(th, z, w), S(th, z, -.6)]
    return marque(maillage(nom, V, [[i, (i+1) % n, n] for i in range(n)]+[[0, n+1, n]], mat), .35)
for th, z, a, b in ((D(-39), 73.0, 2.6, 1.3), (D(-45), 70.4, 1.2, .8), (D(-33), 74.6, .7, .5), (D(140), 14.0, 4.0, 1.4), (D(26), 77.2, 1.7, 1.0), (D(-12), 55.0, 1.2, .5), (D(33), 27.0, 1.5, .9), (D(-48), 33.4, .9, 1.3), (D(88), 46, 2.2, 1.6), (D(-95), 68, 2.0, 2.6), (D(176), 45, 3.0, 2.0)):
    eclat(th, z, a, b)
for th, z, a, b in ((D(-39.5), 73.0, 1.1, .45), (D(140), 14.2, 1.8, .5)):
    eclat(th, z, a, b, 'acier', .11, 'Eclat_vif')

# ---------------- plaque de consigne, cintrée sur la tôle, quatre vis
TP = D(70)
def cintre(nom, th0, w_, z0, z1, mat, w, n=8):
    V = []
    for i in range(n+1):
        u = -w_/2+w_*i/n
        zz = [(z0, -.1), (z0+.25, w)]+[(z, w) for z in ZS if z0+1 < z < z1-1]+[(z1-.25, w), (z1, -.1)]
        for z, dw in zz: V.append(S(th0+u/27., z, dw))
    m = len(zz); T = [[m*i+k, m*i+m+k, m*i+m+1+k, m*i+1+k] for i in range(n) for k in range(m-1)]
    T += [list(range(m)), [m*n+k for k in range(m-1, -1, -1)]]
    return maillage(nom, V, T, mat, lisse=35.)
marque(cintre('Plaque', TP, 19.4, 36.2, 53.4, 'laiton_mat', .5), .12, .15)
for t, z, h, g in (('FÛT 7-0931', 49.6, 2.1, .17), ('180 L  TARE 34', 46.2, 1.7, .16), ('VIDE : RENDRE', 42.4, 1.55, .17), ('OU 40 TH', 39.0, 2.3, .19)):
    bande('Gravure', TP, lettres(t, 0, z, h, g), 'encre', .72, suie=0., pas=2.6)
for u in (-8.7, 8.7):
    for z in (37.6, 52.2):
        th = TP+u/27.; boulon(S(th, z, .5), N(th), .45, 'acier' if (u, z) != (8.7, 37.6) else 'cuivre', 'fendue')

# ---------------- reprise : un trou bouché d'une pièce de fer-blanc soudée et rivée de cuivre
TR = D(-33)
marque(cintre('Piece_soudee', TR, 11.4, 9.0, 20.6, 'fer_blanc', .42, 6), .4, .1)
pts = [S(TR+u/27., z, .28) for u, z in ((-5.9,8.8), (0,8.5), (5.8,9.0), (6.1,14.8), (5.7,20.7), (.3,21.1), (-5.8,20.6), (-6.0,14.6), (-5.9,8.8))]
marque(tuyau('Cordon_soudure', pts, .42, 'zinc', lisse=False, n=4), .3)
tetes([(S(TR+u/27., z, .46), N(TR+u/27.)) for u, z in ((-4.2,10.8), (0,10.5), (4.2,10.9), (4.3,18.8), (.2,19.0), (-4.2,18.7), (-4.4,14.7), (4.4,14.9))], .68, 'cuivre')

# ---------------- le compte de l'huilier, rayé à la pointe à droite du robinet : un trait, dix burettes
Q = []
for g, (u0, z0) in enumerate(((7.6, 20.6), (13.0, 20.9), (7.9, 14.6), (13.2, 14.4))):
    for i in range(4 if g < 3 else 2):
        a = u0+i*1.05+float(rg.uniform(-.15, .15)); Q += _ruban([(a, z0+float(rg.uniform(-.3, .2))), (a+.4, z0+4.0+float(rg.uniform(-.4, .2)))], .26)
    if g < 3: Q += _ruban([(u0-.7, z0+.8), (u0+4.0, z0+3.1)], .26)
bande('Compte_raye', 0, Q, 'acier_poli', .1, suie=.05)

# ---------------- robinet à boisseau : bride rivée, corps de laiton, clé à oreilles, bec
ZR = 21.0; Y0 = S(0, ZR)[1]
AR = repere((0, Y0+.45, ZR), -UY)
marque(tour('Bride_robinet', [(5.0,0), (5.0,.9), (4.4,1.35), (2.9,1.45), (2.9,2.3), (0,2.3)], AR, 'fonte', 10), .35, .7)
for i in range(5): a = .5+i*2*math.pi/5; boulon(AR@V3((3.9*math.cos(a), 3.9*math.sin(a), 1.25)), -UY, .52)
marque(cyl('Corps_robinet', (0, Y0-1.2, ZR), (0, Y0-10.2, ZR), 2.2, 'laiton', 10), .15, .35)
marque(tour('Carre_robinet', [(0,0), (2.75,0), (2.75,1.5), (0,1.5)], repere((0, Y0-1.9, ZR), -UY, math.pi/4), 'laiton', 4), .15, .3)
YB = Y0-7.4
marque(tour('Boisseau', [(0,-4.0), (1.5,-4.0), (1.5,-3.3), (2.6,-3.0), (2.75,-2.1), (3.05,-1.5), (3.05,1.9), (2.6,2.7), (1.6,3.2), (0,3.2)], Matrix.Translation((0, YB, ZR)), 'laiton', 8), .15, .3)
boulon((0, YB, ZR-4.0), -UZ, .9, 'acier', 'fendue')
bec = [(0, Y0-9.8, ZR), (0, Y0-11.8, ZR-.3), (0, Y0-12.9, ZR-1.8), (0, Y0-13.1, ZR-4.6)]
marque(tuyau('Bec', bec, 1.5, 'laiton', lisse=False, n=8), .15, .4)
marque(tour('Levre_bec', [(1.5,0), (1.95,.15), (1.95,.85), (1.5,1.0)], Matrix.Translation((0, Y0-13.1, ZR-4.8)), 'laiton', 8), .1, .9)
cle = pivot('boisseau', (0, YB, ZR+3.2))
with pris(cle):
    marque(tour('Carre_cle', [(0,0), (1.55,0), (1.55,2.3), (0,2.3)], Matrix.Translation((0, YB, ZR+3.0))@Matrix.Rotation(math.pi/4, 4, 'Z'), 'laiton', 4), .1, .2)
    cyl('Bras_cle', (-6.6, YB, ZR+5.3), (6.6, YB, ZR+5.3), .95, 'fer_noir', 8)
    for s in (-1, 1):
        marque(tour('Poire_cle', [(0,-2.2), (1.3,-1.9), (1.75,-.4), (1.15,1.1), (.95,1.7)][::1], repere((s*7.9, YB, ZR+5.3), (-s, 0, 0)), 'laiton', 8), .05, .1)
    boulon((0, YB, ZR+6.0), UZ, .75, 'acier', 'fendue')

# ---------------- godet de reprise pendu au bec par son anse, à moitié plein
YG = Y0-13.1
marque(tour('Godet', [(0,0), (3.5,0), (4.0,.5), (4.35,6.0), (4.75,6.25), (4.6,6.65), (4.0,6.3), (3.7,1.1), (0,.9)], Matrix.Translation((0, YG, 6.4)), 'fer_blanc', 10), .35, .6)
marque(tour('Huile_godet', [(3.95,0), (0,.02)], Matrix.Translation((0, YG, 10.6)), 'bitume', 10), 0., 1.)
tuyau('Anse_godet', [(-4.4, YG, 12.4), (-3.5, YG+.6, 17.8), (-1.75, YG+1.5, ZR+.3), (0, YG+1.7, ZR+1.25), (1.75, YG+1.5, ZR+.3), (3.5, YG+.6, 17.8), (4.4, YG, 12.4)], .3, 'fer_noir', lisse=False, n=4)

# ---------------- bonde vissée à tête carrée (pour la clé), évent, plomb de la Fonderie
XB, YBo = -9.5, -9.0
TB = Matrix.Translation((XB, YBo, ZL))
marque(tour('Bossage_bonde', [(6.2,0), (6.2,1.0), (5.5,1.55), (4.2,1.6)], TB, 'fonte', 12), .35, .6)
marque(tour('Bonde', [(4.3,1.2), (4.3,2.7), (3.9,3.05), (0,3.1)], TB, 'bronze', 11), .2, .45)
marque(tour('Tete_bonde', [(0,2.9), (2.55,2.9), (2.55,4.6), (2.15,5.0), (0,5.0)], TB@Matrix.Rotation(.45, 4, 'Z'), 'bronze', 4), .1, .2)
# la clé à bonde a mordu le fond tout autour : métal à nu en arcs
for a0, a1, r in ((.3, 1.7, 7.0), (2.6, 3.5, 7.5), (4.2, 5.6, 6.8)):
    P = [(a, r+d) for a in np.linspace(a0, a1, 6) for d in (0, .5*math.sin(math.pi*(a-a0)/(a1-a0))+.06)]
    Vm = [(XB+q*math.cos(a), YBo+q*math.sin(a), zl(XB+q*math.cos(a), YBo+q*math.sin(a))+.03) for a, q in P]
    Vm.append((Vm[4][0], Vm[4][1], Vm[4][2]-.4))
    maillage('Morsure_cle', Vm, [[2*i, 2*i+1, 2*i+3, 2*i+2] for i in range(5)]+[[4, 5, 12]], 'acier')
# évent en col de cygne : l'air entre pendant qu'on tire, la suie et l'eau n'entrent pas
EX, EY = 10.0, 7.5
marque(tour('Bossage_event', [(2.8,0), (2.8,.8), (2.2,1.2), (1.2,1.2)], Matrix.Translation((EX, EY, ZL)), 'fonte', 6), .4, .3)
boulon((EX, EY, ZL+1.6), UZ, 1.5, 'acier', 'carree')
col_ = [(EX, EY, ZL+.9), (EX, EY, ZL+6.4), (EX+1.2, EY, ZL+8.3), (EX+3.2, EY, ZL+8.4), (EX+4.5, EY, ZL+6.9), (EX+4.6, EY, ZL+5.2)]
marque(tuyau('Col_event', col_, .95, 'laiton', lisse=False, n=6), .2, .2)
marque(tour('Crepine', [(1.0,0), (1.7,.25), (1.7,1.1), (1.0,1.15), (0,.6)], Matrix.Translation((EX+4.6, EY, ZL+4.2)), 'laiton_mat', 6), .4, .1)
# piton rivé, fil recuit à travers la tête carrée, pastille de plomb écrasée
XP_, YP_ = -.6, -12.6
tour('Piton', [(1.5,0), (1.5,.4), (.6,.6), (.55,2.0), (0,2.3)], Matrix.Translation((XP_, YP_, ZL+.15)), 'fer_noir', 6)
tuyau('Fil_plomb', [(XB+1.9, YBo-.5, ZL+4.2), (XB+4.2, YBo-1.4, ZL+4.7), (-3.6, -11.4, ZL+1.6), (XP_-.5, YP_, ZL+1.6), (XP_+.6, YP_+.1, ZL+1.7)], .16, 'acier', lisse=False, n=4)
tuyau('Fil_plomb_retour', [(XB+1.9, YBo-.5, ZL+4.2), (XB+3.8, YBo-2.6, ZL+3.0), (-3.6, -11.4, ZL+1.6)], .16, 'acier', lisse=False, n=4)
PL = Matrix.Translation((-3.6, -11.4, ZL+.3))
marque(tour('Plomb', [(1.55,0), (1.75,.5), (1.55,1.5), (.8,1.75), (0,1.6)], PL, 'zinc', 9), .1)
for x, y, w, h in ((-.55, .05, .42, 1.3), (.55, .05, .42, 1.3), (0, -.75, 1.5, .3)):
    maillage('Frappe_plomb', [(-3.6+x+sx*w/2, -11.4+y+sy*h/2, ZL+2.01) for sx, sy in ((-1,-1), (1,-1), (1,1), (-1,1))]+[(-3.6+x, -11.4+y, ZL+1.5)], [[0,1,2,3], [0,1,4]], 'encre')

# ---------------- tige de jauge : 80 cm, la hauteur intérieure ; elle dort dans deux brides rivées aux cercles
TJ = D(104); RJ = 30.1
u = V3((math.cos(TJ), math.sin(TJ), 0)); n = N(TJ)
def MJ(z, r=RJ): return base3(C(TJ, r, z), u, n)
marque(bloc('Tige_jauge', (2.0, 79.0, .55), MJ(49.0), 'acier'), .2, .25)
cyl('Poignee_jauge', C(TJ, RJ, 89.0)-u*3.6, C(TJ, RJ, 89.0)+u*3.6, .75, 'laiton', 8)
cyl('Col_jauge', C(TJ, RJ, 88.0), C(TJ, RJ, 89.0), .6, 'acier', 6)
# l'huile est restée jusqu'au dernier niveau lu
marque(bloc('Trace_huile_jauge', (2.08, 25.0, .63), MJ(22.0), 'bitume'), 0., 1.)
# graduations poinçonnées tous les 4,4 cm (10 L), une sur cinq plus longue
GV = {'encre': ([], []), 'acier_poli': ([], [])}
for i in range(1, 18):
    z = 9.5+i*4.4; l = 2.0 if i % 5 == 0 else 1.15
    if 27.5 < z < 32.5 or 55.5 < z < 60.5: continue
    V_, T_ = GV['encre' if z > 34.5 else 'acier_poli']; k = len(V_)
    V_ += [tuple(C(TJ, RJ+.3, z+dz)+u*x) for x, dz in ((-1.0, -.17), (-1.0+l, -.17), (-1.0+l, .17), (-1.0, .17))]; T_.append([k, k+1, k+2, k+3])
for mat_, (V_, T_) in GV.items():
    V_.append(tuple(C(TJ, RJ, sum(v[2] for v in V_[:4])/4))); T_.append([0, 1, len(V_)-1])
    maillage('Graduation', V_, T_, mat_)
# trois brides : sur le jable du haut et sur les deux cercles ; l'huile finit en goutte au bas de la règle
for z, r in ((82.8, 26.9), (58.0, rayon(0, 58)+1.9), (30.0, rayon(0, 30)+1.9)):
    pts = [C(TJ, r, z)-u*2.6, C(TJ, RJ+.55, z)-u*1.6, C(TJ, RJ+.55, z)+u*1.6, C(TJ, r, z)+u*2.6]
    balayage('Bride_jauge', [tuple(p) for p in pts], [(-.3,-1.0), (.3,-1.0), (.3,1.0), (-.3,1.0)], 'fer_noir', haut=UZ, ferme=False)
    for p in (pts[0], pts[-1]): tetes([(p+n*.2, n)], .7)
marque(tour('Goutte_jauge', [(0,-1.3), (.55,-.85), (.6,-.35), (0,.6)], Matrix.Translation(C(TJ, RJ, 9.3)), 'bitume', 6), 0., 1.)

# ---------------- coulures : l'huile brune descend, s'arrête au cercle, repart dessous, finit en perle
def coulure(th, z0, z1, l0, l1, w=.1, mat='bitume', perle=True, derive=.6, nom='Coulure', halo=True):
    n = max(4, int((z0-z1)/3.0)); ph = float(rg.uniform(0, 6))
    couches = [(1.0, w, mat, nom)]+([(2.3, w*.35, 'toile', 'Halo')] if halo else [])
    for k_l, haut, m_, nom_ in couches:
        V = []
        for i in range(n+1):
            t = i/n; z = z0+(z1-z0)*t; c = derive*math.sin(t*4.2+ph)*t
            l = (l0*(1-t)**1.6+l1*(.55+.45*t)+.22*math.sin(t*13+ph))*k_l
            if nom_ == 'Halo' and i == n: z = z1+1.0
            V += [S(th+(c-l/2)/27., z, -.07), S(th+c/27., z, haut), S(th+(c+l/2)/27., z, -.07)]
        T = [[3*i+k, 3*(i+1)+k, 3*(i+1)+k+1, 3*i+k+1] for i in range(n) for k in (0, 1)]
        marque(maillage(nom_, V, T, m_, lisse=75.), 0., 1.)
    if perle:
        c = derive*math.sin(4.2+ph); r = max(.3, l1*.68); n_ = 6
        W = [S(th+(c+math.cos(a)*r*1.0)/27., z1+math.sin(a)*r*(2.0 if math.sin(a) > 0 else .9), -.07) for a in np.linspace(0, 2*math.pi, n_+1)[:n_]]
        W.append(S(th+c/27., z1-.1, w+r*.45))
        T = [[i, (i+1) % n_, n_] for i in range(n_)]
        a, b, c_ = V3(W[0]), V3(W[1]), V3(W[n_])
        if (b-a).cross(c_-a).dot(N(th)) < 0: T = [f[::-1] for f in T]
        marque(maillage('Perle', W, T, mat, lisse=75.), 0., 1.)
# depuis la bonde : sur le fond, par-dessus le jable, puis la virole
th_ = math.atan2(XB, -YBo)
def radial(r, z, l): c = C(th_, r, z); t = V3((math.cos(th_), math.sin(th_), 0)); return [tuple(c-t*l/2), tuple(c+t*l/2)]
prof = [(14.5, ZL+.42, 2.6), (16.0, ZL+.3, 1.7), (17.2, ZL+.95, 1.5), (18.8, ZL+.95, 1.5), (20.2, ZL+.16, 2.0), (24.4, ZL+.16, 2.8), (24.7, 85.1, 3.4), (25.4, 85.62, 3.8), (26.4, 85.62, 3.6), (27.2, 84.7, 3.2), (27.25, 81.9, 2.9), (26.5, 80.7, 2.7), (25.0, 80.3, 2.6)]
V = [p for r, z, l in prof for p in radial(r, z, l)]
marque(maillage('Coulure_jable', V, [[2*i, 2*i+2, 2*i+3, 2*i+1] for i in range(len(prof)-1)], 'bitume', lisse=60.), 0., 1.)
coulure(th_, 80.6, 60.4, 3.2, .8, derive=1.3)
coulure(th_+.05, 55.8, 46.0, 1.3, .45)
coulure(th_-.03, 80.6, 72.0, 1.0, .3, derive=.3, halo=False)
# mare huileuse autour de la bonde
def flaque(nom, cx, cy, z, r, n=16, mat='bitume', irr=(.6, 1.35)):
    V = [(cx, cy, zl(cx, cy)+z+.05)]+[(x, y, zl(x, y)+z) for x, y in ((cx+r*q*math.cos(a), cy+r*q*math.sin(a)) for a, q in zip(np.linspace(0, 2*math.pi, n+1)[:n], rg.uniform(*irr, n)))]
    return marque(maillage(nom, V, [[0, 1+i, 1+(i+1) % n] for i in range(n)], mat, lisse=60.), 0., 1.)
flaque('Huile_bonde', XB-.6, YBo+.4, .04, 7.6, 18, irr=(.8, 1.3))
flaque('Huile_fond', XB-4.5, YBo-5.0, .01, 4.2, 12)
# sous le robinet : la bride suinte
coulure(D(-4.5), 18.0, 4.6, 3.4, .8, derive=.5)
coulure(D(3.5), 17.5, 8.2, 1.8, .4, derive=.3, halo=False)
coulure(D(7.5), 19.0, 12.8, 1.0, .3, derive=.2, halo=False)
coulure(D(72), 80.6, 62.0, 2.4, .5, derive=.7)
coulure(D(76), 55.8, 37.0, 1.1, .4, derive=.5, halo=False)
coulure(D(-84), 27.0, 6.0, 2.4, .6, derive=.8)
coulure(D(-52), 80.6, 68.0, 1.3, .35, derive=.4, halo=False)
coulure(D(196), 80.6, 62.0, 2.8, .6, derive=1.0)
coulure(D(192), 55.5, 36.0, 1.0, .45, derive=.6, halo=False)
# par terre : une nappe qui part de sous le jable et s'élargit sous le bec, puis des éclaboussures
V = []; T = []
def tache(cx, cy, r, n, irr, z=.1):
    k = len(V); V.append((cx, cy, z+.06))
    V.extend((cx+r*q*math.cos(a), cy+r*q*math.sin(a), z) for a, q in zip(np.linspace(0, 2*math.pi, n+1)[:n], rg.uniform(*irr, n)))
    T.extend([k, k+1+i, k+1+(i+1) % n] for i in range(n))
tache(.8, Y0-10.0, 6.6, 15, (.6, 1.3)); tache(-.6, -27.6, 3.4, 9, (.7, 1.2), .09); tache(.1, Y0-4.0, 3.0, 8, (.55, 1.0), .11)
for x, y, r_ in ((8.6, Y0-12.5, 1.1), (-7.8, Y0-6.0, 1.5), (5.0, Y0-17.0, .7), (-4.0, Y0-16.0, .45)): tache(x, y, r_, 6, (.6, 1.3))
marque(maillage('Flaque_sol', V, T, 'bitume', lisse=60.), 0., 1.)

# ---------------- jeu
def doux(a, b, t): q = max(0., min(1., (t-a)/(b-a))); return q*q*(3-2*q)
def tirer(t):
    # un quart de tour, la burette se remplit, on referme d'un coup sec qui dépasse et revient
    o = doux(.05, .22, t)-doux(.72, .84, t)
    tourner(cle, z=90*o-7*math.sin(math.pi*doux(.84, .98, t)))
cycle('travail', 4.0, tirer)
vapeur((0, Y0-13.1, ZR-5.0), (0, 0, -1), debit=.25, taille=.02, vitesse=.7, genre='goutte', rythme=.3)
ancre('interaction', (0, Y0-9.0, ZR+5.0), (0,-1,0), action='tirer')
ancre('poignee', C(TJ, RJ, 89.0), tuple(n), usage='jauge')
ancre('accroche', (0, 0, 85.5), (0,0,1), sorte='dessus')
collision(tour('Col_fut', [(0,0), (29,0), (29,85.5), (0,85.5)], I, 'tole', 6), seul=True)
exporter(dict(titre="Fût d'huile", resume="Fût de 180 L cerclé, robinet à boisseau et godet de reprise : 1 800 burettes dues à la Fonderie, versées ou perdues"), taille=(58, 0, 88))
