"""Croisement des Trois-Marteaux : 16 x 9,6 m. Rue des Chandeliers de Fer selon X (deux voies de tramway, axes y = ±130), chaussée de la Gueuse selon Y (voie de convoi, x = 0).
Effort : roues -> champignon -> longrine de fonte -> lit de cendre. Eau : bombement -> auge à menuaille -> avaloirs des quatre angles. Vapeur : purge de la Veine, bras sud.
Énergie visible : le câble à 3 m/s entraîne le galet de relevage, qui entraîne la pompe à graisse. Dalle annonciatrice : poids -> fléau -> balancier compensateur -> tringle -> timbre (angle nord-est).
Tout le plan des voies est un découpage exact : chaque région a un niveau, les parois naissent entre deux niveaux. Cotes en cm, z = 0 au sol, tête de rail à z = 0 comme dans sol_tram ; auge de 266 à 289, bordure jusqu'à 302."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
from mathutils.geometry import delaunay_2d_cdt
demarrer('sol_carrefour', 'structure')
import meca; _dev = meca._developpante; meca._developpante = lambda m, z, *a, **k: _dev(m, z, *a, **{**k, 'k': 2})     # version légère : 14 000 triangles pour 154 m²
def barre(nom, a, b, r, mat, bv=0., n=8): a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n)
meca.barre = barre
A = np.random.default_rng(69); XM, YM = 800, 480; VT, EC = 130, 61.7; VC = 76.5; TETE = 0.      # axe des voies, faces intérieures des rails, tête de rail
sin, cos, pi = math.sin, math.cos, math.pi
G = Lot('Sol'); NOMB = {}

# ---------------- outils : polygones convexes, dalles
def aire(p): return .5*sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1]))
def coupe(p, n, c):
    """partie du polygone où n.p <= c"""
    o = []; d = [n[0]*x+n[1]*y-c for x, y in p]
    for i in range(len(p)):
        a, b, da, db = p[i-1], p[i], d[i-1], d[i]
        if (da > 0) != (db > 0): t = da/(da-db); o.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
        if db <= 0: o.append(b)
    return o
def moins(p, q):
    """p privé du convexe q (sens direct) : liste de convexes"""
    r = p
    for a, b in zip(q, q[1:]+q[:1]):
        n = (b[1]-a[1], a[0]-b[0]); r = coupe(r, n, n[0]*a[0]+n[1]*a[1])
        if len(r) < 3 or aire(r) < .5: return [p]
    out = []; r = p
    for a, b in zip(q, q[1:]+q[:1]):
        n = (b[1]-a[1], a[0]-b[0]); c = n[0]*a[0]+n[1]*a[1]; e = coupe(r, (-n[0], -n[1]), -c); r = coupe(r, n, c)
        if len(e) > 2 and aire(e) > .5: out.append(e)
        if len(r) < 3 or aire(r) < .5: return out
    return out
def rect(x0, x1, y0, y1): return [(x0,y0), (x1,y0), (x1,y1), (x0,y1)]
def tourne(p, a, x=0., y=0.): c, s = cos(math.radians(a)), sin(math.radians(a)); return [(x+c*u-s*v, y+s*u+c*v) for u, v in p]
def retrait(p, e):
    """convexe rentré de e"""
    r = p
    for a, b in zip(p, p[1:]+p[:1]):
        n = np.array((b[1]-a[1], a[0]-b[0])); L = np.hypot(*n)
        if L > .2: n = n/L; r = coupe(r, n, n@np.array(a)-e)
        if len(r) < 3: return []
    return r
def face(p, z, mat, n=''): NOMB[n] = NOMB.get(n, 0)+len(p)-2; G.add(mat, [(*q, z(*q) if callable(z) else z) for q in p], [tuple(range(len(p)))])
def dalle(p, z, mat, ch=1., prof=2.6, dev=0., n='', inc=None):
    """dalle convexe à arêtes abattues, légèrement versée"""
    q = retrait(p, ch); k = len(q)
    if k != len(p): return face(p, z, mat, n)
    c = np.mean(p, 0); u = inc or (A.normal(0, dev, 2) if dev else (0, 0)); f = lambda x, y: z+(x-c[0])*u[0]+(y-c[1])*u[1]
    G.add(mat, [(*a, f(*a)) for a in q]+[(*a, f(*a)-prof) for a in p], [tuple(range(k))]+[(i+k, (i+1) % k+k, (i+1) % k, i) for i in range(k)], None if mat[0] != 'pave' else [(g[0]+(b-c[1])*.0033, g[1]+(a-c[0])*.0033) for g in (PIERRES[A.integers(len(PIERRES))],) for a, b in q+p]); NOMB[n] = NOMB.get(n, 0)+k-2+2*k
def dist_bordure(x, y):
    """distance au nu de la bordure la plus proche (rayon d'angle 80)"""
    a, b = 690-abs(x), 369-abs(y); return (math.hypot(a, b) if a > 0 and b > 0 else max(a, b))-80
def niveau(x, y): return -.3-4.3*(max(90-max(dist_bordure(x, y), 23), 0)/63)**1.4

# ---------------- 1. les voies : régions à niveaux, de la plus forte à la plus faible
REG = []
def region(p, z, mat, paroi='fonte'): REG.append((p if aire(p) > 0 else p[::-1], z, mat, paroi))
def arc_(r0, r1, a0=0., a1=36., n=6, pas_y=-242.):
    """bande courbe de l'embranchement déposé, arrêtée sous les dalles"""
    a = np.radians(np.linspace(a0, a1, n+1)); p = [(BX+r1*sin(t), BY+r1*cos(t)) for t in a]+[(BX+r0*sin(t), BY+r0*cos(t)) for t in a[::-1]]; return coupe(p, (0, -1), -pas_y)
BR = 900.; BX, BY = -700., -VT-BR
FOSSE = rect(252, 362, -VT-37, -VT+37); PURGE = rect(-532, -412, -466, -386); PESEE = rect(103, 231, 256, 464); COMP = rect(372, 442, 457, 477)
region(FOSSE, -28.3, 'bitume', 'brique'); region(PURGE, -27, 'bitume', 'brique'); region(PESEE, -9, 'fer_noir', 'fonte'); region(COMP, -17, 'bitume', 'brique')
for s in (1, -1): region(rect(-XM, XM, s*VT-1.5, s*VT+1.5), -26, 'trou', 'fer_noir')                              # rainure du câble, fente de 30 mm
for x in (1, -1): region(rect(*sorted((x*70.5, x*VC)), -YM, YM), -3.8, 'fer_noir', 'acier')                       # ornières de boudin, convoi puis tramway
for s in (1, -1):
    for e in (1, -1): region(rect(-XM, XM, *sorted((s*VT+e*(EC-4), s*VT+e*EC))), -3.6, 'fer_noir', 'acier')
for x in (1, -1): region(rect(*sorted((x*VC, x*(VC+7))), -YM, YM), TETE, 'acier_poli', 'acier_poli')
for s in (1, -1):
    for e in (1, -1): region(rect(-XM, XM, *sorted((s*VT+e*EC, s*VT+e*(EC+7)))), TETE, 'acier_poli', 'acier_poli')
for e in (1, -1): region(arc_(*sorted((BR+e*(EC-5), BR+e*EC))), -1.1, ('cendre', .7)); region(arc_(*sorted((BR+e*EC, BR+e*(EC+6)))), -.12, 'tole_rouillee', 'tole_rouillee')
for x in (1, -1):                                                                                                 # huit coeurs moulés d'une pièce, un par croisement de rails ; la rosace passe entre eux
    for s in (1, -1):
        for a, b in ((46, 84), (176, 214)): region(rect(*sorted((x*54, x*102)), *sorted((s*a, s*b))), -.22, 'acier', 'acier')
for s in (1, -1): region(rect(-XM, XM, s*VT-6.5, s*VT+6.5), -.22, ('acier', .1), 'acier')                                              # lèvres de rainure, contre-rails
for x in (1, -1): region(rect(*sorted((x*65, x*70.5)), -YM, YM), -.3, 'fonte')
for s in (1, -1):
    for e in (1, -1): region(rect(-XM, XM, *sorted((s*VT+e*53.5, s*VT+e*(EC-4)))), -.3, 'fonte')
for e in (1, -1): region(arc_(*sorted((BR+e*51, BR+e*72))), -.75, ('fonte', .8))
NID = [(-470+33*cos(t)*(1+.2*sin(3*t)), 6+38*sin(t)) for t in np.linspace(0, 2*pi, 11, endpoint=False)]; region(NID, -3.4, ('cendre', .9), 'cendre')          # nid-de-poule sur conduite percée
PLQ = [(52*cos(t), 52*sin(t)) for t in np.linspace(0, 2*pi, 22, endpoint=False)]; region(PLQ, -1.2, ('fonte', 1.))
LACHE = [rect(-352, -258, -47, 47), rect(258, 352, -47, 47)]
for p in LACHE: region(p, -.35, ('fonte', 1.))
for s in (1, -1): region(rect(-6.5, 6.5, *sorted((s*241, s*YM))), -7, 'fer_noir', 'fonte')                        # fosse de crémaillère
region(rect(-XM, XM, -200, 200), -1.25, ('cendre', .45)); [region(rect(-542, 542, *sorted((s*200, s*240))), -1.25, ('cendre', .45)) for s in (1, -1)]; [region(rect(-542, 542, *sorted((s*240, s*YM))), -2.4, 'bitume') for s in (1, -1)]
v = []; f = []
for p, *_ in REG: f.append(list(range(len(v), len(v)+len(p)))); v += [V3((a, b)) for a, b in p]
V, _, F, _, _, O = delaunay_2d_cdt(v, [], f, 1, 1e-3)
ar = {}; Z = [REG[min(o)] for o in O]
for i, t in enumerate(F):
    z, mat = Z[i][1:3]; G.add(mat, [(*V[k], z) for k in t], [(0, 1, 2)]); NOMB['voies'] = NOMB.get('voies', 0)+1
    for a, b in zip(t, t[1:]+t[:1]): ar.setdefault((min(a, b), max(a, b)), []).append((i, a, b))
for q in ar.values():
    if len(q) != 2 or abs(Z[q[0][0]][1]-Z[q[1][0]][1]) < 1.3: continue
    (i, a, b), (j, *_) = sorted(q, key=lambda w: -Z[w[0]][1]); h, l = Z[i][1], Z[j][1]; l -= .1; G.add(Z[j][3] if l < -8 else Z[i][3], [(*V[a], l), (*V[b], l), (*V[b], h), (*V[a], h)], [(0, 1, 2, 3)]); NOMB['parois'] = NOMB.get('parois', 0)+2
# boulons des coeurs, clous de laiton de la Nouée (un par mètre, en amont de chaque arrêt), boulons d'étrier de la rainure
G.rivets([(x*u, s*VT+e*w, -.22) for x in (1, -1) for s in (1, -1) for e in (1, -1) for u, w in ((58, 80), (98, 50))], UZ, 2.2, 'fer_noir', True)
G.rivets([(-150-100*k, -VT-5.2, -.25) for k in range(7)]+[(150+100*k, VT+5.2, -.25) for k in range(7)], UZ, 2.3, 'laiton', True)
G.rivets([(x, s*VT+5.5*(1 if (x+s) % 2 else -1), -.25) for s in (1, -1) for x in range(-725, 800, 150) if abs(x) > 105 and not (s < 0 and 240 < x < 375)], UZ, 1.6, 'fer_noir', True)

# ---------------- 2. pavés de basalte à six pans, en rosace autour de la plaque
TOLE_ = tourne(rect(-58, 58, -38, 38), 9, 505, 3); TAMP = [(-640+34*cos(t), 34*sin(t)) for t in np.linspace(0, 2*pi, 14, endpoint=False)]
PLOTS = [(sx*515, sy*221) for sx in (1, -1) for sy in (1, -1)]; SERRURE = rect(-704, -662, -VT+12, -VT+46)
OBST = [rect(-XM-9, XM+9, *sorted((s*VT+e*52.8, s*VT+e*69.4))) for s in (1, -1) for e in (1, -1)]+[rect(-XM-9, XM+9, s*VT-7.7, s*VT+7.7) for s in (1, -1)]+[rect(*sorted((x*64.3, x*84.2)), -YM, YM) for x in (1, -1)]
OBST += [rect(-542.7, 542.7, 239, 490), rect(-542.7, 542.7, -490, -239), [(a*1.015, b*1.015) for a, b in PLQ], TOLE_, TAMP, SERRURE]+[rect(p[0][0]-.7, p[1][0]+.7, p[0][1]-.7, p[2][1]+.7) for p in LACHE+[rect(248, 366, -VT-41, -VT+41)]]
OBST += [rect(*sorted((x*53.3, x*102.7)), *sorted((s*a, s*b))) for x in (1, -1) for s in (1, -1) for a, b in ((45.3, 84.7), (175.3, 214.7))]
OBST += [[(x+14*cos(t), y+14*sin(t)) for t in np.linspace(0, 2*pi, 8, endpoint=False)] for x, y in PLOTS]
BO = [(min(q[0] for q in o), max(q[0] for q in o), min(q[1] for q in o), max(q[1] for q in o)) for o in OBST]
TROU = [(-470, 12), (-452, -8), (-486, -10), (-466, 30), (-445, 14)]                                             # nid-de-poule gelé
def teinte(i, j, x, y):
    """rosace : six pétales de brique réfractaire sur fond de basalte noir, cercle de pierre claire tangent aux dalles"""
    r = math.hypot(x, y); t = (math.degrees(math.atan2(y, x))) % 60-30; w = 50*max(0, sin(pi*min(1, max(0, (r-52)/160))))**.65
    if 217 < r < 243: return ('beton', .5)
    if r <= 217: return ('refractaire', .75) if r*abs(sin(math.radians(t))) < w-6 else ('pave', 1.)
    if A.random() < .1+.4*lisse01(330, 740, abs(x)): return ('bitume', A.choice([.1, .35, .55]))
    return ('pave', .1+.45*A.random()) if A.random() < .82 else ('beton', .75)
def quant(m): return (m[0], round(m[1]*4)/4)
PIERRES = [(1.245,1.65), (1.255,1.45), (.943,.75), (1.35,.55), (1.067,.85), (1.328,1.75), (.84,.25), (1.245,.25), (1.626,.25), (1.423,.45), (.756,.75), (1.429,1.05), (.249,1.45), (1.845,1.65), (1.83,.25), (.268,.85), (1.757,.95), (.32,1.35), (.931,.15), (1.521,1.15), (.339,1.75), (1.712,.35), (1.531,.15), (.721,1.15)]   # centres de pierre, comme dans sol_tram
def pave(m, V, F, x, y): u = PIERRES[A.integers(len(PIERRES))]; k = .0033 if m[0] in ('pave', 'refractaire') else .011; (PU if abs(x) < 92 or abs(abs(y)-VT) < 72 else G).add(m, V, F, [(u[0]+(b-y)*k, u[1]+(a-x)*k) for a, b, _ in V])       # roues : basalte lustré
PU = Lot('Pave_use')
N = 0
for j in range(-13, 14):
    for i in range(-46, 47):
        x, y = 25*(i+j/2), 21.65*j; ax, ay = abs(x), abs(y)
        if ax > XM+13: continue
        d = dist_bordure(x, y)
        if d < 12 or any(math.hypot(x-a, y-b) < 13 for a, b in TROU): continue
        P = [[(x+13.65*cos(a), y+13.65*sin(a)) for a in np.radians(np.arange(30, 390, 60))]]
        for n, c in (((1,0), XM), ((-1,0), XM), ((0,1), YM), ((0,-1), YM)): P = [q for q in (coupe(p, n, c) for p in P) if len(q) > 2]
        if d < 42:                                                                                                # lèvre de l'auge
            a, b = 690-ax, 370-ay; n = (0, 1) if a <= 0 else (1, 0) if b <= 0 else (a/math.hypot(a, b), b/math.hypot(a, b)); sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1); c = n[0]*690+n[1]*369-107.7; P = [q for q in (coupe(p, (n[0]*sx, n[1]*sy), c) for p in P) if len(q) > 2]
        if y < -100 and x < -180:                                                                                 # embranchement déposé
            dx, dy = x-BX, y-BY; r = math.hypot(dx, dy); n = (dx/r, dy/r); o = n[0]*BX+n[1]*BY
            if dx > -13:
                for r0, r1 in ((BR-72.7, BR-50.3), (BR+50.3, BR+72.7)):
                    if r0-15 < r < r1+15: P = [q for p in P for q in (coupe(p, n, o+r0), coupe(p, (-n[0], -n[1]), -o-r1)) if len(q) > 2]
        for o, (x0, x1, y0, y1) in zip(OBST, BO):
            if x1 < x-14 or x0 > x+14 or y1 < y-14.5 or y0 > y+14.5: continue
            P = [q for p in P for q in moins(p, o)]
        noye = ax > 575 and abs(ay-VT) > 60 and A.random() < lisse01(560, 700, ax)           # entre les rails, le pavage continue dans la rue
        if noye and A.random() < .7: continue                      # vers la rue, la cendre avale les pavés
        m = quant(teinte(i, j, x, y)); dz = A.uniform(-.32, .16)-.3*float(fbm(np.array([[x*.011, y*.011, 0]]), 2, 4)[0]); ux, uy = A.normal(0, .013, 2)
        if noye: dz -= .55
        for p in P:
            p = [q for q, w in zip(p, p[1:]+p[:1]) if math.dist(q, w) > 5.4]                                      # éclats de taille abattus
            if len(p) < 3 or aire(p) < (60 if math.hypot(x, y) < 250 else 175): continue
            c = np.mean(p, 0); g = lambda a, b: niveau(a, b)+dz+(a-c[0])*ux+(b-c[1])*uy
            if len(p) == 6 and aire(p) > 470 and math.hypot(x, y) < 245 and m[1] < .9: pave(m, [(*q, g(*q)-1.1) for q in p]+[(c[0], c[1], g(*c)+.35)], [(a, (a+1) % 6, 6) for a in range(6)], x, y); NOMB['pavés'] = NOMB.get('pavés', 0)+6
            else: pave(m, [(*q, g(*q)-.25) for q in p], [tuple(range(len(p)))], x, y); NOMB['coupés'] = NOMB.get('coupés', 0)+len(p)-2
            N += 1

