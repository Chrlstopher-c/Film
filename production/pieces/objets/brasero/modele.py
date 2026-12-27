"""Brasero de rue : une cuve d'accumulateur réformée pour couture fendue, calotte tranchée au chalumeau.
Énergie : la houille. Transformation : combustion sur grille. Mouvement : l'air monte par l'ancienne bouche d'injection
(clapet à levier) et par les jours découpés ; la potence pivote pour ôter la bouilloire. Chaleur perdue : c'est elle qu'on vient
chercher. Entretien : tisonnier pour la grille, cendrier à tirer par sa poignée, rustine vissée sur la fente."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('brasero', 'objet')
import random
rnd = random.Random(1729)
rad = math.radians
def pol(th, r, z): return V3((r*math.cos(rad(th)), r*math.sin(rad(th)), z))
def radial(th): return V3((math.cos(rad(th)), math.sin(rad(th)), 0))
def ecart(a, b): return (a-b+180) % 360-180
# budget d'objet : versions maigres des primitives (6 500 triangles)
def pave(nom, centre, dims, mat, biseau=0, Mx=None):
    V = [V3((x*dims[0]/2, y*dims[1]/2, z*dims[2]/2))+V3(centre) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    if Mx is not None: V = [Mx@v for v in V]
    return maillage(nom, V, [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)], mat, lisse=20.)
def fer(nom, a, b, r, mat, n=5): return tuyau(nom, [V3(a), V3(b)], r, mat, lisse=False, n=n)
def boulon(p, n, r=.5, mat='acier', fendue=False):
    """tête carrée, ou tête fendue : une rayure noire en travers"""
    M_ = repere(p, n, (p[0]*7+p[2]*13) % 3.1); V = [M_@V3((x*r*k, y*r*k, z*r)) for k, z in ((1.2, -.45), (.95, 1.05)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    maillage('Boulon', V, [[k, (k+1) % 4, 4+(k+1) % 4, 4+k] for k in range(4)]+[[4, 5, 6, 7]], mat, lisse=30.)
    if fendue: maillage('Fente_vis', [M_@V3((x*r*.85, y*r*.2, r*(1.05+.05*y))) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[0, 1, 2, 3]], 'trou')

# ---------------------------------------------------------------- virole : une tôle enroulée, découpée
R0, EP, Z0, ZM = 22.5, .9, 31., 54.
JOURS = [(264, 23, 48.5, 62.5), (352, 15, 49.5, 60.5), (158, 14, 48.5, 59.)]      # centre, demi-ouverture, bas, haut
LANGUES = [(56, 7, 83.5), (304, 6, 80.5), (176, 8, 82.)]                          # restes de calotte laissés debout
SIEGES = [125, 148, 212, 235]; ZS = 74.6                                          # entailles qui portent les deux fers à galets
def jour(th):
    for c, w, zb, zt in JOURS:
        s = ecart(th, c)/w
        if abs(s) < 1:
            q = max(0., 1-s**4)**.38; mi = (zb+zt)/2; dz = (zt-zb)/2
            return mi-dz*q+.5*math.sin(s*7+c), mi+dz*q+.7*math.sin(s*5.3+c*.7)+(.9*(1-s*s))
    return ZM, ZM
def bord(th):
    z = 72.4+1.1*math.sin(rad(th*3+40))+.7*math.sin(rad(th*7))+.45*math.sin(rad(th*17+10))
    for c in SIEGES:
        k = max(0., min(1., (7-abs(ecart(th, c)))/3.5)); z = z*(1-k)+ZS*k
    for c, w, h in LANGUES:
        d = ecart(th, c)
        if abs(d) < w*1.7:
            k = max(0., min(1., (w*1.7-abs(d))/(w*.75))); z = max(z, z*(1-k)+(h+d*.16)*k)
    return z
def chauffe(th): return 60.5+3.2*math.sin(rad(th*2+70))+1.7*math.sin(rad(th*5))+1.1*math.sin(rad(th*11+30))
def bosse(th, z): return -.8*math.exp(-((ecart(th, 24)/11)**2+((z-50)/6)**2))
TH = set(np.round(np.arange(0, 360, 10.), 2))
for c, w, zb, zt in JOURS: TH |= {round((c+s*w) % 360, 2) for s in (-1, -.975, -.9, .9, .975, 1)}
for c, w, h in LANGUES: TH |= {round((c+s*w) % 360, 2) for s in (-1.7, -.95, 0, .95, 1.7)}
TH = sorted(TH); TH = [t for i, t in enumerate(TH) if i == 0 or t-TH[i-1] > .45]; TH.append(TH[0]+360)

def nappe(nom, cols, mat, flip=False):
    """cols : liste de (point bas, point haut) ; quadrillage continu, texture déroulée"""
    V = []; F = []; U = []; u = 0.
    for i, (a, b) in enumerate(cols):
        if i: u += ((a+b)/2-(cols[i-1][0]+cols[i-1][1])/2).length*.01
        V += [a, b]; U += [(u, a.z*.01), (u, b.z*.01)]
    for i in range(len(cols)-1):
        if (cols[i][1]-cols[i][0]).length < .03 and (cols[i+1][1]-cols[i+1][0]).length < .03: continue
        q = [2*i, 2*i+2, 2*i+3, 2*i+1]; F.append(q[::-1] if flip else q)
    if F:
        u = sorted({v for f in F for v in f}); m = {v: j for j, v in enumerate(u)}
        return maillage(nom, [V[v] for v in u], [[m[v] for v in f] for f in F], mat, uv=[U[v] for v in u], lisse=35.)
def strates(th):
    b, t = jour(th); h = bord(th); m = chauffe(th); m1 = max(Z0, min(m, b)); m2 = max(t, min(m, h-.3))
    return [(Z0, m1, 'tole'), (m1, b, 'tole_rouillee'), (t, m2, 'tole'), (m2, h, 'tole_rouillee')]
ST = [strates(t) for t in TH]
for k in range(4):
    nappe('Virole', [(pol(t, R0+bosse(t, s[k][0]), s[k][0]), pol(t, R0+bosse(t, s[k][1]), s[k][1])) for t, s in zip(TH, ST)], ST[0][k][2])
# dedans : sous le lit de braises on ne voit rien, deux bandes suffisent
for za, zb in ((lambda t: 46., lambda t: jour(t)[0]), (lambda t: jour(t)[1], bord)):
    nappe('Virole_dedans', [(pol(t, R0-EP+bosse(t, za(t)), za(t)), pol(t, R0-EP+bosse(t, zb(t)), zb(t))) for t in TH], 'fonte', True)
# tranches de la découpe (crête, allèges et linteaux des jours), réunies par matière
TR = {}
def tranche(i, zf, mat, flip):
    V, F = TR.setdefault(mat, ([], [])); n = len(V)
    for k in (i, i+1):
        t = TH[k]; z = zf(t)-.03 if flip else zf(t)+.03; V += [pol(t, R0+.04+bosse(t, z), z), pol(t, R0-EP-.04+bosse(t, z), z)]
    q = [n, n+2, n+3, n+1]; F.append(q[::-1] if flip else q)
for i in range(len(TH)-1):
    a, c = TH[i], TH[i+1]; mid = (a+c)/2
    # la crête est polie là où le tisonnier frotte et là où l'on pose les mains
    tranche(i, bord, 'acier_poli' if (abs(ecart(mid, 14)) < 13 or abs(ecart(mid, 285)) < 9) else 'fer_noir', True)
    if max(jour(a)[1]-jour(a)[0], jour(c)[1]-jour(c)[0]) > .05:
        tranche(i, lambda t: jour(t)[0], 'acier_poli' if abs(ecart(mid, 264)) < 12 else 'fer_noir', True)
        tranche(i, lambda t: jour(t)[1], 'fer_noir', False)
for mat, (V, F) in TR.items(): maillage('Tranche', V, F, mat, lisse=30.)
# coulures de métal fondu sous la découpe (le chalumeau allait vite)
for th, dz in ((38, 0), (281, -.2), (329, .4)):
    z = bord(th)-.3
    tour('Bavure', [(0, -2.4-dz), (.38, -1.7-dz), (.55, 0), (0, .25)], repere(pol(th, R0+.05, z), UZ), 'tole_rouillee', 4)

# fond embouti et son collet
tour('Fond', [(4.3, 24.2), (11, 24.8), (18.5, 26.9), (22.4, 30.6), (22.55, 31.3), (22.2, 31.5)], Matrix.Identity(4), 'tole', 20)

# ---------------------------------------------------------------- rivets : deux rangs en quinconce (K-M06, Ø 10)
def tetes(liste, r, mat, nom='Rivets'):
    V = []; F = []
    for p, n in liste:
        M_ = repere(p, n, rnd.random()); b = len(V)
        for k in range(6): a = math.pi*k/3; V.append(M_@V3((r*math.cos(a), r*math.sin(a), -.14)))
        V.append(M_@V3((0, 0, r*.72)))
        F += [[b+k, b+(k+1) % 6, b+6] for k in range(6)]
    maillage(nom, V, F, mat, lisse=89.)
NEUFS = {(0, 17), (1, 18)}
vieux = []; neufs = []
for rang, z in enumerate((32.1, 34.3)):
    for k in range(24):
        th = k*15+rang*7.5; (neufs if (rang, k) in NEUFS else vieux).append((pol(th, R0+.02, z), radial(th)))
# couture longitudinale : recouvrement de 30 mm, deux rangs
def plaque_courbe(nom, th0, th1, z0, z1, r, ep, mat, n=6):
    ts = np.linspace(th0, th1, n+1)
    nappe(nom, [(pol(t, r+ep, z0), pol(t, r+ep, z1)) for t in ts], mat)
    for z, fl in ((z0, False), (z1, True)): nappe(nom+'_c', [(pol(t, r-.2, z), pol(t, r+ep+.05, z)) for t in ts], mat, not fl)
    for t, fl in ((th0, True), (th1, False)): nappe(nom+'_b', [(pol(t, r-.2, z0), pol(t, r+ep+.05, z0)), (pol(t, r-.2, z1), pol(t, r+ep+.05, z1))], mat, fl)
plaque_courbe('Couvre_joint', 112, 123, 31.3, bord(117)-1.4, R0, .35, 'tole', 2)
for k in range(9):
    for j, th in enumerate((114.6, 120.4)):
        z = 39+k*3.9+j*1.9
        if z < bord(th)-2: (neufs if (k, j) == (5, 0) else vieux).append((pol(th, R0+.35, z), radial(th)))
tetes(vieux, .62, 'fer_noir'); tetes(neufs, .66, 'acier_poli', 'Rivets_neufs')

# ---------------------------------------------------------------- fente, trous d'arrêt, rustine
def peau(th):
    """rayon réel de la virole facettée à l'angle th"""
    th %= 360
    for a, c in zip(TH, TH[1:]):
        if a <= th <= c or a <= th+360 <= c:
            t = th if a <= th <= c else th+360; return R0*math.cos(rad((c-a)/2))/math.cos(rad(t-(a+c)/2))
    return R0
