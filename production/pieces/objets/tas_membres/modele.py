"""Tas de membres de rebut étiquetés, en attente de refonte, sur un traîneau de tôle. 200 x 160 x 110 cm.
Rien n'est jeté : les jambes sont rangées côte à côte, semelles alignées à gauche ; les bras croisés par-dessus, mains pendantes
sur le bord avant ; les calottes posées en rang, toutes tournées vers qui passe ; les derniers arrivés sont sous la toile.
Énergie : retirée (batteries déposées, flexibles coupés et noués). Transformation : la Trieuse, puis la Presse. Mouvement : aucun,
les membres sont froids. Chaleur perdue : aucune, la rosée et l'huile gouttent dans la lèchefrite. Entretien : l'Huissier étiquette."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('tas_membres', 'objet')
rg = np.random.default_rng(417)
U = lambda a, b: float(rg.uniform(a, b))

# ---------------------------------------------------------------- fabrique légère : tout est versé par matière
LOTS = {}
def verser(mat, V, F):
    L = LOTS.setdefault(mat, [[], [], 0]); L[0].extend(tuple(v) for v in V); L[1].extend([[i+L[2] for i in f] for f in F]); L[2] += len(V)
def orient(a, b):
    d = (V3(b)-V3(a)).normalized(); u = d.orthogonal().normalized(); return d, u, d.cross(u)
def cyl(a, b, r0, r1=None, mat='acier', n=8, c0=True, c1=True):
    a = V3(a); b = V3(b); r1 = r0 if r1 is None else r1; d, u, v = orient(a, b); n = {5: 4, 6: 4, 7: 5, 8: 5, 9: 6, 10: 6, 12: 7}.get(n, n)
    ring = lambda p, r: [p+u*(r*math.cos(t))+v*(r*math.sin(t)) for t in np.linspace(0, 2*math.pi, n, endpoint=False)]
    V = ring(a, r0)+ring(b, r1); F = [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    if c0: F.append(list(range(n))[::-1])
    if c1: F.append(list(range(n, 2*n)))
    verser(mat, V, F)
def fil(pts, r, mat, n=3):
    for a, b in zip(pts, pts[1:]): cyl(a, b, r, r, mat, n, False, False)
def bloc(M, dims, mat, b=0.0):
    """pavé ; b : chanfrein sur les arêtes du dessus"""
    x, y, z = (d/2 for d in dims)
    if max(dims) < 60: b = 0
    V = [M@V3((sx*x, sy*y, -z)) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    if b > 0:
        V += [M@V3((sx*x, sy*y, z-b)) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]+[M@V3((sx*(x-b), sy*(y-b), z)) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
        F = [[3,2,1,0]]+[[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]+[[4+i, 4+(i+1) % 4, 8+(i+1) % 4, 8+i] for i in range(4)]+[[8,9,10,11]]
    else:
        V += [M@V3((sx*x, sy*y, z)) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
        F = [[3,2,1,0]]+[[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]+[[4,5,6,7]]
    verser(mat, V, F)
T = lambda p: Matrix.Translation(V3(p))
def tete(p, n, r, mat='acier'):
    """tête de vis bombée : une pyramide"""
    M = repere(p, n, U(0, 2)); verser(mat, [M@V3((r*1.15*math.cos(k*2.094), r*1.15*math.sin(k*2.094), -.1)) for k in range(3)]+[M@V3((0, 0, r*.75))], [[0,1,3],[1,2,3],[2,0,3]])

# ---------------------------------------------------------------- organes
def joint(p, axe, r, L, mat='bronze', vis_='acier'):
    """articulation : moyeu, deux joues, axe et vis de chapeau"""
    p = V3(p); a = V3(axe).normalized()
    cyl(p-a*(L/2), p+a*(L/2), r, r, mat, 9 if r > 5 else 6)
    for side in (1, -1): tete(p+a*side*(L/2+.1), a*side, r*.5, vis_)
def coque(a, b, r0, r1, mat, bagues='fer_noir'):
    a = V3(a); b = V3(b); d = b-a
    d_, u, v = orient(a, b); ring = lambda t, r: [a+d*t+u*(1.06*r*math.cos(k*math.pi/3))+v*(1.06*r*math.sin(k*math.pi/3)) for k in range(6)]
    V = ring(.06, r0*.84)+ring(.3, (r0*1.6+r1*.4)/2*1.04)+ring(.72, (r0*.5+r1*1.5)/2*1.06)+ring(.94, r1*.84)
    verser(mat, V, [[j*6+i, j*6+(i+1) % 6, j*6+6+(i+1) % 6, j*6+6+i] for j in range(3) for i in range(6)]+[list(range(6))[::-1], list(range(18, 24))])
    cyl(a+d*.8, a+d*.87, r1*1.13, r1*1.13, bagues, 8, False, False)
    d_, u, v = orient(a, b)
    if v.z < 0: u, v = -u, -v
    for t in (.45,): tete(a+d*t+v*((r0+r1)*.5+.2), v, .9)
def cadre(a, b, r, mat, piston='cuivre'):
    """segment ajouré : deux joues, entretoises et vérin entre elles"""
    a = V3(a); b = V3(b); d, u, v = orient(a, b); L = (b-a).length
    if abs(u.z) > abs(v.z): u, v = v, u
    for s in (1, -1):
        for t0, t1 in ((0, .5), (.5, 1)):
            cyl(a+d*(L*t0)+u*s*r*(.95 if t0 == 0 else .7), a+d*(L*t1)+u*s*r*(.7 if t1 == .5 else .95), r*.24, r*.24, mat, 3, False, False)
    for t in (.18, .82): cyl(a+d*L*t-u*r*.85, a+d*L*t+u*r*.85, r*.16, r*.16, mat, 3, False, False)
    cyl(a+d*L*.12, a+d*L*.56, r*.38, r*.38, 'fer_noir', 8)
    cyl(a+d*L*.56, a+d*L*.94, r*.18, r*.18, 'acier_poli', 6, False, False)
    cyl(a+d*L*.54, a+d*L*.59, r*.46, r*.46, 'laiton', 6, False, True)
    fil([a+d*L*.15+v*r*.34, a+v*r*.2], .55, piston)
def segment(plein, a, b, r0, r1, mat):
    if plein: coque(a, b, r0, r1, mat)
    else: cadre(a, b, (r0+r1)/2, mat)
def coupe(p, d, n=2, mat='fer_noir'):
    """flexibles coupés, sertis d'un fil, noués vers le bas"""
    p = V3(p); d = V3(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
    for k in range(n):
        o = p+u*((k-(n-1)/2)*2.8)+v*U(-1.5, 1.5); m = o+d*U(4.5, 6.5)+V3((0, 0, U(-1, 1))); e = m+d*U(2, 4)+V3((0, U(-1.5, 1.5), -U(3, 6)))
        e.z = max(e.z, 1.2); fil([o, m, e] if k == 0 else [o, e], 1.1, mat, 3); cyl(e, e+(e-m).normalized()*1.4, 1.4, 1.4, 'laiton', 5, False, True)
def main(p, d, up, mat, long_=7.0, doigts=4, pli=.55, bout='acier'):
    """paume plate et doigts à deux phalanges qui retombent"""
    p = V3(p); d = V3(d).normalized(); up = V3(up); up = (up-d*up.dot(d)).normalized(); s = d.cross(up)
    M = base3(p+d*4.2, d, up); bloc(M, (8.4, 10.5, 3.8), mat, 0)
    cyl(p-d*1.6, p+d*.6, 3.4, 3.4, 'bronze', 7, True, False)
    for k in range(doigts):
        y = (k-(doigts-1)/2)*(10.4/doigts); o = p+d*8.2+s*y
        a = pli*U(.75, 1.2); e1 = o+(d*math.cos(a)-up*math.sin(a))*long_*.62
        e2 = e1+(d*math.cos(2.1*a)-up*math.sin(2.1*a))*long_*.52
        cyl(o, e1, 1.7, 1.3, mat, 5, False, False); cyl(e1, e2, 1.3, .8, bout, 4, False, False)
    o = p+d*3+s*(5.6); e1 = o+(d*.7+s*.55-up*.35).normalized()*long_*.6; cyl(o, e1, 1.7, 1.3, mat, 5, False, False); cyl(e1, e1+(d*.9-s*.15-up*.4).normalized()*long_*.5, 1.15, .75, bout, 4, False, False)
    return p+d*8.4-up*3
def pied(p, d, up, mat, genre=0):
    p = V3(p); d = V3(d).normalized(); up = V3(up); up = (up-d*up.dot(d)).normalized(); s = d.cross(up)
    M = base3(p+d*3.6, s, d)                       # Z local : vers la semelle
    if genre == 0:     # semelle longue à deux orteils articulés
        bloc(M, (15, 25, 4.2), mat, .9)
        for y in (-4, 4): bloc(base3(p+d*4+s*y+up*(-14.5), s, d), (6.4, 6, 3.2), 'fonte', 0)
        for x, y in ((-5, -9), (5, 8)): tete(M@V3((x, y, 2.1)), d, 1.2)
    elif genre == 1:   # patin rond de manoeuvre
        cyl(p+d*.5, p+d*4.5, 7.5, 9.6, mat, 10); cyl(p+d*4.5, p+d*6, 9.6, 9.2, 'fer_noir', 10)
        for k in range(4): tete(p+d*6+(s*math.cos(k*1.571)+up*math.sin(k*1.571))*6.4, d, 1.1)
    else:              # griffe à trois doigts
        cyl(p, p+d*3.5, 6, 5, mat, 9)
        for k in range(3):
            a = k*2.09+.5; r_ = s*math.cos(a)+up*math.sin(a); e = p+d*5+r_*8.5; cyl(p+d*2.5+r_*3, e, 1.9, 1.5, mat, 6); cyl(e, e+d*4+r_*1.2, 1.5, .2, 'acier', 6)

# ---------------------------------------------------------------- étiquettes de la Fonderie : fer-blanc, fil, numéro frappé
def _arc(g=True): return [(1.75,6),(1,6),(0,5),(0,1),(1,0),(1.75,0)] if g else [(2.25,6),(3,6),(4,5),(4,1),(3,0),(2.25,0)]
G = {
 'A': [[(0,0),(1.7,6)], [(2.3,6),(4,0)], [(1,2),(3,2)]], 'C': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1)]],
 'D': [[(0,0),(0,6),(2.6,6),(4,4.6),(4,1.4),(2.6,0),(0,0)]], 'E': [[(0,0),(0,6)], [(0,6),(4,6)], [(0,3),(3,3)], [(0,0),(4,0)]],
 'G': [[(4,5),(3,6),(1,6),(0,5),(0,1),(1,0),(3,0),(4,1),(4,3),(2.2,3)]], 'H': [[(0,0),(0,6)], [(4,0),(4,6)], [(0,3),(4,3)]],
 'I': [[(2,0),(2,6)]], 'K': [[(0,0),(0,6)], [(4,6),(0,2.5)], [(1.4,3.6),(4,0)]], 'L': [[(0,6),(0,0),(4,0)]], 'M': [[(0,0),(0,6),(2,3),(4,6),(4,0)]],
 'O': [_arc(), _arc(False)], 'P': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)]], 'R': [[(0,0),(0,6),(3,6),(4,5),(4,3.8),(3,2.8),(0,2.8)], [(2,2.8),(4,0)]],
 'S': [[(4,5),(3,6),(1,6),(0,5),(0,4),(1,3),(3,3),(4,2),(4,1),(3,0),(1,0),(0,1)]], 'T': [[(0,6),(4,6)], [(2,0),(2,6)]],
 'U': [[(0,6),(0,1),(1,0),(3,0),(4,1),(4,6)]], 'V': [[(0,6),(2,0),(4,6)]], 'Y': [[(0,6),(2,3),(4,6)], [(2,3),(2,0)]],
 '0': [_arc(), _arc(False)], '1': [[(.8,4.6),(2.2,6),(2.2,0)]], '2': [[(0,5),(1,6),(3,6),(4,5),(4,4),(0,0),(4,0)]],
 '3': [[(0,6),(3,6),(4,5),(4,4),(3,3),(1.4,3)], [(3,3),(4,2),(4,1),(3,0),(0,0)]], '4': [[(3,0),(3,6),(0,1.8),(4,1.8)]],
 '5': [[(4,6),(0,6),(0,3.4),(3,3.4),(4,2.4),(4,1),(3,0),(0,0)]], '6': [[(3.6,6),(1,4),(0,2),(0,1),(1,0),(3,0),(4,1),(4,2),(3,3),(0,3)]],
 '7': [[(0,6),(4,6),(1.4,0)]], '8': [[(1,6),(3,6),(4,5),(4,4),(3,3),(1,3),(0,4),(0,5),(1,6)], [(1,3),(0,2),(0,1),(1,0),(3,0),(4,1),(4,2),(3,3)]],
 '-': [[(.6,3),(3.4,3)]], ',': [[(1.6,.6),(.9,-1.2)]], '.': [[(1.6,0),(2.3,0)]], '/': [[(0,0),(4,6)]],
}
G['É'] = G['E']+[[(1.4,6.8),(3,8)]]
def trait(M, a, b, e, mat, w):
    a = np.array(a, float); b = np.array(b, float); d = (b-a)/max(1e-6, np.linalg.norm(b-a)); n = np.array((-d[1], d[0]))*e/2; a = a-d*e*.35; b = b+d*e*.35
    verser(mat, [M@V3((p[0], p[1], w)) for p in (a-n, b-n, b+n, a+n)], [[0,1,2,3]])