# ---------------- 3. angles : auge à menuaille, bordure de fonte, trottoir
def ligne(o, n=5): return [(XM, 289-o)]+[(690-(80+o)*sin(t), 369-(80+o)*cos(t)) for t in np.linspace(0, pi/2, n+1)]+[(610-o, YM)]
def pose(mat, V, F, sx, sy, n=''): NOMB[n] = NOMB.get(n, 0)+sum(len(q)-2 for q in F); G.add(mat, [(sx*a, sy*b, c) for a, b, c in V], F if sx*sy > 0 else [q[::-1] for q in F])
def bande_(mat, o0, z0, o1, z1, sx, sy):
    a, b = ligne(o0), ligne(o1); k = len(a); pose(mat, [(*p, z0) for p in a]+[(*p, z1) for p in b], [(i, i+1, k+i+1, k+i) for i in range(k-1)], sx, sy, 'auge')
VUS = set(); Lt = [0, 110, 110+pi/2*91, 220+pi/2*91]
def point(s, o):
    """point à l'abscisse s de l'auge, à la distance o de la bordure"""
    if s < 110: return (XM-s, 289-o)
    if s > Lt[2]: return (610-o, 369+s-Lt[2])
    t = (s-110)/91; return (690-(80+o)*sin(t), 369-(80+o)*cos(t))