def trait(nom, pts, larg, mat, sors=.06):
    """trait posé sur la virole : pts = [(theta, z)], larg en cm"""
    V = []; F = []
    for (t0, z0), (t1, z1) in zip(pts, pts[1:]):
        du = rad(t1-t0)*R0; dv = z1-z0; L = math.hypot(du, dv) or 1; nu, nv = -dv/L*larg/2, du/L*larg/2; b = len(V)
        for t, z, s in ((t0, z0, -1), (t1, z1, -1), (t1, z1, 1), (t0, z0, 1)):
            th = t+s*math.degrees(nu/R0); V.append(pol(th, peau(th)+bosse(th, z)+(sors if s > 0 else -.025), z+s*nv))
        F.append([b, b+1, b+2, b+3])
    maillage(nom, V, F, mat, lisse=5.)
fente = [(213, bord(213)-.1), (214.6, 71), (213.4, 69), (215.5, 67.2), (214.8, 65)]
trait('Fente', fente, .4, 'trou', .09)
fente2 = [(215.8, 52), (214.6, 49.8), (216.4, 47.4), (215.6, 45.2)]
trait('Fente_bas', fente2, .3, 'trou', .09)
tour('Trou_arret', [(.75, -.2), (.6, .12), (0, .12)], repere(pol(215.6, R0, 44.6), radial(215.6)), 'trou', 7)
plaque_courbe('Rustine', 203, 227, 51.5, 66, R0, .45, 'fer_blanc', 4)
for i, (th, z, t) in enumerate(((205.5, 53.5, 'carree'), (215, 53.2, 'fendue'), (224.5, 54, 'carree'), (206, 63.8, 'fendue'), (224, 63.4, 'carree'))):
    boulon(pol(th, R0+.45, z), radial(th), .72 if i != 3 else .5, 'bronze' if i == 3 else 'acier', t == 'fendue')

