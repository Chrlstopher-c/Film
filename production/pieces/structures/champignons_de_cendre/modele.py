"""Champignons de cendre (BES-FLO-CHAM) : colonie d'entre-chaudières sur la cendre que personne ne pelle. 130 x 180 x 165 cm.
Rien ne pousse : la cendre meuble s'en va, les chapeaux de mâchefer protègent quatre colonnes. Derrière, un dôme qui couve (charbon imbrûlé, environ 50 W).
Énergie : oxydation lente sous la croûte. Chaleur : fentes en braise et dos de l'habitué. Gaz : évent au sommet. Entretien : le Fouisseur, dont la trace contourne la colonie.
L'avant (-Y) regarde l'allée de la nef."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from anim import *; from archi import Lot; from export import exporter
demarrer('champignons_de_cendre', 'structure')
rng = np.random.default_rng(417)
def br(x, y, z, s=0): return float(bruit(np.array([[x, y, z]], float), s)[0])
def lis(a, b, x): t = min(max((x-a)/(b-a), 0.), 1.); return t*t*(3-2*t)
def pose_objet(nom, V, F, mat, lisse=35., val=None):
    o = maillage(nom, np.array(V, float), F, mat, None, lisse)
    if val is not None: o['intensite'] = val
    return o

# ---------------- implantation
COL = [  # x, y, hauteur, r base, r milieu, r taille, r tête, dérive (x, y), graine
    (39., -28., 141., 20., 10.5, 4.0, 8.5, (-2.5, 1.5), 1),
    (44., 38., 104., 16., 9.0, 4.2, 7.5, (1.5, -1.0), 2),
    (-46., -48., 72., 14.5, 8.5, 4.0, 7.0, (2.5, 1.0), 3),
    (20., 76., 42., 11.5, 7.0, 4.2, 6.0, (-1.0, -1.0), 4)]
DX, DY, DR, DH = -9., 30., 52.2, 70.
SIEGE = (-18., -44.)
TRACE = lambda x: -77.+14.*lis(0., 58., x)-2.5*math.sin(x/19.)

# ---------------- sol de cendre : lit bosselé, douves d'érosion autour des colonnes, creux du dormeur, gorge de chenille
def h_sol(x, y, bord=0.):
    h = 3.2+2.6*br(x*.07, y*.07, 0, 5)+1.0*br(x*.2, y*.2, 0, 7)
    for cx, cy, H, rb, *_ in COL:
        d = math.hypot(x-cx, y-cy); h -= 2.6*math.exp(-((d-rb-2)/6)**2); h += 1.5*math.exp(-(d/(rb*.8))**2)
    h += 2.8*math.exp(-((math.hypot(x-DX, y-DY)-DR)/7)**2)
    h -= 3.0*math.exp(-(((x-SIEGE[0])/14)**2+((y-SIEGE[1])/11)**2))
    d = abs(y-TRACE(x)); h = h+(1.6-h)*lis(17., 12., d)
    h = max(h, .9)
    return h*(1-lis(.72, 1., bord))+.15*lis(.72, 1., bord)
def bord_r(t):
    c, s = math.cos(t), math.sin(t); r = 1/((abs(c)/65)**2.5+(abs(s)/90)**2.5)**(1/2.5)
    return r*(1-.16*abs(math.sin(2*t))**.6*(.55+.45*math.sin(7*t+1.3)*math.cos(3*t)))
NT, NS = 38, 13
SS = [1-(1-k/NS)**1.25 for k in range(1, NS+1)]
V = [(0, 0, h_sol(0, 0))]
for s in SS:
    for i in range(NT):
        t = 2*math.pi*i/NT; r = bord_r(t)*s; x, y = r*math.cos(t), r*math.sin(t)
        if s < .9: x += 1.6*br(i*.7, s*9, 0, 11); y += 1.6*br(i*.7, s*9, 3, 12)
        V.append((x, y, h_sol(x, y, s) if s < 1 else -.3))
F = [(0, 1+i, 1+(i+1) % NT) for i in range(NT)]+[(1+k*NT+i, 1+(k+1)*NT+i, 1+(k+1)*NT+(i+1) % NT, 1+k*NT+(i+1) % NT) for k in range(NS-1) for i in range(NT)]
pose_objet('Lit_de_cendre', V, F, 'cendre', 48.)

# ---------------- traces de chenille du Fouisseur : deux rubans à patins imprimés
for dec_, ph in ((-8.5, 0.), (8.5, 1.7)):
    V = []; F = []; xs = []; x = -54.
    k = 0
    while x < 52.:
        xs.append((x, (k % 3))); x += (1.2, 3.4, 1.4)[k % 3]; k += 1
    for x, k in xs:
        y = TRACE(x)+dec_; dy = (TRACE(x+.5)-TRACE(x-.5)); n = V3((-dy, 1, 0)).normalized(); fond = 1.9+(2.0 if k == 0 else 0)+.3*br(x, dec_, 0, 8)
        fin = lis(54., 40., abs(x))
        for u, z in ((-6.4, .6), (-4.6, 3.4+br(x*.4, 0, ph, 3)), (-3.6, fond), (3.6, fond), (4.6, 3.4+br(x*.4, 5, ph, 3)), (6.4, .6)):
            V.append((x+n.x*u, y+n.y*u, max(.3, z*fin+.3) if abs(u) < 6 else .5))
    for i in range(len(xs)-1):
        for j in range(5): F.append((i*6+j, (i+1)*6+j, (i+1)*6+j+1, i*6+j+1))
    pose_objet('Trace_chenille', V, F, 'cendre', 20.)

# ---------------- cailloux de mâchefer, gravats, sels
def caillou(L, x, y, z, r, mat, g):
    a = rng.uniform(0, 6.28); P = []
    for dx, dy, dz in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, .75), (0, 0, -.6)):
        k = r*rng.uniform(.6, 1.35); c, s = math.cos(a), math.sin(a); P.append((x+(dx*c-dy*s)*k, y+(dx*s+dy*c)*k, z+dz*k))
    L.add(mat, P, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
L = Lot('Gravats')
foyers = [(c[0], c[1], c[3]) for c in COL]+[(DX, DY, DR), (5., -59., 17.)]
for i in range(46):
    cx, cy, rr = foyers[i % len(foyers)]; t = rng.uniform(0, 6.28); d = rr*rng.uniform(1.0, 1.55)
    x, y = cx+d*math.cos(t), cy+d*math.sin(t)
    if (x/58)**2+(y/82)**2 > 1 or abs(y-TRACE(x)) < 15 or math.hypot(x-SIEGE[0], y-SIEGE[1]) < 13 or math.hypot(x-DX, y-DY) < DR: continue
    r = rng.uniform(.7, 2.2) if i % 11 else rng.uniform(3, 4.6)
    caillou(L, x, y, h_sol(x, y)+r*.2, r, ('charbon', 'cendre', 'fer_noir', 'cendre', 'pierre', 'charbon')[i % 6], i)
L.fin()

# ---------------- colonnes : strates d'un épisode de cendre à l'autre, taille pincée à 8 cm
def colonne_cendre(k, cx, cy, H, rb, rm, rt, rh, der, g):
    N = 12 if H > 100 else 10
    zs = [0, .07, .18, .34, .56, .77, .90, 1.0]; rs = [rb, rb*.72, rm*1.12, rm, rm*.82, rt, rt*1.25, rh]
    bandes = []; z = -.6; i = 0
    while z < H-.5:
        e = rng.uniform(4.5, 12.5); z1 = min(H, z+e)
        if H-z1 < 3: z1 = H
        bandes.append((z, z1, i)); z = z1; i += 1
    noires = {1, 3, 5, 8, 10, 12, 14} if k == 0 else {1, 4, 6, 9, 13}          # « Sept Étages » : sept bandes nettes sur la grande
    lots = {}
    def anneau(z, f, seed):
        u = min(max(z/H, 0), 1); r = float(np.interp(u, zs, rs))*f; r = max(r, 4.0)
        ox, oy = cx+der[0]*u*u*3*(1-u*.4), cy+der[1]*u*u*3*(1-u*.4)
        pts = []
        for j in range(N):
            t = 2*math.pi*j/N
            ravine = 1+.16*math.sin(5*t+g*1.7+br(z*.05, j, 0, g)*1.5)*max(0, 1-u/.42)
            q = r*ravine*(1+.2*br(math.cos(t)*1.5, math.sin(t)*1.5, z*.075, g)+.07*br(j*1.3, z*.3, 0, g+20))
            if f > 1.0: q = max(q, 4.0)
            pts.append((ox+q*math.cos(t), oy+q*math.sin(t), z+(1.8*br(j*.6, seed*.37, 0, g+4) if 1 < z < H-1 else 0)))
        return pts
    bas = None
    for z0, z1, i in bandes:
        dure = i % 2 == 0
        f = rng.uniform(1.0, 1.11) if dure else rng.uniform(.91, .99)
        if abs(z0/H-.77) < .08: f = 1.0
        mat = 'charbon' if i in noires else ('beton' if i % 4 == 2 else 'cendre')
        A = anneau(z0+.05, f*.96, i); B = anneau((z0+z1)/2, f*(1.03 if dure else .97), i+.5); C = anneau(z1-.05, f, i+1)
        rings = ([bas] if bas is not None else [])+[A, B, C]; bas = C
        P = [p for r in rings for p in r]; n = len(rings)
        Fc = [(a*N+j, a*N+(j+1) % N, (a+1)*N+(j+1) % N, (a+1)*N+j) for a in range(n-1) for j in range(N)]
        lots.setdefault(mat, [[], []])
        off = len(lots[mat][0]); lots[mat][0] += P; lots[mat][1] += [tuple(q+off for q in f_) for f_ in Fc]
    lots['cendre'][0] += bas; off = len(lots['cendre'][0])-N; lots['cendre'][1].append(tuple(range(off, off+N)))
    for mat, (P, Fc) in lots.items(): pose_objet(f'Colonne{k+1}_{mat}', P, Fc, mat, 38.)
    boite_col((cx, cy, H/2), (rm*2.1, rm*2.1, H))
    return (cx+der[0]*1.8, cy+der[1]*1.8, H)
TETES = [colonne_cendre(k, *c) for k, c in enumerate(COL)]

# ---------------- chapeaux de mâchefer vitrifié : dessus poli par la goutte, bord tranchant, ventre rugueux
def chapeau(nom, R_, Mx, g, N=17):
    ang = [2*math.pi*(j+.35*br(j*1.9, g, 0, 31))/N for j in range(N)]
    ray = [R_*(1+.10*br(j*.8, g*3.1, 0, 33)+(.08 if j % 6 == 0 else 0)-(.13 if j == (g*5) % N else 0)) for j in range(N)]
    def ring(f, z, amp, s): return [Mx@V3((ray[j]*f*math.cos(a), ray[j]*f*math.sin(a), z+amp*br(j*1.7, s, g, 35))) for j, a in enumerate(ang)]
    e = R_/22.
    dessus = [ring(1.0, 0, .9*e, 1), ring(.90, 1.3*e, .5, 2), ring(.62, 2.6*e, .8, 3), ring(.3, 3.0*e, .25, 4)]
    dessous = [dessus[0], ring(.86, -3.0*e, .8, 5), ring(.62, -5.4*e, 1.6*e, 6), ring(.34, -7.2*e, 1.2*e, 7)]
    out = []
    for suf, rings, mat, sens, z_c, li in (('dessus', dessus, 'fer_noir', 1, 3.05*e, 30.), ('ventre', dessous, 'charbon', -1, -7.3*e, 16.)):
        P = [p for r in rings for p in r]+[Mx@V3((.06*R_, -.05*R_, z_c))]; n = len(rings); c = n*N
        Fc = [(a*N+j, a*N+(j+1) % N, (a+1)*N+(j+1) % N, (a+1)*N+j) for a in range(n-1) for j in range(N)]+[((n-1)*N+j, (n-1)*N+(j+1) % N, c) for j in range(N)]
        if sens < 0: Fc = [f[::-1] for f in Fc]
        out.append(pose_objet(f'{nom}_{suf}', P, Fc, mat, li))
    # coulures figées et cassure conchoïdale au bord
    L = Lot(nom+'_eclats')
    for j in (2+g % 4, 9+g % 3):
        a, b = dessus[0][j % N], dessus[0][(j+1) % N]; m = a.lerp(b, .5); c = Mx@V3((0, 0, -1.5*e))
        L.add('bitume', [a.lerp(b, .25), a.lerp(b, .75), m.lerp(c, .28)+V3((0, 0, -.8)), m+V3((0, 0, -3.6*e))], [(0, 1, 2), (1, 3, 2), (3, 0, 2), (0, 3, 1)])
    out += L.fin()
    return out
CAPS = [(22.5, (9, -7)), (17., (-6, 11)), (15.5, (12, 5)), (12.5, (-13, -4))]
for k, ((R_, (tx, ty)), (x, y, H)) in enumerate(zip(CAPS, TETES)):
    e = R_/22.; C = V3((x+1.2*(-1)**k, y-.8, H+5.8*e)); Mx = Matrix.Translation(C)@Matrix.Rotation(math.radians(tx), 4, 'X')@Matrix.Rotation(math.radians(ty), 4, 'Y')
    if k == 0:
        bascule = pivot('chapeau_bascule', C); C0 = C.copy()
        with pris(bascule): chapeau('Chapeau1', R_, Mx, 1)
    else: chapeau(f'Chapeau{k+1}', R_, Mx, k+1)
    boite_col((C.x, C.y, C.z-1), (R_*1.6, R_*1.6, 8*e))

# ---------------- filet de grains qui coule de la taille de la grande colonne
cx, cy = COL[0][0], COL[0][1]; gx, gy = cx-6.5, cy-8.6
filet = pivot('filet_de_grains', (gx, gy, 108))
L = Lot('Grains')
for i in range(14):
    z = 110-i*6.2+rng.uniform(-1, 1); caillou(L, gx+rng.uniform(-.5, .5), gy+rng.uniform(-.5, .5), z, .55+.25*(i % 3 == 0), 'cendre', i)
L.fin(filet)
tour('Tas_de_filet', [(8.5, 0), (6, 3), (3.6, 5.6), (1.5, 6.8), (.1, 7)], Matrix.Translation((gx-.5, gy-.5, 17)), 'cendre', 10, lambda a, i: (.9*np.sin(3*a+i)+.6*np.sin(7*a))*(i < 3))
tour('Levre_de_coulee', [(2.2, 0), (1.4, 3.2), (.1, 4)], repere((cx-2.5, cy-3.2, 114), (-.45, -.8, .35)), 'cendre', 7)

# ---------------- dôme : ventre chaud sous une croûte en plaques
def dome_pt(a, b, d=0.):
    """disque (a, b) de rayon 1 -> surface du dôme, décalée de d cm le long de la normale"""
    def S(a, b):
        rho = min(math.hypot(a, b), 1.0); t = math.atan2(b, a); u = rho*math.pi/2
        r = DR*math.sin(u)**.85; z = DH*max(math.cos(u), 0)**.72
        k = 1+.045*br(a*2.3, b*2.3, 0, 41)+.02*br(a*6, b*6, 0, 42)
        return V3((DX+r*k*math.cos(t), DY+r*k*math.sin(t), z*k-.6))
    p = S(a, b)
    if not d: return p
    rho = math.hypot(a, b)
    if rho < .03: return p+V3((0, 0, d))
    ea = S(a*(1-.02/rho), b*(1-.02/rho)); t = math.atan2(b, a); e = .02
    tg = V3((-math.sin(t), math.cos(t), 0)); n = tg.cross(ea-p).normalized()
    if n.z < 0 and rho < .9: n = -n
    if n.dot(p-V3((DX, DY, 10))) < 0: n = -n
    return p+n*d
def dseg(p, a, b):
    p, a, b = np.array(p), np.array(a), np.array(b); t = np.clip((p-a)@(b-a)/((b-a)@(b-a)), 0, 1); return float(np.linalg.norm(p-a-t*(b-a)))
def polar(rho, deg): return (rho*math.cos(math.radians(deg)), rho*math.sin(math.radians(deg)))
FISSURES = [[polar(.12, -90), polar(.4, -68), polar(.66, -73), polar(.82, -62), polar(.99, -64)],          # grande fente avant droite, visible de l'allée
            [polar(.15, -160), polar(.5, -135), polar(.72, -112), polar(.95, -108)],
            [polar(.2, 20), polar(.55, -5), polar(.93, -12)],
            [polar(.3, 130), polar(.7, 150), polar(.98, 172)]]
def pres_fente(q): return min(dseg(q, a, b) for f in FISSURES for a, b in zip(f, f[1:]))
# ventre : braise là où l'air neuf entre, charbon ailleurs
NT, NR = 36, 11
V = [dome_pt(0, 0, -2.4)]
for k in range(1, NR+1):
    for i in range(NT): V.append(dome_pt(*polar(k/NR, 360*(i+.5*(k % 2))/NT), d=-2.4))
faces = {'charbon': [], 'braise': [], 'vive': []}
def classe(ids):
    q = np.mean([[(V[i].x-DX)/DR, (V[i].y-DY)/DR] for i in ids], 0); rho = math.hypot(*q); t = math.atan2(q[1], q[0]); q = polar(min(rho, 1)**1.15, math.degrees(t)); d = pres_fente(q); n = br(q[0]*7, q[1]*7, 0, 51)
    return 'vive' if d < .09 and n > -.3 else 'braise' if (d < .16 and n > -.4) or math.hypot(*q) < .2 else 'charbon'
for i in range(NT):
    f = (0, 1+i, 1+(i+1) % NT); faces[classe(f)].append(f)
for k in range(NR-1):
    for i in range(NT):
        a, b = 1+k*NT+i, 1+k*NT+(i+1) % NT; c, d = 1+(k+1)*NT+(i+1) % NT, 1+(k+1)*NT+i
        for f in ((a, d, b), (b, d, c)): faces[classe(f)].append(f)
for nom, mat, val in (('charbon', 'charbon', None), ('braise', 'braise', .2), ('vive', 'braise', .65)):
    u = sorted({i for f in faces[nom] for i in f}); m = {v: j for j, v in enumerate(u)}
    pose_objet('Ventre_'+nom, [V[i] for i in u], [tuple(m[i] for i in f) for f in faces[nom]], mat, 30., val)
# plaques de croûte (cellules de Voronoï dans le disque)
graines = [polar(.05, 90)]
for n, rho in ((5, .34), (8, .64), (12, .92)):
    for i in range(n): graines.append(polar(rho+rng.uniform(-.11, .09), 360*i/n+rng.uniform(-22, 22)+rho*140))
def coupe(P, n, c):
    out = []
    for i, p in enumerate(P):
        q = P[(i+1) % len(P)]; dp, dq = np.dot(n, p)-c, np.dot(n, q)-c
        if dp <= 0: out.append(p)
        if dp*dq < 0: out.append(p+(q-p)*(dp/(dp-dq)))
    return out
plaques = []
for i, s in enumerate(graines):
    s = np.array(s); P = [np.array(polar(1.0, a)) for a in range(0, 360, 10)]
    for j, o in enumerate(graines):
        if i == j: continue
        o = np.array(o); d = o-s; L_ = np.linalg.norm(d)
        if L_ > .8: continue
        n = d/L_; m = (s+o)/2; large = pres_fente(m) < .09
        gap = (2.8 if large else .25+.35*abs(br(m[0]*9, m[1]*9, 0, 55)))/78.
        P = coupe(P, n, float(n@m)-gap/2)
        if not P: break
    if len(P) >= 3: plaques.append((s, P))
def plaque_croute(P, s, mat, leve):
    B = []
    for i, p in enumerate(P):
        q = P[(i+1) % len(P)]; l = np.linalg.norm(q-p)
        if l < .02: continue
        n = max(1, int(l/.155))
        for k in range(n):
            x = p+(q-p)*(k/n)
            if k: x = x+np.array([br(x[0]*23, x[1]*23, 0, 57), br(x[0]*23, x[1]*23, 0, 58)])*.022
            B.append(x)
    if len(B) < 3: return
    c = np.mean(B, 0); n = len(B)
    bas = [dome_pt(*p, d=-3.0) if np.linalg.norm(p) < .995 else dome_pt(*p) for p in B]
    lip = [dome_pt(*p, d=leve-.2) for p in B]
    r1 = [dome_pt(*(c+(p-c)*.56), d=leve+.45+.8*br(p[0]*4, p[1]*4, 0, 59)) for p in B]
    V = bas+lip+r1+[dome_pt(*c, d=leve+.4)]
    F = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(2) for i in range(n)]+[(2*n+i, 2*n+(i+1) % n, 3*n) for i in range(n)]
    o = pose_objet('Croute_'+mat, V, F, mat, 34.); o.data.materials.append(M['charbon'])                  # tranches des plaques : noires, la fente se lit creuse
    for f in o.data.polygons:
        if f.index < n: f.material_index = 1
    return o
souffle = []
for i, (s, P) in enumerate(plaques):
    rho = float(np.linalg.norm(s))
    mat = 'tole_rouillee' if rho < .2 or (rho < .5 and i % 2) else 'cendre'
    o = plaque_croute(P, s, mat, rng.uniform(-.1, .15))
    if o is not None and .2 < rho < .8 and pres_fente(s) < .24 and s[1] < .35 and len(souffle) < 4 and all(np.linalg.norm(s-t) > .3 for _, t in souffle): souffle.append((o, s))
PLAQUES = []
for k, (o, s) in enumerate(souffle):
    p = dome_pt(*s); n = (dome_pt(*s, d=1.)-p).normalized(); pv = pivot(f'croute_souffle_{k}', p); attacher(o, pv); PLAQUES.append((pv, n))
boite_col((DX, DY, 20), (84, 84, 40)); boite_col((DX, DY, 50), (60, 60, 24))
# fêlures fines : la croûte prise casse aussi entre les grandes fentes
L = Lot('Felures')
for k in range(19):
    rho, t = rng.uniform(.3, .9), 360*k/19+rng.uniform(-8, 8); q = np.array(polar(rho, t)); d = rng.uniform(0, 6.28); pts = []
    for i in range(5):
        if np.linalg.norm(q) > .97: break
        pts.append(q.copy()); d += rng.uniform(-.9, .9); q = q+np.array([math.cos(d), math.sin(d)])*.075
    for i in range(len(pts)-1):
        a_, b_ = pts[i], pts[i+1]; nn = np.array([-(b_-a_)[1], (b_-a_)[0]]); nn /= np.linalg.norm(nn); wa, wb = .011*(1-i/5), .011*(1-(i+1)/5)
        P = [dome_pt(*(a_+nn*wa), d=1.15), dome_pt(*(a_-nn*wa), d=1.15), dome_pt(*(b_-nn*wb), d=1.15), dome_pt(*(b_+nn*wb), d=1.15), dome_pt(*((a_+b_)/2), d=.2)]
        L.add('charbon', P, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)])
L.fin()
# sels blancs dans les fentes du bas
L = Lot('Sels')
for t in (-128, -52, -20, 6, 143, 205):
    for i in range(4):
        q = polar(.97-.035*i+rng.uniform(-.01, .01), t+rng.uniform(-4, 4)); p = dome_pt(*q, d=.5); caillou(L, p.x, p.y, p.z, rng.uniform(.6, 1.3), 'beton', i)
L.fin()

# ---------------- évent Ø 4 à lèvres jaunes
q = polar(.13, -92); p = dome_pt(*q, d=.4); n = (dome_pt(*q, d=3)-p+V3((0, -.8, 1.5))).normalized(); E = repere(p, n)
tour('Cheminee_event', [(9.5, -3), (7.2, .8), (5.2, 2.6)], E, 'refractaire', 16, lambda a, k: .8*np.sin(3*a+1)+.5*np.sin(7*a))
tour('Levre_soufree', [(5.3, 2.2), (4.6, 4.4), (3.3, 4.9), (2.0, 4.0), (2.0, 1.0)], E, 'peinture_creme', 16, lambda a, k: (.45*np.sin(5*a+k)+.3*np.sin(9*a))*(k < 3))
tour('Gueule_event', [(2.1, 1.2), (0, 1.0)], E, 'trou', 12)
L = Lot('Soufre')
for i in range(16):
    a = rng.uniform(0, 6.28); d = rng.uniform(5.5, 11); w = E@V3((d*math.cos(a), d*math.sin(a), 0)); qq = ((w.x-DX)/DR, (w.y-DY)/DR)
    rho = math.hypot(*qq); u = math.asin(min(1, (rho)**(1/.85)))/(math.pi/2) if rho < 1 else 1
    s = dome_pt(*polar(u, math.degrees(math.atan2(qq[1], qq[0]))), d=.75); caillou(L, s.x, s.y, s.z, rng.uniform(.5, 1.25), 'peinture_creme' if i % 3 else 'laine_laitier', i)
L.fin()
for o in bpy.context.scene.objects:
    if o.name.startswith('Croute_tole'): o['suie'] = .45
    if o.name.startswith(('Levre_soufree', 'Soufre')): o['suie'] = 0.            # le soufre reste jaune : le gaz le renouvelle
vapeur(E@V3((0, 0, 5)), n, debit=.3, taille=.06, vitesse=.25, genre='fumee', rythme=.03)
vapeur((DX, DY-18, DH+6), (0, 0, 1), debit=.5, taille=.45, vitesse=.25, genre='chaleur')

# ---------------- tôle plantée par un dormeur entre son dos et le coeur
TX, TY, TL = -18., -29., 43.
def tp(u, v, ep=0.):
    """u de -1 à 1, v de 0 à 1 ; inclinée vers le dôme, ondée, un coin plié vers l'avant"""
    x = TX+u*TL/2+1.5*br(v*3, u*2, 0, 61)*(abs(u) > .9)
    haut = 40+5*u+3.5*br(u*4.2, 0, 0, 62)-9*lis(.45, 1.0, u)*lis(.9, 1, v)
    z = -3+v*(haut+3)
    y = TY+v*7.5+3.2*(u*u-.35)+1.5*math.sin(u*7.5)*.6-10*lis(.5, 1, u)*lis(.6, 1, v)+ep
    return V3((x, y, z))