for sx in (1, -1):
    for sy in (1, -1):
        for m, o0, z0, o1, z1 in (('fonte', -13, .5, -1.6, .45), ('acier', -1.6, .45, 0, -1.1), ('fonte', 0, -1.1, 0, -28), ('bitume', 0, -27.6, 23, -27.6), ('fonte', 23, -28, 23, -4.6), ('fonte', 23, -4.6, 27, -4.55)): bande_(m, o0, z0, o1, z1, sx, sy)
        q0 = (542, 200, -1.25); f_ = [(542, 240, -1.25), (542, YM, -2.6)]+[(*p, -5.4) for p in ligne(26)[::-1]]+[(XM, 200, -1.25)]; pose(('cendre', .45), [q0]+f_, [(0, i+1, i) for i in range(1, len(f_))], sx, sy, 'fond')
        g = {(1,1): (4, 30, 62), (1,-1): (0, 38, 70), (-1,1): (8, 41, 66), (-1,-1): (2, 26, 71)}[sx, sy]                # grilles : l'avaloir d'angle, puis un panneau selon l'angle
        S = [110+91*pi/2*(k+.5)/19 for k in range(19) if not (sx < 0 < sy and k == 8)]+[Lt[2]+g[0]+5.7*k for k in range(9)]+([g[1]+5.7*k for k in range(9)] if sx > 0 < sy else [])
        for s in S:
            c, d_ = np.array(point(s, 0)), np.array(point(s, 23.4)); t = d_-c; t = np.array((-t[1], t[0]))/np.hypot(*t)*1.15; z = -4.7-(.0 if A.random() > .1 else .9)
            V_ = [(*(c-t), z), (*(d_-t), z), (*(d_+t), z), (*(c+t), z), (*(c-t), z-3), (*(d_-t), z-3), (*(d_+t), z-3), (*(c+t), z-3)]; pose('acier' if A.random() > .3 else 'fonte', V_, [(0, 1, 2, 3)], sx, sy, 'grilles')
        # brides des tronçons de bordure
        for s in (36, 110, 181, 253, 327):
            p, q = np.array(point(s, -12)), np.array(point(s, -3)); t = q-p; t = np.array((-t[1], t[0]))/np.hypot(*t)*5; pose('fer_noir', [(*(p-t), 1.2), (*(q-t), 1.2), (*(q+t), 1.2), (*(p+t), 1.2), (*(p-t*1.3), .3), (*(p+t*1.3), .3), (*(q+t*1.3), .3), (*(q-t*1.3), .3)], [(0, 1, 2, 3), (4, 7, 1, 0), (6, 5, 3, 2)], sx, sy, 'brides')
            m_ = (p+q)/2; G.rivets([(sx*(m_[0]+k*t[0]*.55), sy*(m_[1]+k*t[1]*.55), 1.2) for k in (1, -1)], UZ, 1.5, 'acier', True)
        R = [(XM, 302.4), (XM, YM), (623.4, YM), (623.4, 369)]+[(690-66.6*cos(t), 369-66.6*sin(t)) for t in np.linspace(0, pi/2, 5)][1:]; pose(('cendre', .6), [(*p, -1.8) for p in R], [tuple(range(len(R)))], sx, sy)
        xs = [600, 684, 748, 800] if sx > 0 else [600, 664, 739, 800]; dec_ = 21*(sy > 0)
        for a, b in zip(xs, xs[1:]):
            ys = [290, 352-dec_, 419+dec_*.4, YM] if xs.index(a) % 2 else [290, 338+dec_, 401, YM]
            for c, d_ in zip(ys, ys[1:]):
                p = R
                for n, k in (((1,0), b-.5), ((-1,0), -a-.5), ((0,1), d_-.5), ((0,-1), -c-.5)): p = coupe(p, n, k) if len(p) > 2 else p
                if len(p) > 2 and aire(p) > 60: p = [(sx*u, sy*w) for u, w in retrait(p, .5)]; q_ = .1+A.uniform(-.25, .2); u_ = A.normal(0, .004, 2); p = p if aire(p) > 0 else p[::-1]; m_ = quant(('beton', A.choice([.1, .35, .6]))); face(p, lambda x, y: q_+(x-sx*700)*u_[0]+(y-sy*390)*u_[1], m_, 'trottoir') if m_ in VUS else dalle(p, .15, m_, .9, 2.4, 0, 'trottoir'); VUS.add(m_)

