import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('mousse_de_condensation', 'objet')
# BES-FLO-MOUS : la couronne du collier. Dos (mur) en y = 0, origine au point de fuite (z = 0), tout descend.
rg = np.random.default_rng(419)
def alea(a, b): return float(rg.uniform(a, b))
def bruit2(x, z, f, s):
    return float(fbm(np.array([[x*f, z*f, s*7.3]]), 3, s)[0])

class Amas:
    """maillage accumulé par matière : un seul objet à la fin"""
    def __init__(s): s.V = []; s.F = []
    def face(s, pts):
        b = len(s.V); s.V += [tuple(p) for p in pts]; s.F.append(tuple(range(b, b+len(pts))))
    def fin(s, nom, mat, lisse=40., suie=.2, huile=0.):
        if not s.F: return None
        o = maillage(nom, s.V, s.F, mat, lisse=lisse); o['suie'] = suie; o['huile'] = huile; return o

def lame(A, B, p, d, L, r):
    """aiguille vue d'un mur : deux faces tournées vers la rue ; si B, la pointe est bleuie de suie"""
    p, d = V3(p), V3(d).normalized(); u = d.cross(UY).normalized(); c = p-UY*r*1.1; t = p+d*L
    for q0, q1 in ((p+u*r, c), (c, p-u*r)):
        f = [(q0, q1, t)] if B is None else [(q0, q1, q1.lerp(t, .55), q0.lerp(t, .55)), (q0.lerp(t, .55), q1.lerp(t, .55), t)]
        for k, v in enumerate(f):
            if (V3(v[1])-v[0]).cross(V3(v[2])-v[0]).dot((q0+q1)/2-(p+UY*r)) < 0: v = v[::-1]
            (A if k == 0 else B).face(v)

def pointe(A, B, p, d, L, r, bout=None):
    """aiguille de sel : 3 pans ; si bout, la pointe est d'une autre matière (suie bleue)"""
    p, d = V3(p), V3(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); a0 = alea(0, 6.3)
    base = [p+(u*math.cos(a0+k*2.094)+v*math.sin(a0+k*2.094))*r for k in range(3)]; t = p+d*L
    if B is None:
        for k in range(3): A.face((base[k], base[(k+1) % 3], t))
    else:
        m = [q.lerp(t, .6) for q in base]
        for k in range(3):
            A.face((base[k], base[(k+1) % 3], m[(k+1) % 3], m[k])); B.face((m[k], m[(k+1) % 3], t))

# ================= la conduite et son collier qui fuit
PY_, PZ = -8.5, 3.6                                                       # axe de la conduite
def coude_(sx, t):
    a = t*math.pi/2; return (sx*(27-0+4.5*math.sin(a)), PY_+4.5*(1-math.cos(a)), PZ)
pts = [(-31.5, 0, PZ)]+[coude_(-1, t) for t in (1, .66, .33, 0)]+[(x, PY_, PZ) for x in (-21, -16.9, -14.1, -9, -4, -1.2, 1.2, 4, 9, 22)]+[coude_(1, t) for t in (0, .33, .66, 1)]+[(31.5, 0, PZ)]
tuyau('Conduite', pts, 2.1, 'cuivre', lisse=False, n=8, bouts=False)
for x in (-31.5, 31.5):                                                   # rosaces de traversée
    tour('Rosace', [(2.0, 0), (3.8, 0), (3.8, .5), (3.0, 1.0), (2.2, 1.1)], repere((x, 0, PZ), -UY), 'fonte', n=7)
    for a in (.8,): vis((x+3*math.cos(a), -.8, PZ+3*math.sin(a)), -UY, .42, tete='fendue', rondelle=False)
for s in (-1, 1):                                                         # brides du collier et joint crevé
    tour('Bride', [(1.7, 0), (4.9, 0), (5.0, .25), (5.0, 1.1), (3.0, 1.4), (1.7, 2.4)], repere((s*.3, PY_, PZ), UX*s), 'bronze', n=10)