# ---------------------------------------------------------------- écriture au trait (poinçon sur la plaque, clou sur la tôle)
def plat(M, txt, u, v, h, larg, pas, ep, mat, rot=0.):
    """texte frappé : M porte un point (u, v, relief) de la surface écrite dans le monde ; un bord de chaque trait mord la tôle"""
    c_, s_ = math.cos(rad(rot)), math.sin(rad(rot)); V = []; F = []; u0 = -(len(txt)-1)*pas/2-larg/2
    q_ = lambda x, y, d: M(u+x*c_-y*s_, v+x*s_+y*c_, d)
    for i, c in enumerate(txt):
        for l in GLYPHES.get(c, ()):
            pts = [V3((u0+i*pas+x*larg, (y-.5)*h, 0)) for x, y in l]
            for p, q in zip(pts, pts[1:]):
                d = (q-p).normalized(); m = V3((-d.y, d.x, 0))*ep/2; p2, q2 = p-d*ep*.4, q+d*ep*.4; n = len(V); V += [q_(w.x, w.y, d_) for w, d_ in ((p2-m, -.05), (q2-m, -.05), (q2+m, .06), (p2+m, .06))]; F.append([n, n+1, n+2, n+3])
    maillage('Frappe', V, F, mat, lisse=5.)
GLYPHES = {'A': [[(0,0),(.5,1),(1,0)], [(.2,.4),(.8,.4)]], 'B': [[(0,0),(0,1),(.8,.85),(0,.52),(.95,.25),(0,0)]],
 'C': [[(1,.85),(.5,1),(0,.65),(0,.3),(.5,0),(1,.15)]], 'E': [[(.95,1),(0,1),(0,0),(.95,0)], [(0,.52),(.7,.52)]],
 'I': [[(.5,0),(.5,1)]], 'L': [[(0,1),(0,0),(.85,0)]], 'M': [[(0,0),(.05,1),(.5,.45),(.95,1),(1,0)]], 'N': [[(0,0),(0,1),(1,0),(1,1)]],
 'O': [[(.5,0),(0,.3),(0,.7),(.5,1),(1,.7),(1,.3),(.5,0)]], 'P': [[(0,0),(0,1),(.9,.85),(.9,.62),(0,.48)]],
 'R': [[(0,0),(0,1),(.9,.85),(.9,.62),(0,.48),(1,0)]], 'S': [[(.95,.88),(.4,1),(0,.75),(1,.3),(.6,0),(0,.1)]], 'T': [[(0,1),(1,1)], [(.5,1),(.5,0)]],
 'U': [[(0,1),(0,.2),(.5,0),(1,.2),(1,1)]], 'V': [[(0,1),(.5,0),(1,1)]], 'F': [[(0,0),(0,1),(.95,1)], [(0,.52),(.7,.52)]],
 'É': [[(.95,.82),(0,.82),(0,0),(.95,0)], [(0,.44),(.7,.44)], [(.35,.96),(.75,1.18)]], '-': [[(.15,.5),(.85,.5)]],
 '1': [[(.15,.75),(.6,1),(.6,0)]], '2': [[(0,.8),(.45,1),(.95,.75),(0,0),(1,0)]], '6': [[(.85,1),(.2,.65),(0,.2),(.5,0),(.95,.25),(.6,.52),(.05,.4)]],
 '7': [[(0,1),(1,1),(.3,0)]], '9': [[(.15,0),(.8,.35),(1,.8),(.5,1),(.05,.75),(.4,.48),(.95,.6)]]}