# ---------------- 4. bras de la Gueuse : dalles de voie portante, crémaillère
def voie_portante(x0, x1, y0, y1, num=None, casse=False, sens=0, inc=(0, 0), vieux=None):
    """dalle de fonte striée : cadre, cendre tassée au fond, stries lustrées là où passent les roues"""
    p = rect(x0+1, x1-1, y0+1, y1-1); z = A.uniform(-.5, 0); cx, cy = (x0+x1)/2, (y0+y1)/2; f = lambda x, y, h=0.: z+h+(x-cx)*inc[0]+(y-cy)*inc[1]
    if casse: p = p[:2]+[(x1-1, y1-21), (x1-31, y1-1)]+p[3:]
    dalle(p, z, quant(('fonte', A.choice([.1, .3, .5]))), 1.3, 4.4, 0, 'dalles', inc)
    a, b, c, d = x0+8, x1-8, y0+8, y1-(25 if num or casse else 8); G.add(('cendre', .95), [(x, y, f(x, y, .07)) for x, y in rect(a, b, c, d)], [(0, 1, 2, 3)])
    if casse: G.add(('cendre', .5), [(x1-33, y1, -1.7), (x1, y1-23, -1.6), (x1, y1, -.5)], [(0, 1, 2)])
    L, W = (d-c, b-a) if sens else (b-a, d-c); n = max(3, round(L/(25 if W < 60 else 17.5)))
    for k in range(n):                                                                                            # stries : 110 mm de large, 14 de haut
        u = (k+.5)*L/n; w = 5.6; q = [(u-w, 2, .05), (u+w, 2, .05), (u+w, W-2, .05), (u-w, W-2, .05), (u+.8, 2.6, 1.4), (u+.8, W-2.6, 1.4)]; X_ = abs(a+u) if not sens else 0; roule = (150 < X_ < 215 or 285 < X_ < 350 or X_ > 480) if not sens else A.random() < .55
        q = [(a+u_, c+v_) if not sens else (a+v_, c+u_) for u_, v_, _ in q]; F = [(1,2,5,4), (3,0,4,5)]; G.add(('acier', A.choice([.45, .62])) if roule else ('fonte', A.choice([.1, .4])), [(*e, f(*e, h)) for e, h in zip(q, (.05,.05,.05,.05,1.4,1.4))], [t[::-1] for t in F] if sens else F); NOMB['stries'] = NOMB.get('stries', 0)+4
    for x in (x0+13, x1-13) if x1-x0 > 100 and num else (): face([(x-4, y1-17), (x+4, y1-17), (x+4, y1-13), (x-4, y1-13)], lambda a, b: f(a, b, .12), 'trou')      # trous de levage
    if num: ecrire(num, (cx+(24 if vieux else 0), y1-15, f(cx, y1-15, .15)), 10, UX)
    if vieux: ecrire(vieux, (cx-30, y1-15, f(cx-30, y1-15, .15)), 10, UX); G.boite(cx-54, cx-6, y1-16.2, y1-14.2, f(cx-30, y1-15, .1), f(cx-30, y1-15, .5), 'acier', '-z')
def ecrire(t, p, h, x, mat='fonte'):
    """lettres venues de fonte, dessus poli par les roues"""
    o = texte(t, base3(p, x, UZ), h, 'acier_poli', 0); o.data.resolution_u = 1; o.data.extrude = 0; bpy.context.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); W_ = o.matrix_world
    G.add(mat, [tuple(W_@q.co) for q in m.vertices], [tuple(q.vertices) if q.normal.z > 0 else tuple(q.vertices)[::-1] for q in m.polygons]); bpy.data.objects.remove(o)