tour('Joint', [(2.0, -.35), (4.55, -.35), (4.55, .35), (2.0, .35)], repere((0, PY_, PZ), UX), 'toile', n=10)
for k in range(4):                                                        # boulons traversants, un neuf, un rongé
    a = .55+k*math.pi/2; y, z = PY_+3.9*math.cos(a), PZ+3.9*math.sin(a)
    barre('Goujon', (-2.3, y, z), (2.3, y, z), .42, 'acier' if k != 2 else 'tole_rouillee', bv=0, n=4)
    for s in (-1, 1): tour('Ecrou', [(.3, 0), (.85, 0), (.85, .5), (.01, .75)], repere((s*1.35, y, z), UX*s), 'acier' if (k, s) != (0, 1) else 'laiton', n=5)
for x, m in ((-21, 'fer_noir'), (22, 'tole_rouillee')):                    # colliers de fixation au mur
    tour('Collier', [(2.05, -.8), (2.6, -.8), (2.6, .8), (2.05, .8)], repere((x, PY_, PZ), UX), m, n=9)
    barre('Tige_collier', (x, -.3, PZ), (x, PY_+2.0, PZ), .65, m, bv=0, n=5)
    boite('Platine', (x, -.35, PZ), (3.4, .7, 6.2), m, .15)
    for dz in (2.2,): vis((x, -.7, PZ+dz), -UY, .5, rondelle=False)

# ================= velours vert : manchon bosselé de vert-de-gris autour du collier
vert, blanc_bord, doigts = Amas(), Amas(), Amas()
def manchon(x0, x1, s):
    na, nx = 10, 5; G = []
    for i in range(nx+1):
        t = i/nx; L = []
        for k in range(na):
            a = 2*math.pi*k/na; bas = max(0, -math.sin(a))
            ext = x0+(x1-x0)*t*(.6+.55*bas+.5*bruit2(k*1.0, s*3.0, .9, 2))
            e = .12+(.75*(1-t)**.6+.3*bas*(1-t))*(.75+.9*abs(bruit2(ext*s, k*2.0, .45, 5)))
            if i == nx: e = -.05
            r = 2.1+e
            L.append(V3((s*ext, PY_+r*math.cos(a), PZ+r*math.sin(a))))
        G.append(L)
    for i in range(nx):
        for k in range(na):
            q = (G[i][k], G[i][(k+1) % na], G[i+1][(k+1) % na], G[i+1][k])
            A = blanc_bord if i >= nx-1 and alea(0, 1) < .3 else vert
            A.face(q if s > 0 else q[::-1])
    for _ in range(8):                                                   # mouchetis au-delà du front
        a = alea(0, 6.3); x = s*(x1*alea(.75, 1.25)); r = 2.13
        d = V3((0, math.cos(a), math.sin(a))); c = V3((x, PY_, PZ))+d*r; u = UX*alea(.15, .45); w = d.cross(UX)*alea(.15, .4)
        vert.face((c-u, c-w, c+u, c+w) if s > 0 else (c-u, c+w, c+u, c-w))
manchon(2.4, 10.5, 1); manchon(2.4, 8.5, -1)
for k, x in enumerate((-4.6, -3.4, -2.3)):                                # trois doigts bruns d'huile
    a = 2.55-k*.04; d = V3((0, math.cos(a), math.sin(a))); c = V3((x, PY_, PZ))+d*2.75; w = d.cross(UX)
    doigts.face([c+d*.0+UX*.36*math.cos(q)+w*(1.0-.1*k)*math.sin(q) for q in np.linspace(0, 6.28, 7)[:-1]][::-1])