def pochoir(txt, M, u, v, h, mat='encre', w=.3, gras=.14):
    k = h/6.; av = [2.2 if c == ' ' else (2.6 if c in 'I1,.' else 4.) for c in txt]; x = u-(sum(av)*k+1.5*k*(len(txt)-1))/2
    for c, a in zip(txt, av):
        for l in G.get(c, []):
            for p, q in zip(l, l[1:]): trait(M, (x+a*k/2+(p[0]-2)*k, v+(p[1]-3)*k), (x+a*k/2+(q[0]-2)*k, v+(q[1]-3)*k), h*gras, mat, w)
        x += (a+1.5)*k
def etiquette(accroche, p, txt, incl=0.0, n=(0, -1, .35), barre_=None):
    """p : centre de l'étiquette ; fil noué à accroche"""
    n = V3(n).normalized(); u = V3((math.cos(incl), 0, math.sin(incl))); u = (u-n*u.dot(n)).normalized(); v = n.cross(u)
    M = Matrix((u, v, n)).transposed().to_4x4(); M.translation = V3(p)
    w, h = 16.0, 8.4
    Q = [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2+2.4, h/2), (-w/2, h/2-2.4)]
    V = [M@V3((x, y, .15)) for x, y in Q]+[M@V3((x, y, -.15)) for x, y in Q]
    verser('fer_blanc', V, [list(range(5)), [9,8,7,6,5]]+[[i+5, (i+1) % 5+5, (i+1) % 5, i] for i in range(5)])
    pochoir(txt, M, 0.6, -.5 if not barre_ else -1.9, 3.8 if len(txt) < 8 else 3.0, 'encre', .22, .17)
    if barre_:     # l'ancien matricule est barré, le nouveau gravé au-dessus
        pochoir(barre_, M, .6, 2.1, 2.3, 'encre', .22, .16); trait(M, (-5, 1.6), (6, 2.9), .55, 'encre_rouge', .17)
    o = M@V3((-w/2+1.4, h/2-1.4, .2)); tete(o, n, .75, 'laiton')
    a = V3(accroche); fil([o, (o+a)/2+V3((0, -1.2, 1.4)), a], .3, 'acier', 3)