for s in (1, -1):
    for x0, x1 in ((-65, -5.5), (5.5, 65)): [voie_portante(x0, x1, *sorted((s*a, s*b)), sens=1) for a, b in ((240, 356), (356, YM))]
    for sx in (1, -1):
        for c, (x0, x1) in enumerate(((83.5, 242), (242, 392), (392, 542))):
            for r, (y0, y1) in enumerate(((240, 330), (330, 455 if (s, sx) == (1, 1) else YM))):
                if (s, sx, c) == (1, 1, 0) or (s, sx, c, r) in ((-1, -1, 2, 1), (1, -1, 2, 1)): continue
                voie_portante(*sorted((sx*x0, sx*x1)), *sorted((s*y0, s*y1)), num={(1,-1,1,1): '1 107', (-1,1,0,1): '1 112', (-1,1,2,0): '1 098', (-1,-1,0,0): '1 131'}.get((s, sx, c, r)), casse=(s, sx, c, r) in ((-1,1,1,0), (1,-1,1,1)), sens=(c+r+(s > 0)) % 2, inc={(-1,1,1,1): (.006, .019), (1,-1,1,0): (-.012, .008)}.get((s, sx, c, r), (0, 0)), vieux={(-1,1,0,1): '0 946'}.get((s, sx, c, r)))
    n = 38; pas = 2*pi; P = []                                                                                    # crémaillère de module 20, dents d'entrée fuyantes
    for k in range(2, n):
        y = 243+k*pas; h = .8-max(0, 4-k)*1.1; P += [(y, -4.2), (y+pas*.21, h), (y+pas*.5, h), (y+pas*.71, -4.2)]
    P.append((YM, -4.2)); m = len(P); pose('acier', [(-6, y, z) for y, z in P]+[(6, y, z) for y, z in P], [(i, m+i, m+i+1, i+1) for i in range(m-1) if i % 4 != 3], 1, s, 'crémaillère')

for x, y, a, b in ((-190, 300, 34, 46), (168, -420, 26, 60), (465, -300, 40, 34), (-420, 455, 52, 16), (-30, -330, 13, 52), (330, 320, 20, 44)):   # cendre hors des roues
    n = 13; G.add(('cendre', .85), [(x+a*k*cos(t), y+b*k*sin(t), .75) for t, k in zip(np.linspace(0, 2*pi, n, endpoint=False), A.uniform(.45, 1.3, n))], [tuple(range(n))])

# ---------------- 5. plaque des Trois-Marteaux
tour('Cercle', [(44.5,-1.3), (45.3,.3), (50.6,.5), (52,-.4), (52,-1.3)], Matrix(), 'fonte', 16)
for k in range(3):
    T = Matrix.Rotation(math.radians(90+120*k), 4, 'Z')@Matrix.Translation((0, 0, -1.3))
    G.prisme([(5,-2.2), (17,-2.6), (17,2.6), (5,2.2)], 1.8, 'acier_poli', T); G.prisme([(14,-12.5), (20,-13.2), (28.5,-9.5), (29.5,8), (27.5,13), (14,13)], 2.8, 'acier_poli', T)
tour('Repere', [(5.4,-1.3), (5,.4), (3,.9), (0,.9)], Matrix(), 'laiton', 12)
for k, c in enumerate('TROIS·MARTEAUX·AN·69·'):
    a = math.radians(90-k*360/21); ecrire(c, (37*cos(a), 37*sin(a), -.95), 9.5, (sin(a), -cos(a), 0), 'laiton') if c != '·' else G.rivets([(37*cos(a), 37*sin(a), -1.2)], UZ, 1.7, 'laiton_mat')
# « Lâcher de croisement » : une plaque par sens, lue par le tramway qui arrive
for (p, d, L) in ((LACHE[0], -UY, (('LÂCHE ICI.', 15), ('SIX MÈTRES.', 12.5), ("NE T'ARRÊTE PAS.", 9.6))), (LACHE[1], UY, (('LÂCHE ICI.', 15),))):
    c = V3(((p[0][0]+p[1][0])/2, 0, -.08)); u = UZ.cross(d)
    for k, (t, h) in enumerate(L): ecrire(t, c+u*(27-25*k), h*1.12, d, 'laiton')
    for a in (-41, 41):
        for b in (-41, 41): G.rivets([(c.x+a, b, -.35)], UZ, 2.4, 'acier')

# ---------------- 6. regard de graissage : le câble entraîne le galet, le galet entraîne la pompe
xf, yf, zg = 310., -VT, -17.5; W = 3/(2*pi*.1)
for s in (1, -1): tuyau('Cable', [(-XM, s*VT, -10), (xf-75, s*VT, -10), (xf-16, s*VT, -6.4), (xf+16, s*VT, -6.4), (xf+75, s*VT, -10), (XM, s*VT, -10)] if s < 0 else [(-XM, s*VT, -10), (XM, s*VT, -10)], 1.5, 'acier', False, n=6)
Mg = base3((xf, yf, zg), UX, UY); o = tour('Galet', [(0,-3.4), (10.8,-3.4), (10.8,-2.2), (9.6,-1.4), (9.6,1.4), (10.8,2.2), (10.8,3.4), (0,3.4)], Mg, 'bronze', 14); r = rotor(o, W)
with pris(r):
    barre('Arbre', (xf, yf-32, zg), (xf, yf+18, zg), 1.7, 'acier_poli', n=8)
    for k in range(3): a = k*pi/1.5; barre('Oeil', (xf+6.2*cos(a), yf-3.6, zg+6.2*sin(a)), (xf+6.2*cos(a), yf+3.6, zg+6.2*sin(a)), 1.9, 'fer_noir', n=4)
Mp = base3((xf, yf-22, zg), UX, UY); train('Graisse', Mp, [(.8, 12, 24, math.radians(-6))], W, mats=('acier', 'laiton'), ep=3.4)
for o in [o for o in bpy.context.scene.objects if o.name.startswith('Arbre') and o not in r.children_recursive]: bpy.data.objects.remove(o)
for o in bpy.context.scene.objects:
    if o.type == 'CURVE' and o.name.startswith('Graisse_'): o.data.bevel_depth = 0; o.data.extrude = 1.7; o.data.fill_mode = 'BACK'          # la face arrière est contre le palier