NU, NV = 22, 7
for ep, nom, sens in ((0., 'face', 1), (.8, 'dos', -1)):
    V = [tp(-1+2*i/NU, j/NV, ep) for j in range(NV+1) for i in range(NU+1)]
    F = [(j*(NU+1)+i, j*(NU+1)+i+1, (j+1)*(NU+1)+i+1, (j+1)*(NU+1)+i) for j in range(NV) for i in range(NU)]
    pose_objet('Tole_'+nom, V, F if sens > 0 else [f[::-1] for f in F], 'tole', 45.)
bordT = [(-1, j/NV) for j in range(NV+1)]+[(-1+2*i/NU, 1.) for i in range(1, NU+1)]+[(1, 1-j/NV) for j in range(1, NV+1)]
for o in bpy.context.scene.objects:
    if o.name.startswith('Tole_face'): o['suie'] = .05                              # le dormeur essuie sa tôle : les coups du tour restent lisibles
tuyau('Tole_chant', [tp(u, v, .4) for u, v in bordT], .65, 'tole_rouillee', False, n=5)
tuyau('Tole_prise_polie', [tp(-.62+.55*i/6, 1.0, .3)+V3((0, 0, .35)) for i in range(7)], .95, 'laiton', False, n=7)
L = Lot('Tole_details')
for j in range(5): L.rivets([tp(-.93, .12+.19*j, -.15)], (0, -1, 0), 1.05, 'fer_noir')
for u, v in ((.9, .2), (.9, .42), (.55, .93), (-.3, .9)): L.rev([(.9, 0), (.7, .15), (0, .15)], tp(u, v, -.1), (0, -1, 0), 'trou', 7, False)
# le tour gravé : des groupes de cinq coups, le dernier inachevé
for gr, (u0, v0, nb) in enumerate(((-.72, .68, 5), (-.42, .70, 5), (-.12, .69, 5), (-.70, .46, 5), (-.40, .47, 3))):
    for i in range(min(nb, 4)):
        u = u0+i*.055; L.barreau(tp(u, v0, -.12), tp(u+.008*br(i, gr, 0, 63), v0+.13, -.12), .55, .25, 'acier_poli', (0, -1, 0))
    if nb == 5: L.barreau(tp(u0-.035, v0+.02, -.22), tp(u0+.2, v0+.115, -.22), .55, .25, 'acier_poli', (0, -1, 0))