vert.fin('Velours_vert', 'peinture_verte', 35, .05); blanc_bord.fin('Velours_bord', 'porcelaine', 35, .25); doigts.fin('Traces_doigts', 'laiton_mat', 30, .4, 1.)
for x, z, r in ((-.7, PZ-5.4, .55), (3.8, .75, .42),):   # gouttes pendues au collier
    tour('Goutte_collier', [(.01, -r*1.5), (r, -.4*r), (r*.6, r*.6), (.01, r*1.3)], repere((x, PY_, z), UZ), 'verre', n=6)

# ================= coussin blanc : champ de sel, trois plaques, base jaunie
def interp(z, T):
    xs, ys = zip(*T[::-1]); return float(np.interp(z, xs, ys))
W = [(-.5, 4.0), (-5, 8.5), (-14, 12.5), (-28, 17), (-42, 22.5), (-52, 22), (-60, 16), (-68, 7.5), (-76, 4.2), (-87, 3.3)]
C = [(-.5, 0), (-14, -2.5), (-30, -6.5), (-45, -8), (-60, -6.5), (-72, -5), (-87, -5)]
T = [(-.5, 5.6), (-8, 6.2), (-20, 6.6), (-34, 8.4), (-46, 8.8), (-57, 7.0), (-66, 4.4), (-76, 3.6), (-87, 3.0)]
def bords(z):
    w, c = interp(z, W), interp(z, C); return c-w*(1+.22*bruit2(3.0, z, .13, 1)), c+w*(1+.22*bruit2(11.0, z, .13, 3))
RX0, RX1, RZ0, RZ1 = -19.5, -7.0, -45.5, -35.0                            # rectangle gratté à la raclette
def epais(x, z):
    a, b = bords(z); u = 2*(x-a)/max(b-a, .1)-1
    f = max(0., 1-abs(u)**2.6)**.55
    bosse = 1+.34*bruit2(x, z, .16, 4)+.24*bruit2(x, z, .42, 9)
    dx, dz = max(RX0-x, 0, x-RX1), max(RZ0-z, 0, z-RZ1)
    creux = float(lisse01(0, 7.5, math.hypot(dx, dz)))                  # les bords amincis par la raclette
    return .25+interp(z, T)*f*max(.35, bosse)*.93*creux+3.3*(1-creux)*min(1, f*1.6)
NU, ZS = 16, [.9, -3.8, -7.5, -11.5, -15.8, -20.3, -25, -29.8, -35, -38.5, -42, -45.5, -49.5, -53.5, -57.5, -61.5, -66, -71, -76, -81, -86.5]
NV = len(ZS)-1
P = {}
for j, z in enumerate(ZS):
    a, b = bords(z)
    for i in range(NU+1):
        u = i/NU; u = .5-.5*math.cos(math.pi*u)*(.55+.45*abs(math.cos(math.pi*u)))
        x = a+(b-a)*u; zz = z+(alea(-.7, .7) if 0 < i < NU and 0 < j < NV else 0)
        if RZ0-1.2 <= zz <= RZ1+1.2:
            for r in (RX0, RX1):
                if abs(x-r) < 1.25: x = r
        if RX0-1.2 <= x <= RX1+1.2:
            for r in (RZ0, RZ1):
                if abs(zz-r) < 1.3: zz = r
        P[i, j] = (x, zz)
def centre(i, j): return tuple(np.mean([P[i+a, j+b] for a in (0, 1) for b in (0, 1)], 0))
def region(i, j):
    x, z = centre(i, j)
    if RX0 < x < RX1 and RZ0 < z < RZ1: return 'trou'
    if i in (0, NU-1) or j == 0 or z < -63: return 0
    zz = z+2.5*bruit2(x, z, .2, 12); xx = x+2.5*bruit2(x, z, .2, 13)
    if zz < -38: return 3
    return 1 if xx < -4 else 2
R = {(i, j): region(i, j) for i in range(NU) for j in range(NV)}
coins = lambda i, j: ((i, j), (i+1, j), (i+1, j+1), (i, j+1))
dans = {}
for (i, j), g in R.items():
    for q in coins(i, j): dans.setdefault(q, set()).add(g)
