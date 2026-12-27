"""Artère de 600 (ENE-VAP-ART), tronçon répétable de 12 m, axe X, axe du tube à z = 540. -Y : trottoir ; +Y : chaussée et passerelle de visite.
L'effort : tube -> patin à galets du chevalet A (x = -300, rivé, fixe) et -> selle articulée du chevalet pendulaire B (x = 300, fonte, bielle à deux axes de bronze) -> semelles.
La dilatation : le tube roule sur A et fait pencher B ; l'index du pied de B montre la chaleur du tronçon.
L'eau : fond du tube -> pot de purge -> robinet d'isolement -> purgeur à cloche -> compteur à auget (les kilos perdus par le tronçon, répartis sur les livrets) -> robinet d'essai -> retour de condensat sous le trottoir.
La pression : selle de piquage au sommet -> robinet -> siphon de cuivre -> cadran de 300 au chevalet B.
Raccord : aux deux bouts tôle de rayon 41, passerelle (dessus z = 436, y de 46 à 100), longerons, lisses et plinthe coupés net à x = -600 et 600."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('artere_600', 'structure')
cos, sin, pi, rad = math.cos, math.sin, math.pi, math.radians
H = 540.; X0, X1 = -600., 600.; XA, XB = -300., 300.; ZD = 436.; YP0, YP1 = 46., 100.
alea = np.random.default_rng(600)
def pol(x, t, r): return V3((x, -r*sin(rad(t)), H+r*cos(rad(t))))          # t en degrés : 0 dessus, 90 trottoir, 180 dessous, 270 chaussée
def ntube(t): return V3((0, -sin(rad(t)), cos(rad(t))))
def peau(L, x0, x1, t0, t1, fr, mat, nx=3, nt=20):                         # nappe enroulée sur le tube, fr(x, t) = rayon
    X = np.linspace(x0, x1, nx+1); T = np.linspace(t0, t1, nt+1); V = []; U = []
    for x in X:
        for t in T: r, dt = (fr(x, t), 0) if not isinstance(fr(x, t), tuple) else fr(x, t); V.append(tuple(pol(x, t+dt, r))); U.append((x*.01, rad(t)*.41))
    m = nt+1; L.add(mat, V, [(i*m+j, i*m+j+1, i*m+m+j+1, i*m+m+j) for i in range(nx) for j in range(nt)][::1], U)
def anneau(L, x, w, r0, r1, mat, n=26): L.rev([(r0, -w/2), (r1, -w/2), (r1, w/2), (r0, w/2)], (x, 0, H), UX, mat, n, False)
def bout4(L, p, n, r, mat='acier'): L.boite(-r*.92, r*.92, -r*.92, r*.92, -.3, r*1.15, mat, '-z', repere(p, n, (p[0]*7+p[2]*13) % 1.5))   # tête carrée, dix triangles
def nu(o): o.data.bevel_depth = 0; return o                               # tôle sans chanfrein : la moitié des triangles
def roulette(p, n, r, mat, bras=4, tige=0., L=None):                       # volant léger : jante, bras plats, moyeu
    F = repere(p, n); Q = Lot('Volant', F); Q.tube([(r*cos(a), r*sin(a), 0) for a in np.arange(12)*2*pi/12], r*.095, mat, 4, True); Q.rev([(r*.2, -r*.16), (r*.24, 0), (r*.2, r*.16)], (0, 0, 0), UZ, mat, 6); [Q.boite(r*.12, r*.97, -r*.055, r*.055, -r*.04, r*.04, mat, '-x+x', Matrix.Rotation(k*2*pi/bras+.3, 4, 'Z')) for k in range(bras)]
    if tige: Q.cyl((0, 0, -tige), (0, 0, r*.1), r*.08+.25, 'acier_poli', 6)
    Q.rev([(r*.09+.2, 0), (r*.09+.2, r*.24)], (0, 0, 0), UZ, 'acier', 4); Q.fin()
def romain(x, t):                                                          # III au pochoir, d'une bague de secteur
    T = base3(pol(x, t, 42.75), UX if t == 90 else -UX, ntube(t)); Q = Lot('Romain', T)
    for q in (-4, 0, 4): Q.boite(q-1.05, q+1.05, -5.4, 5.4, -.7, .3, 'encre', '-z')
    for v in (-5.8, 5.8): Q.boite(-6, 6, v-.5, v+.5, -.9, .3, 'encre', '-z')
    Q.fin()
YZ = lambda x: base3((x, 0, 0), UY, UX)                                    # plan vertical en travers : X local = y, Y local = z

# ================= 1. LE TUBE : viroles de tôle à recouvrement, frettes, sections refaites
L = Lot('Calorifuge')
NU0, NU1 = -208., -132.; LA0, LA1 = 12., 116.                              # bride nue, laine à l'air
feuilles = [(-600,-492,('tole',.45)), (-492,-384,('zinc',.4)), (-384,-296,('tole',.5)), (-296,NU0,('tole_rouillee',.3)), (NU1,LA0,('tole',.35)), (LA1,212,('fer_blanc',.45)), (212,320,('tole',.5)), (320,404,('peinture_creme',.6)), (404,508,('tole',.4)), (508,600,('zinc',.45))]
for k, (a, b, m) in enumerate(feuilles):
    g = float(k*3.7); bord = lambda x: min(1, (x-X0)/30, (X1-x)/30)
    def fr(x, t, a=a, b=b, g=g):
        s = (x-a)/(b-a); w = max(0, bord(x)); p = np.array([[x*.02, sin(rad(t))*1.3+g, cos(rad(t))*1.3]])
        r = 41.+w*(.9*s-.1)+w*sin(pi*min(max(s, 0), 1))*1.3*(float(fbm(p*1.6, 3, 2).ravel()[0])-.45)
        return r if x > X0+.1 and x < X1-.1 else 41.
    peau(L, a, b, 0, 360, fr, m)
    if b < X1 and b not in (NU0, LA0): L.rev([(41.95, 0), (40.3, .05)], (b, 0, H), UX, m, 20, False)    # chant du recouvrement
    tj = (62, 128, 100, 74, 118, 66, 124, 96, 58, 112)[k]                  # couture en long, jamais en bas (l'eau y stagne)
    T = base3(pol((a+b)/2, tj, 41.3), UX, ntube(tj)); l = (b-a)/2-1.5; L.boite(-l, l, -1.9, 1.9, -.6, .75, m, '-z', T)
    L.couture(T@V3((-l+4, 0, .75)), T@V3((l-4, 0, .75)), 24, .9, 'acier', ntube(tj), True)
frettes = [-566,-492,-438,-384,-342,-222,-118,-52,13.5,114.5,212,262,404,508,560]
for i, x in enumerate(frettes):
    L.rev([(40.8, -2), (42.7, -1.2), (42.7, 1.2), (40.8, 2)] if i % 3 == 0 else [(40.8, -2.1), (43.2, 0), (40.8, 2.1)], (x, 0, H), UX, ('fer_noir', .45) if i % 5 != 3 else ('tole_rouillee', .3), 20 if i % 3 == 0 else 18, False); t = 205 if i % 4 else 150    # serrage : deux pattes et un boulon
    for q in (-1, 1): L.boite(-1.8, 1.8, -.5, .5, -1.8, 3.4, 'fer_noir', '-z', base3(pol(x, t+q*3.4, 43.4), UX, ntube(t+q*3.4)))
    L.boite(-.75, .75, -4.8, 4.8, -.75, .75, 'acier', '-z', base3(pol(x, t, 45.2), UX, ntube(t)))
for a, b, t0, t1, m, g in ((-548,-502,60,150,'tole_rouillee',0), (-105,-70,150,228,('fer_blanc',.3),1), (150,205,20,84,'tole_rouillee',2), (420,476,95,190,('cuivre',.5),3), (536,572,215,300,'tole_rouillee',4)):   # rapiéçages boulonnés
    peau(L, a, b, t0, t1, lambda x, t: 42.35, m, 1, 8)
    for t in (t0, t1):
        T = base3(pol((a+b)/2, t, 41.5), UX, ntube(t)); L.boite(-(b-a)/2, (b-a)/2, -.35, .35, -1, .9, m, '-z', T)
        for q in (.16, .84): bout4(L, pol(a+(b-a)*q, t+(6 if t == t0 else -6), 42.4), ntube(t), .95)
    for q in (.5,): [bout4(L, pol(x, t0+(t1-t0)*q, 42.4), ntube(t0+(t1-t0)*q), .95) for x in (a+4, b-4)]
L.fin()

# ---- bride nue : les couronnes ne sont jamais calorifugées
L = Lot('Bride_nue'); XF = (NU0+NU1)/2
L.rev([(31, 0), (31, NU1-NU0+8)], (NU0-4, 0, H), UX, ('fer_noir', .55), 24, False)
for x, s in ((NU0, 1), (NU1, -1)): L.rev([(41.3, -1), (41.3, 1.4), (30.8, 7)], (x, 0, H), UX*s, ('zinc', .5), 22, False); [L.rivets([pol(x+s*q, t+o, 31)], ntube(t+o), 1.35, ('fer_noir', .4), True) for q, o in ((12, 0), (18, 10)) for t in range(40, 320, 20)]
[L.rev([(30.8, .3+7.8), (32.8, .3+7), (33.2, 5.2), (39, 5.2), (39, .3), (36, .3)][::-1], (XF, 0, H), UX*q, ('acier', .5), 26, False) for q in (-1, 1)]; L.rev([(39.25, -.32), (39.25, .32)], (XF, 0, H), UX, 'cuivre', 26, False)
for t in range(0, 360, 15):
    for s in (-1, 1): bout4(L, pol(XF+s*5.2, t+4, 36), UX*s, 1.75, 'acier')
for t in (118, 196):                                                       # joint soufflé : étriers à vis de fortune
    n = ntube(t); T = base3(pol(XF, t, 40.6), UX, n); L.boite(-10, 10, -2.2, 2.2, 0, 3.4, 'tole_rouillee', T=T); L.boite(-10, -7, -2.2, 2.2, -8, .5, 'tole_rouillee', T=T); L.boite(7, 10, -2.2, 2.2, -8, .5, 'tole_rouillee', T=T); L.cyl(T@V3((5.5, 0, -5.4)), T@V3((16, 0, -5.4)), 1.2, 'acier_poli', 6); L.cyl(T@V3((15, 0, -9.6)), T@V3((15, 0, -1.2)), .7, 'acier', 5)
peau(L, XF-6, XF+6, 128, 186, lambda x, t: 39.5+1.3*sin(rad((t-128)/58*180)), 'toile', 2, 8)            # filasse d'amiante et mastic
for k, (a, b, f) in enumerate(((96, 172, 16), (110, 205, 23))):                              # fil de cuivre laissé par les araignées tireuses
    A, B = pol(XF+6-k, a, 38), pol(XF-14+9*k, b, 38 if k else 32); L.tube([A.lerp(B, q)-UZ*f*4*q*(1-q)-UY*3*sin(pi*q) for q in np.linspace(0, 1, 9)], .22, 'cuivre', 3)
L.fin()

# ---- laine à l'air : tôle arrachée par des sabots ferrés
L = Lot('Laine')
def rl(x, t):
    p = np.array([[x*.05, sin(rad(t))*3.1, cos(rad(t))*3.1]]); f = float(fbm(p*1.5, 3, 7).ravel()[0]); e = ((x-70)/30)**2+((t-140)/26)**2
    return max(39.2+3.2*(f-.45)-9.6*float(lisse01(1.25, .55, e+(f-.5)*.9)), 30.4)
peau(L, LA0-3, LA1+3, 52, 232, rl, 'laine_laitier', 8, 18)
L.rev([(31, 0), (31, LA1-LA0)], (LA0, 0, H), UX, ('fer_noir', .3), 22, False); [L.rev([(42, 0), (30.8, .2)], (x, 0, H), UX*q, ('tole', .5), 20, False) for x, q in ((LA0+.8, 1), (LA1-1, -1))]; [L.rivets([pol(x, t, 31)], ntube(t), 1.15, ('fer_noir', .3)) for x in (60, 66) for t in range(112, 172, 11)]
def rt(x, t):                                                              # la tôle rabattue s'enroule vers le dehors
    s = (x-LA0)/(LA1-LA0); u = max(0, t-52)/22; return (41.4+9*u*u*(.55+.45*sin(s*5+.6)), -10*u*u)
peau(L, LA0, LA1, -128, 74, rt, ('tole', .3), 4, 20)
for x in (92,): L.tube([pol(x+2*sin(t*.05), t, rl(x, t)+.5) for t in np.linspace(56, 236, 10)], .3, 'fer_noir', 3)             # treillis
for x0, l, t in ((38, 34, 176), (88, 22, 186), (54, 15, 196)):             # lambeaux de laine
    P = pol(x0, t, 39); L.add('laine_laitier', [tuple(P+V3((q*w+1.6*sin(z*.3), q*.8, -z))) for z, w in ((-3, 5.5), (l*.35, 4.6), (l*.7, 3), (l, .8)) for q in (-1, 1)], [(0,1,3,2), (2,3,5,4), (4,5,7,6), (2,3,1,0), (4,5,3,2), (6,7,5,4)])
L.fin()

# ---- bagues de secteur, une tous les 6 m
L = Lot('Bague')
for x in (-460, 158): anneau(L, x, 15, 40.8, 42.9, ('email_blanc', .45), 22)
L.fin()
for x in (-460, 158):
    for t in ((90, 270) if x < 0 else (90,)): romain(x, t)
T = base3(pol(181, 108, 42.4), UX, ntube(108)); L = Lot('Metrage', T); L.boite(-12.5, 12.5, -5.5, 5.5, -1.6, .5, ('laiton_mat', .2), '-z'); L.fin(); panneau('prop_percer', T@V3((0, 0, .56)), ntube(108), 24, T.to_3x3()@UY)      # plaque de métrage : PERCER, REFONTE

# ================= 2. CHEVALET A : fer rivé, fixe, porte aussi la passerelle et l'échelle
L = Lot('Chevalet_A'); F = ('fer_noir', .4); YA = (-39.5, 42.)
def contour_tete():
    c = [(-46.5, 474), (-46.5, 372), (-33, 372)]+[(1.5-34.5*cos(a), 372+74*sin(a)) for a in np.linspace(.12, pi-.12, 10)]+[(36, 372), (49, 372)]+[(49+51*(1-cos(a)), 372+37*sin(a)) for a in np.linspace(.35, pi/2, 5)]+[(100, 423), (49, 423), (49, 474)]; return c[::-1]
for s in (-1, 1): nu(plaque('Flasque_A', [contour_tete()]+[cercle(y, z, r, 8) for y, z, r in ((-32, 450, 8), (1.5, 460, 5.5), (35, 450, 8), (62, 407, 6.5), (80, 412, 4.5))], 1.6, YZ(XA+s*12), 'fer_noir', .3))
L.boite(XA-15, XA+15, -47.5, 50, 472.6, 475.2, F, col=False); L.boite(XA-15, XA+15, 49, 100, 421.4, 423, F); L.boite(XA-12, XA+12, 48, 50, 423, 473, F); L.boite(XA-12, XA+12, -47.4, -45.8, 372, 474, F); L.boite(XA-12, XA+12, 98.4, 100, 409, 423, F)
for s in (-1, 1): L.couture((XA+s*12.9, -42, 470), (XA+s*12.9, 45, 470), 18, 1.25, F, UX*s, True); L.couture((XA+s*12.9, 54, 419), (XA+s*12.9, 97, 419), 17, 1.25, F, UX*s, True)
for k, y in enumerate(YA):
    for s in (-1, 1):
        L.boite(XA+s*11-.7, XA+s*11+.7, y-6.5, y+6.5, 14, 400, F, '-z+z'); [L.boite(min(XA+s*11, XA+s*6), max(XA+s*11, XA+s*6), y+q*6.5-.6, y+q*6.5+.6, 14, 400, F, '-z+z') for q in (-1, 1)]
    Z = np.linspace(62, 366, 10)
    for q in (-1, 1):
        for i in range(9): s = 1 if (i+k) % 2 else -1; L.barreau((XA-s*9, y+q*7.2, Z[i]), (XA+s*9, y+q*7.2, Z[i+1]), 3.6, .8, F, UY, False)
        for z0, z1 in ((16, 60), (205, 222)): L.boite(XA-12, XA+12, y+q*7.4-.5, y+q*7.4+.5, z0, z1, F); L.rivets([(XA+u*9.5, y+q*7.9, z) for u in (-1, 1) for z in (z0+4, z1-4)]+([(XA+u*9.5, y+q*7.9, 38) for u in (-1, 1)] if z1 < 100 else []), UY*q, 1.3, F, True)
    ya, yb = ((-48.5, -24) if k == 0 else (26, 64)); L.boite(XA-29-5*k, XA+29, ya, yb, 0, 9, ('pierre', .5), '-z', col=True); L.boite(XA-24, XA+24, ya+1.5, yb-2.5, 8.5, 12.5, ('fonte', .4))
    for s in (-1, 1): L.prisme([(12, 12), (22, 12), (22, 15), (12, 44)] if s > 0 else [(-12, 12), (-12, 44), (-22, 15), (-22, 12)], 2.4, ('fonte', .4), base3((XA, y+1.2, 0), UX, -UY), True); [bout4(L, (XA+s*18.5, y+q, 12.5), UZ, 1.7) for q in (-5, 5 if k == 0 else 13)]
    L.col(XA-13, XA+13, y-8, y+8, 0, 474)
for z in (246, 262): [L.boite(XA+s*9-.5, XA+s*9+.5, -36, 38, z-2.6, z+2.6, F, '-y+y') for s in (-1, 1)]
for a, b in (((-34, 264), (37, 384)), ((37, 264), (-34, 384))): L.barreau((XA, a[0], a[1]), (XA, b[0], b[1]), 5, 1.2, F, UX)
L.boite(XA-6, XA+6, -5, 8, 315, 333, F); [L.rivets([(XA+s*6, y, z) for y in (-2, 5) for z in (319, 329)], UX*s, 1.1, F, True) for s in (-1, 1)]
L.boite(XA-11.8, XA+11.8, 34.4, 49.8, 40, 58, 'peinture_creme', '-z+z'); L.boite(XA-11.9, XA+11.9, 34.3, 49.9, 76, 94, 'peinture_creme', '-z+z')      # repères de choc pour les convois
# contrefiches de la passerelle et béquille côté amont : la seule pièce de A qui tient la rue en long
for x0, x1 in ((XA-12, -418), (XA+12, -182)): L.barreau((x0, 45.6, 328), (x1, 45.6, 424), 7, 1.2, F, UY); L.barreau((x0, 45.6, 328), (x1, 45.6, 424), 1.2, 6, F, UY); L.boite(x1-9, x1+9, 45, 47.4, 415, 435, F); L.boite(min(x0, x0+(x1-x0)*.16), max(x0, x0+(x1-x0)*.16), 45, 46.2, 316, 350, F); L.rivets([(x1+u, 45, z) for u in (-6, 6) for z in (419, 431)], -UY, 1.1, F, True)
BP, BH = V3((-398, 42, 14)), V3((XA-11, 42, 332)); bd = (BH-BP).normalized(); bn = bd.cross(UY)
for q in (-1, 1): L.barreau(BP+bn*q*6, BH+bn*q*6, 10, 1.2, F, bn, False); L.barreau(BP+bn*q*5+UY*4.4, BH+bn*q*5+UY*4.4, 1.1, 3.4, F, bn, False)
for i in range(9): q = 1 if i % 2 else -1; a, b = BP.lerp(BH, .07+i*.1), BP.lerp(BH, .17+i*.1); [L.barreau(a+bn*q*5.4+UY*y, b-bn*q*5.4+UY*y, 3, .8, F, UY, False) for y in ((-4.6, 4.8) if i % 2 else (-4.6,))]
L.boite(-424, -372, 25, 59, 0, 8, ('pierre', .5), '-z', col=True); L.prisme([(-418, 8), (-378, 8), (-380, 13), (-388, 30), (-401, 26), (-416, 13)], 14, ('fonte', .4), base3((0, 49, 0), UX, -UY), True); [bout4(L, (x, y, 8), UZ, 1.8) for x, y in ((-419, 30), (-419, 54), (-377, 30), (-377, 54))]; L.col(0, 330, -6, 6, -7, 7, base3(BP, bd, UY))
# patin : semelle sous le tube, deux galets de bronze, table de fonte
L.boite(XA-20, XA+20, -30, 30, 475, 478, ('fonte', .3)); L.boite(XA-24, XA+24, -29, 29, 487, 490, ('acier_poli', .3))
for x in (-10, 10): L.rev([(3.2, -31), (3.2, -27.5), (4.5, -27.5), (4.5, 27.5), (3.2, 27.5), (3.2, 31)], (XA+x, 0, 482.5), UY, 'bronze', 8)
for y in (-30.6, 30.6): L.boite(XA-15, XA+15, y-.8, y+.8, 480, 485, 'fer_noir')
for y in (-20, 0, 20): L.boite(XA-20, XA+20, y-1, y+1, 489, 502+y*y*.013, ('fonte', .4))
for x in (-21, 21): L.boite(XA+x-1, XA+x+1, -30, 30, 489, 500, ('fonte', .4)); [L.boite(XA+x-1, XA+x+1, min(s*20, s*33), max(s*20, s*33), 489, 513, ('fonte', .4)) for s in (-1, 1)]
peau(L, XA-24, XA+24, 122, 238, lambda x, t: 43.3, ('fer_noir', .35), 1, 8); [peau(L, x-.6, x+.6, 122, 238, lambda x_, t: 44.6, ('fer_noir', .35), 1, 8) for x in (XA-23, XA+23)]
for x in (XA-15, XA+15): anneau(L, x, 6, 41.4, 43.7, ('fer_noir', .3), 26); [L.boite(x-3, x+3, s*44-2.6, s*44+2.6, 533, 547, 'fer_noir') for s in (-1, 1)]; [bout4(L, (x, s*44, 547), UZ, 1.5) for s in (-1, 1)]
L.fin()

# ================= 3. CHEVALET PENDULAIRE B : deux bielles de fonte en ventre de poisson, axes de bronze en pied et en tête
PEN = Matrix.Translation((XB, 0, 34))@Matrix.Rotation(rad(-1.0), 4, 'Y')@Matrix.Translation((-XB, 0, -34)); XH = (PEN@V3((XB, 0, 482))).x; G = ('fonte', .4); YB = (-35., 38.)
S = Lot('Sabots_B')
for y in YB:
    ya, yb = ((-48.5, -22) if y < 0 else (24, 64)); S.boite(XB-32, XB+32, ya, yb, 0, 9, ('pierre', .5), '-z', col=True); S.boite(XB-26, XB+26, max(y-13, ya+1), y+13, 8.5, 13, G)
    for s in (-1, 1): S.prisme([(-19, 12.5), (19, 12.5), (15, 19), (8.5, 38), (5, 41.5), (-5, 41.5), (-8.5, 38), (-15, 19)], 2.6, G, base3((XB, y+s*8+1.3, 0), UX, -UY), True); S.rev([(4.6, 0), (4.6, 2.4)], (XB, y+s*9.2, 34), UY*s, 'bronze', 7)
    for u in (-21, 21): [bout4(S, (XB+u, y+q, 13), UZ, 1.7) for q in (-8, 8)]
    S.col(XB-11, XB+11, y-10, y+10, 0, 490)
S.fin()
B = Lot('Bielles_B', PEN)
for y in YB:
    B.rev([(5.4, -6.4), (5.4, 6.4)], (XB, y, 34), UY, G, 12); B.rev([(4.4, 37), (4.6, 46), (7, 49), (7, 53), (5.6, 56), (7.4, 130), (8.8, 250), (7.4, 370), (5.6, 440), (7.4, 447), (5, 453), (4.6, 474)], (XB, y, 0), UZ, G, 10, False)
    for a in range(6): t = a*pi/3+pi/6; T = Matrix.Translation((XB, y, 0))@Matrix.Rotation(t, 4, 'Z'); B.boite(5.2, 8.15, -.8, .8, 66, 186, G, '-x', T@Matrix.Rotation(rad(-1.15), 4, 'Y')@Matrix.Translation((.8, 0, 0)))
    for z in (188, 312): B.rev([(8, -3), (10.3, 0), (8, 3)], (XB, y, z), UZ, G, 10, False)
    B.rev([(5.6, -6), (5.6, 6)], (XB, y, 482), UY, G, 12)
[B.cyl((XB, y-9, 34), (XB, y+9, 34), 3, 'bronze', 8) for y in YB]; B.cyl((XB, -46, 482), (XB, 49, 482), 3.2, 'bronze', 10); [B.rev([(4.6, 0), (4.6, 3), (3, 3.6)], (XB, y, 482), UY*s, 'acier', 6) for y, s in ((-44, -1), (47, 1))]
for y0, z0, y1, z1 in ((-31, 190, 34, 310), (34, 190, -31, 310)):          # croix de tirants à lanterne
    a, b = V3((XB+(1.6 if y0 < 0 else -1.6), y0, z0)), V3((XB+(1.6 if y0 < 0 else -1.6), y1, z1)); B.cyl(a, b, 1.1, 'acier', 6, False); d = (b-a).normalized(); c = a.lerp(b, .3); B.cyl(c-d*8, c+d*8, 2.1, ('laiton_mat', .3), 6)
for z in (190, 310): B.cyl((XB, -30, z), (XB, 33, z), 2.2, G, 8, False)
B.fin()
def rot(o): o.matrix_world = PEN@o.matrix_world; return nu(o)
arc = [(-30, 440), (-30, 384)]+[(1.5-28.5*cos(a), 384+38*sin(a)) for a in np.linspace(.2, pi-.2, 9)]+[(33, 384), (33, 440)]
rot(plaque('Arcade_B', [arc[::-1]]+[cercle(y, z, r, 8) for y, z, r in ((-21, 428, 5), (-8, 432.5, 3.6), (1.5, 431, 3.8), (11, 432.5, 3.6), (24, 428, 5))], 3, YZ(XB), 'fonte', .4))
cons = [(43, 372), (47, 372)]+[(47+51*(1-cos(a)), 372+32*sin(a)) for a in np.linspace(.3, pi/2, 5)]+[(98, 413), (43, 413)]
rot(plaque('Console_B', [cons]+[cercle(57, 401, 6, 8), cercle(74, 405.5, 4, 8)], 3.2, YZ(XB), 'fonte', .4))
B = Lot('Rouleaux_B', PEN); B.boite(XB-7, XB+7, 42, 99, 412, 414.6, G)
for y in (49.5, 96.5): B.rev([(3.6, -2.8), (3.6, 2.8)], (XB, y, 418.9), UY, 'bronze', 10); B.cyl((XB, y-4.4, 418.9), (XB, y+4.4, 418.9), 1, 'bronze', 5); [B.boite(XB-2.2, XB+2.2, y+s*3.6-.5, y+s*3.6+.5, 413.5, 421, 'fer_noir') for s in (-1, 1)]
B.fin()
L = Lot('Selle_B')                                                         # selle articulée : elle suit le tube
for y in (-24, 24): L.prisme([(-9, 474), (9, 474), (18, 503), (18, 511), (-18, 511), (-18, 503)], 3, G, base3((XH, y+1.5, 0), UX, -UY), True); L.rev([(6, -2.6), (6, 2.6)], (XH, y, 482), UY, 'bronze', 10)
L.boite(XH-17, XH+17, -24, 24, 497, 499.6, G)
peau(L, XH-20, XH+20, 126, 234, lambda x, t: 43.3, ('fer_noir', .35), 1, 8); [peau(L, x-.6, x+.6, 126, 234, lambda x_, t: 44.6, ('fer_noir', .35), 1, 8) for x in (XH-19, XH+19)]
anneau(L, XH, 9, 41.4, 43.7, ('fer_noir', .3), 26); [L.boite(XH-4.5, XH+4.5, s*44-2.6, s*44+2.6, 533, 547, 'fer_noir') for s in (-1, 1)]; [bout4(L, (XH, s*44, 547), UZ, 1.6) for s in (-1, 1)]
L.fin()
# index de dilatation : secteur de laiton fixé au sabot, aiguille clavetée sur la bielle
FI = base3((XB, -45.6, 34), UX, -UY); sec = [(47*sin(a), 47*cos(a)) for a in np.linspace(-.36, .36, 9)]+[(37*sin(a), 37*cos(a)) for a in np.linspace(.36, -.36, 9)]
nu(plaque('Secteur', [sec[::-1]], .7, FI, 'laiton_mat', .15)); I = Lot('Index', FI)
for s in (-1, 1): I.barreau((s*14.6, 38, -.6), (s*18, -20, -.6), 2.2, .9, 'fer_noir', UZ); I.boite(s*18-1.6, s*18+1.6, -21, -15, -4.5, -.3, 'fer_noir')
for k in range(-6, 7): a = k*.05; r0 = 41.5 if k % 3 else 39.5; T = Matrix.Rotation(-a, 4, 'Z'); I.boite(-.18, .18, r0, 46, .3, .46, 'encre_rouge' if k < -3 else 'encre', '-z', T)
I.fin(); I = Lot('Aiguille', PEN@FI); I.barreau((0, 20, 1.2), (0, 40.5, 1.2), 1.7, .5, 'peinture_rouge', UZ); I.add('peinture_rouge', [(-1.5, 40, 1.2), (1.5, 40, 1.2), (0, 45.6, 1.2)], [(0, 1, 2)]); I.boite(-2.6, 2.6, 17, 21, -4, 1.7, 'laiton'); I.fin()
for t, x in (('CHAUD', -8.5), ('FROID', 8.5)): texte(t, FI@Matrix.Rotation(-x*.026, 4, 'Z')@Matrix.Translation((0, 38.6, .37)), 2.1, 'encre', 0)

# ================= 4. PASSERELLE DE VISITE, côté chaussée, coupée net aux deux bouts
L = Lot('Passerelle')
for y, s in ((YP0+3.5, 1), (YP1-3.5, -1)): L.boite(X0, X1, y-.6, y+.6, 423, 435, F, '-x+x'); [L.boite(X0, X1, y-3, y+3, z-.6, z+.6, F, '-x+x') for z in (423.6, 434.2)]
for x in np.arange(-540, 541, 120): L.boite(x-2, x+2, YP0+4, YP1-4, 426, 434, F, '-y+y+z')
TR = (-268., -206.)                                                        # trémie de l'échelle
pan_ = [(-600, -486, 'plaque_sol'), (-486, -372, 'plaque_sol'), (-372, TR[0], 'plaque_sol'), (92, 206, 'plaque_sol'), (206, 330, ('tole_rouillee', .3)), (330, 452, 'plaque_sol'), (452, 600, 'plaque_sol')]
for a, b, m in pan_: L.boite(a+.3*(a > X0), b-.3*(b < X1), YP0, YP1, 434.6, ZD+(.5 if m != 'plaque_sol' else 0), m, ('-x' if a == X0 else '')+('+x' if b == X1 else '')); [bout4(L, (x, y, ZD-.2), UZ, .9) for x, y in ((a+5, YP0+4), (b-5, YP1-7))]
L.boite(TR[0], TR[1], YP0, YP0+3, 434.6, ZD, F); L.boite(TR[1]-1, TR[1]+2, YP0, YP1, 431, ZD, F)
T = base3((-237, 88.5, ZD), UX, UY*-.99+UZ*.1); L.boite(-29, 29, 1, 47, -1, .6, 'plaque_sol', T=T); [L.boite(q-2, q+2, 2, 45, -2.4, -1, F, T=T) for q in (-22, 22)]; L.tube([T@V3(p) for p in ((-6, 41, .4), (-6, 41, 3.4), (6, 41, 3.4), (6, 41, .4))], .8, 'laiton', 5); [L.cyl((-237+q, 88.5, ZD+.9), (-237+q+7, 88.5, ZD+.9), 1.2, 'laiton_mat', 6) for q in (-25, 18)]
L.fin(); caillebotis(TR[1]+2, 92, YP0, YP1-1, ZD, 10.0, 'fer_noir', False)
L = Lot('Garde_corps'); YR = 97.4; LA = ('laiton_mat', .25)
poteaux = [-540, -420, -300, -180, -60, 60, 180, 300, 420, 540]
for i, x in enumerate(poteaux):
    if i == 6: L.barreau((x, YR, ZD-10), (x+2.5, YR, ZD+104), 5, 1.2, ('tole_rouillee', .3), UY); L.barreau((x+1.9, YR-2, ZD-10), (x+4.4, YR-2, ZD+104), 1.2, 4, ('tole_rouillee', .3), UY)
    else: L.cyl((x, YR, ZD-2), (x, YR, ZD+101), 1.7, F, 6, False); L.rev([(2.9, -.5), (1.8, 3.4)], (x, YR, ZD), UZ, F, 6, False); L.rev([(1.7, 96.5), (3.1, 100), (3.1, 105)], (x, YR, ZD), UZ, F, 6, False)
    L.boite(x-2.5, x+2.5, YP1-1.2, YP1, 423, 436, F); bout4(L, (x, YP1-.1, 429), UY*-1, .9)
L.cyl((X0, YR, ZD+102), (X1, YR, ZD+102), 2.1, LA, 8, False)
for z, trou_ in ((38, None), (70, (300, 420))):
    for a, b in ([(X0, X1)] if not trou_ else [(X0, trou_[0]), (trou_[1], X1)]): L.cyl((a, YR, ZD+z), (b, YR, ZD+z), 1.2, F, 6, False)
L.boite(X0, X1, YR-.9, YR-.4, ZD, ZD+10, F, '-x+x'); L.fin()
P = [V3((300, YR, ZD+70)).lerp(V3((420, YR, ZD+70)), q)-UZ*17*4*q*(1-q) for q in np.linspace(0, 1, 7)]; K = Lot('Chaine_lisse')   # lisse volée, chaîne à la place
d_ = [P[0].lerp(P[-1], 0)]; pts = lissage(P, 18)
for i, (a, b) in enumerate(zip(pts, pts[1:])): e = (b-a)*.14; K.barreau(a-e, b+e, 2.5, .8, ('tole_rouillee', .3), UY if i % 2 else UZ, False)
K.fin()
affiche(pan((-120, YR-1.6, ZD)), 0, 66, 'cons_plancher', 30, None)

# échelle : un montant de chaque côté, on monte face au chevalet
L = Lot('Echelle'); XE = -272.
for y in (51, 91): L.boite(XE-.7, XE+.7, y-2.6, y+2.6, 0, ZD+88, F); L.tube(coudes([(XE, y, ZD+86), (XE, y, ZD+97), (XE-22, y, ZD+97), (XE-22, y, ZD)], 7), 1.7, LA, 5)
for i, z in enumerate(np.arange(28, ZD-10, 29.4)): L.cyl((XE, 51, z), (XE, 91, z), 1.3, ('acier_poli', .1) if i < 8 else 'acier', 5, False)
for z in (150, 330): L.boite(XE-17, XE, 47, 52.5, z-2, z+2, F); [L.barreau((XE-12, 48, z), (XE, 90, z), 4, 1, F)]
L.fin()

# ================= 5. LA CHAÎNE DE L'EAU : pot, robinet, purgeur, compteur à auget, retour
XC, YC = -250., -33.; L = Lot('Pot_de_purge'); C = 'cuivre'
L.rev([(4, -2), (13, 0), (15, 3), (15, 46)], (XC, 0, 455), UZ, ('fonte', .45), 14, False); L.rev([(17.6, 0), (17.6, 5), (15, 5.4)], (XC, 0, 461), UZ, ('fonte', .4), 14); [bout4(L, (XC+16.2*cos(a), 16.2*sin(a), 461), -UZ, 1.1) for a in np.arange(8)*pi/4]; L.rev([(15, 0), (18.5, 1), (18.5, 3), (17.6, 5)], (XC, 0, 496), UZ, ('zinc', .4), 14, False); L.rev([(2.6, -4), (2.6, 0)], (XC+8, 0, 456.5), UZ, 'acier', 4)
_t = lambda pts, r, m=C, c=7, n=8: L.tube(coudes(pts, c), r, m, n, bouts=True)
_t([(XC, 0, 456), (XC, 0, 384)], 2.8); [L.rev([(4.6, -2), (4.6, 2)], (XC, 0, z), UZ, 'laiton_mat', 6) for z in (447, 402)]
L.rev([(13.4, 0), (15, 2), (15, 23)], (XC, 0, 353), UZ, ('fonte', .45), 12); L.rev([(17.8, 0), (17.8, 5.2), (10, 9), (4, 9.6)], (XC, 0, 375), UZ, ('fonte', .4), 12); [bout4(L, (XC+16.3*cos(a), 16.3*sin(a), 380.6), UZ, 1.3) for a in np.arange(6)*pi/3+.3]
L.boite(XC-34, XC+2, -4, 4, 350.4, 353, F); L.barreau((XC-37, 0, 318), (XC-3, 0, 351), 4, 1.2, F, UY)
L.boite(XC-7, XC+7, -15.6, -14.4, 360, 369, 'laiton_mat')
_t([(XC, 0, 353), (XC, 0, 334), (XC, YC, 312), (XC, YC, 176)], 2.3); L.rev([(4.4, 0), (4.4, 74)], (XC, YC, 226), UZ, 'toile', 8); [L.rev([(4.2, -1), (4.8, -1), (4.8, 1), (4.2, 1)], (XC, YC, z), UZ, 'fer_noir', 8, False) for z in (228, 250, 274, 298)]
for z in (214, 306): L.boite(XC-41, XC+1, YC-1.6, YC+1.6, z-1.2, z+1.2, F)
L.rev([(3.8, 0), (3.8, 4)], (XC, YC, 174), UZ, 'laiton', 6)
_t([(XC, YC, 113), (XC, YC, 8)], 2.6); L.rev([(4.2, 0), (4.2, 3.4)], (XC, YC, 107), UZ, 'laiton', 6); L.rev([(12, 0), (12, 3), (9, 4.6), (4.4, 9), (3.4, 9)], (XC, YC, 0), UZ, ('fonte', .5), 12, False); [bout4(L, (XC+9.8*cos(a), YC+9.8*sin(a), 3.6), UZ, 1.0) for a in np.arange(4)*pi/2+.7]
L.rev([(3.9, -4), (4.6, -3), (4.6, 3), (3.9, 4)], (XC, YC, 82), UZ, 'laiton', 8); _t([(XC, YC, 82), (XC+15, YC, 82), (XC+15, YC, 68)], 1.5, 'laiton', 4, 7); L.rev([(2.1, 0), (2.1, 3)], (XC+15, YC, 66), UZ, 'laiton', 6)
L.boite(XC-41, XC, YC-1.5, YC+1.5, 94, 97, F)
L.rev([(4.8, -8), (4.8, -6), (3.4, -5.4), (5.4, -2), (5.4, 2), (3.4, 5.4), (4.8, 6), (4.8, 8)], (XC, 0, 425), UZ, 'laiton', 8); L.rev([(3.4, 3), (3.4, 7), (4.6, 7.2), (4.6, 8.6), (1.4, 13)], (XC, 0, 425), -UY, 'laiton', 7); L.fin()
roulette((XC, -15, 425), -UY, 7.5, 'peinture_rouge', 5, 8); roulette((XC, YC-11, 82), -UY, 4.4, 'laiton', 4, 9)

# compteur à auget : la chute de l'eau fait battre la balancelle, le rochet avance, le train divise, les tambours comptent les kilos
FC = base3((XC, -23, 142), UX, -UY); L = Lot('Compteur', FC); W, HH, E = 25., 31., 23.
L.boite(-W, W, -HH, HH, 0, 1.4, ('peinture_verte', .35)); [L.boite(min(s*W, s*(W-1.6)), max(s*W, s*(W-1.6)), -HH, HH, 0, E, ('peinture_verte', .35)) for s in (-1, 1)]; L.boite(-W, W, -HH, -HH+1.8, 0, E, ('peinture_verte', .35)); L.boite(-W, W, HH-1.6, HH, 0, E, ('peinture_verte', .35)); L.add('zinc', [(-W-2, HH-.4, E+1.5), (W+2, HH-.4, E+1.5), (W+2, HH+6, -1), (-W-2, HH+6, -1), (-W-2, HH-.4, -1), (W+2, HH-.4, -1)], [(0,1,2,3), (0,3,4), (1,5,2), (0,4,5,1)])
L.boite(-W+1.5, W-1.5, -HH+1.8, HH-1.6, 1.3, 1.7, ('peinture_creme', .2), '-x+x-y+y-z')
for x0, x1, y0, y1 in ((-W, -W+4.5, -HH, HH), (W-4.5, W, -HH, HH), (-W+4.5, W-4.5, -HH, -HH+5), (-W+4.5, W-4.5, HH-4.5, HH)): L.boite(x0, x1, y0, y1, E-1, E+.8, ('peinture_verte', .35), '-z')
for x0, x1, y0, y1 in ((-W+4, -W+5.4, -HH+4.5, HH-4), (W-5.4, W-4, -HH+4.5, HH-4), (-W+4, W-4, -HH+4.5, -HH+5.9), (-W+4, W-4, HH-5.4, HH-4), (-W+4, W-4, 15.6, 17.2)): L.boite(x0, x1, y0, y1, E-1, E+1.5, ('laiton', .1), '-z')
L.boite(-W+4, W-4, -HH+4, HH-4, E-.7, E-.4, 'verre', '-x+x-y+y'); [L.rivets([(x, y, E+.8)], UZ, .8, 'bronze', True) for x in (-W+2.2, W-2.2) for y in np.linspace(-HH+3, HH-3, 6)]
for y in (-18, 18): L.cyl((-W-.6, y-3.5, E), (-W-.6, y+3.5, E), 1.1, 'laiton', 6)
L.rev([(1.7, 0), (1.7, 1.3)], (W-2.2, -2, E+.7), UZ, 'acier', 4); [L.rev([(1.5, 0), (1.5, .9)], (W-2.2, y, E+.8), UZ, 'zinc', 7) for y in (6.5, -10.5)]; L.tube([(W-2.2, 6, E+1), (W-.8, 2, E+1.8), (W-1.2, -5, E+1.7), (W-2.2, -10, E+1)], .16, 'cuivre', 3)
L.tube([(0, 30, 3), (0, 0, 3), (0, -4.5, 5), (0, -6.4, 8.6)], 1.3, C, 6); L.rev([(1.3, 0), (2.2, .8), (2.2, 3)], (0, -6.2, 8), V3((0, -.7, .7)), 'laiton', 7)          # bec
L.boite(-14, 14, 14.4, 15.4, 1.5, 17, 'laiton_mat'); L.add('zinc', [(-19, -23, 2), (19, -23, 2), (19, -23, 18), (-19, -23, 18), (-3, -28.8, 6), (3, -28.8, 6), (3, -28.8, 13), (-3, -28.8, 13)], [(0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0), (4,0,3,7), (5,1,0,4), (6,2,1,5), (7,3,2,6)])
for z in (3, 15.4): L.boite(-1.2, 1.2, -24, -15.4, z-.5, z+.5, 'fonte')
L.fin()
bal = pivot('balancelle', FC@V3((0, -16.6, 9)), None, -UY)
with pris(bal):
    L = Lot('Balancelle', FC@Matrix.Translation((0, -16.6, 9))); m = ('laiton', .15); L.cyl((0, 0, -7.4), (0, 0, 7.4), .7, 'acier_poli', 6); L.boite(-.35, .35, 0, 8.6, -4.6, 4.6, m)
    for s in (-1, 1):
        T = Matrix.Rotation(s*rad(9), 4, 'Z'); L.boite(min(0, s*13), max(0, s*13), .2, .9, -4.6, 4.6, m, T=T)
        for z in (-4.6, 4.3): L.add(m, [(0, .5, z), (s*13*cos(rad(9)), 2.6, z), (s*13.4, 5, z), (0, 8.6, z), (0, .5, z+.35), (s*13*cos(rad(9)), 2.6, z+.35), (s*13.4, 5, z+.35), (0, 8.6, z+.35)], [(0,1,2,3), (3,2,1,0), (4,5,6,7), (7,6,5,4), (3,2,6,7), (7,6,2,3)])
    L.barreau((0, 8, -5.2), (0, 14, -5.2), 1.2, .5, 'acier', UZ); L.fin()
TC = FC@Matrix.Translation((-13.4, 5.6, 9.6)); Mo = .8; axes = [TC]; w = .05; ph = 0.; dz = 0.                      # deux étages au module 8, dents taillées droites
for z1, z2, an, m2 in ((12, 20, rad(6), 'laiton'), (12, 18, rad(-8), 'bronze')):
    A = axes[-1]@Matrix.Translation((0, 0, dz)); roue(f'Pignon_{z1}_{z2}', Mo, z1, 1.3, A@Matrix.Rotation(ph, 4, 'Z'), 'acier', w, trou=.9, k=2); nu(ENGRENAGES[-1]['o'])['suie'] = .05
    C_, ph = engrener(A, Mo, z1, z2, an, ph); w = -w*z1/z2; roue(f'Roue_{z2}', Mo, z2, 1.1, C_@Matrix.Rotation(ph, 4, 'Z'), m2, w, trou=.9, bras=4, k=2); nu(ENGRENAGES[-1]['o'])['suie'] = .05; axes.append(C_@Matrix.Translation((0, 0, -dz))); dz += 1.9
ro = [(R_*cos((a+o)*2*pi/16), R_*sin((a+o)*2*pi/16)) for a in range(16) for R_, o in ((6.8, 0), (5.6, .12))]
rotor(nu(plaque('Rochet', [ro, cercle(0, 0, 1, 6)], .5, TC@Matrix.Translation((0, 0, -1.8)), 'laiton', .08)), .05)
L = Lot('Cliquet', FC); L.barreau((-.5, -5.5, 7.8), (-8.2, 1.6, 7.8), 1.3, .5, 'acier', UZ); L.cyl((-.5, -5.5, 1.4), (-.5, -5.5, 8.6), .7, 'laiton', 6)
AX = [FC.inverted()@(A@V3((0, 0, 0))) for A in axes]
for a in AX: L.rev([(1.9, 0), (1.9, .7), (1.1, 1)], (a.x, a.y, 1.5), UZ, 'bronze', 8); L.cyl((a.x, a.y, 1.5), (a.x, a.y, 14), .95, 'acier_poli', 7)
L.cyl((-13, 21.6, 16.5), (13, 21.6, 16.5), .8, 'acier_poli', 6); [L.boite(s*13-.5, s*13+.5, 15, 24, 13, 19, 'laiton_mat') for s in (-1, 1)]; L.barreau((AX[2].x, AX[2].y, 14), (AX[2].x, 21.6, 14), .9, .8, 'acier'); L.fin()
for k, c in enumerate('04823'):                                            # tambours : kilos perdus
    x = -9.6+4.8*k; tour('Tambour', [(0, -2.2), (3.6, -2.2), (3.6, 2.2), (0, 2.2)], FC@Matrix.Translation((x, 21.6, 16.5))@Matrix.Rotation(pi/2, 4, 'Y'), 'email_blanc' if k < 4 else 'peinture_rouge', 11)['suie'] = .02; texte(c, FC@Matrix.Translation((x, 21.6, 20.13)), 4.6, 'encre' if k < 4 else 'email_blanc', 0)
L = Lot('Ferrures_compteur')
for z in (118, 164): L.boite(XA+12, XC+12, -23.4, -21.6, z-2.4, z+2.4, F); [bout4(L, (XC+u, -21.7, z), UY, 1.2) for u in (-14, 9)]
L.boite(XA+10, XA+13, -36, -21.6, 114, 168, F)
# lampe de relève : tube de fer depuis le pied, abat-jour d'émail
L.tube(coudes([(XA+14, -46, 0), (XA+14, -46, 206), (XC, -40, 206)], 6), 1.1, 'fer_noir', 6); [L.boite(XA+11.5, XA+15.4, -47.4, -42, z-1.2, z+1.2, 'zinc') for z in (70, 188)]
L.rev([(10.5, 0), (10, .8), (5, 5), (2.6, 6.2), (2.4, 9.4)], (XC, -38.5, 197), UZ, ('peinture_verte', .4), 12, False); L.rev([(10.1, 0), (4.8, 4.2), (.5, 5.4)], (XC, -38.5, 197.1), UZ, 'email_blanc', 12, False)
L.fin(); A_ = Lot('Ampoule'); A_.rev([(1.8, 0), (1.8, 2.6)], (XC, -38.5, 200.5), UZ, 'laiton', 6); A_.rev([(.2, 0), (.7, 1), (.7, 2.4), (.2, 3.6)], (XC, -38.5, 197), UZ, 'lampe', 5); A_.rev([(.4, 0), (1.9, 1.6), (2, 3.4), (1.1, 5.8)], (XC, -38.5, 195.2), UZ, 'verre_ambre', 7, False); A_.fin(); lampe((XC, -38.5, 197), 42., portee=5.)
affiche(pan((XA-7, -47.4, 0)), 0, 226, 'prop_artere', 50, None)

# ================= 6. PRESSION : selle de piquage, robinet, siphon, cadran de 300
XS = 352.; L = Lot('Piquage')
peau(L, XS-25, XS+25, -34, 34, lambda x, t: 43.4+(.0 if abs(x-XS) > 24 else 0), ('fonte', .4), 2, 8); [peau(L, *q, -34, 34, lambda x, t, s=s: 43.4 if (x-XS)*s < 24.99 else 40.8, ('fonte', .4), 1, 8) for q, s in (((XS+24.98, XS+25.0), 1), ((XS-25.0, XS-24.98), -1))]
for t in (-34, 34): T = base3(pol(XS, t, 42), UX, ntube(t)); L.boite(-25, 25, -.4, .4, -1.4, 1.4, ('fonte', .4), T=T)
[L.rivets([pol(XS+u, t, 43.4)], ntube(t), 1.4, 'fer_noir', True) for u, t in [(u, t) for u in (-20, 20) for t in (-28, -14, 0, 14, 28)]+[(u, t) for u in (-7, 7) for t in (-28, 28)]]
L.rev([(12.5, 0), (10, 3), (9.6, 11), (15, 11.4), (15, 14.2), (15, 14.6), (15, 17.8), (8, 18.2), (7.4, 21), (8.6, 24), (8.6, 30), (6, 33), (6.6, 34), (6.6, 36), (3, 36.6)], (XS, 0, 583.4), UZ, ('bronze', .35), 10, False); L.rev([(3.4, 0), (3.4, 1.2)], (XS, 0, 619.2-.9), UZ, 'acier', 6); [bout4(L, (XS+12.4*cos(a), 12.4*sin(a), 601.2), UZ, 1.2) for a in np.arange(8)*pi/4]
L.cyl((XS, 0, 606), (XS, 26, 606), 1.6, 'acier_poli', 7); L.rev([(6, 0), (6, 3), (4, 4), (3.4, 11)], (XS, 7, 606), UY, 'laiton', 8)
L.rev([(5, 0), (5, 3), (3, 4), (2.4, 6)], (XS, -7, 606), -UY, 'laiton', 6)
sp = [(XS, -8, 606), (XS, -30, 606), (XS, -47, 586), (XS, -47, 500), (XS-10, -44, 470), (XB+26, -40, 440), (XB+26, -40, 262)]; L.tube(coudes(sp, 17), 1.15, C, 5)
L.tube([(XB+26+5.5*sin(a)*1, -40+.55*a-1.5, 254+6.5*cos(a)) for a in np.linspace(0, 2*pi, 11)]+[(XB+26, -40, 250), (XB+26, -40, 233)], 1.15, C, 5)
for z in (300, 380): L.boite(XB+3, XB+28, -41.6, -38.4, z-1, z+1, 'fer_noir')
L.rev([(2.4, 0), (2.4, 4)], (XB+26, -40, 231), UZ, 'laiton', 6); L.boite(XB+4, XB+34, -39, -37.4, 206, 224, F); L.fin()
roulette((XS, 26, 606), UY, 12.5, 'laiton', 5)
CA = base3((XB+26, -38.4, 215), UX, -UY*.985-UZ*.17); L = Lot('Cadran', CA); an = lambda v: rad(225-13.5*v)
L.rev([(13, 0), (14.6, .5), (14.6, 5.6), (15.4, 6.2), (15.4, 8.2), (13.7, 8.8), (13.4, 6)], (0, 0, 0), UZ, ('laiton', .25), 18, False); L.rev([(13, 0), (.1, 0)], (0, 0, 0), -UZ, 'laiton_mat', 12, False); L.rev([(13.6, 6), (.1, 6.02)], (0, 0, 0), UZ, ('email_blanc', .3), 18, False); L.rev([(1.2, 6), (1.2, 7.4)], (0, 0, 0), UZ, 'laiton', 6)
for v in range(21): a = an(v); T = Matrix.Rotation(a, 4, 'Z'); q = v % 5 == 0; w_ = .34 if q else .17; L.add('encre_rouge' if v > 16 else 'encre', [(9.6 if q else 10.6, -w_, 6.12), (12.4, -w_, 6.12), (12.4, w_, 6.12), (9.6 if q else 10.6, w_, 6.12)], [(0, 1, 2, 3)], T=T)
L.fin()
for v in (0, 5, 10, 15, 20): texte(str(v), CA@Matrix.Translation((7.4*cos(an(v)), 7.4*sin(an(v)), 6.12)), 2.7, 'encre' if v < 16 else 'encre_rouge', 0)
o = maillage('Aiguille', [(-3.4, -.6, 0), (10.8, 0, 0), (-3.4, .6, 0)], [(0, 1, 2)], 'encre'); o.matrix_world = CA@Matrix.Translation((0, 0, 7.1))@Matrix.Rotation(an(13.7), 4, 'Z'); oscillant(o, .03, .7)

# ================= 7. CE QUI S'AJOUTE, CE QUI S'USE
affiche(pan((XB-2, -43.6, 0)), 0, 136, 'cons_conduite_nuit', 46, None); L = Lot('Colliers')
for z in (142, 158): L.boite(XB-10, XB+10, -44.8, -34, z-1.6, z+1.6, F); L.boite(XB-3, XB-.8, -46.2, -44.4, z-1.1, z+1.1, 'acier', '+y')
for x, y, l in ((-200, 97, 21), (-176, 97, 33), (-168, 52, 14), (-150, 97, 17), (44, 97, 12), (70, 52, 26), (83, 97, 19)): L.cyl((x, y, 424), (x+.6, y, 424-l), 1.5+l*.02, 'verre', 5, False, .2)       # glaçons sous l'égouttage
L.fin()
for x, y in ((XA-44, 79), (XB+4, 80)): L = Lot('Chasse_roue', Matrix.Translation((x, y, 0))@Matrix.Rotation(rad(5), 4, 'X')); L.rev([(19.5, -2), (19.5, 5), (10.5, 27), (8, 45), (3, 51)], (0, 0, 0), UZ, ('fonte', .4), 9, True); L.rev([(11.8, 21.5), (13.4, 22.5), (11.2, 29), (9.8, 29.4)], (0, 0, 0), UZ, ('acier', .1), 10, False); L.col(-15, 15, -15, 15, 0, 50); L.fin()
depot(-588, -372, 50, 92, ZD+.2, 3.2, 'cendre', 3, n=(7, 2)); depot(210, 440, 52, 95, ZD+.6, 2.6, 'cendre', 5, n=(6, 2))

# ================= 8. COLLISIONS, ÉMETTEURS, ANCRES
L = Lot('Corps'); L.col(X0, X1, -38, 38, 502, 578); L.col(X0, TR[0], YP0, YP1, 424, ZD); L.col(TR[1], X1, YP0, YP1, 424, ZD); L.col(X0, X1, 97.5, 100, ZD, ZD+105); L.col(XE-2, XE+2, 48, 94, 0, ZD+90); L.col(XC-26, XC+26, -48, -20, 108, 180); L.col(XC-7, XC+18, -44, -26, 0, 108); L.fin()
vapeur(pol(XF, 158, 41), ntube(158)+UX*.3, .7, .06, 2.6); vapeur((XC+15, YC, 65), (0, -.15, -1), .5, .05, .9, 'vapeur', .08); vapeur(pol(70, 178, 40), (0, -.1, -1), .35, .05, .4, 'goutte'); vapeur(pol(60, 110, 40), (0, -.5, .8), .35, .3, .35, 'vapeur')
ancre('interaction', (XC, -62, 142), (0, -1, 0), action='lire_compteur'); ancre('interaction', (XC, -60, 82), (0, -1, 0), action='purger'); ancre('poste', (XC, -105, 0), (0, 1, 0), metier='releveur')
ancre('interaction', (XE+38, 71, 0), (1, 0, 0), action='echelle', sens='monter'); ancre('interaction', (-184, 71, ZD), (1, 0, 0), action='echelle', sens='descendre'); ancre('poste', (XS, 72, ZD), (0, -1, 0), metier='vannier')
ancre('chemin', (X0+12, 71, ZD), id='a', liens='b'); ancre('chemin', (-184, 71, ZD), id='b', liens='a,c'); ancre('chemin', (X1-12, 71, ZD), id='c', liens='b'); ancre('accroche', pol(-60, 180, 45), (0, 0, -1), sorte='lanterne'); ancre('accroche', pol(262, 180, 45), (0, 0, -1), sorte='lanterne')

def pose(t):                                                               # deux godets par boucle : bascule franche en 0,2 s, un rebond
    def cote(u):
        if u < .02: return -1+2*(u/.02)**2
        if u < .06: return 1-.22*sin((u-.02)/.04*pi)
        return 1
    tourner(bal, z=15*(cote(t*2) if t < .5 else -cote(t*2-1)))
cycle('repos', 16., pose)
exporter(dict(titre='Artère de 600, tronçon courant', resume='Conduite maîtresse à 16 bar sur chevalet à galets et chevalet pendulaire, purge comptée et passerelle de visite', fiche='docs/energie/reseau-vapeur/arteres.md', pression='16 bar au départ', troncon='12 m'), taille=(1200, 140, 620),
    tolerer=('Cadran_encre', 'Cadran_encre_rouge', 'Index_encre', 'Index_encre_rouge', 'Texte', 'Aiguille', 'Romain_encre'))   # marques peintes, pas des pièces