# rapiéçage boulonné sur une déchirure
pp = [tp(u, v, -.35) for u, v in ((.18, .16), (.66, .2), (.62, .52), (.22, .5))]
L.add('tole', pp+[p+V3((0, .5, 0)) for p in pp], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
L.rivets([p.lerp((pp[0]+pp[2])/2, .14)+V3((0, -.1, 0)) for p in pp], (0, -1, 0), 1.0, 'bronze')
L.fin()
for u, v, w_, h_ in ((-.55, .12, 15, 9), (.6, .06, 11, 12)):                            # la rouille monte du pied, là où la cendre reste mouillée
    a_, b_ = u-w_/TL, u+w_/TL
    q_ = [tp(a_, 0, -.25), tp(b_, 0, -.25), tp(b_-.05, v+h_/70, -.25), tp(u, v+h_/55, -.25), tp(a_+.08, v+h_/80, -.25)]
    pose_objet('Tole_rouille', q_, [(0, 1, 2, 3, 4)], 'tole_rouillee', 30.)
for u in (-.8, -.2, .45, .95):
    p = tp(u, 0); tour('Butte_de_calage', [(6.5, 0), (3.5, 2.8), (.1, 3.8)], Matrix.Translation((p.x, TY+3.2*(u*u-.35)-.3, .8)), 'cendre', 8, lambda a, i, u=u: 1.2*np.sin(3*a+7*u)*(i < 2))
boite_col((TX, TY+4, 24), (TL, 12, 50))

# ---------------- le coin du dormeur : creux poli, quart d'huile cabossé, tuyau où l'on frappe son tour
p = (7.5, -38.5); zz = h_sol(*p)
tour('Quart_huile', [(0, 0), (3.6, 0), (3.9, 7.6), (4.3, 8), (3.6, 8.1), (3.3, 1.2), (0, 1.2)], repere((p[0], p[1], zz-.5), (.08, -.05, 1)), 'fer_blanc', 12, lambda a, k: -.35*np.maximum(0, np.cos(a-4))**4*np.isin(k, (2, 3)))
tuyau('Quart_anse', [(p[0]+3.6, p[1], zz+6.4), (p[0]+6.3, p[1], zz+5.6), (p[0]+6.3, p[1], zz+2.6), (p[0]+3.5, p[1], zz+1.6)], .55, 'fer_blanc', True, n=5)
tuyau('Tuyau_du_tour', coudes([(-48, -19, -2), (-48, -19, 14), (-42, -28, 21)], 6), 2.6, 'tole_rouillee', False, n=9)
tour('Manchon_frappe', [(2.6, 0), (3.4, .4), (3.4, 4.2), (2.6, 4.6)], repere((-45.2, -23.2, 17.2), (6, -9, 7)), 'laiton', 12)
tour('Bride_bout', [(2.6, 0), (4.0, .2), (4.0, 1.8), (2.0, 2.0), (2.0, .2)], repere((-42.8, -26.8, 20), (6, -9, 7)), 'fonte', 10)
a, b = V3((-34, -31, h_sol(-34, -31)+1.2)), V3((-24, -37, h_sol(-24, -37)+1.2))
barre('Frappoir', a, b, 1.3, 'acier', .2, 8); tour('Frappoir_tete', [(0, -.5), (2.4, -.2), (2.4, 2.6), (0, 3)], repere(a, b-a), 'acier_poli', 6)
L = Lot('Tole_assise')                                     # éclat de tôle sur la cendre, là où l'on pose son séant : deux creux polis
z0 = h_sol(*SIEGE)
P = [(SIEGE[0]+dx, SIEGE[1]+dy, z0+.9+.5*br(dx, dy, 0, 65)) for dx, dy in ((-11, -6), (-3, -8.5), (9, -7), (12, 1), (7, 7.5), (-6, 8), (-12.5, 2))]
L.add('tole', P+[(SIEGE[0], SIEGE[1], z0+.4)], [(i, (i+1) % 7, 7) for i in range(7)])
for s in (-1, 1): L.rev([(3.2, 0), (2.1, .1), (0, .08)], (SIEGE[0]+s*4.6, SIEGE[1], z0+.45), (0, 0, 1), 'acier', 10, False)
L.tube([(x, y, z) for x, y, z in P], .55, 'tole', 4, True)
L.fin()

# ---------------- le chapeau tombé, et le moignon qu'il a laissé
zz = h_sol(5, -59)
chapeau('Chapeau_tombe', 16., Matrix.Translation((5, -59, zz+3.0))@Matrix.Rotation(math.radians(-17), 4, 'Y')@Matrix.Rotation(math.radians(9), 4, 'X'), 6)
boite_col((5, -59, 7), (27, 27, 14))
L = Lot('Eclats_de_chapeau')
for x, y, r in ((19, -62, 3.6), (-13, -63, 2.6), (15, -71, 1.7), (-9, -52, 1.3), (23, -54, 2.0)): caillou(L, x, y, h_sol(x, y)+r*.3, r, 'fer_noir', 0)
L.fin()
for k, (f, z0_, z1_, mat) in enumerate(((1.0, -1, 5, 'cendre'), (.84, 5, 8, 'charbon'), (.76, 8, 15, 'cendre'))):
    tour(f'Moignon_{k}', [(10.5*f*(1.15 if k == 0 else .55), z0_-.7), (10.5*f*.92, (z0_+z1_)/2), (10.5*f*.86, z1_), (10.5*f*.4, z1_-(2.5 if k == 2 else -.1)), (0, z1_-(1.0 if k == 2 else -.1))], Matrix.Translation((22, -47, 0)), mat, 11, lambda a, i, k=k: (np.sin(3*a+k)+.6*np.sin(7*a+2*k))*.8*(i < 3))

# ---------------- débris et poussière de la chute (cachés sous le lit tant que le chapeau tient)
CHUTE = V3((37., -59., 9.))
DEB = []
for i in range(7):
    pv = pivot(f'debris_{i}', (CHUTE.x, CHUTE.y, -9)); t = 6.28*i/7+.4; L = Lot(f'Debris{i}')
    caillou(L, CHUTE.x, CHUTE.y, -9, 2.6+1.3*(i % 3 == 0), 'fer_noir' if i % 2 else 'cendre', i); L.fin(pv); DEB.append((pv, t, 16+7*(i % 3)))
pous = pivot('poussiere', (CHUTE.x, CHUTE.y, -120))
vapeur((CHUTE.x, CHUTE.y, -112), (0, 0, 1), debit=1.6, taille=.22, vitesse=.5, genre='suie', parent=pous)

# ---------------- ancres, lampe de braise
ancre('assise', (SIEGE[0], SIEGE[1], z0+1.5), (0, -1, 0), adosse='dome', chaleur=50)
ancre('interaction', (COL[0][0]-2, COL[0][1]-24, 70), (0, -1, 0), action='casser_chapeau', cible='chapeau_bascule')
lampe((17, -16, 42), puissance=6., couleur=(1.0, .34, .07), portee=2.6, groupe='forge')

# ---------------- cycles
def couler(t, n):
    placer(filet, dz=-6.2*((t*n) % 1.0))
def repos(t):
    for k, (pv, n) in enumerate(PLAQUES):
        a = .5-.5*math.cos(2*math.pi*(t+.17*k)); d = n*(.7*a*a); placer(pv, d.x, d.y, d.z)
    couler(t, 27)
def peur(t):
    ouvre = .5-.5*math.cos(2*math.pi*min(1, t*2.5)) if t < .2 else (1. if t < .75 else .5+.5*math.cos(math.pi*(t-.75)/.25))
    for k, (pv, n) in enumerate(PLAQUES):
        d = n*(ouvre*(2.6+.5*math.sin(2*math.pi*(9*t+.3*k)))); placer(pv, d.x, d.y, d.z)
    tourner(bascule, x=1.8*ouvre*math.sin(2*math.pi*11*t), y=1.2*ouvre*math.sin(2*math.pi*7*t))
    couler(t, 24)
def travail(t):
    """le chapeau bascule, glisse, tombe devant la colonne, rebondit et reste ; la poussière monte"""
    fin = V3((CHUTE.x-C0.x, CHUTE.y-C0.y, CHUTE.z-C0.z))
    if t < .22:
        a = t/.22; tourner(bascule, x=a*a*16+2.5*math.sin(a*25)*(1-a))
    elif t < .62:
        a = (t-.22)/.40; placer(bascule, fin.x*a, fin.y*min(1, a*1.35), fin.z*a*a, rx=16+150*a, ry=18*a)
    else:
        a = min(1, (t-.62)/.30); b = 11*math.sin(math.pi*a)*(1-a); placer(bascule, fin.x, fin.y, fin.z+b, rx=166+14*lis(0, 1, a), ry=18-9*a)
    if t >= .60:
        a = min(1, (t-.60)/.30)
        for pv, ang, d in DEB: placer(pv, d*a*math.cos(ang), d*a*math.sin(ang), 14*lis(0, .25, a)+22*math.sin(math.pi*a)*(1-.4*a)-3*a)
        placer(pous, dz=124*lis(0, .12, a))
    couler(t, 7)
cycle('repos', 10., repos)
cycle('peur', 4., peur)
cycle('travail', 3.2, travail, boucle=False)

exporter(dict(titre='Champignons de cendre', resume="Colonie d'entre-chaudières : quatre tables de cendre coiffées de mâchefer et un dôme qui couve, où dort un insolvable.", espece='BES-FLO-CHAM', fiche='docs/bestiaire/flore-mecanique/champignons-de-cendre.md'), taille=(130, 180, 165), tolerer=('Colonne3_beton', 'Grains_cendre')+tuple(f'Debris{i}_{m}' for i in range(7) for m in ('cendre', 'fer_noir')))