def point(q, g):
    x, z = P[q]; y = -epais(x, z)
    if g in (1, 2, 3) and len(dans[q] & {0, 1, 2, 3}) > 1: y = y*.72      # fissures entre plaques
    return V3((x, y, z))
def normale(x, z):
    h = .7; dx = (epais(x+h, z)-epais(x-h, z))/(2*h); dz = (epais(x, z+h)-epais(x, z-h))/(2*h)
    return V3((-dx, -1, -dz)).normalized()
amas = {g: {m: Amas() for m in ('blanc', 'jaune', 'gris', 'bleu', 'flanc')} for g in (0, 1, 2, 3)}
for (i, j), g in R.items():
    if g == 'trou': continue
    pts = [point(q, g) for q in coins(i, j)]
    for tri in ((0, 3, 2), (0, 2, 1)):                                    # sens : la face regarde -Y ; z décroît avec j
        x, z = np.mean([(pts[k].x, pts[k].z) for k in tri], 0); a, b = bords(z); u = abs(2*(x-a)/(b-a)-1)
        m = 'jaune' if (u > .8+.16*bruit2(x, z, .3, 20) or z < -62-4*bruit2(x, z, .3, 21)) else ('gris' if bruit2(x, z, .11, 22) > .22 else 'blanc')
        amas[g][m].face([pts[k] for k in tri])
    # tranches : flancs des plaques et du rectangle gratté
    for (di, dj, e0, e1) in ((-1, 0, 3, 0), (1, 0, 1, 2), (0, -1, 0, 1), (0, 1, 2, 3)):
        v = R.get((i+di, j+dj))
        besoin = (g in (1, 2, 3) and v != g) or (v == 'trou') or (v is None and g == 0 and dj == 1)
        if not besoin: continue
        p0, p1 = pts[e0], pts[e1]
        yf = -2.05 if v == 'trou' else -.45; q0, q1 = V3((p0.x, yf, p0.z)), V3((p1.x, yf, p1.z))
        F = amas[g]['flanc']; F.face((p0, p1, q1, q0))
# couche qui reste au mur (visible quand les plaques tombent)
reste = Amas(); zr = [-3.5, -12, -22, -32, -35]
for zs_ in (zr, [-45.5, -54, -62]):
    for z0, z1 in zip(zs_, zs_[1:]):
        (a0, b0), (a1, b1) = bords(z0), bords(z1); reste.face(((a0+2, -.45, z0), (a1+2, -.45, z1), (b1-2, -.45, z1), (b0-2, -.45, z0)))
for z0, z1 in ((-35, -45.5),):
    b0, b1 = bords(z0)[1], bords(z1)[1]; reste.face(((RX1, -.45, z0), (RX1, -.45, z1), (b1-2, -.45, z1), (b0-2, -.45, z0)))
reste.fin('Tache_restante', 'peinture_creme', 20, .55)
# aiguilles : touffes orientées vers le bas, plus longues au ventre ; aucune dans le rectangle gratté
def surf(x, z):
    a, b = bords(z); return x > a+.4 and x < b-.4 and not (RX0-.4 < x < RX1+.4 and RZ0-.4 < z < RZ1+.4)
def reg_pt(x, z):
    i = min(range(NU), key=lambda i: abs(centre(i, max(0, min(NV-1, sum(1 for s in ZS if s > z)-1)))[0]-x)); j = max(0, min(NV-1, sum(1 for s in ZS if s > z)-1)); g = R[i, j]; return 0 if g == 'trou' else g