def gravure(txt, th_c, z, h, larg, pas):
    n = len(txt); u0 = -(n*pas)/2
    for i, c in enumerate(txt):
        if c == ' ': continue
        dz = rnd.uniform(-.15, .15); pente = rnd.uniform(-.07, .07)
        for l in GLYPHES[c]:
            pts = [(th_c+math.degrees((u0+i*pas+x*larg*(.45 if c == 'I' else 1)+y*pente*h)/R0), z+dz+y*h+rnd.uniform(-.06, .06)) for x, y in l]
            trait('Rayure', pts, .36, 'acier_poli', .1)
TP, ZP = 312., 55.
def surf(u, v, d=None, ep=.45):
    th = TP+math.degrees(u/R0); c = 14.6/4; a = (th-(TP-14.6)) % (2*c)-c      # facette de la plaque
    return pol(th, (R0+ep)*math.cos(rad(c))/math.cos(rad(a))+(0. if d is None else (-.006 if d < 0 else .1)), ZP+v)
plaque_courbe('Plaque_cuve', TP-14.6, TP+14.6, ZP-3.7, ZP+3.7, R0, .45, 'laiton_mat', 4)
plat(surf, 'CUVE 16 BAR', 0, 2.35, 1.4, .68, .93, .24, 'encre')
plat(surf, 'III-2291', 0, -2.45, 1.3, .72, 1.1, .26, 'encre')
plat(lambda u, v, d: surf(u, v, d), 'RÉFORMÉE', .2, -.15, 1.6, .92, 1.32, .34, 'encre_rouge', 6)
for sx, sy in ((-1, 1), (1, -1)): boulon(surf(sx*5.1, sy*3.0), radial(TP+sx*13), .36, 'fer_noir', True)
gravure('LA BRAISE', 263, 44.6, 2.1, 1.25, 1.75)
gravure('NE SE COMPTE PAS', 265, 41.0, 1.9, .95, 1.36)

# ---------------------------------------------------------------- les deux colliers de la cage dorsale, réemployés
def collier_cuve(z, h, th_serrage, mat):
    tour('Collier_cuve', [(R0-.1, z-h/2), (R0+1.05, z-h/2+.3), (R0+1.05, z+h/2-.3), (R0-.1, z+h/2)], Matrix.Identity(4), mat, 20)
    for s in (-1, 1):
        th = th_serrage+s*3.4; pave('Oreille', (0, 0, 0), (3.6, 1.1, h-.2), mat, .25, base3(pol(th, R0+2.1, z), radial(th), UZ))
    a, b = pol(th_serrage-7, R0+2.8, z), pol(th_serrage+7, R0+2.8, z)
    fer('Tirant', a-(b-a).normalized()*1.2, b+(b-a).normalized()*1.2, .42, 'acier', 4)
    for p, s in ((a, -1), (b, 1)): boulon(p-(b-a).normalized()*s*.2, (b-a)*s, .8)
collier_cuve(37.8, 3.2, 300, 'fer_noir'); collier_cuve(66.4, 2.8, 128, 'fer_noir')

# ---------------------------------------------------------------- trois pieds : deux cornières et une bielle de récupération
def pied(th): return pol(th, 28.6, .9)
def attache(th): return pol(th, R0+1.15, 39.2)
def sur_pied(th, z): a, b = pied(th), attache(th); return a.lerp(b, (z-a.z)/(b.z-a.z))
for th in (212, 328):
    a, b = pied(th), attache(th); t = UZ.cross(radial(th))
    for nom, dims, off in (('Aile', (3.6, .6), (0, 0)), ('Aile2', (.6, 2.6), (1.5, -1.2))):
        M_ = base3((a+b)/2, t, (b-a)); pave(nom, (off[0], off[1], 0), (dims[0], dims[1], (b-a).length+.4), 'fer_noir', .15, M_)
    nn = (b-a).cross(t).normalized(); nn = nn if nn.dot(radial(th)) > 0 else -nn
    for z, mat in ((37.8, 'acier'), (33.6 if th == 212 else 35, 'acier' if th == 212 else 'bronze')): boulon(sur_pied(th, z)+nn*.3, nn, .7, mat)
    tour('Patin', [(0, 0), (3.1, 0), (3.1, .7), (1.8, 1.3), (0, 1.3)], Matrix.Translation(pol(th, 28.6, 0)), 'fonte', 6)
# la bielle : grosse tête au collier, petite tête au sol
a, b = pied(90)+V3((0, 0, 1.2)), attache(90); d = a-b; M_ = base3(b, d, radial(90))
plaque('Pied_bielle', [capsule(d.length, 3.1, 2.2)[::2], rectangle(d.length-13, 1.1, .001, d.length/2+.6, 0)], 1.3, M_, 'acier', .2)
for x, r in ((0, 1.6), (d.length, 1.15)):
    p = M_@V3((x, 0, 0)); fer('Axe_bielle', p-radial(90)*1.3, p+radial(90)*1.15, r*.8, 'bronze', 7); boulon(p+radial(90)*1.1, radial(90), r*.5, 'fer_noir' if x == 0 else 'acier')