# ---------------------------------------------------------------- le traîneau : patins, plancher de tôle, rebords, ridelles
def boite_(c, d, mat, b=0): bloc(T(c), d, mat, b)
for y in (-52, 56):
    boite_((0, y, 2.6), (170, 9, 5.2), 'fer_noir', .9)
    for s in (1, -1): cyl((s*85, y, 2.6), (s*94, y, 6.5), 3.2, 2.6, 'fer_noir', 8)      # nez relevés, pour le traîner
boite_((0, 2, 7.6), (178, 134, 4.8), 'tole', .5)
for x in (-44, 44): boite_((x, 2, 10.2), (1.6, 132, .7), 'tole_rouillee', 0)            # joints des feuilles
def rebord(x0, x1, y, h, mat):
    boite_(((x0+x1)/2, y, 10+h/2), (x1-x0, 2.2, h), mat, .5); cyl((x0, y, 10+h), (x1, y, 10+h), 1.7, 1.7, 'fer_noir', 7)
rebord(-89, 89, -64, 8, 'tole_rouillee')
rebord(-89, 6, 68, 24, 'tole'); rebord(6, 89, 68, 22, 'tole_rouillee')
for s in (1, -1): boite_((s*88, 44, 17), (2.2, 48, 14), 'tole_rouillee', .5)
for x in np.linspace(-72, 72, 4): tete((x, -65.2, 14), (0, -1, 0), 1.2)
for x, y, h in ((-88, 68, 108), (6, 69.5, 108), (88, 68, 96), (-88, -63, 30), (88, -63, 24)):   # ridelles à pointe
    boite_((x, y, 10+(h-10)/2), (6, 6, h-10), 'fer_noir', .8); cyl((x, y, h), (x, y, h+2), 4.2, 1.6, 'fonte', 8)