n = 0
while n < 66:
    z = alea(-58, -2.5); a, b = bords(z); x = alea(a, b)
    if n % 3 == 0: x = a+.9 if alea(0, 1) < .5 else b-.9
    if not surf(x, z): continue
    n += 1; g = reg_pt(x, z); gros = alea(.55, 1.0)*(1 if z < -14 else .7)
    for k in range(4):
        xx, zz = x+alea(-.55, .55), z+alea(-.55, .55)
        if not surf(xx, zz): continue
        a_, b_ = bords(zz); bord_ = min(xx-a_, b_-xx) < 1.6; N = normale(xx, zz)+(V3((-2.2 if xx-a_ < b_-xx else 2.2, .5, 0)) if bord_ else V3()); d = N+V3((alea(-.95, .95), alea(-.2, .2), alea(-1.1, .55)))
        p = V3((xx, -epais(xx, zz)+.3, zz)); L = .75+alea(.35, 1.1)*gros
        bleu = g > 0 and k == 0 and bruit2(xx, zz, .09, 30)+alea(-.25, .25) > .1
        lame(amas[g]['blanc'], amas[g]['bleu'] if bleu else None, p, d, L, alea(.3, .5))
noms = {0: 'Socle', 1: 'Plaque_1', 2: 'Plaque_2', 3: 'Plaque_3'}
mats = dict(blanc=('porcelaine', .05), jaune=('peinture_creme', .3), gris=('porcelaine', .5), bleu=('zinc', .35), flanc=('peinture_creme', .5))
pivs = {1: pivot('plaque_1', (-12, -3, -20)), 2: pivot('plaque_2', (6, -3, -20)), 3: pivot('plaque_3', (-7, -3, -50))}
def emettre():
    for g in (0, 1, 2, 3):
        def faire(g=g):
            for m, (mat, su) in mats.items(): amas[g][m].fin(noms[g]+'_'+m, mat, 58 if m != 'flanc' else 20, su)
        if g:
            with pris(pivs[g]): faire()
        else: faire()
emettre()

# ---- rectangle gratté : brique, joint, trois coups de raclette, sel en miettes sur la lèvre basse
brique, joint, trace, miettes = Amas(), Amas(), Amas(), Amas()
def pl(A, x0, x1, z0, z1, y): A.face(((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)))
pl(joint, RX0-.3, RX1+.3, RZ0-.3, RZ1+.3, -2.1)
z, k = RZ0, 0
while z < RZ1-.5:
    h = min(3.0, RZ1-z); x = RX0; lim = RX0+(5.0 if k % 2 else 9.0)
    for x0, x1 in ((RX0, lim), (lim+.45, RX1)):
        y = -2.45-alea(0, .3); pl(brique, x0, x1, z, z+h-.45, y)
        brique.face(((x0, -2.1, z+h-.45), (x0, y, z+h-.45), (x1, y, z+h-.45), (x1, -2.1, z+h-.45)))
    z += 3.4; k += 1
for k, (x, z, L) in enumerate(((-18.3, -37.2, 8.6), (-16.0, -36.0, 9.8), (-13.4, -37.6, 8.0))):
    d = V3((.55, 0, -.84)); w = d.cross(UY).normalized()
    p = V3((x+1.0, -2.85, z)); q = p+d*L
    trace.face((p-w*.3, q-w*.62, q+w*.62, p+w*.3) if d.cross(w).y > 0 else (p+w*.3, q+w*.62, q-w*.62, p-w*.3))
    for _ in range(3): pointe(miettes, None, q+V3((alea(-.7, .7), .2, alea(-.3, .5))), (alea(-1, 1), -1, alea(-.4, 1)), alea(.4, .9), .32)
for _ in range(20):
    x = alea(RX0+.2, RX1-.2); pointe(miettes, None, (x, -alea(2.6, 4.0), RZ0+.1), (alea(-.5, .5), alea(-.5, .5), 1), alea(.3, .9), .42)
pl_ = [(RX0, -epais(RX0, RZ0)*.6, RZ0), (RX1, -epais(RX1, RZ0)*.6, RZ0), (RX1, -2.05, RZ0+.05), (RX0, -2.05, RZ0+.05)]
miettes.face(pl_)
brique.fin('Brique', 'refractaire', 20, .12); joint.fin('Mortier', 'beton', 20, .0); trace.fin('Coups_raclette', 'porcelaine', 20, .2); miettes.fin('Miettes', 'porcelaine', 15, .15)