pave('Chape_pied', (0, 28.6, 1.55), (3.4, 3.2, 1.9), 'fonte', .3)
tour('Patin', [(0, 0), (3.3, 0), (3.3, .5), (2.6, .75), (0, .75)], Matrix.Translation(pol(90, 28.6, 0)), 'fonte', 6)
# croisillon qui entretoise les pieds et porte le cendrier
for th in (212, 328, 90):
    p = sur_pied(th, 10.6); pave('Traverse', (0, 0, 0), ((V3((p.x, p.y, 0))).length+1, 2.6, .8), 'fer_noir', .2, base3(V3((p.x/2, p.y/2, 10.6)), radial(th), UZ))
    boulon((p.x*.93, p.y*.93, 10.95), UZ, .55)

# ---------------------------------------------------------------- cendrier : tôle emboutie, cendres, une braise tombée
tour('Cendrier', [(0, 10.85), (13.2, 10.85), (14.6, 14.6), (15.3, 15.1), (14.1, 15.0), (12.8, 11.6), (0, 11.6)], Matrix.Identity(4), 'tole_rouillee', 14)
def tas(nom, z0, R, H, mat, nr, nt, rug, c=(0, 0)):
    V = [(c[0], c[1], z0+H)]; F = []
    for i in range(1, nr+1):
        q = i/nr
        for k in range(nt):
            a = 2*math.pi*(k+.5*(i % 2))/nt; j = rnd.uniform(-1, 1)*rug*(1 if i < nr else 0); V.append((c[0]+R*q*math.cos(a), c[1]+R*q*math.sin(a), z0+H*(1-q**2.2)+j))
    F += [[0, 1+k, 1+(k+1) % nt] for k in range(nt)]
    for i in range(nr-1):
        A, B = 1+i*nt, 1+(i+1)*nt
        for k in range(nt):
            k1 = (k+1) % nt
            if (i+1) % 2: F += [[A+k, B+k, B+k1], [A+k, B+k1, A+k1]]
            else: F += [[A+k, B+k, A+k1], [A+k1, B+k, B+k1]]
    return maillage(nom, V, F, mat, lisse=20.)
def morceau(c, r, mat, inten=None, aplat=.8):
    """éclat de houille : bloc à cassures franches"""
    Q = Matrix.Rotation(rnd.uniform(0, 6.3), 3, 'Z')@Matrix.Rotation(rnd.uniform(-.7, .7), 3, 'X')@Matrix.Rotation(rnd.uniform(-.7, .7), 3, 'Y'); c = V3(c)
    W = []
    for k in range(6):
        a = math.pi*k/3+rnd.uniform(-.35, .35); h = (1 if k % 2 else -1)*rnd.uniform(.45, .95)*aplat; l = rnd.uniform(.75, 1.55)
        W.append(Q@V3((l*math.cos(a), l*math.sin(a)*.82, h))*r)
    F = [(1, 3, 5), (0, 4, 2), (0, 2, 1), (1, 2, 3), (2, 4, 3), (3, 4, 5), (4, 0, 5), (5, 0, 1)]
    o = maillage('Houille', [c+w for w in W], F, mat, lisse=18.)
    if inten is not None: o['intensite'] = inten
    if mat == 'charbon': o['suie'] = 1.
    return o
tas('Cendres', 11.55, 12.6, 3.1, 'cendre', 3, 10, .7, (.6, -.8))
for x, y, r, m, i in ((-4, -6, 1.7, 'charbon', None), (5, -8.5, 1.3, 'braise', .2), (2.5, 3, 1.6, 'cendre', None), (-7, 1, 1.2, 'charbon', None)):
    morceau((x, y, 11.6+3.1*(1-((x*x+y*y)**.5/12.6)**2.2)), r, m, i)
# poignée pour tirer et vider : le milieu est poli
tuyau('Anse_cendrier', [(-4.2, -13.2, 14), (-3.8, -18.6, 14.2), (3.8, -18.6, 14.2), (4.2, -13.2, 14)], .55, 'fer_noir', lisse=False, n=5)
fer('Anse_polie', (-2.6, -18.6, 14.2), (2.6, -18.6, 14.2), .68, 'acier_poli', 6)

# ---------------------------------------------------------------- ancienne bouche d'injection devenue prise d'air à clapet
tour('Bouche', [(3.4, 20.4), (4.3, 20.4), (4.3, 23), (5.6, 23.3), (5.6, 24.5), (4.2, 24.8)], Matrix.Identity(4), 'bronze', 10)
tour('Bouche_noire', [(3.4, 20.45), (0, 22.8)], Matrix.Identity(4), 'trou', 10)
for th in (20, 200): fer('Ergot', pol(th, 4, 21.6), pol(th, 5.5, 21.6), .55, 'bronze')
# clapet pivotant, à moitié ouvert
axe_cl = pol(150, 4.9, 0)
M_ = base3((axe_cl.x, axe_cl.y, 19.9), (Matrix.Rotation(rad(24), 3, 'Z')@-axe_cl), UZ)
plaque('Clapet', [capsule(4.9, 1.5, 4.5)[::2]], .9, M_, 'fonte', .15)
fer('Pivot_clapet', (axe_cl.x, axe_cl.y, 19.2), (axe_cl.x, axe_cl.y, 23.6), .55, 'acier')
boulon((axe_cl.x, axe_cl.y, 19.4), -UZ, .65)
q = M_@V3((6.5, -3, 0)); bout = V3((8.5, -25.5, 19.9))
tuyau('Levier_clapet', [q, V3((5, -14, 19.9)), bout], .62, 'fer_noir', lisse=False, n=6)
tour('Pommeau', [(0, -.4), (.8, 0), (1.5, 1.3), (1.3, 2.7), (0, 3.2)], repere(bout, bout-V3((5, -14, 19.9))), 'laiton', 8)