xr, zr = xf+14.4*cos(math.radians(-6)), zg+14.4*sin(math.radians(6)); o = barre('Arbre_pompe', (xr, yf-32, zr), (xr, yf-13, zr), 1.4, 'acier_poli', n=8); r2 = rotor(o, -W/2)
with pris(r2): tour('Moyeu', [(0,-2.6), (3.6,-2.6), (3.6,2.6), (0,2.6)], base3((xr, yf-22, zr), UX, UY), 'laiton', 10); barre('Maneton', (xr+3, yf-20, zr), (xr+3, yf-14.6, zr), 1.1, 'acier_poli', n=6)
F6 = Lot('Regard')
for y in (yf-30, yf-10.5, yf+13): F6.boite(xf-4, xf+4, y-2, y+2, -28.4, zg+3.4, 'fonte', '-z'); F6.boite(xf-3, xf+3, y-1.6, y+1.6, zg+3.4, zg+4.6, 'laiton_mat', '-z')
F6.boite(xr-3, xr+3, yf-32, yf-28.5, -28.4, zr+3, 'fonte', '-z'); F6.boite(xr+15, xr+34, yf-23, yf-11, -28.4, zr-3.4, 'fonte', '-z')
o = barre('Plongeur', (xr+4, yf-17, zr), (xr+18, yf-17, zr), 1.2, 'acier_poli', n=6); o.matrix_world = repere((xr+6, yf-17, zr), UX); piston(o, 6, W/2)
barre('Corps_pompe', (xr+14, yf-17, zr), (xr+31, yf-17, zr), 4.2, 'laiton', n=12); barre('Presse_etoupe', (xr+11.5, yf-17, zr), (xr+14.5, yf-17, zr), 2.8, 'bronze', n=8); tour('Godet', [(1.2,-.6), (1.2,1), (2.2,1.4), (2.2,3.6), (0,4.2)], repere((xr+27, yf-17, zr+4), UZ), 'laiton', 8)
tuyau('Graissage', coudes([(xr+24, yf-13, zr), (xr+24, yf-3, zr), (xr+24, yf-3, -9.3), (xr+16, yf-1, -9.3)], 2.5), .8, 'cuivre', False, n=4)
for e in (1, -1):                                                                                                 # lèvres portées et grille à deux vantaux
    F6.boite(251, 363, *sorted((yf+e*1.5, yf+e*8)), -1.6, .3, 'acier', '-z'); [F6.boite(251, 363, yf+e*q-1, yf+e*q+1, -2.4, 0, 'acier', '-z-x+x') for q in ((14, 20.4, 26.8, 33.2) if e > 0 else (14, 26.8, 33.2))]; [F6.boite(x-1.2, x+1.2, *sorted((yf+e*8, yf+e*38)), -3.4, -.6, 'fonte', '-z-y+y') for x in (279, 335)]
    F6.boite(247, 367, *sorted((yf+e*37, yf+e*41)), -3, .5, 'fonte', '-z'); F6.boite(300, 314, *sorted((yf+e*34.4, yf+e*38)), 0, .9, 'laiton', '-z')
for x in (247, 362): F6.boite(x, x+5, yf-37, yf+37, -3, .5, 'fonte', '-z-y+y')
F6.boite(251, 257, yf-30, yf-18, -13, -5, 'fonte', '-x'); F6.boite(256, 260, yf-28, yf-20, -12, -6, ('lampe', .7), '-x'); F6.boite(354, 362, yf-29, yf-21, -11, -5, 'fonte', '+x'); F6.boite(351, 355, yf-27.5, yf-22.5, -10, -6, ('lampe', .7), '+x'); F6.fin()
lampe((266, yf-24, -7), 95, portee=5., groupe='rue'); lampe((345, yf-25, -7), 60, portee=3., groupe='rue')

for s in (1, -1): [G.boite(x-2, x+2, s*VT-2, s*VT+2, -13, -10.6, 'fonte', '-z') for x in (-620, -210, 210, 620)]      # étriers qui portent le câble au croisement

# ---------------- 7. dalle annonciatrice, câble à noeuds de la Nouée, balancier compensateur
F7 = Lot('Pesee'); xa, ya = 167., 360.
for x0, x1, y0, y1 in ((91.5, 102, 241, 479), (232, 241.5, 241, 479), (102, 232, 241, 255), (102, 232, 465, 479)): F7.boite(x0, x1, y0, y1, -2.6, .4, 'fonte', '-z')
F7.rivets([(x, y, .4) for x in (97, 236.5) for y in range(255, 480, 42)], UZ, 2., 'acier'); F7.fin()
D = pivot('dalle_pesee', (xa, ya, 0)); [G.boite(xa-61, xa+61, y-4, y+4, -9.3, -3.7, 'fonte', '-z') for y in (ya-70, ya+70)]; D7 = Lot('Dalle'); D7.boite(xa-60, xa+60, ya-100, ya+100, -4, .1, 'tole', '-z'); D7.boite(xa-55, xa+55, ya-95, ya+95, .1, 2.4, 'plaque_sol', '-z')
for x in (-55, 55): D7.couture((xa+x*.955, ya-90, 2.4), (xa+x*.955, ya+90, 2.4), 30, 1.8, 'acier', UZ, True)
ecrire('3 T', (xa, ya-2, 2.55), 40, UX, 'laiton')
for y in (-32, 32): D7.boite(xa-50, xa+50, ya+y-1.6, ya+y+1.6, 2.3, 3, 'acier', '-z')
def bord(s):
    """tranche de la dalle, abscisse en cm depuis l'angle sud-ouest, sens direct"""
    for L, a, u in ((115, (-57.5, -97.5), (1, 0)), (195, (57.5, -97.5), (0, 1)), (115, (57.5, 97.5), (-1, 0)), (195, (-57.5, 97.5), (0, -1))):
        if s <= L: return V3((xa+a[0]+u[0]*s, ya+a[1]+u[1]*s, .8))
        s -= L
bord0 = bord; bord = lambda s: bord0(s)+UZ*.4
fin_ = 392; tuyau('Cable_noue', [bord(s) for s in (6, 60, 112, 115.5, 150, 215, 280, 309, 312, 350, fin_)], 1.7, 'acier', False, n=6)
for k in range(4):                                                                                                # un noeud par mètre ; les trois derniers sont coupés
    p = bord(20+100*k); t = (bord(21+100*k)-p); w = t.cross(UZ); tour('Noeud', [(1.6,-7), (3.3,-2.8), (3.3,2.6), (1.6,6.8)], repere(p, t), 'fer_noir', 6)
p = bord(fin_); t = p-bord(fin_-1); [barre('Brin', p, p+t*7+V3((A.normal(0, 1.6), A.normal(0, 1.2), .6+A.random())), .32, 'acier', n=3) for _ in range(3)]
for s in (45, 95, 160, 195, 260, 330, 372): q = bord(s); t = (bord(s+.5)-q).normalized(); w = t.cross(UZ); D7.barreau(q-w*2.6+UZ*1.8, q+w*2.6+UZ*1.8, 3., .6, 'laiton', UZ)
attacher([o for o in bpy.context.scene.objects if o.name.startswith(('Cable_noue', 'Noeud', 'Boucle', 'Brin'))], D); D7.fin(D)
F8 = Lot('Tringle'); xs = [242.5, 300, 371]; [F8.boite(a+.5, b-.5, 456, 479.5, -2.6, .3+.3*(k % 2), 'fonte', '-z') for k, (a, b) in enumerate(list(zip(xs, xs[1:]))+[(443, 492), (492, 541.5)])]
for x in (371, 439): F8.boite(x, x+4, 456, 479.5, -3, .5, 'fonte', '-z')
for y in (456, 476): F8.boite(375, 439, y, y+3.5, -3, .5, 'fonte', '-z')
[F8.boite(375, 439, y-.7, y+.7, -2, .1, 'acier', '-z-x+x') for y in (462.5, 466.7, 471)]; F8.boite(403, 411, 458, 476, -17.5, -14, 'fonte', '-z')
F8.rivets([(x, y, .5) for x in (250, 293, 307, 364, 450, 485, 499, 534) for y in (460, 475.5)], UZ, 1.5, 'acier', True); F8.fin()
B = pivot('balancier', (407, 467, -10)); L8 = Lot('Balancier'); L8.boite(405, 409, 459.5, 474.5, -14, -7.5, 'laiton'); L8.fin(B); tour('Axe', [(0,0), (2.4,0), (2.4,9), (1.2,10), (0,10)], Matrix.Translation((407, 467, -15)), 'acier_poli', 8)
T1, T2 = pivot('tringle_dalle', (390, 460.5, -10)), pivot('tringle_timbre', (425, 473.5, -10))
with pris(T1): barre('Tringle', (373, 460.5, -10), (407, 460.5, -10), 1.5, 'acier_poli', n=6)
with pris(T2): barre('Tringle', (407, 473.5, -10), (441, 473.5, -10), 1.5, 'acier_poli', n=6)
def pese(t):
    d = lisse01(0, .025, t)*(1-lisse01(.25, .95, t))+(.12*sin(60*t)*math.exp(-60*t) if t < .1 else 0); placer(D, dz=-2.6*d); tourner(B, z=22*d); placer(T1, dx=2.4*d); placer(T2, dx=-2.4*d)