# ================= coulure orange et cinq tubercules de rouille
TX = [(1.0, 3.0), (-6, 8.5), (-18, 14.5), (-34, 19.5), (-52, 23), (-70, 24.5), (-92, 23.5)]
TW = [(1.0, 1.4), (-6, 3.0), (-18, 4.2), (-34, 6.0), (-52, 5.4), (-70, 3.4), (-92, .5)]
def tr_y(x, z): return -max(interp(z, [(1, 4.6), (-6, 2.6), (-16, 1.4), (-92, .5)]), epais(x, z)+.35 if bords(z)[0] < x < bords(z)[1] else 0)
orange, rouille = Amas(), Amas(); zs = np.linspace(1.0, -92, 20); G = []
for z in zs:
    c, w = interp(z, TX), interp(z, TW); c += 1.3*bruit2(0, z, .11, 40)
    w0 = w*(1+.45*bruit2(5, z, .22, 41)); w1 = w*(1+.45*bruit2(9, z, .22, 42))
    xs = [c-w0, c-w0*.45, c+.25*bruit2(2, z, .5, 43), c+w1*.5, c+w1]
    G.append([V3((x, -.05 if k in (0, 4) else tr_y(x, z)*(1+.35*bruit2(x, z, .3, 44) if k == 2 else .85), z)) for k, x in enumerate(xs)])
for j in range(len(zs)-1):
    for k in range(4):
        (orange if k in (1, 2) else rouille).face((G[j][k], G[j+1][k], G[j+1][k+1], G[j][k+1]))
for _ in range(16):
    z = alea(-90, -8); x = interp(z, TX)+interp(z, TW)*alea(-1.3, 1.4); r = alea(.2, .7); y = -.12
    if bords(z)[0] < x < bords(z)[1]: y = -epais(x, z)-.15
    orange.face(((x-r, y, z), (x, y, z-r*1.8), (x+r, y, z), (x, y, z+r)))
orange.fin('Coulure_orange', 'refractaire', 40, .05); rouille.fin('Coulure_bord', 'tole_rouillee', 40, .25)
def tubercule(x, z, r, h, creve=False):
    y = tr_y(x, z)+.45; M = repere((x, y, z), -UY+UZ*.12)
    mod = lambda a, k: r*(.13*np.sin(3*a+r*5)+.08*np.sin(5*a+k))*(k < 3)
    if not creve:
        tour('Tubercule', [(r*1.18, 0), (r*.86, h*.45), (r*.52, h*.72), (.02, h*1.04)], M, 'tole_rouillee', n=8, mod=mod)['suie'] = .1
        tour('Anneau_tub', [(r*.92, h*.36), (r*.84, h*.5)], M, 'refractaire', n=8, mod=mod)['suie'] = 0
    else:
        tour('Tubercule_creve', [(r*1.18, 0), (r, h*.45), (r*.8, h*.8), (r*.62, h*.98), (r*.36, h*.2)], M, 'tole_rouillee', n=10, mod=lambda a, k: mod(a, k)+r*.16*np.sin(7*a)*(k == 3))['suie'] = .1
        tour('Creux_tub', [(r*.45, h*.22), (.02, h*.18)], M, 'trou', n=10)
        L = Amas(); zz = np.linspace(z-r*.35, z-13, 9)
        for k in range(8):
            a, b = zz[k], zz[k+1]; wa, wb = r*.34*(1-k/10), r*.34*(1-(k+1)/10)
            ya, yb = y-h*(.98 if k == 0 else 0)-(0 if k else 0), tr_y(x, b)-.3
            ya = y-h*.9 if k == 0 else tr_y(x, a)-.3
            L.face(((x-wa, ya, a), (x-wb, yb, b), (x+wb, yb, b), (x+wa, ya, a)))
        L.fin('Pleurs_rouille', 'refractaire', 40, 0., .8)