# ---------------------------------------------------------------- grille : sept fers ronds passés dans la virole
ZG = 49.6
for i, x in enumerate(np.linspace(-17, 17, 7)):
    y = math.sqrt(R0*R0-x*x)
    fer('Fer_grille', (x, -y+.1, ZG), (x, y-.1, ZG), .85, 'fer_noir', 4)

# ---------------------------------------------------------------- le lit de braises
def lit(z0, R, H, nr, nt, rug):
    """le tas, facette par facette : vif en bas où l'air arrive, couvert de croûte en haut"""
    V = [V3((0, 0, z0+H))]; F = []
    for i in range(1, nr+1):
        q = i/nr
        for k in range(nt):
            a = 2*math.pi*(k+.5*(i % 2)+rnd.uniform(-.22, .22)*(i < nr))/nt; j = rnd.uniform(-1, 1)*rug*(i < nr)
            V.append(V3((R*q*math.cos(a), R*q*math.sin(a), z0+H*(1-q**2.2)+j)))
    F += [(0, 1+k, 1+(k+1) % nt) for k in range(nt)]
    for i in range(nr-1):
        A, B = 1+i*nt, 1+(i+1)*nt
        for k in range(nt):
            k1 = (k+1) % nt
            if (i+1) % 2: F += [(A+k, B+k, B+k1), (A+k, B+k1, A+k1)]
            else: F += [(A+k, B+k, A+k1), (A+k1, B+k, B+k1)]
    lots = {}
    for n_, f in enumerate(F):
        hz = (sum(V[v].z for v in f)/3-z0)/H; u = rnd.random()
        g = 3 if u < .07+.12*(1-hz) else (2 if u < .24+.3*(1-hz) else (1 if u < .5+.25*(1-hz) else 0))
        lots.setdefault(g, []).append(f)
    for g, fs in sorted(lots.items()):
        used = sorted({v for f in fs for v in f}); m = {v: j for j, v in enumerate(used)}
        o = maillage('Coeur', [V[v] for v in used], [[m[v] for v in f] for f in fs], 'charbon' if g == 0 else 'braise', lisse=5.)
        if not g: o['suie'] = 1.
        if g: o['intensite'] = (0, .004, .018, .08)[g]
    # éclats vifs tombés dans les creux : ce sont eux que l'on voit de loin
    for k in range(16):
        v = V[1+nt*(2+k % (nr-2))+(k*7) % nt]; morceau(v+V3((0, 0, .15)), rnd.uniform(.9, 1.45), 'braise', rnd.uniform(.12, .22), .65)
lit(50.3, 21.2, 18.5, 6, 20, 1.3)
def haut_lit(r): return 50.3+18.5*(1-(r/21.2)**2.2)
# dessus : noir et cendre, la braise vive dans les creux
for i in range(27):
    q = math.sqrt((i+.5)/27); a = i*2.39996; r = 19.2*q+rnd.uniform(-.8, .8); x, y = r*math.cos(a), r*math.sin(a)
    u = rnd.random(); m, it = ('braise', .28) if u < .26 else (('cendre', None) if u < .36 else ('charbon', None))
    morceau((x, y, haut_lit(abs(r))+rnd.uniform(-.6, .4)), rnd.uniform(2.2, 3.5) if m != 'braise' else rnd.uniform(1.6, 2.4), m, it)
# derrière les jours : des morceaux posés sur la grille
for c, w, zb, zt in JOURS:
    for k, s in enumerate(np.linspace(-.75, .75, 3 if w > 20 else 2)):
        u = rnd.random()
        morceau(pol(c+s*w, R0-EP-2.2, ZG+2.3+rnd.uniform(-.3, .8)), rnd.uniform(2.4, 3.1) if k % 2 else rnd.uniform(3.0, 3.6), 'braise' if k % 2 else 'charbon', .06 if k % 2 else None)
        if k % 2 == 0: morceau(pol(c+s*w+5, R0-EP-2.6, ZG+6+rnd.uniform(-.8, .8)), rnd.uniform(1.6, 2.2), 'braise' if k else 'charbon', .12 if k else None)

# ---------------------------------------------------------------- anses de portage, poli là où les pinces prennent
for th, z in ((184, 61.5), (35, 61.5)):
    n = radial(th); t = UZ.cross(n); c = pol(th, R0, z)
    tuyau('Anse', [c-t*6-n*1.1, c-t*5.4+n*4.3, c+t*5.4+n*4.3, c+t*6-n*1.1], .72, 'fer_noir', lisse=False, n=5)
    fer('Anse_poignee', c-t*3+n*4.3, c+t*3+n*4.3, .95, 'acier_poli', 6)
    for s in (-1, 1):
        pave('Patte_anse', (0, 0, 0), (2.8, 2.6, .7), 'fer_noir', .2, base3(c+t*s*5.8-n*.4, t, n))
        boulon(c+t*s*6.7-n*.05, n, .45)