def repos(t): d = .02*sin(2*pi*t)+.012*sin(6*pi*t); placer(D, dz=-3*d); tourner(B, z=22*d); placer(T1, dx=2.4*d); placer(T2, dx=-2.4*d)     # la rue tremble sous les presses
cycle('repos', 4, repos); cycle('pese', 11, pese, boucle=False)

# ---------------- 8. bouche à purge de la Veine
F9 = Lot('Purge'); x0, x1, y0, y1 = -532, -412, -466, -386
for a in ((x0-7, x1+7, y0-7, y0), (x0-7, x1+7, y1, y1+7), (x0-7, x0, y0, y1), (x1, x1+7, y0, y1)): F9.boite(*a, -3.5, .8, 'fonte', '-z')
for k in range(14): x = x0+8.6*(k+.5); F9.boite(x-1.5, x+1.5, y0, y1, -3.4, .3 if k != 9 else -.6, 'acier' if k % 3 else 'fonte', '-z-y+y')
F9.boite(x0, x1, -428, -424, -5.5, -3, 'fonte', '-z-x+x'); [F9.boite(x, x+8, -429.5, -422.5, -3.2, .6, 'laiton', '-z') for x in (x0-1, x1-7)]; F9.fin()
for a in ((-541, -396, -476, -467), (-404, -391, -468, -378)): dalle(rect(*a), -.2, ('beton', .5), .8, 2.4)
dalle(rect(-541, -392, -378, -331), -.1, 'plaque_sol', 1., 2.5); barre('Collecteur', (x0-1, -406, -18), (x1+1, -406, -18), 5, 'cuivre', n=10)
tour('Purgeur', [(0,-27.3), (9,-27.3), (10.5,-14), (12,-13), (8,-10), (0,-8)], Matrix.Translation((-470, -442, 0)), 'bronze', 10); tuyau('Piquage', coudes([(-470, -406, -18), (-470, -430, -18)], 3), 2.4, 'cuivre', False, n=8); Fv = Matrix.Translation((-498, -406, -7)); tour('Volant', [(5.2,-.6), (6.3,0), (5.2,.6), (4.6,0), (5.2,-.6)], Fv, 'peinture_rouge', 8); [barre('Rayon', (-498, -406, -7), (-498+5.4*cos(a), -406+5.4*sin(a), -7), .5, 'peinture_rouge', n=4) for a in (0, 1.57)]; barre('Tige_vanne', (-498, -406, -14), (-498, -406, -6.5), 1.1, 'acier', n=6)
vapeur((-470, -430, -4), (0, 0, 1), 1.6, .5, .9, rythme=.06); vapeur((-500, -440, -6), (.1, 0, 1), .35, .35, .4)

# ---------------- 9. réparations, tampon, serrure d'aiguille, feux de chaussée
Rp = Lot('Repares'); T = Matrix.Translation((505, 3, 0))@Matrix.Rotation(math.radians(9), 4, 'Z'); q = [(-60,-40,-.4), (60,-40,-.2), (60,24,.5), (47,40,2.6), (-60,40,-.3)]; Rp.add('tole_rouillee', q+[(a*.985, b*.98, c+.9) for a, b, c in q], [(0,1,6,5), (1,2,7,6), (2,3,8,7), (3,4,9,8), (4,0,5,9), (5,6,7,8), (5,8,9)], T=T)
for x, y in ((-52,-32), (0,-33), (52,-32), (-52,32), (4,33), (53,14)): Rp.rivets([T@V3((x, y, .5))], UZ, 2.6, 'fer_noir')
Rp.barreau(T@V3((-55, 6, .9)), T@V3((50, 6, .9)), 7, 1.6, 'acier', UZ)
Rp.boite(-703, -663, -VT+13, -VT+45, -3, 1.2, 'fonte', '-z'); Rp.boite(-698, -668, -VT+17, -VT+41, 1.2, 2.2, 'tole_rouillee', '-z'); Rp.barreau((-683, -VT+20, 2.9), (-683, -VT+38, 2.9), 5, 1.6, 'acier', UZ); Rp.boite(-687.5, -678.5, -VT+25, -VT+34, 2.2, 3.9, 'laiton', '-z')
for x, y in ((-700, -VT+16), (-666, -VT+16), (-700, -VT+42), (-666, -VT+42)): Rp.rivets([(x, y, 1.2)], UZ, 1.8, 'acier')
barre('Barre_ecart', (-683, -VT+44, .9), (-683, -VT+57, .9), 1.4, 'acier', n=6); Rp.fin()

# ---------------- 9 bis. ce que la rue laisse : glace noire aux points bas, congères de cendre, charbon du convoi, pavés déchaussés
FL = Lot('Glace')
def flaque(P, z): FL.add(('bitume', 0.), [(x, y, z) for x, y in P], [tuple(range(len(P)))])
def tache(x, y, a, b, r=0., n=10): c, s_ = cos(r), sin(r); return [(x+c*u-s_*v, y+s_*u+c*v) for u, v in [(a*cos(t)*k, b*sin(t)*k) for t, k in zip(np.linspace(0, 2*pi, n, endpoint=False), A.uniform(.78, 1.15, n))]]
flaque([(-470+(x+470)*.98, 6+(y-6)*.98) for x, y in NID], -2.3)
for sx in (1, -1):                                                                                                # l'eau du bombement gèle contre les avaloirs
    for sy in (1, -1):
        a, b = ligne(26.5, 4), ligne(62, 4); FL.add(('bitume', 0.), [(sx*x, sy*y, -4.2) for x, y in a+b], [q if sx*sy > 0 else q[::-1] for q in [(i, i+1, 8+i, 7+i) for i in range(6)]])