tubercule(13.5, -15, 2.2, 1.8); tubercule(20.3, -28, 3.4, 2.6, True); tubercule(17.8, -40, 1.5, 1.2); tubercule(23.6, -49, 2.9, 2.4); tubercule(22.5, -63, 1.2, .9)

# ================= lambeau de feutre noir, décollé en bas
feutre, poils = Amas(), Amas()
def lambeau(cx, z0, z1, w, decol):
    nz, nx = 9, 3; G = []
    for j in range(nz+1):
        t = j/nz; z = z0+(z1-z0)*t; c = cx+2.2*bruit2(1, z, .09, 50)-t*1.0; ww = w*(math.sin(math.pi*min(.93, t*.85+.08)))*(1+.3*bruit2(7, z, .2, 51))
        L = []
        for i in range(nx+1):
            x = c+ww*(i/nx*2-1); zz = z+(alea(-.5, .5) if 0 < j < nz else 0)
            if j == nz: zz += (-3.6 if i % 2 else 1.2)+alea(-1, 1)
            a, b = bords(z); base = epais(min(max(x, a+1), b-1), z) if j < nz*.68 else max(2.2, epais(min(max(x, a+2), b-2), z0+(z1-z0)*.6))
            y = -base-.55-(0 if i not in (0, nx) else -.35)-decol*max(0, t-.6)*6-.35*abs(bruit2(x, z, .5, 52))
            L.append(V3((x, y, zz)))
        G.append(L)
    for j in range(nz):
        for i in range(nx):
            q = (G[j][i], G[j+1][i], G[j+1][i+1], G[j][i+1]); feutre.face(q)
    for j in range(nz+1):
        for i in range(nx+1):
            for _ in range(1 if (i in (0, nx) and j % 2) or j == nz else 0):
                p = G[j][i]; d = V3((alea(-.6, .6)+(i/nx-.5)*1.6, -.7, alea(-1.2, .1)))
                pointe(poils, None, p+V3((alea(-.4, .4), .1, alea(-.4, .4))), d, alea(.5, 1.5), .17)
lambeau(-19.5, -47, -84, 5.2, 1.0); lambeau(-8, -58, -71, 2.2, .3)
feutre.fin('Feutre_noir', 'charbon', 50, .9); poils.fin('Feutre_poils', 'toile', 20, .9)

# ================= stalactite creuse de 35 cm à anneaux comptables
SX, SY, SZ = -5.0, -3.6, -83.0
rayon = [3.3, 2.7, 2.45, 2.0, 1.85, 1.5, 1.35, 1.1, .95]
M = repere((SX, SY, SZ), -UZ); L_ = 38.5
h = 0.
pas = [5.6, 3.6, 6.0, 3.2, 5.4, 3.8, 6.2, 4.7]
for k, dz in enumerate(pas):
    r0, r1 = rayon[k], rayon[k+1]; ph = alea(0, 6)
    mod = lambda a, i, ph=ph, r0=r0: r0*(.08*np.sin(3*a+ph)+.05*np.sin(5*a-ph))
    tour('Stal_anneau', [(r0*.88, h-.4), (r0*1.04, h+dz*.3), (r1*.92, h+dz+.05)], M, ('pierre', 'peinture_creme', 'peinture_creme')[k % 3], n=7, mod=mod)['suie'] = (.0, .15, .55)[k % 3]
    h += dz
casse = lambda a, i: .07*np.sin(4*a)
bout = tour('Stal_levre', [(.7, h-.6), (1.15, h+.1), (.95, h+.9), (.55, h+.95), (.5, h-.3), (.01, h-.3)], M, 'pierre', n=7, mod=casse)
tour('Stal_noyau', [(.75, h+.5), (.01, h+.55)], M, 'trou', n=7)
bas = SZ-h-.95
grain = Amas()
for k in range(9):                                                        # concrétions de la racine
    a = alea(0, 6.3); pointe(grain, None, (SX+2.6*math.cos(a), SY+2.6*math.sin(a), SZ-alea(0, 5)), (math.cos(a), math.sin(a), -1.6), alea(1.0, 2.4), .45)