for x in (-88, 88):
    for y in (-52,): tete((x*1.012, y, 7.6), (np.sign(x), 0, 0), 1.6, 'bronze')
# ---------------------------------------------------------------- lèchefrite sous l'avant : l'huile des poignets coupés
boite_((-22, -72.5, .6), (66, 16, 1.2), 'zinc', 0)
for c, d in (((-22, -80, 2.2), (66, 1.2, 3.6)), ((-55, -72.5, 2.2), (1.2, 16, 3.6)), ((11, -72.5, 2.2), (1.2, 16, 3.6))): boite_(c, d, 'zinc', 0)
for x in (-48, 4): boite_((x, -65.3, 6.8), (4, 1.6, 8.4), 'zinc')
def flaque(cx, cy, rx, ry, z, mat='bitume', n=11):
    V = [(cx+math.cos(a)*rx*U(.7, 1.1), cy+math.sin(a)*ry*U(.7, 1.1), z) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    verser(mat, V, [list(range(n))])
flaque(-30, -73, 17, 4.8, 1.05); flaque(0, -74.5, 8, 3.6, 1.07)

# ---------------------------------------------------------------- les jambes : couchées en travers, semelles alignées à gauche
def jambe(y, z, mats, genre, gp, num, mat_pied, x_pied=-84, hanche=66, genou=None, num_barre=None):
    P = V3((x_pied, y, z)); K = V3((-14+U(-5, 5), y+U(-3, 3), z+1.5)); H = V3((hanche, y+U(-4, 4), z))
    if genou: K = V3(genou)
    A = P+V3((9, 0, 0))
    segment(genre[0], A, K, 6.0, 8.2, mats[0])
    segment(genre[1], K, H, 8.6, 10.4, mats[1])
    joint(A, (0, 1, 0), 5.2, 10); joint(K, (0, 1, 0), 8.6, 15.5, 'laiton' if genre[0] else 'bronze'); joint(H, (0, 1, 0), 8.0, 12)
    cyl(A, P, 3.6, 3.6, 'fer_noir', 8)
    pied(P, (-1, 0, 0), (0, -1, .15), mat_pied, gp)
    coupe(H+V3((5, 0, 1)), (1, U(-.3, .3), .25), 2)
    return A, K, H
Z1 = 18.6
jambe(-45, Z1, ('tole', 'peinture_bleue'), (True, True), 0, '', 'fer_noir', x_pied=-92, hanche=60)
jambe(-20, Z1+.6, ('laiton_mat', 'laiton_mat'), (False, True), 1, '', 'bronze', x_pied=-92)
jambe(31, Z1+.4, ('fer_noir', 'tole_rouillee'), (False, True), 2, '', 'fer_noir', x_pied=-91)
jambe(54, Z1, ('cuivre', 'fonte'), (True, True), 1, '', 'fonte', x_pied=-92, hanche=60)
# chaque semelle porte son étiquette, pendue à la cheville
for i, (y, t) in enumerate(((-45, '7-0388'), (-20, '5-1204'), (31, '7-2210'))):
    etiquette((-80, y-5, 24), (-78+i*4 if i == 0 else -69+i*4, -56 if i == 0 else y-13, 24.5 if i == 0 else 31+i), t, U(-.14, .14), (-.25, -.7, .65))

# ---------------------------------------------------------------- les bras : croisés par-dessus, mains pendantes sur le rebord avant
def bras(x0, x1, mats, genre, mat_main, doigts=4, pli=.5, lg=7.5, z=34.5, ye=40, main_z=9.0):
    S = V3((x0, ye, z+1.5)); E = V3((x1, -24+U(-4, 4), z)); W = V3((x1+U(-4, 4), -66, z-3))
    segment(genre[0], S, E, 7.4, 6.2, mats[0])
    segment(genre[1], E, E.lerp(W, .97), 6.2, 4.6, mats[1])
    ax = (1, (x0-x1)/(ye+24), 0)
    joint(S, ax, 7.6, 11); joint(E, ax, 6.2, 11.5, 'laiton' if genre[1] else 'bronze'); joint(W, (1, 0, 0), 3.6, 7.5)
    P = V3((W.x+U(-2, 2), -73, main_z+10))
    cyl(W, P, 2.2, 2.2, 'fer_noir', 7)
    fin = main(P, (U(-.12, .12), -.22, -1), (0, -1, .15), mat_main, lg, doigts, pli)
    fil([E+V3((3.5, 0, 6)), W+V3((3, 0, 3))], .8, 'fer_noir', 5)
    coupe(S+V3((0, 5, 1)), (U(-.2, .2), 1, .5), 1)
    return S, E, W, P, fin
b1 = bras(-44, -59, ('peinture_creme', 'peinture_creme'), (True, True), 'email_blanc', 4, .42, 7.6, z=34)
b2 = bras(-12, -30, ('laiton_mat', 'laiton'), (True, False), 'laiton_mat', 3, .8, 8.0, z=35.5, main_z=8)
b3 = bras(22, 0, ('peinture_rouge', 'fer_noir'), (True, False), 'fer_noir', 3, .35, 10.0, z=34)
b4 = bras(-28, 30, ('tole', 'tole'), (False, True), 'bronze', 3, .5, 8.6, z=45.5, main_z=11)
for b, t, dx in ((b1, '7-0951', -4), (b2, '6-4417', 3), (b4, '5-0071', 6)):
    W = b[2]; etiquette((W.x, W.y-2.5, W.z+2), (W.x+dx+8, -77, 24.0 if b is not b2 else 29), t, U(-.2, .2), (0, -1, .2), barre_='5-1833' if b is b2 else None)

# poignet de b3 ouvert : son réducteur, module 4 mm, 12 et 14 dents en prise ; il ne tournera plus
def pignon(M, z, ep, mat, a0, m=.4):
    r = m*z/2; pts = []
    for k in range(z):
        t = a0+k*2*math.pi/z
        for dt, rr in ((-.3, r-1.2*m), (-.13, r+m), (.13, r+m), (.3, r-1.2*m)): pts.append((rr*math.cos(t+dt*2*math.pi/z), rr*math.sin(t+dt*2*math.pi/z)))
    n = len(pts); V = [M@V3((x, y, h)) for h in (0, ep) for x, y in pts]+[M@V3((0, 0, 0)), M@V3((0, 0, ep))]
    verser(mat, V, [[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]+[[2*n, (i+1) % n, i] for i in range(n)]+[[2*n+1, n+i, n+(i+1) % n] for i in range(n)])
    cyl(M@V3((0, 0, -3.5)), M@V3((0, 0, ep+1.2)), .75, .75, 'acier_poli', 6, False, True)
A = repere((b3[1].x*.45+b3[2].x*.55, -42, 40.4), (-.15, -.3, 1)); an = .7
B_ = A@T((.4*13*math.cos(an), .4*13*math.sin(an), 0))
pignon(A, 12, 1.8, 'acier', an); pignon(B_, 14, 1.5, 'laiton', an+math.pi+math.pi/14)
bloc(A@T((2, 1.5, -2.2)), (13, 10, 1.4), 'fer_noir')
cyl(A@V3((2, 1.5, -2.4)), b3[1].lerp(b3[2], .48)+V3((0, 0, 2)), 1.7, 1.7, 'fer_noir', 6, False, False)
for x, y in ((7, 5),): tete(A@V3((x, y, -1.5)), (-.15, -.3, 1), 1.0, 'laiton')

# la main d'émail tient encore la clé de son barillet
k = b1[4]+V3((0, -.5, -.6))
cyl(k+V3((-6, 0, 0)), k+V3((6, 0, 0)), .9, .9, 'laiton', 8)
for s in (1, -1):
    c = k+V3((s*7.8, 0, 0)); fil([c+V3((2*math.cos(a)*.9, 0, 2.6*math.sin(a))) for a in np.linspace(0, 2*math.pi, 9)], .6, 'laiton', 5)
cyl(k, k+V3((.6, -.4, -5.5)), .75, .75, 'laiton', 6); bloc(T(k+V3((1.5, -.4, -5.4))), (2.6, .8, 1.7), 'laiton', 0)
# au poignet de laiton, un cerclage riveté par un proche : une heure, gravée au dos d'un avis
W = b2[2]; cyl(W+V3((0, -1, 0)), W+V3((0, 1.8, 0)), 5.6, 5.6, 'cuivre', 12)
M = base3(W+V3((0, -1.15, 0)), (1, 0, 0), (0, -1, 0)); pochoir('5 H', M, 0, .2, 3.0, 'encre', .3, .2)

# ---------------------------------------------------------------- la toile : les derniers arrivés, couverts jusqu'au poignet
def toile():
    nu, nv = 8, 10; xs = np.linspace(33, 94, nu); ys = np.linspace(-68.5, 55, nv); V = []
    def h(x, y):
        hx = math.exp(-((x-60)/26.)**4); hy = math.exp(-((y-8)/46.)**6)
        z = 27+25*hx*hy+5.5*math.exp(-((x-52)/10.)**2-((y-18)/17.)**2)+4.5*math.exp(-((x-68)/9.)**2-((y+22)/13.)**2)
        z += 1.5*math.sin(x*.42+y*.11)*hx+1.2*math.sin(y*.33-x*.14)
        if y < -55: z = z-(z-17)*min(1, (-55-y)/9.)      # retombe sur le rebord
        if x > 80: z = z-(z-13)*min(1, (x-80)/13.)
        if x < 41: z = max(z-(41-x)*1.0, 30 if y > -45 else 18)
        return z
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            yy = y+(U(-1, 1) if 0 < j < nv-1 else 0); xx = x+(2.4*math.sin(y*.21) if i in (0, nu-1) else 0)
            V.append((min(96, xx), yy, h(x, y)-(3 if j == 0 and i % 2 == 1 else 0)))
    F = [[j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]
    verser('toile', V, F)
    bord = [V[i] for i in range(nu)]
    fil([V3(p)+V3((0, -.3, .2)) for p in bord[::2]+bord[-1:]], .75, 'toile', 3)
    for i in (1, 3, 6): tete(V3(V[nu*2+i])+V3((0, 0, .5)), (0, -.3, 1), 1.3, 'laiton')       # plombs de saisie cousus
    return V, h
_, haut_toile = toile()
# une main dépasse de la toile, paume vers le haut
cyl((50, -47, 33), (48, -62, 34), 4.0, 3.2, 'peinture_bleue', 8)
joint((48, -63, 34), (1, -.1, 0), 3.4, 6.5)
main((47.6, -65, 33.5), (-.08, -1, -.35), (0, .3, -1), 'tole', 7.4, 4, .5)
etiquette((51, -62, 36), (65, -68, 29), '7-0417', -.12, (.1, -1, .3))

# un bras resté droit sous la toile, main ouverte : raidi avant qu'on ait retiré sa batterie
E_ = V3((50, 26, 66)); W = V3((46, 20, 90))
coque((55, 30, 42), E_, 6.4, 5.2, 'tole'); joint(E_, (1, -.2, 0), 5.6, 10, 'laiton')
cadre(E_, W, 4.6, 'bronze'); joint(W, (1, 0, 0), 3.4, 7)
main(W+V3((-.3, -.4, 1.5)), (-.12, -.12, 1), (0, 1, 0), 'laiton_mat', 7.6, 4, .22)

# ---------------------------------------------------------------- les calottes : en rang, toutes tournées vers la rue
def dome(C, n, R, mat, seg_=8):
    M = repere(C, n)
    prof = [(R*1.08, -.2), (R*.9, R*.36), (R*.7, R*.62), (R*.4, R*.77), (0, R*.83)]
    V = []; F = []
    for r, z in prof[:-1]: V += [M@V3((r*math.cos(a), r*math.sin(a), z)) for a in np.linspace(0, 2*math.pi, seg_, endpoint=False)]
    V.append(M@V3((0, 0, prof[-1][1])))
    for k in range(len(prof)-2): F += [[k*seg_+i, k*seg_+(i+1) % seg_, (k+1)*seg_+(i+1) % seg_, (k+1)*seg_+i] for i in range(seg_)]
    top = (len(prof)-2)*seg_; F += [[top+i, top+(i+1) % seg_, len(V)-1] for i in range(seg_)]
    F.append(list(range(seg_))[::-1]); verser(mat, V, F)
    for k in (0, 2): tete(M@V3((R*1.02*math.cos(k*1.2-2.8), R*1.02*math.sin(k*1.2-2.8), 2.1)), M.to_3x3()@UZ, .9, 'laiton_mat')
    return M
def face(C, n, R, genre):
    """le devant : repère sur le flanc qui regarde −Y"""
    q = V3(C)+V3((0, -R*.86, R*.34)); f = V3((0, -1, .38)).normalized(); M = base3(q, (1, 0, 0), f)
    if genre == 'fente':
        bloc(M@T((0, 0, .4)), (R*1.15, 4.4, 1.6), 'fer_noir', .5); bloc(M@T((0, 0, 1.3)), (R*.9, 1.5, .5), 'trou', 0)
    elif genre == 'oeil':
        cyl(M@V3((0, .5, -1)), M@V3((0, .5, 2.6)), 4.6, 4.2, 'laiton', 10); cyl(M@V3((0, .5, 2.6)), M@V3((0, .5, 3.1)), 3.0, 2.4, 'verre_ambre', 10, False, True)
    elif genre == 'deux':
        for s in (1, -1): cyl(M@V3((s*4.4, .5, -1)), M@V3((s*4.4, .5, 1.8)), 2.8, 2.6, 'fer_noir', 8); cyl(M@V3((s*4.4, .5, 1.8)), M@V3((s*4.4, .5, 2.2)), 1.8, 1.5, 'trou', 8)
    else:
        bloc(M@T((0, 0, .4)), (R*1.1, 7.0, 1.6), 'tole', .5)
        for k in range(5): bloc(M@T((-R*.4+k*R*.2, 0, 1.3)), (1.1, 5, .4), 'trou', 0)
    return M
CAL = ((-64, 42, 53, 14.5, 'laiton', 'fente'), (-32, 44, 54, 13.0, 'email_blanc', 'oeil'), (-1, 40, 55, 15.5, 'fer_noir', 'grille'), (30, 45, 53, 13.0, 'cuivre', 'deux'))
for i, (x, y, z, R, mat, g) in enumerate(CAL):
    z -= 6; dome((x, y, z), (U(-.07, .07), -.1, 1), R, mat); face((x, y, z), None, R, g)
    cyl((x, y, 37), (x, y, z), R*.55, R*.7, 'fer_noir', 8)                          # le col, posé sur les épaules
for x, t in ((-64, '7-0388'),):
    etiquette((x+6, 29, 52), (x+10, 19, 49.5), t, U(-.18, .18), (0, -.6, .8))
# le bouton de tempe d'une calotte, usé clair par le pouce ; la fêlure d'une autre, agrafée
cyl((-49.5, 42, 52), (-46.5, 42, 52.4), 2.4, 2.2, 'acier_poli', 8)
pts = [V3((-35, 33.6, 59.3)), V3((-31.5, 35.4, 60.8)), V3((-33, 38.6, 63)), V3((-29.5, 41.5, 64.2))]
fil(pts, .28, 'encre', 3)
for p, q in zip(pts, pts[1:]):
    m = (p+q)/2+V3((0, -.4, .5)); fil([m+V3((-2, 0, -.5)), m+V3((2, .3, .1))], .4, 'laiton_mat', 4)

# ---------------------------------------------------------------- une jambe debout, trop longue pour le rang, contre la ridelle
P = V3((77, 49, 17.8)); K = V3((79, 55, 55)); H = V3((77.5, 56, 91))
cyl((77, 48, 10), (77, 48, 14), 9.8, 8.4, 'fer_noir', 10); joint(P, (1, 0, 0), 9.4, 14, 'bronze')
coque(P, K, 9.4, 7.6, 'peinture_creme'); cadre(K, H, 6.4, 'laiton')
joint(K, (1, 0, 0), 7.8, 14, 'laiton'); joint(H, (1, 0, 0), 4.8, 9.5)
pied(H, (0, -.62, .78), (0, -.78, -.62), 'fer_noir', 0)
coupe(P+V3((-7, -3, 0)), (-.7, -.6, .2), 2)
fil([(70, 62, 72), (78, 49.0, 73), (90, 62, 72), (90, 71.5, 72)], .7, 'acier', 4)        # elle est attachée
etiquette((82, 49, 72), (78, 43.5, 66), '7-0562', .1, (0, -1, .1))

# ---------------------------------------------------------------- le panneau de la Fonderie, entre les deux ridelles
S_ = base3((-41, 67.0, 87), (1, 0, -.012), (0, -1, 0))
bloc(S_@T((0, 0, -.9)), (92, 29, 1.8), 'email_blanc', .5)
for u in (-43, 43):
    for v in (-11.5, 11.5): tete(S_@V3((u, v, 0)), (0, -1, 0), 1.6, 'laiton_mat')
pochoir('REPRISE', S_, 0, 5.4, 11.0, 'encre', .03, .17)
pochoir('0,6 TH LE KG', S_, 0, -7.8, 7.0, 'encre_rouge', .03, .17)
verser('encre_rouge', [S_@V3((-18.5, -7.8, .3)), S_@V3((-17.5, -7.8, .3)), S_@V3((-18, -7.8, -.4))], [[0, 1, 2]])     # l'encre a mordu l'émail
# émail sauté au coin, là où les crochets tapent
for q in ([(38, 14.5), (46, 14.5), (46, 8), (42.5, 11)], [(-46, -14.5), (-40, -14.5), (-46, -10)]):
    verser('tole_rouillee', [S_@V3((u, v, .1)) for u, v in q], [list(range(len(q)))])
# le compte des arrivées : traits à la craie de métal sur la ridelle grise
F_ = base3((48, 66.7, 22), (1, 0, 0), (0, -1, 0))
for g in range(3):
    for i in range(4 if g < 2 else 2): trait(F_, (-30+g*11+i*1.8, 1.5), (-29.4+g*11+i*1.8, 8.5), .5, 'email_blanc', .2)
    if g < 2: trait(F_, (-31.5+g*11, 3), (-23+g*11, 7), .5, 'email_blanc', .25)

for mat, (V, F, _) in LOTS.items():
    maillage('Lot_'+mat, V, F, mat, lisse=42.)
vapeur((-30, -72, 14), (0, 0, -1), .15, .02, .4, genre='goutte', rythme=.25)
ancre('interaction', (0, -82, 30), (0, -1, 0), action='lire les étiquettes')
ancre('poste', (-60, -100, 0), (.2, 1, 0), metier='huissier')
collision(boite_col((0, 2, 25), (184, 138, 50)), seul=True)
exporter(dict(titre='Tas de membres', resume='Membres de rebut étiquetés, rangés sur un traîneau de tôle en attente de refonte'), taille=(200, 160, 110))