# ---------------------------------------------------------------- tisonnier pendu à son crochet, poignée en ressort qui ne brûle pas
tt = 13.; n = radial(tt); t = UZ.cross(n)
tuyau('Crochet', [pol(tt, R0+.6, 66.4), pol(tt, R0+3.6, 66.4), pol(tt, R0+4.4, 68.6)], .5, 'fer_noir', lisse=False, n=5)
haut = pol(tt, R0+3.6, 66.9)
tuyau('Oeil', [haut+t*1.5*math.cos(a)+UZ*(1.5*math.sin(a)-1.2) for a in np.linspace(0, 2*math.pi, 9)], .42, 'fer_noir', lisse=False, n=4, bouts=False)
bas = pol(tt, R0+5.2, 14.5); h2 = haut-UZ*2.6
fer('Tige_tisonnier', h2+UZ*.4, bas, .62, 'fer_noir')
Rp = repere(h2.lerp(bas, .02), bas-h2); Lp = (bas-h2).length*.23
tuyau('Ressort', [Rp@V3((.82*math.cos(a), .82*math.sin(a), Lp*a/(10*math.pi))) for a in np.linspace(0, 10*math.pi, 31)], .3, 'acier_poli', lisse=False, n=3)
tuyau('Croc', [bas+UZ*.3, bas-UZ*1.6, bas-UZ*2.2-t*2.4, bas-UZ*.6-t*3.6], .58, 'tole_rouillee', lisse=False, n=5)

# ---------------------------------------------------------------- fers à galets et brique de chauffe numérotée
for x in (-13.2, -19.):
    y = math.sqrt((R0-.3)**2-x*x)+1.6
    fer('Fer_galet', (x, -y, ZS+.45), (x, y, ZS+.45), .65, 'fer_noir')
def galet(c, rz, rx, num):
    M_ = Matrix.Translation(V3(c))@Matrix.Rotation(rad(rz), 4, 'Z')@Matrix.Rotation(rad(rx), 4, 'X')
    tour('Galet', [(0, 0), (6.3, 0), (6.9, .6), (6.9, 3.9), (6.2, 4.6), (0, 4.6)], M_, 'brique', 12)
    tour('Cercle_galet', [(6.8, 1.6), (7.15, 1.7), (7.15, 2.8), (6.8, 2.9)], M_, 'fer_noir', 12)
    tuyau('Oreille_galet', [M_@V3(p) for p in ((-2.4, 0, 4.3), (-1.5, 0, 6.3), (1.5, 0, 6.3), (2.4, 0, 4.3))], .45, 'fer_noir', lisse=False, n=5)
    plat(lambda u, v, d: M_@V3((u, v, 4.6+(-.006 if d < 0 else .09))), num, 0, -3.3, 2.4, 1.4, 2.0, .45, 'encre')
galet((-15.8, -3.5, ZS+.95), 8, 0, '27')

# ---------------------------------------------------------------- potence à bouilloire : pivote pour l'ôter du feu
YP = 26.2
for z in (44.5, 66.4):
    tour('Fourreau', [(1.4, -2), (2.3, -2), (2.3, 2), (1.4, 2)], Matrix.Translation((0, YP, z)), 'fonte', 8)
    pave('Patte_fourreau', (0, (R0+YP-1.6)/2, z), (4.6, YP-1.6-R0+.6, 2.4 if z < 60 else 2.0), 'fonte', .3)
    for sx in (-1, 1):
        if z < 60: boulon((sx*3.1, math.sqrt(R0*R0-9.6)+.55, z), radial(math.degrees(math.atan2(R0, sx*3.1))), .55); pave('Semelle', (sx*2.9, R0+.05, z), (2.6, .9, 2.6), 'fonte', .2)
grue = pivot('potence', (0, YP, 44.5), None, UZ, UX)
with pris(grue):
    mat_ = [V3((0, YP, 40.6)), V3((0, YP, 96.5)), V3((0, YP-2, 101.3)), V3((0, YP-6.8, 103.3)), V3((0, -3.5, 103.3))]
    tuyau('Mat', mat_, 1.45, 'fer_noir', lisse=False, n=7)
    tour('Butee', [(1.2, 0), (2.3, 0), (2.3, 1.6), (1.2, 1.6)], Matrix.Translation((0, YP, 46.4)), 'bronze', 8)
    tour('Graisseur', [(.3, -.2), (.3, .6), (.65, .8), (.6, 1.6), (0, 1.9)], repere((0, YP+1.35, 62), UY), 'laiton', 6)
    fer('Jambe_de_force', (0, YP, 85), (0, 9, 102.8), .85, 'fer_noir')
    for p in ((0, YP, 85), (0, 9, 103)): tour('Bague', [(1.0, -1.4), (1.85, -1.2), (1.85, 1.2), (1.0, 1.4)], repere(p, UZ if p[2] < 90 else UY), 'fonte', 7)
    tour('Pommeau_potence', [(0, -.2), (1.7, 0), (2.0, 1.2), (1.2, 2.3), (0, 2.5)], repere((0, -3.3, 103.3), -UY), 'laiton', 9)
    # crémaillère : une lame crantée ; la bouilloire descend ou monte d'un cran
    pave('Chape_cremaillere', (0, 1, 102.6), (2.4, 3.0, 3.6), 'fonte', .35)
    dents = [(-.9, 101.5), (-.9, 91.8), (0, 91.2), (.7, 92)]
    for k in range(4): z = 93.2+k*2.; dents += [(.7, z), (1.9, z+.2), (.7, z+1.5)]
    dents += [(.9, 101.5)]
    plaque('Cremaillere', [[(u, v) for u, v in dents]], .7, base3((0, 1, 0), UY, UX), 'acier', .1)