grain.fin('Stal_racine', 'porcelaine', 20, .2)
pg = pivot('goutte', (SX, SY, bas))
with pris(pg):
    tour('Goutte', [(.01, -1.0), (.5, -.75), (.66, -.2), (.4, .35), (.01, .7)], repere((SX, SY, bas-.1), UZ), 'verre', n=6)

# ================= plaque du relevé, ligaturée à la conduite
for x in (-16.9, -14.1):
    tuyau('Fil_plaque', [(x, PY_-1.2, PZ+1.75), (x, PY_-2.3, PZ+.4), (x, PY_-2.1, PZ-4.2)], .14, 'acier', lisse=False, n=3, bouts=False)
    tour('Ligature', [(2.1, -.14), (2.33, -.14), (2.33, .14), (2.1, .14)], repere((x, PY_, PZ), UX), 'acier', n=8)
plaque_id((-15.5, PY_-2.1, PZ-6.2), -UY, [('19 mm', 2.0), ('1140 th', 1.7)], 9.8, 5.4)
# plomb du contrôleur sous la plaque
barre('Fil_plomb', (-11.2, PY_-2.1, PZ-7.8), (-10.4, PY_-2.0, PZ-10.6), .1, 'acier', bv=0, n=4)
tour('Plomb', [(.01, -.35), (.85, -.3), (.9, .2), (.01, .35)], repere((-10.35, PY_-2.0, PZ-11.1), -UY), 'zinc', n=9)

# ================= jeu
vapeur((-.6, PY_-1.5, -1.6), (-.2, -.8, -.5), debit=.12, taille=.04, vitesse=.6, genre='vapeur')
vapeur((SX, SY, bas-1.0), (0, 0, -1), debit=.05, taille=.012, vitesse=.4, genre='goutte', rythme=.25)
ancre('interaction', (-13.2, -2.0, -40), (0, -1, 0), action='gratter')
ancre('interaction', (-3.0, -epais(-3, -44), -44), (0, -1, 0), action='jauger')
boite_col((-5, -4.5, -34), (38, 9, 62))
def pose_repos(t):
    if t < .82: tourner(pg); placer(pg, dz=.6*(1-t/.82)-.45*(t/.82))
    elif t < .94: u = (t-.82)/.12; placer(pg, dz=-.45-28*u*u)
    else: placer(pg, dz=.6)
    for p in pivs.values(): placer(p)
def pose_froid(t):
    placer(pg, dz=1.3)
    for p in pivs.values(): placer(p)
def pose_chute(t):
    placer(pg, dz=1.3)
    for k, (i, retard, dx, rx, ry) in enumerate(((1, .0, -5, 38, -24), (2, .14, 6, 55, 18), (3, .28, -2, 70, -9))):
        u = max(0., (t-retard)/(1-retard)); a = min(1, u*5)
        placer(pivs[i], dx=dx*u, dy=-3.5*a-4*u, dz=-72*u*u, rx=rx*u, ry=ry*u)
cycle('repos', 4.0, pose_repos)
cycle('froid', 4.0, pose_froid)
cycle('travail', 14/24, pose_chute, boucle=False)
exporter(dict(titre='Mousse de condensation', resume="La couronne du collier : sel, vert-de-gris et rouille nourris par un trou de 1 mm, facturés au millimètre.", fiche='docs/bestiaire/flore-mecanique/mousses-de-condensation.md', echelle_min=.4, echelle_max=1.6), au_sol=False, taille=(70, 14, 130),
         tolerer=('Plaque_1_bleu', 'Plaque_2_bleu', 'Plaque_3_bleu'))   # pointes de suie : soudées par leur base à l'aiguille
