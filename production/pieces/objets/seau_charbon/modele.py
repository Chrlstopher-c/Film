"""Seau à charbon de détail : tôle agrafée et rivée, bec verseur devant, poignée de bascule derrière, plein de houille.
32 cm à la poignée de l'anse ; Ø 25 en haut, Ø 19 au fond, environ 8 L, soit les 5 kg vendus 1,5 th au détail (K-A09).
Le prix est écrit chaque jour à la craie de métal sur un rectangle repeint en noir. Tare au pochoir : 1,8 kg.
Énergie : le bras du porteur. Entretien : rustine rivée, oreille droite remplacée, boulonnée, avec une butée qui
retient l'anse hors de la houille. Usures : bec frotté par la houille versée, poignée de porcelaine polie et ébréchée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('seau_charbon', 'objet')
rg = np.random.default_rng(1509)

# ---------------- la surface du seau : (theta, z) -> point. theta = 0 devant (-Y), croît vers +X
Z0, ZH, R0, R1 = .9, 22.4, 9.4, 12.3
BOSSES = [(.95, 9.5, 1.25, .30, 3.2), (-2.2, 14.0, .9, .25, 2.6), (2.55, 5.0, .7, .2, 2.2), (-.85, 4.2, .55, .16, 1.8), (1.9, 20.0, .8, .22, 2.0)]   # theta, z, creux, largeur, hauteur
def ecart(a, b): return (a-b+math.pi) % (2*math.pi)-math.pi
def bec(t, z): return math.exp(-(ecart(t, 0)/.34)**2)*max(0., (z-14.)/(ZH-14.))**2
def rayon(t, z):
    r = R0+(R1-R0)*(z-Z0)/(ZH-Z0)+3.1*bec(t, z)
    for zn in (6.2, 17.6): r += .32*math.exp(-((z-zn)/.45)**2)
    for bt, bz, p, lt, lz in BOSSES: r -= p*math.exp(-(ecart(t, bt)/lt)**2-((z-bz)/lz)**2)
    return r
def haut(t): return ZH+1.3*math.exp(-(ecart(t, 0)/.3)**2)-.7*math.exp(-(ecart(t, 1.9)/.16)**2)        # bec relevé, un bord écrasé
def S(t, z, off=0.):
    r = rayon(t, z)+off; return V3((r*math.sin(t), -r*math.cos(t), z))
def U(u, z, off=0.): return S(u/rayon(0, 11.) if False else u/11., z, off)          # u en cm d'arc (rayon moyen 11)

def coque(nom, off, mat, n=36, inv=False, lisse=55., zs=None):
    ts = np.linspace(-np.pi, np.pi, n, endpoint=False); zs = zs or [Z0, 3.6, 5.4, 6.2, 7.0, 9.5, 12.0, 14.5, 16.8, 17.6, 18.4, 20.2, 1.]
    V = []; 
    for z in zs:
        for t in ts:
            zz = haut(t) if z == 1. else z; V.append(tuple(S(t, zz, off)))
    k = len(zs); F = [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(k-1) for i in range(n)]
    if inv: F = [f[::-1] for f in F]
    return maillage(nom, V, F, mat, lisse=lisse)
coque('Corps', 0., 'tole')
coque('Corps_dedans', -.28, 'tole_rouillee', inv=True, n=28, zs=[18.4, 20.2, 1.])
ts = np.linspace(-np.pi, np.pi, 28, endpoint=False)
# fond
V = [tuple(S(t, Z0, .02)) for t in ts]+[(0, 0, Z0+.25)]; maillage('Fond', V, [[(i+1) % 28, i, 28] for i in range(28)], 'tole_rouillee')
# cercle de pied : rouillé, il prend le choc
tour('Cercle_pied', [(9.0, 0), (9.95, 0), (10.15, .35), (9.95, 1.5), (9.55, 1.8)], Matrix.Identity(4), 'fer_noir', 28)
# bord roulé sur fil ; devant, le bec est usé jusqu'au métal par la houille versée
bord = [S(t, haut(t), -.1) for t in np.linspace(-np.pi, np.pi, 40, endpoint=False)]
tuyau('Bord_roule', bord+[bord[0]], .52, 'fer_noir', lisse=False, n=6, bouts=False)
tuyau('Bec_use', [S(t, haut(t)+.06, -.1) for t in np.linspace(-.3, .27, 7)], .57, 'acier_poli', lisse=False, n=6)

# ---------------- plaquages conformes à la tôle
def plaquage(nom, contour_t, contour_z, mat, off, nu=10, nv=4):
    """bande entre deux lignes (fonctions de s) : suit la tôle, mord dedans par son dos"""
    V = []
    for o in (off, -.12):
        for j in range(nv+1):
            for i in range(nu+1):
                s, q = i/nu, j/nv; t = contour_t(s); a, b = contour_z(s); V.append(tuple(S(t, a+(b-a)*q, o)))
    w = nu+1; N = w*(nv+1); F = [[j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i] for j in range(nv) for i in range(nu)]
    bordure = [i for i in range(nu+1)]+[j*w+nu for j in range(1, nv+1)]+[nv*w+i for i in range(nu-1, -1, -1)]+[j*w for j in range(nv-1, 0, -1)]
    for a, b in zip(bordure, bordure[1:]+bordure[:1]): F.append([b, a, a+N, b+N])
    return maillage(nom, V, F, mat, lisse=30.)
# rectangle repeint en noir : l'ardoise du prix, coups de brosse irréguliers
def zz_ard(s): return (7.4+.35*math.sin(s*11)+.2*math.sin(s*29), 16.35+.3*math.sin(s*17+1))
plaquage('Ardoise', lambda s: -.82+1.64*s, zz_ard, 'encre', .09, 16, 3)

# ---------------- écriture : traits à la craie ou au poinçon, portés par la surface
G = {'1': [[(.6,4.4),(2,6),(2,0)]], '5': [[(3.7,6),(.4,6),(.2,3.4),(2.6,3.6),(3.8,2.6),(3.8,1.1),(2.7,0),(.2,.2)]], ',': [[(.9,.9),(1,.3),(.3,-1.1)]],
 'T': [[(0,6),(4,6)], [(2,6),(2,0)]], 'H': [[(0,0),(0,6)], [(4,0),(4,6)], [(0,3),(4,3)]], 'K': [[(0,0),(0,6)], [(4,6),(0,2.6)], [(1.4,3.6),(4,0)]],
 'G': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1),(4,2.8),(2.2,2.8)]], 'A': [[(0,0),(2,6),(4,0)], [(.8,2.2),(3.2,2.2)]], 'R': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)], [(2,2.8),(4,0)]],
 'E': [[(4,0),(0,0),(0,6),(4,6)], [(0,3),(3,3)]], 'N': [[(0,0),(0,6),(4,0),(4,6)]], 'D': [[(0,0),(0,6),(2.5,6),(4,4.5),(4,1.5),(2.5,0),(0,0)]], 'V': [[(0,6),(2,0),(4,6)]],
 '8': [[(1,3),(0,4),(0,5),(1,6),(3,6),(4,5),(4,4),(3,3),(1,3),(0,2),(0,1),(1,0),(3,0),(4,1),(4,2),(3,3)]], 'I': [[(2,0),(2,6)]], 'O': [[(1,0),(0,1),(0,5),(1,6),(3,6),(4,5),(4,1),(3,0),(1,0)]]}
ETROIT = {',': 1.6, '1': 3., ' ': 2.5, 'I': 4.}
def traits(nom, lignes, mat, off, e, tremble=0., t0=0., morde=True):
    """lignes : listes de (u, z) en cm d'arc. Ruban d'épaisseur e posé sur la tôle"""
    V = []; F = []
    for L in lignes:
        P = [np.array(L[0], float)]
        for a, b in zip(L, L[1:]):
            a, b = np.array(a, float), np.array(b, float); k = max(1, int(np.linalg.norm(b-a)/2.0))
            for i in range(1, k+1): P.append(a+(b-a)*i/k+(rg.uniform(-tremble, tremble, 2) if i < k else 0))
        cote = []
        for i, p in enumerate(P):
            d = P[min(i+1, len(P)-1)]-P[max(i-1, 0)]; d = d/(np.linalg.norm(d) or 1); n = np.array([-d[1], d[0]]); w = e/2*float(rg.uniform(.75, 1.15)); cote.append((p+n*w, p-n*w))
        k0 = len(V)
        for g, h in cote:
            for p in (g, h): V.append(tuple(S(t0+p[0]/11.6, p[1], off)))
        for i in range(len(cote)-1): a = k0+2*i; F.append([a, a+1, a+3, a+2])
        if morde: j = len(V); u, z = P[0]; V += [tuple(S(t0+u/11.6, z, off)), tuple(S(t0+(u+.3)/11.6, z, off)), tuple(S(t0+u/11.6, z-.1, -.15))]; F.append([j, j+1, j+2])
    o = maillage(nom, V, F, mat, lisse=60.)
    # les faces regardent dehors
    m = o.data; m.update()
    for p in m.polygons:
        if p.normal.dot(Vector((p.center.x, p.center.y, 0))) < 0: p.flip()
    return o
def mot(txt, u, z, h, esp=.24, pente=0., dz=0.):
    k = h/6.; larg = [ETROIT.get(c, 4.)*k for c in txt]; x = u-(sum(larg)+esp*h*(len(txt)-1))/2; out = []
    for i, (c, l) in enumerate(zip(txt, larg)):
        for L in G.get(c, []): out.append([(x+a*k+b*k*pente, z+b*k+(x-u)*dz-h/2) for a, b in L])
        x += l+esp*h
    return out
traits('Craie_prix', mot('1,5 TH', -.1, 13.0, 4.0, .17, .1, .03), 'email_blanc', .2, .62, .09)
traits('Craie_poids', mot('5 KG', .4, 8.8, 2.1, .22, .1, -.02), 'email_blanc', .2, .36, .05)
traits('Craie_souligne', [[(-5.6, 10.45), (-1., 10.6), (5.4, 10.55)]], 'email_blanc', .2, .24, .08)
# le prix de la veille, effacé à la main : poussière de craie restée dans la brosse
traits('Craie_effacee', [[(-7.6, 15.4), (-5.4, 14.6), (-3.6, 15.2)], [(-7.2, 14.4), (-5.8, 14.0)], [(4.2, 8.3), (6.9, 8.9)]], 'laine_laitier', .14, .16, .12)
# tare au pochoir dans la bande du bas, sous l'ardoise : la bascule la retranche
traits('Tare', mot('TARE 1,8', -2.7, 3.7, 1.9, .22), 'peinture_creme', .13, .28)

# ---------------- plaque de rappel en laiton, rivée sur le flanc gauche
def zz_pl(s): return (8.8, 13.4)
plaquage('Plaque', lambda s: -1.95+.82*s, zz_pl, 'laiton_mat', .22, 6, 1)
tc = -1.54
traits('Grave_rendre', mot('A RENDRE', 0, 11.9, 1.35, .2)+[[(-4.15, 13.1), (-3.65, 12.78)]]+mot('VIDE', 0, 9.95, 1.5, .24), 'encre', .27, .2, t0=tc, morde=False)
rivets([S(tc+s*.37, z, .2) for s in (1,-1) for z in (9.3, 12.9)], [S(tc+s*.37, z, 1)-S(tc+s*.37, z, 0) for s in (1,-1) for z in (9.3, 12.9)], .3, 'fer_noir')

# ---------------- agrafure verticale rivée (à l'arrière gauche) et rustine rouillée
ts_ = -2.55
plaquage('Agrafure', lambda s: ts_-.08+.16*s, lambda s: (1.6, 22.1), 'tole', .2, 1, 8)
P = [S(ts_, z, .2) for z in np.linspace(2.6, 21., 6)]; rivets(P, [V3((p.x, p.y, 0)).normalized() for p in P], .34, 'fer_noir')
# rustine boulonnée sur le trou de rouille, en bas à droite devant
plaquage('Rustine', lambda s: .66+.56*s, lambda s: (2.0+.25*s, 8.1-.7*s), 'tole_rouillee', .3, 5, 2)
for k, (t, z) in enumerate(((.70, 2.7), (.94, 2.8), (1.17, 2.9), (.70, 7.4), (.93, 7.1), (1.17, 6.8))):
    p = S(t, z, .28); n = V3((p.x, p.y, 0)).normalized()
    if k == 4: vis(p, n, .52, 'laiton', tete='fendue', rondelle=True)
    else: rivets([p], [n], .34, 'fer_noir')

# rouille au pied et sous le bord, coulures de poussier sous le bec
def tache(nom, t, z, lt, lz, mat, off=.05, k=8):
    V = [tuple(S(t, z, off))]
    for i in range(k):
        a = 2*math.pi*i/k; q = float(rg.uniform(.45, 1.2)); V.append(tuple(S(t+lt*q*math.cos(a), max(1.2, z+lz*q*math.sin(a)), off-.02)))
    V += [tuple(S(t, z, -.12)), tuple(S(t+.01, z, -.12))]
    F = [[0, 1+i, 1+(i+1) % k] for i in range(k)]+[[0, k+1, k+2]]; o = maillage(nom, V, F, mat); m = o.data; m.update()
    for p in m.polygons:
        if p.normal.dot(Vector((p.center.x, p.center.y, 0))) < 0: p.flip()
for t, z, lt, lz in ((-.5, 2.1, .2, 1.3), (.35, 1.9, .28, .9), (1.75, 2.6, .25, 1.8), (-1.45, 2.3, .34, 1.4), (2.9, 2.2, .3, 1.6), (-2.85, 3.4, .14, 2.6), (.96, 9.4, .16, 1.3), (1.9, 19.8, .15, 1.2), (-2.2, 13.6, .12, 1.4), (-.95, 4.4, .09, .9)):
    tache('Rouille', t, z, lt, lz, 'tole_rouillee')
for t, l, e in ((-.14, 5.6, .5), (.09, 3.6, .34), (.2, 4.8, .28), (-.3, 2.6, .3)):
    z = haut(t)-.4; V = [tuple(S(t-e/22, z, .07)), tuple(S(t+e/22, z, .07))]+[tuple(S(t+.008, z-l*.55, .07)), tuple(S(t-.01, z-l*.55, .07)), tuple(S(t, z-l, .06)), tuple(S(t, z-.2, -.15))]
    maillage('Poussier', V, [[0, 3, 2, 1], [3, 4, 2], [0, 1, 5]], 'charbon')
# éraflures de métal nu : le seau traîne sur son flanc avant quand on le bascule
traits('Eraflure', [[(-6.2, 4.9), (-4.6, 5.3)], [(4.0, 2.4), (6.4, 2.1)], [(-3.0, 2.2), (-1.8, 2.35)], [(7.2, 18.9), (9.0, 19.6)], [(-9.2, 17.0), (-8.0, 15.9)]], 'acier', .1, .14, .05)

# ---------------- poignée de bascule, derrière et en bas : la main qui ne tient pas l'anse
for t in (math.pi-.4, -math.pi+.4):
    p = S(t, 6.9, 0); n = V3((p.x, p.y, 0)).normalized(); plaquage('Patte_bascule', lambda s, t=t: t-.11+.22*s, lambda s: (5.3, 8.6), 'fer_noir', .3, 2, 2)
    for z in (5.8, 8.1): rivets([S(t, z, .3)], [n], .32, 'bronze')
a, b = S(math.pi-.4, 6.9, .15), S(-math.pi+.4, 6.9, .15)
tuyau('Poignee_bascule', [a, a+V3((0, 2.6, 0)), b+V3((0, 2.6, 0)), b], .55, 'fer_noir', lisse=False, n=6)
tuyau('Poli_bascule', [a.lerp(b, .25)+V3((0, 2.6, 0)), a.lerp(b, .75)+V3((0, 2.6, 0))], .62, 'acier', lisse=False, n=6)

# ---------------- oreilles : la gauche d'origine (rivée), la droite remplacée (boulonnée, avec butée)
ZP = 19.6; XP = rayon(math.pi/2, ZP)+.75
def oreille(s, contour, mat):
    F = base3((s*(rayon(s*math.pi/2, ZP-1.6)+.18), 0, ZP), (0, s, 0), (s, 0, 0))      # local : x = le long du flanc, y vers le haut
    Y = F.to_3x3()@UY
    if Y.z < 0: F = base3(F.translation, (0, -s, 0), (s, 0, 0))
    plaque('Oreille', [contour], .45, F, mat, .12); return F
F = oreille(-1, [(-2.5,-4.0), (2.5,-4.0), (2.1,-.6), (1.5,1.2), (0,1.9), (-1.5,1.2), (-2.1,-.6)], 'fer_noir')
for u, v in ((-1.4,-3.0), (1.4,-3.0), (0,-1.7)): rivets([F@V3((u, v, .22))], [F.to_3x3()@UZ], .36, 'bronze')
F = oreille(1, [(-3.3,-4.6), (3.0,-4.3), (3.2,-.4), (1.6,1.5), (0,1.9), (-1.6,1.3), (-3.3,-.9)], 'tole_rouillee')
for u, v, m, tt in ((-2.0,-3.2, 'acier', 'carree'), (1.9,-2.9, 'laiton', 'fendue')): vis(F@V3((u, v, .24)), F.to_3x3()@UZ, .55, m, tete=tt)
for s in (1,-1):
    tour('Oeillet', [(.55,0), (1.05,0), (1.05,.55), (.55,.55)], repere((s*(rayon(s*math.pi/2, ZP)+.1), 0, ZP), (s,0,0)), 'bronze', 8)

# anse : fil de fer de 8, retenue à 17° vers l'arrière par la butée ; les bouts traversent les oeillets et se recourbent
PHI = math.radians(17); HA = (30.6-ZP)/math.cos(PHI)
def A(x, h, d=0.): return V3((x, h*math.sin(PHI)+d*math.cos(PHI), ZP+h*math.cos(PHI)-d*math.sin(PHI)))
anse = pivot('anse', (0, 0, ZP), None, (1, 0, 0))
with pris(anse):
    pts = [A(XP-1.6, -.9), A(XP-1.35, 0), A(XP+.15, 0), A(XP+.55, 1.3), A(XP-.1, HA*.5), A(XP-2.6, HA*.82), A(7.0, HA*.975), A(3.0, HA)]
    pts = pts+[V3((-p.x, p.y, p.z)) for p in pts[::-1]]
    tuyau('Anse', coudes(pts, 1.2), .5, 'fer_noir', lisse=False, n=5)
    # poignée de porcelaine en deux demi-manchons : l'un ébréché, remplacé par une bague de fer-blanc
    G0 = A(0, HA)
    tour('Manchon', [(.55,-4.3), (1.25,-4.2), (1.5,-3.4), (1.22,-1.6), (1.32,.2), (1.22,1.8), (1.5,3.1), (1.2,3.9), (.55,3.9)], repere(G0, (1,0,0)), 'porcelaine', 10)
    for x, r in ((-4.55, 1.05), (4.2, 1.05)): tour('Bague', [(.5,-.3), (r,-.3), (r,.3), (.5,.3)], repere(G0+V3((x,0,0)), (1,0,0)), 'laiton_mat', 8)
    tour('Bague_reparee', [(1.25,-.55), (1.62,-.55), (1.62,.55), (1.25,.55)], repere(G0+V3((2.6,0,0)), (1,0,0)), 'fer_blanc', 10)
    # éclat de l'émail : la terre cuite grise dessous
    n = V3((0, -math.cos(PHI), math.sin(PHI))); Fe = base3(G0+V3((-2.5,0,0))+n*1.25, (1,0,0), n)
    maillage('Ebrechure', [tuple(Fe@V3(p)) for p in ((-.8,-.1,.06), (-.1,-.55,.09), (.7,-.15,.07), (.3,.5,.08), (-.45,.4,.07), (0,0,-.25))], [[0,1,2,3,4], [0,5,1]], 'laine_laitier')
# butée soudée à l'oreille remplacée : l'anse s'y appuie, elle ne tombe plus dans la houille
d = A(XP+.3, 3.0, 1.0)
tuyau('Butee', [(rayon(math.pi/2, ZP)+.15, 2.0, ZP+.4), (XP+.2, d.y+.15, d.z-.45), (XP+.9, d.y+.1, d.z-.35)], .42, 'acier', lisse=False, n=6)

# ---------------- la houille : lit de poussier puis blocs à cassures franches
def lit():
    n = 30; V = []; an = np.linspace(-np.pi, np.pi, n, endpoint=False); anneaux = ((1., 0.), (.72, 1.6), (.42, 3.0), (.15, 3.6))
    for q, h in anneaux:
        for t in an:
            r = (rayon(t, 19.4)-.35)*q; V.append((r*math.sin(t), -r*math.cos(t), 19.4+h+(float(rg.uniform(-.4, .5)) if q < 1 else 0)))
    V.append((0, 0, 23.4)); k = len(anneaux)
    F = [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(k-1) for i in range(n)]+[[(k-1)*n+i, (k-1)*n+(i+1) % n, k*n] for i in range(n)]
    maillage('Poussier_lit', V, F, 'charbon', lisse=15.)
lit()
ICO_V = None
def ico():
    f = (1+5**.5)/2; V = [V3(p).normalized() for p in ((-1,f,0),(1,f,0),(-1,-f,0),(1,-f,0),(0,-1,f),(0,1,f),(0,-1,-f),(0,1,-f),(f,0,-1),(f,0,1),(-f,0,-1),(-f,0,1))]
    F = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    return V, F
def bloc(c, r, gros=False):
    """bloc de houille : polyèdre irrégulier aplati, cassé par deux ou trois plans francs"""
    V, F = ico(); F = list(F)
    if gros:
        mil = {}; G_ = []
        def m(a, b):
            k = (min(a,b), max(a,b))
            if k not in mil: mil[k] = len(V); V.append((V[a]+V[b]).normalized())
            return mil[k]
        for a, b, d in F: x, y, z = m(a,b), m(b,d), m(d,a); G_ += [(a,x,z), (b,y,x), (d,z,y), (x,y,z)]
        F = G_
    P = [v*float(rg.uniform(.82, 1.16)) for v in V]
    for _ in range(4):
        n = V3(rg.normal(size=3)).normalized(); d = float(rg.uniform(.45, .72)); P = [p-n*max(0., p.dot(n)-d) for p in P]
    Mx = Matrix.Translation(V3(c))@Matrix.Rotation(float(rg.uniform(-.5,.5)), 4, 'X')@Matrix.Rotation(float(rg.uniform(-.5,.5)), 4, 'Y')@Matrix.Rotation(float(rg.uniform(0, 6.28)), 4, 'Z')
    ech = V3((float(rg.uniform(1.0,1.35)), float(rg.uniform(.85,1.1)), float(rg.uniform(.7,.95))))*r
    maillage('Houille', [tuple(Mx@V3((p.x*ech.x, p.y*ech.y, p.z*ech.z))) for p in P], F, 'charbon', lisse=12.)
# couronne contre le bord, puis le dôme
for i in range(11):
    t = -math.pi+i*2*math.pi/11+float(rg.uniform(-.12, .12)); q = 8.9+float(rg.uniform(-.4, .4)); bloc((q*math.sin(t), -q*math.cos(t), 21.7+float(rg.uniform(-.2, .7))), float(rg.uniform(2.4, 3.1)))
for i in range(7):
    t = i*2*math.pi/7+.3; q = 5.2+float(rg.uniform(-.6, .6)); bloc((q*math.sin(t), -q*math.cos(t), 23.5+float(rg.uniform(-.3, .7))), float(rg.uniform(2.6, 3.4)), i % 2 == 0)
bloc((-1.6, -.8, 25.3), 3.8, True); bloc((2.9, 1.7, 24.9), 2.9); bloc((1.2, -3.4, 24.6), 2.4); bloc((-3.6, 2.9, 24.7), 2.3)
bloc((.6, -11.6, 22.8), 2.2); bloc((-2.3, -10.4, 22.5), 1.6)          # deux blocs engagés dans le bec
for i in range(10):
    t = float(rg.uniform(-3.14, 3.14)); q = float(rg.uniform(2, 8.5)); bloc((q*math.sin(t), -q*math.cos(t), 25.0-q*q*.03), float(rg.uniform(.9, 1.4)))

# ---------------- jeu
ancre('poignee', A(0, HA), (0, -1, 0), parent=anse, cote='droite')
ancre('interaction', (0, -13, 20), (0, -1, 0), action='prendre')
collision(boite_col((0, 0, 13), (25, 25, 26)), seul=True)
exporter(dict(titre='Seau de houille', resume="Seau de détail de 5 kg de houille, prix chaque jour à la craie de métal, à rendre vide"), taille=(0, 0, 32))