G.add(('cendre', .7), [(x, y, -2.1) for x, y in rect(-542, -392, 330, 480)], [(0, 1, 2, 3)]); flaque(tache(-478, 398, 44, 30, .5), -1.75)      # dalle retirée, lit rebouché
for x, y, d in ((-424, 352, 0), (-404, 372, 20), (-428, 380, 8), (-409, 440, 40), (-520, 352, 15), (-528, 444, 5), (-505, 458, 33), (-441, 458, 12)): dalle([(x+12.6*cos(a), y+12.6*sin(a)) for a in np.radians(np.arange(d, d+360, 60))], A.uniform(-1.1, .1), ('pave', .2), 1.4, 2., .03, 'reprise')
for x, y, d, u in ((-424, 34, 10, (.16, .1)), (-508, -26, 40, (-.2, .05)), (-440, -34, 25, (.05, -.22))): dalle([(x+12.6*cos(a), y+12.6*sin(a)) for a in np.radians(np.arange(d, d+360, 60))], 1., ('pave', .1), 1.6, 5, 0, 'reprise', u)
for o in FL.fin(): o['huile'] = 1.; o['suie'] = 0.
def congere(pts, l, h, n=6, mat=('cendre', .2)):
    """bourrelet de cendre poussé par les roues et le vent"""
    P = [V3((*p, 0)) for p in pts]; T = [P[min(int(t*(len(P)-1)), len(P)-2)].lerp(P[min(int(t*(len(P)-1)), len(P)-2)+1], t*(len(P)-1)-min(int(t*(len(P)-1)), len(P)-2)) for t in np.linspace(0, 1, n+1)]; V = []
    for i, p in enumerate(T):
        d = (T[min(i+1, n)]-T[max(i-1, 0)]).normalized(); w = UZ.cross(d); k = sin(pi*i/n)**.6*A.uniform(.6, 1.05) if 0 < i < n else .02; V += [tuple(p+w*l*(k*A.uniform(.7, 1)+.1)+UZ*-2.6), tuple(p+w*l*A.uniform(-.25, .25)*k+UZ*(h*k-1.2)), tuple(p-w*l*(k*A.uniform(.7, 1)+.1)+UZ*-2.6)]
    G.add(mat, V, [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(n) for j in (0, 1)]); NOMB['congères'] = NOMB.get('congères', 0)+4*n
for pts, l, h, n in ((((-790, 44), (-560, 38)), 11, 3.4, 6), (((790, -42), (600, -36)), 12, 4.2, 6), (((-770, -45), (-590, -42)), 8, 3, 5), (((790, 226), (640, 230), (570, 262), (556, 400)), 15, 5, 8), (((-780, -226), (-650, -226), (-572, -270), (-560, -330)), 14, 5, 8), (((560, -240), (557, -470)), 11, 4.5, 6), (((-556, 260), (-562, 470)), 10, 4, 6), (((236, 226), (90, 231)), 8, 3, 5), (((-240, -232), (-520, -229)), 9, 3.2, 7)): congere(pts, l, h, n)
def morceau(x, y, r, z=0., mat='charbon'):
    t = A.uniform(0, 6.3); V = [(x+r*k*cos(t+a), y+r*k*sin(t+a), z+h) for k, h, d in ((1, -.4, 0), (.6, r*.95, .7)) for a in np.array((0, 1.9, 4.1))+d]; G.add(mat, V, [(0,1,4,3), (1,2,5,4), (2,0,3,5), (3,4,5)])
for _ in range(24): s_ = A.choice((1, -1)); morceau(s_*A.choice((A.uniform(12, 60), A.uniform(88, 135))), A.choice((1, -1))*A.uniform(215, 470), A.uniform(2.2, 4.3), 0)     # tombé des wagonnets
for _ in range(6): morceau(A.uniform(-50, 50)-470, A.uniform(-50, 50)+6, A.uniform(2, 4), -1)
for x, y, a in ((-392, -34, .5), (452, 31, 2.4)):                                                                 # semelles de frein perdues avant le croisement
    T = Matrix.Translation((x, y, -.3))@Matrix.Rotation(a, 4, 'Z'); P = [(17*sin(t)*1.0, 17*cos(t)-17) for t in np.linspace(-.9, .9, 6)]+[(12.5*sin(t), 12.5*cos(t)-17) for t in np.linspace(.9, -.9, 6)]; G.prisme(P[::-1], 4.2, 'fonte', T); G.boite(-3, 3, -1, 3.2, .8, 3.8, 'acier', '-z', T=T)
tour('Tampon', [(0,.1), (13,.1), (14,-.8), (27,-.8), (28,.1), (33,.1), (34.5,-2.6)], Matrix.Translation((-640, 0, 0)), 'fonte', 12)
for k in range(8): a = k*pi/4; G.boite(13.5, 28, -1.3, 1.3, -.9, 0, 'fonte', '-z-x+x', T=Matrix.Translation((-640, 0, 0))@Matrix.Rotation(a, 4, 'Z'))
for i, (x, y) in enumerate(PLOTS):
    z = niveau(x, y); tour('Plot', [(13.8,-2.4), (11.4,1.2), (7.6,1.3)], Matrix.Translation((x, y, z)), 'laiton_mat' if i else 'fonte', 8); o = tour('Verre_plot', [(9.6,.9), (7.2,3.4), (0,4.4)], Matrix.Translation((x, y, z)), 'lueur', 8); o['intensite'] = 1.9; [G.boite(-11.5, 11.5, -1, 1, 3.7, 4.8, 'fonte', '-z', T=Matrix.Translation((x, y, z))@Matrix.Rotation(q, 4, 'Z')) for q in (.4, .4+pi/2)]; G.rivets([(x+11*cos(t), y+11*sin(t), z+1.1) for t in (.5, 2.6, 4.7)], UZ, 1.2, 'acier', True)
    lampe((x, y, z+16), 24, portee=4.2, groupe='rue')

# ---------------- 10. appuis des corps, repères du jeu
C = Lot('Appuis'); C.col(-XM, XM, -YM, YM, -30, 0); [C.col(*sorted((sx*690, sx*XM)), *sorted((sy*290, sy*YM)), -2, .9) for sx in (1, -1) for sy in (1, -1)]; [C.col(*sorted((sx*610, sx*690)), *sorted((sy*370, sy*YM)), -2, .9) for sx in (1, -1) for sy in (1, -1)]; C.col(107, 227, 260, 460, -2, 2.3); C.fin()
ancre('interaction', (xa, ya-60, 3), UZ, action='peser_la_dalle'); ancre('interaction', (xf, yf+48, 0), -UY, action='regarder_le_galet'); ancre('interaction', (0, -40, 0), UY, action='lire_la_plaque'); ancre('interaction', (-683, -VT+30, 5), UZ, action='examiner_l_aiguille')
ancre('poste', (655, 440, .9), (-1, -.8, 0), metier='aiguilleur'); ancre('poste', (-480, -372, 0), -UY, metier='dormeur_de_grille'); ancre('assise', (-420, -372, 0), UY)
G.fin()
for o_ in PU.fin(): o_["huile"] = .3
exporter(dict(titre='Croisement des Trois-Marteaux', resume='Deux voies de tramway coupent la voie du convoi, autour de la plaque de l\'an 69', fiche='docs/ville/transports/rues-et-regles-de-circulation.md'), taille=(1600, 960, 30))