ZH = 95.; crochet = pivot('anse_bouilloire', (0, 1.9, ZH), grue, UX, UY)
with pris(crochet):
    tuyau('Crochet_bouilloire', [(0, 3.4, ZH+.9), (0, 2.1, ZH-.4), (0, .5, ZH-.3), (0, .2, ZH-1.6), (0, .9, ZH-2.8)], .42, 'fer_noir', lisse=False, n=4)
    # anse rabattable en fer, pendue au crochet par son sommet
    tuyau('Anse_bouilloire', [(-7.6, 1, 84.3), (-6.8, 1, 89.6), (-3.6, 1, 92.2), (0, 1, 92.9), (3.6, 1, 92.2), (6.8, 1, 89.6), (7.6, 1, 84.3)], .42, 'fer_noir', lisse=False, n=4)
    fer('Poignee_porcelaine', (-2.4, 1, 92.75), (2.4, 1, 92.75), .9, 'porcelaine', 6)
    tour('Bouilloire', [(6.8, 76.6), (8.3, 78), (8.8, 81), (8.1, 84.2), (6.0, 86.4), (4.3, 87), (4.3, 87.7), (3.6, 87.7)], Matrix.Translation((0, 1, 0)), 'cuivre', 14)
    tour('Cul_noirci', [(0, 76.45), (6.9, 76.45), (8.45, 78), (8.78, 79.4)], Matrix.Translation((0, 1, 0)), 'peinture_noire', 14)
    tour('Cerclage', [(8.7, 80.4), (9.05, 80.7), (9.05, 81.3), (8.7, 81.6)], Matrix.Translation((0, 1, 0)), 'laiton_mat', 14)
    for s in (-1, 1): pave('Oreille_anse', (s*7.6, 1, 84.3), (1.6, 1.6, 2.4), 'laiton_mat', .3)
    bec = [(6.9, -2.2, 80.2), (10.4, -4.6, 82.6), (11.8, -5.6, 86.4), (13.4, -6.7, 88)]
    tuyau('Bec', bec, 1.0, 'cuivre', lisse=False, rayons=[1.8, 1.25, 1.0, .8], n=6)
    # une pièce brasée sur un coup
    pave('Rustine_bouilloire', (0, 0, 0), (4.2, .5, 3.4), 'fer_blanc', .2, base3(V3((0, 1, 81.8))+radial(252)*8.62, UZ.cross(radial(252)), radial(252))@Matrix.Rotation(rad(90), 4, 'X'))
couv = tour('Couvercle', [(0, 0), (4.6, 0), (4.6, .5), (3.2, 1.2), (0, 1.6)], Matrix.Translation((0, 1, 87.6)), 'cuivre', 12)
bout_ = tour('Bouton', [(.6, 0), (.55, .8), (1.15, 1.2), (.9, 2.1), (0, 2.3)], Matrix.Translation((0, 1, 89)), 'laiton', 6)
# l'eau bout : le couvercle tressaute
e = piston(couv, .35, 3.4, parent=crochet); attacher(bout_, e)
vapeur((13.6, -6.8, 88.2), (.75, -.5, .45), .5, .05, .6, 'vapeur', 1.3, parent=crochet)

# ---------------------------------------------------------------- feu, lumière, ancres
lampe((0, -13, 83), 60, (1., .34, .08), 7., ombre=True, groupe='braise')
lampe((0, -4, 17.5), 12, (1., .34, .09), 1.6, groupe='braise')
vapeur((0, 0, 73), (0, 0, 1), 1.2, .05, .9, 'braises')
vapeur((-3, -6, 71), (.1, -.2, 1), .5, .03, 1.8, 'etincelles', .45)
vapeur((2, 2, 78), (0, 0, 1), .7, .22, .8, 'chaleur')
vapeur((5, 8, 76), (0, .1, 1), .2, .12, .55, 'fumee')
vapeur(pol(264, R0-1, 56), (0, -1, .4), .3, .02, 1.0, 'etincelles', .25)
for th in (236, 318, 28, 152):
    p = pol(th, 84, 0); ancre('assise', p, -radial(th))
ancre('interaction', bout, (.2, -1, 0), action='regler_air')
ancre('interaction', haut, radial(tt), action='tisonner')
ancre('interaction', (13.4, -6.7, 88), (.8, -.6, 0), action='verser', parent=crochet)
ancre('main', pol(184, R0+4.3, 61.5), radial(184), cote='gauche'); ancre('main', pol(35, R0+4.3, 61.5), radial(35), cote='droite')
collision(tour('COL', [(0, 0), (25, 0), (25, 76), (0, 76)], Matrix.Identity(4), 'trou', 8), True)

def doux(x): x = max(0., min(1., x)); return x*x*(3-2*x)
cycle('repos', 3.2, lambda t: (tourner(grue, z=0), tourner(crochet, x=1.6*onde(t), y=.7*onde(t, 2, .2))))
def travail(t):
    k = doux(t/.28)-doux((t-.66)/.28)
    tourner(grue, z=52*k); tourner(crochet, x=1.6*onde(t)+5*math.sin(t*2*math.pi*4)*(k*(1-k)*4), y=.7*onde(t, 2, .2))
cycle('travail', 5., travail)
exporter(dict(titre='Brasero de rue', resume="Cuve d'accumulateur réformée pour couture fendue, découpée au chalumeau : on s'assied autour, on y chauffe l'eau et les galets."), taille=(60, 60, 105))
