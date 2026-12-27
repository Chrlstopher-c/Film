"""Artère de 600, lyre en arche (ENE-VAP-PFD-01) sur la rue des Chandeliers de Fer. Axe X, raccords d'artere_600 aux deux bouts (axe à z = 540, calorifuge r = 41, passerelle z = 436 de y = 46 à 100).
-Y : côté est (réducteur, purge, cadrans) ; +Y : chaussée et passerelle. La rue occupe x de -360 à 600 ; les trottoirs x de -360 à -170 et de 410 à 600 : les chevalets y sont des portiques qu'on franchit.
L'effort : boucle -> jambes -> chevalets (nord, mât treillis et point fixe ; sud, portique à galets) -> semelles. La vanne a son propre massif.
La dilatation : la boucle plie, le chevalet sud roule. L'eau : point bas -> pot -> purgeur -> caniveau. La manoeuvre : volant au sol -> z12/z36 -> tringle à cardans -> z12/z72 sur l'écrou -> vis."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('artere_lyre', 'structure')
cos, sin, pi, rad = math.cos, math.sin, math.pi, math.radians
H = 540.; ZT = 900.; R0 = 41.; RC = 90.; XN = 470.; XS = -260.; ZD = 436.; YP0, YP1 = 46., 100.; XV = -470.
F = ('fer_noir', .4); G = ('fonte', .4); LA = ('laiton_mat', .25)
rg = np.random.default_rng(1188)

def bout4(L, p, n, r, mat='acier'): L.boite(-r*.92, r*.92, -r*.92, r*.92, -.3, r*1.15, mat, '-z', repere(p, n, (p[0]*7+p[2]*13) % 1.5))
def roulette(p, n, r, mat, bras=4):
    Q = Lot('Volant', repere(p, n)); Q.tube([(r*cos(a), r*sin(a), 0) for a in np.arange(12)*2*pi/12], r*.095, mat, 5, True); Q.rev([(r*.2, -r*.16), (r*.24, 0), (r*.2, r*.16)], (0, 0, 0), UZ, mat, 6)
    for k in range(bras): Q.boite(r*.12, r*.97, -r*.055, r*.055, -r*.04, r*.04, mat, '-x+x', Matrix.Rotation(k*2*pi/bras+.3, 4, 'Z'))
    Q.rev([(r*.09+.2, 0), (r*.09+.2, r*.3)], (0, 0, 0), UZ, 'acier', 4); Q.fin()

# ================= 1. LA BOUCLE : quatre coudes emboutis, viroles de tôle rapiécée
CHEMIN = coudes([(600, 0, H), (XN, 0, H), (XN, 0, ZT), (XS, 0, ZT), (XS, 0, H), (-600, 0, H)], RC)
S = [0.]
for a, b in zip(CHEMIN, CHEMIN[1:]): S.append(S[-1]+(b-a).length)
LT = S[-1]
def en(s):
    s = min(max(s, 0), LT); i = max(0, min(len(CHEMIN)-2, int(np.searchsorted(S, s, 'right'))-1)); a, b = CHEMIN[i], CHEMIN[i+1]; t = (s-S[i])/max(S[i+1]-S[i], 1e-6); return a.lerp(b, t), (b-a).normalized()
def sfil(x=None, z=None, leg=None):                                           # abscisse curviligne d'un point du tracé
    best = 0; d = 1e9
    for s in np.linspace(0, LT, 800):
        p = en(s)[0]; e = (abs(p.x-x) if x is not None else 0)+(abs(p.z-z) if z is not None else 0)
        if e < d and (leg is None or abs(s-leg) < 500): d = e; best = s
    return best
def sous(a, b, pas=42.):
    out = [en(a)[0]]+[CHEMIN[i] for i in range(len(CHEMIN)) if a+1 < S[i] < b-1]+[en(b)[0]]
    fin = [out[0]]
    for p in out[1:]:
        n = int((p-fin[-1]).length/pas)
        q = fin[-1]
        for k in range(1, n+1): fin.append(q.lerp(p, k/(n+1)))
        fin.append(p)
    return fin
def tg_(s): return en(s)[1]
def nor(s, ang):                                                              # normale à la peau, ang autour du tube (0 = -Y)
    t = tg_(s); u = V3((0, -1, 0)); v = t.cross(u).normalized(); return (u*cos(rad(ang))+v*sin(rad(ang))).normalized()
def sur(s, ang, r=R0): return en(s)[0]+nor(s, ang)*r

L = Lot('Calorifuge')
MATS = [('tole', .45), ('zinc', .4), ('tole', .55), ('tole_rouillee', .3), ('tole', .35), ('fer_blanc', .4), ('tole', .5), ('peinture_creme', .6), ('zinc', .5), ('tole', .4), ('tole_rouillee', .25), ('tole', .5)]
n = int(LT/118); COUPES = np.linspace(0, LT, n+1)
for k, (a, b) in enumerate(zip(COUPES, COUPES[1:])):
    w = 0 if k in (0, n-1) else .7*(k % 3)-.4
    L.tube(sous(a, b+1.5 if k < n-1 else b), R0+w, MATS[k % len(MATS)], 14, False, False)
for k, s in enumerate(np.arange(40, LT-25, 82.)):                              # colliers, là où la Scolopendre prend pied
    p, t = en(s); L.rev([(R0-.2, -2.1), (R0+2.4 if k % 4 else R0+2.9, 0), (R0-.2, 2.1)], p, t, ('fer_noir', .45) if k % 5 != 2 else ('tole_rouillee', .3), 14, False)
    ang = (200, 160, 250, 120)[k % 4]; q = nor(s, ang); L.boite(-.8, .8, -1.5, 1.5, -1, 4.2, 'fer_noir', '-z', base3(en(s)[0]+q*(R0+1.6), t, q)); bout4(L, en(s)[0]+q*(R0+4.5), q, 1.1)
# coudes : gorges de calorifuge plissé
ELB = []
for i in range(1, len(CHEMIN)-1):
    d0 = (CHEMIN[i]-CHEMIN[i-1]).normalized(); d1 = (CHEMIN[i+1]-CHEMIN[i]).normalized()
    if d0.dot(d1) < .995: ELB.append(S[i])
for j, s in enumerate(ELB[::2]):
    p, t = en(s); L.rev([(R0-.3, -1.4), (R0+1.3, 0), (R0-.3, 1.4)], p, t, ('toile', .4), 16, False)
# rapiéçages boulonnés
def patch(s0, s1, a0, a1, mat, rr=R0+1.6):
    X = np.linspace(s0, s1, 3); A = np.linspace(a0, a1, 6); V = [tuple(sur(s, a, rr)) for s in X for a in A]; m = 6
    L.add(mat, V, [(i*m+j, i*m+j+1, i*m+m+j+1, i*m+m+j) for i in range(2) for j in range(m-1)])
    L.add(mat, V, [(i*m+m+j, i*m+m+j+1, i*m+j+1, i*m+j) for i in range(2) for j in range(m-1)])
    for s in (s0+4, s1-4):
        for a in (a0+6, (a0+a1)/2, a1-6): bout4(L, sur(s, a, rr+.2), nor(s, a), 1.1)
patch(S[0]+30, S[0]+90, -20, 70, ('tole_rouillee', .3)); patch(sfil(z=760, x=XN), sfil(z=760, x=XN)+62, -70, 40, ('cuivre', .45))
s_ = sfil(x=250, z=ZT); patch(s_, s_+84, -100, -10, ('tole_rouillee', .25)); patch(s_+34, s_+120, 40, 110, ('fer_blanc', .45))
s_ = sfil(x=XS, z=700); patch(s_, s_+56, -40, 60, ('zinc', .5))
# laine de laitier à l'air : la tôle arrachée
sl = sfil(x=-40, z=ZT)
def peau_(a, b, t0, t1, fr, mat, nx, nt):
    X = np.linspace(a, b, nx+1); T = np.linspace(t0, t1, nt+1); V = [tuple(sur(s, q, fr(s, q))) for s in X for q in T]; m = nt+1
    L.add(mat, V, [(i*m+j, i*m+j+1, i*m+m+j+1, i*m+m+j) for i in range(nx) for j in range(nt)])
peau_(sl, sl+80, -115, 20, lambda s, q: R0+1.8+1.9*float(fbm(np.array([[s*.07, q*.05, 1.3]]), 3, 4).ravel()[0]-.45), 'laine_laitier', 7, 12)
L.tube([sur(sl+38, q, R0+3.4) for q in np.linspace(-110, 25, 10)], .35, 'fer_noir', 4)
P0 = sur(sl+22, -60, R0+2); L.add('laine_laitier', [tuple(P0+V3((q*w, 0, -z))) for z, w in ((0, 9), (14, 7), (27, 2)) for q in (-1, 1)], [(0,1,3,2), (2,3,5,4), (2,3,1,0), (4,5,3,2)])
# repères de course peints sur les jambes
for x_, zz in ((XN, 712), (XS, 712)):
    s0 = sfil(x=x_, z=zz)
    for k, m in enumerate(('encre_rouge', 'email_blanc', 'encre_rouge')): p, t = en(s0+k*5); L.rev([(R0+.7, -1.7), (R0+1.2, 0), (R0+.7, 1.7)], p, t, m, 16, False)
L.fin()
# plaque de métrage sur la jambe nord
s_ = sfil(x=XN, z=665); q = nor(s_, 0); T = base3(sur(s_, 0, R0+2.4), UX, q); L = Lot('Metrage', T); L.boite(-13, 13, -6, 6, -4, .5, ('laiton_mat', .2), '-z'); L.fin(); panneau('prop_percer', T@V3((0, 0, .6)), q, 24, T.to_3x3()@UY)

# ---------------- brides nues boulonnées aux deux côtés de la vanne et au point fixe
def nu(o): o.data.bevel_depth = 0; return o
def brides(x, w=9., r=58., n=14):
    L = Lot('Brides')
    for q in (-1, 1): L.rev([(38, 0), (r, 0), (r, w), (44, w+1), (43, w+6)], (x, 0, H), UX*q, ('fonte', .4), 18, False)
    L.rev([(r*.93, -.4), (r*.93, .4)], (x, 0, H), UX, 'cuivre', 18, False)
    for a in np.arange(n)*2*pi/n+.2:
        for s in (-1, 1): bout4(L, V3((x+s*(w+.4), r*.82*cos(a), H+r*.82*sin(a))), UX*s, 2.2)
    L.fin()

# ================= 2. CHEVALET NORD : mât treillis, point fixe, plate-forme de visite de la soupape
L = Lot('Mat_nord'); PN = (420., 555.); YM = 36.
def fer_u(x, y, z0, z1, w=11., mat=F):
    L.boite(x-w/2, x+w/2, y-1.2, y+1.2, z0, z1, mat, '-z'); [L.boite(x-w/2 if s < 0 else x+w/2-1.6, x-w/2+1.6 if s < 0 else x+w/2, y-4, y+4, z0, z1, mat, '-z+z') for s in (-1, 1)]
def croix(x, y0, y1, z0, z1, w=4.6):
    L.barreau((x, y0, z0), (x, y1, z1), w, 1.1, F, UX); L.barreau((x, y1, z0), (x, y0, z1), w, 1.1, F, UX); L.boite(x-.9, x+.9, (y0+y1)/2-4, (y0+y1)/2+4, (z0+z1)/2-4, (z0+z1)/2+4, F)
for x in PN:
    for s in (-1, 1):
        fer_u(x, s*YM, 30, 500); fer_u(x, s*31, 500, 790, 9.)
        L.boite(x-17, x+17, s*YM-17, s*YM+17, 0, 30, ('brique', .5), '-z', col=True); L.boite(x-19, x+19, s*YM-19, s*YM+19, 29, 33, ('pierre', .5), '-z')
        L.boite(x-10, x+10, s*YM-9, s*YM+9, 33, 36, G); [bout4(L, V3((x+u*7, s*YM+v*7, 36)), UZ, 1.7) for u in (-1, 1) for v in (-1, 1)]
        for u in (-1, 1): L.prisme([(u*5, 36), (u*15, 36), (u*5, 68)] if u > 0 else [(-5, 36), (-5, 68), (-15, 36)], 2., G, base3((x, s*YM+1, 0), UX, -UY), True)
        L.col(x-7, x+7, s*YM-5, s*YM+5, 0, 500)
    L.boite(x-6, x+6, -YM, YM, 486, 500, F); L.boite(x-6, x+6, -YM, YM, 250, 262, F)
    for z0, z1 in ((262, 373), (373, 486), (505, 640), (640, 780)):
        y = YM if z1 <= 500 else 31; croix(x, -y, y, z0, z1); L.boite(x-3.5, x+3.5, -y, y, z1-3, z1+3, F)
    for z in (255, 378, 494, 642, 780):
        for s in (-1, 1): L.rivets([V3((x+u*3, s*(YM if z < 500 else 31)-1.3, z+v*3)) for u in (-1, 1) for v in (-1, 1)], -UY, 1.2, F, True)
    # goussets de pied de cadre
    for s in (-1, 1): L.prisme([(0, 250), (-s*30, 250), (0, 205)] if s > 0 else [(0, 250), (0, 205), (30, 250)], 1.6, G, base3((x+.8, s*YM, 0), UY, UX), True)
for y in (-47, 47):                                                       # moises hautes, hors du tube
    for z in (496, 788): L.boite(PN[0]-6, PN[1]+6, y-2.4, y+2.4, z-4, z+4, F)
    L.barreau((PN[0], y, 500), (PN[1], y, 640), 4.4, 1., F, UY); L.barreau((PN[0], y, 640), (PN[1], y, 500), 4.4, 1., F, UY); L.barreau((PN[0], y, 642), (PN[1], y, 788), 4.4, 1., F, UY)
for y in (-1, 1):
    for x in PN: L.boite(x-3, x+3, min(y*31, y*47), max(y*31, y*47), 492, 500, F); L.boite(x-3, x+3, min(y*31, y*47), max(y*31, y*47), 780, 790, F)
# guide de jambe : collier à jeu, on y voit la course
s_ = sfil(x=XN, z=762); L.rev([(R0+4, -6), (R0+11, -6), (R0+11, 6), (R0+4, 6), (R0+4, -6)], (XN, 0, 762), UZ, G, 18, False)
for x in (PN[0]+4, PN[1]-4): L.boite(min(x, XN+math.copysign(R0+9, x-XN)), max(x, XN+math.copysign(R0+9, x-XN)), -7, 7, 757, 767, G)
for a in range(3): bout4(L, V3((XN+(R0+11.5)*cos(rad(-90+a*40-40)), (R0+11.5)*sin(rad(-90+a*40-40)), 762)), V3((cos(rad(-90+a*40-40)), sin(rad(-90+a*40-40)), 0)), 1.6)
# point fixe : collier en deux coquilles et butées rivées, tirants ajoutés
L.rev([(R0, -9), (R0+6, -9), (R0+6, 9), (R0, 9)], (576, 0, H), UX, ('fer_noir', .3), 20, False)
for s in (-1, 1):
    L.boite(566, 586, s*(R0+5), s*(R0+15), 506, 572, F); bout4(L, V3((576, s*(R0+15), 556)), UY*s, 2.4); bout4(L, V3((576, s*(R0+15), 522)), UY*s, 2.4)
    L.boite(548, 588, s*(R0+2)-2.5 if s < 0 else s*(R0+2)-2.5, s*(R0+2)+2.5, 488, 500, F); L.barreau((588, s*47, 508), (PN[1], s*36, 280), 3., 2.2, ('tole_rouillee', .3), UX)
    L.boite(565, 589, s*26-4, s*26+4, 499, 505, F)
L.boite(PN[1]-4, 589, -48, 48, 488, 499, F)
# berceau sous le coude
for y in (-22, 22): L.prisme([(440, 488), (556, 488), (556, 500), (510, 511), (470, 507)], 3., G, base3((0, y+1.5, 0), UX, -UY), True)
L.fin()
brides(560, 8, 56, 8)

# plate-forme de visite au sommet du mât, côté chaussée
L = Lot('Plateforme'); ZP = 790.
for y in (47, 108): L.boite(408, 570, y-2.5, y+2.5, ZP-7, ZP+.5, F)
for x in (412, 488, 566): L.boite(x-2, x+2, 47, 108, ZP-6, ZP, F, '-y+y'); L.barreau((x, 33, ZP-52), (x, 104, ZP-4), 4., 1.4, F, UX)
L.fin(); caillebotis(412, 566, 50, 105, ZP+1, 9., 'fer_noir', False)
L = Lot('Gc_plateforme')
def gc_(pts, z, h=100):
    for a, b in zip(pts, pts[1:]):
        a, b = V3(a), V3(b); L.cyl(a+UZ*(z+h), b+UZ*(z+h), 2., LA, 6, False); L.cyl(a+UZ*(z+52), b+UZ*(z+52), 1.2, F, 5, False); L.boite(min(a.x, b.x), max(a.x, b.x)+.5, min(a.y, b.y), max(a.y, b.y)+.5, z, z+9, F)
    for p in pts: L.cyl(V3(p)+UZ*z, V3(p)+UZ*(z+h+1), 1.7, F, 5, False)
gc_([(410, 50, 0), (410, 106, 0), (466, 106, 0), (520, 106, 0)], ZP); gc_([(568, 46, 0), (568, 54, 0)], ZP)
L.fin()

# ================= 3. PASSERELLE (raccords d'artere_600), poutre en treillis au-dessus du tram
L = Lot('Passerelle'); X0, X1 = -600., 600.
for y in (49.5, 96.5): L.boite(X0, X1, y-.6, y+.6, 423, 435, F, '-x+x'); [L.boite(X0, X1, y-3, y+3, z-.6, z+.6, F, '-x+x') for z in (423.6, 434.2)]
for x in np.arange(-540, 541, 120): L.boite(x-2, x+2, YP0+4, YP1-4, 426, 434, F, '-y+y+z')
CUT = [(-600, -486, 'plaque_sol'), (-486, -372, 'plaque_sol'), (-372, -258, 'plaque_sol'), (-258, -144, 'plaque_sol'), (-144, -30, ('tole_rouillee', .3)), (-30, 84, 'plaque_sol'), (84, 198, 'plaque_sol'), (198, 312, 'plaque_sol'), (312, 426, ('tole', .5)), (426, 540, 'plaque_sol'), (540, 600, 'plaque_sol')]
for a, b, m in CUT: L.boite(a+.3*(a > X0), b-.3*(b < X1), YP0, YP1, 434.6, ZD+(.5 if m != 'plaque_sol' else 0), m, ('-x' if a == X0 else '')+('+x' if b == X1 else '')); [bout4(L, V3((x, y, ZD-.2)), UZ, .9) for x, y in ((a+5, YP0+4), (b-5, YP1-7))]
L.fin()
L = Lot('Treillis'); ZB = 368.
XA_, XB_ = XS-60, PN[0]
XT0, XT1 = -200., 420.
for y in (51, 94):
    L.boite(XT0, XT1, y-2.6, y+2.6, ZB-3, ZB+3, F)
    Z = np.linspace(XT0, XT1, 9)
    for i in range(8):
        a, b = Z[i], Z[i+1]; L.barreau((a, y, ZB if i % 2 == 0 else 424), (b, y, 424 if i % 2 == 0 else ZB), 5., 1.3, F, UY); L.boite(a-1.8, a+1.8, y-1.6, y+1.6, ZB, 423, F)
    L.boite(XT1-1.8, XT1+1.8, y-1.6, y+1.6, ZB, 423, F)
    for x in Z: L.rivets([V3((x+u*4, y-(2.7), ZB+v*3)) for u in (-1, 1) for v in (-1, 1)], -UY, 1.1, F, True)
for x in (XT0, XT1): L.boite(x-3, x+3, 50, 96, ZB-3, ZB+3, F)
# consoles des poteaux : la passerelle repose sur les chevalets
for x in (XT0, XT1, -335.):
    y0 = 36
    L.barreau((x, y0, 340), (x, 96, 423), 6., 1.6, F, UX); L.boite(x-3, x+3, y0, 100, 415, 423, F)
L.fin()
L = Lot('Garde_corps'); YR = 97.4
for i, x in enumerate(range(-540, 541, 120)):
    if i == 3: L.barreau((x, YR, ZD-10), (x+3, YR, ZD+103), 5, 1.2, ('tole_rouillee', .3), UY)
    else: L.cyl((x, YR, ZD-2), (x, YR, ZD+101), 1.7, F, 6, False)
    L.boite(x-2.5, x+2.5, YP1-1.2, YP1, 423, 436, F)
L.cyl((X0, YR, ZD+102), (XS+84, YR, ZD+102), 2.1, LA, 8, False); L.cyl((XS+84, YR, ZD+102), (X1, YR, ZD+102), 2.1, LA, 8, False)
for z in (38, 70):
    for a, b in ((X0, 525), (592, X1)): L.cyl((a, YR, ZD+z), (b, YR, ZD+z), 1.2, F, 6, False)
L.boite(X0, 525, YR-.9, YR-.4, ZD, ZD+10, F, '-x+x'); L.boite(592, X1, YR-.9, YR-.4, ZD, ZD+10, F, '-x+x')
L.fin()
L = Lot('Gc_rue')
for x in np.arange(-390, 421, 135): L.cyl((x, 47.5, ZD-2), (x, 47.5, ZD+101), 1.7, F, 5, False)
L.cyl((-390, 47.5, ZD+102), (418, 47.5, ZD+102), 2.0, LA, 7, False); L.cyl((-390, 47.5, ZD+55), (418, 47.5, ZD+55), 1.2, F, 5, False); L.boite(-390, 418, 47, 48, ZD, ZD+9, F, '-x+x'); L.col(-390, 418, 46, 49, ZD, ZD+105); L.fin()
depot(-90, 150, 52, 94, ZD+.4, 3., 'cendre', 3, n=(6, 2)); depot(-600, -500, 50, 92, ZD+.2, 2.6, 'cendre', 4, n=(3, 2))
# échelles : du sol à la passerelle (+Y), puis de la passerelle à la plate-forme
def echelle_(x0, x1, y, z0, z1, n0=10.):
    E = Lot('Echelle')
    for x in (x0, x1): E.boite(x-.8, x+.8, y-2.6, y+2.6, z0, z1+92, F); E.tube([(x, y, z1+90), (x, y-4, z1+100), (x, y-22, z1+100), (x, y-22, z1)], 1.6, LA, 5)
    for i, z in enumerate(np.arange(z0+28, z1-8, 29.5)): E.cyl((x0, y, z), (x1, y, z), 1.3, ('acier_poli', .1) if i < 9 else 'acier', 5, False)
    for z in (z0+(z1-z0)*.45, z0+(z1-z0)*.85): E.boite(x0-.8, x1+.8, y-16, y-2.6, z-1.8, z+1.8, F, '-z+z') if False else [E.boite(x-1.5, x+1.5, y-16, y-2.4, z-1.8, z+1.8, F) for x in (x0, x1)]
    E.fin()
echelle_(524, 564, 112, 0, ZP)
L = Lot('Ech_attaches'); [L.boite(x-1.5, x+1.5, 96, 112, z-2, z+2, F) for x in (524, 564) for z in (ZD-5, ZP-4)]; L.fin()

# ================= 4. CHEVALET SUD : portique, galets sous le coude bas
L = Lot('Portique_sud'); PS = (-335., -200.)
for x in PS:
    for s in (-1, 1):
        y = s*31; top = 478
        L.cyl((x, y, 14), (x, y, top), 7.6, G, 10, False); [L.rev([(9, -5), (11.5, -2), (9, 5)], (x, y, z), UZ, G, 10, False) for z in (60, 232, 462)]
        L.rev([(17, 0), (16, 4), (10, 8), (8.5, 24)], (x, y, 14), UZ, G, 10, False)
        L.boite(x-18, x+18, y-18, y+18, 0, 14, ('pierre', .5), '-z', col=True)
        for u in (-1, 1): bout4(L, V3((x+u*13, y+s*4, 14)), UZ, 2.0)
        L.col(x-8, x+8, y-8, y+8, 0, top)
    L.boite(x-5, x+5, -31, 31, 454, 472, F); L.boite(x-5, x+5, -31, 31, 250, 262, F)
    L.barreau((x, -31, 262), (x, 31, 454), 4.4, 1.1, F, UX); L.barreau((x, 31, 262), (x, -31, 454), 4.4, 1.1, F, UX)
    for s in (-1, 1): L.prisme([(0, 254), (-s*26, 254), (0, 214)] if s > 0 else [(0, 254), (0, 214), (26, 254)], 2., G, base3((x+1, s*31, 0), UY, UX), True)
for y in (-31, 31):
    L.boite(PS[0]-12, PS[1]+12, y-6, y+6, 468, 480, F)
    L.couture((PS[0]-10, y-6, 474), (PS[1]+10, y-6, 474), 17, 1.2, F, -UY, True)
    for x, dx in ((PS[0], 34), (PS[1], -34)): L.barreau((x+math.copysign(7, dx), y, 404), (x+dx, y, 468), 5., 1.4, F, UY)
# galets et selle
GX = (-355., -318.)
for x in GX:
    L.rev([(3.2, -36), (3.2, -26), (10, -26), (10, 26), (3.2, 26), (3.2, 36)], (x, 0, 489), UY, ('acier_poli', .2), 10, True)
    for s in (-1, 1): L.boite(x-6, x+6, s*30-1.6, s*30+1.6, 480, 494, F); L.boite(x-2, x+2, s*27-1.2, s*27+1.2, 489, 496, 'bronze')
L.boite(-372, -300, -20, 20, 499, 503, ('acier', .3))
for x in (-362, -330, -310): L.boite(x-1.2, x+1.2, -19, 19, 503, 508+0, G)
# règle de course sur le portique : laiton gradué, deux traits rouges, index
L.boite(-372, -300, -38.6, -37, 478, 488, 'laiton'); [L.boite(x-.35, x+.35, -39.1, -38.4, 480, 487 if k % 5 == 0 else 484, 'encre') for k, x in enumerate(np.arange(-368, -302, 4.6))]
for x in (-352, -320): L.boite(x-.6, x+.6, -39.3, -38.5, 478, 488, 'encre_rouge')
L.add('peinture_rouge', [(-340, -38.5, 490), (-336, -38.5, 490), (-338, -38.5, 484)], [(0, 1, 2)])
L.fin()

# ================= 5. LE DESSOUS DE L'ARCHE : bielle-contrefiche et fanal de rue
L = Lot('Bretelle')
for x in (-150, 100, 340):
    p = en(sfil(x=x, z=ZT))[0]; L.rev([(R0+.4, -4), (R0+3.4, 0), (R0+.4, 4)], (x, 0, ZT), UX, ('fer_noir', .3), 18, False); L.boite(x-3, x+3, -3, 3, ZT-R0-11, ZT-R0-1, F); bout4(L, V3((x, -3, ZT-R0-6)), -UY, 1.6)
for y in (-2.4, 2.4):
    for a, b in (((XS+84, y, 838), (-150, y, 850)), ((-150, y, 850), (100, y, 788)), ((100, y, 788), (340, y, 850)), ((340, y, 850), (XN-80, y, 838))): L.cyl(a, b, 1.6, 'acier', 6, False)
L.cyl((100, 0, 788), (100, 0, 850), 3.0, F, 8, False); L.rev([(4.4, 0), (4.4, 7)], (100, 0, 786), UZ, 'laiton', 8)
# tendeur à lanterne sur la branche sud
a, b = V3((XS+84, 0, 838)), V3((-150, 0, 850)); c = a.lerp(b, .5); d = (b-a).normalized(); L.cyl(c-d*9, c+d*9, 3.4, LA, 6)
L.fin()
# fanal de pression : suspendu sous la bretelle, au-dessus du tram
L = Lot('Fanal')
L.cyl((100, 0, 786), (100, 0, 738), .7, 'fer_noir', 5, False)
for z in np.arange(738, 784, 8): L.rev([(1.6, -1), (2.4, 0), (1.6, 1)], (100, 0, z), UZ, 'fer_noir', 6, False)
L.rev([(24, 0), (21, 5), (11, 12), (4, 17), (3, 22)], (100, 0, 722), UZ, ('cuivre', .4), 10); L.rev([(4, 0), (18, 5), (18, 9), (6, 12)], (100, 0, 686), UZ, ('fer_noir', .4), 10)
for a in np.arange(6)*pi/3: L.cyl((100+17*cos(a), 17*sin(a), 696), (100+17*cos(a), 17*sin(a), 724), 1., LA, 5, False)
L.rev([(14, 0), (14, 25)], (100, 0, 697), UZ, 'signal_rouge', 10); L.rev([(16, 0), (16, 27)], (100, 0, 695), UZ, 'verre', 10, False)
L.fin(); lampe((100, 0, 709), 34., (1., .3, .15), 8., groupe='signal')

# ================= 6. SOUPAPE ET SIFFLET au sommet nord
L = Lot('Soupape'); XSV = 420.; C = 'cuivre'
L.rev([(16, 0), (13, 9), (11.5, 19), (17, 20), (17, 26)], (XSV, 0, ZT+R0-8), UZ, ('bronze', .35), 12)
L.rev([(12, 0), (12, 20), (15, 22), (15, 26), (8, 28), (8, 38)], (XSV, 0, ZT+R0+16), UZ, ('bronze', .3), 14)
[bout4(L, V3((XSV+13.6*cos(a), 13.6*sin(a), ZT+R0+20)), UZ, 1.4) for a in np.arange(8)*pi/4]
L.tube(coudes([(XSV, -6, ZT+R0+26), (XSV, -30, ZT+R0+26), (XSV, -30, 999)], 8), 6., C, 10, False, True)      # échappement
L.rev([(5.6, -2), (9, 0), (5.6, 2)], (XSV, -30, 996), UZ, 'laiton', 10, False)
pivL = (XSV+18, 0, ZT+R0+44)
L.boite(XSV+8, XSV+22, -6, 6, ZT+R0+25, ZT+R0+44, G); L.cyl((XSV+18, -8, pivL[2]), (XSV+18, 8, pivL[2]), 1.4, 'acier_poli', 7)
L.fin()
lev = pivot('levier_soupape', pivL, None, -UY, x=UX)
with pris(lev):
    L = Lot('Levier')
    L.barreau((XSV+26, 0, pivL[2]), (XSV-70, 0, pivL[2]), 3.8, 2.2, 'acier', UZ); L.cyl((XSV, 0, pivL[2]-11), (XSV, 0, pivL[2]), 2.4, 'acier_poli', 8)
    L.rev([(3, -9), (9.6, -6), (9.6, 6), (3, 9)], (XSV-58, 0, pivL[2]-11), UZ, ('fonte', .4), 12); L.cyl((XSV-58, 0, pivL[2]-2), (XSV-58, 0, pivL[2]+4), 1.2, 'laiton', 6)
    for x in (XSV-30, XSV-38, XSV-46): L.boite(x-.4, x+.4, -1.8, 1.8, pivL[2]+1, pivL[2]+2.4, 'encre')
    L.fin()
L = Lot('Sifflet')                                                       # sifflet d'alarme, sur le même collecteur
L.rev([(5.6, 0), (5.6, 10), (3, 12), (3, 25)], (340, 0, ZT+R0-8), UZ, ('laiton', .2), 10)
L.rev([(8, 0), (7.6, 3), (7.6, 24), (8.4, 26), (3, 34), (1, 40)], (340, 0, ZT+R0+13), UZ, ('laiton', .15), 12); L.rev([(7.2, -1), (8.8, 0), (7.2, 1)], (340, 0, ZT+R0+26), UZ, 'acier', 12, False)
L.fin()

# ================= 7. VANNE DE SECTIONNEMENT, sur le tronçon sud, avec son massif et sa tringle
brides(-532, 8, 52, 9); brides(-408, 8, 52, 9)
L = Lot('Vanne_corps')
L.rev([(42, -51), (46, -40), (46, -34), (50, -30), (55, -14), (57, 0), (55, 14), (50, 30), (46, 34), (46, 40), (42, 51)], (XV, 0, H), UX, ('fonte', .45), 20, False)
L.rev([(34, 0), (34, 20), (40, 22), (40, 30), (28, 33), (28, 72), (36, 74), (36, 82), (15, 85), (12, 98)], (XV, 0, H+55), UZ, ('fonte', .4), 18, False)
[bout4(L, V3((XV+37*cos(a), 37*sin(a), H+55+30)), UZ, 1.9) for a in np.arange(8)*pi/4]
[bout4(L, V3((XV+32*cos(a), 32*sin(a), H+55+82)), UZ, 1.8) for a in np.arange(8)*pi/4]
L.rev([(17, 0), (17, 6), (9, 8)], (XV, 0, H+55+96), UZ, ('bronze', .35), 12)                     # presse-étoupe
for s in (-1, 1):                                                        # arcade
    L.prisme([(s*26, 682), (s*35, 682), (s*31, 724), (s*23, 724)] if s > 0 else [(-35, 682), (-26, 682), (-23, 724), (-31, 724)], 9., G, base3((XV, 4.5, 0), UX, -UY), True)
    L.boite(XV+s*27-6, XV+s*27+6, -6, 6, 676, 686, G)
L.boite(XV-33, XV+33, -8, 8, 720, 727, G); [bout4(L, V3((XV+s*26, 0, 727)), UZ, 2.0) for s in (-1, 1)]
# massif et colonne de fonte : le tube ne porte pas la vanne
L.boite(XV-48, XV+48, -48, 48, 0, 41, ('brique', .55), '-z', col=True); L.boite(XV-52, XV+52, -52, 52, 36.5, 46.5, ('pierre', .5), col=True)
for x in (XV-28, XV+28): L.barreau((x, -48.6, 2), (x+8, -48.6, 37), 5., 1.2, ('tole_rouillee', .3), UY)
L.rev([(27, 45), (22, 54), (12, 74), (10, 250), (10, 410), (13, 430), (24, 462), (28, 470), (28, 476)], (XV, 0, 0), UZ, ('fonte', .45), 12, False)
L.boite(XV-30, XV+30, -34, 34, 470, 483, ('fonte', .4)); L.prisme([(-30, 483), (30, 483), (24, 494), (-24, 494)], 56, ('fonte', .4), base3((XV, 28, 0), UX, -UY), True)
[bout4(L, V3((XV+s*19, -30, 476)), -UY, 2.2) for s in (-1, 1)]
L.col(XV-12, XV+12, -12, 12, 45, 470)
L.fin()
# by-pass d'égalisation, côté passerelle
L = Lot('By_pass'); L.tube(coudes([(-522, -44, H+22), (-522, -66, H+22), (-418, -66, H+22), (-418, -44, H+22)], 10), 4.6, C, 8, False, True)
L.rev([(8, -6), (9.5, 0), (8, 6)], (XV, -66, H+22), UX, ('bronze', .4), 10, False); L.cyl((XV, -66, H+22), (XV, -66, H+52), 1.6, 'acier_poli', 6); L.fin(); roulette((XV, -66, H+52), UZ, 14, 'laiton', 4)
# tas de frappe
L = Lot('Tas'); L.boite(-393, -377, -46, -38, H-4, H+5, ('acier_poli', .5)); [bout4(L, V3((x, -46, H)), -UY, 1.1) for x in (-391, -379)]; L.fin()
# chapeau -> écrou -> train z72/z12 -> arbre horizontal -> tringle -> réducteur au sol
AXG = Matrix.Translation((XV, 0, 732))                                   # écrou et roue
TRAIN = []
nut = pivot('ecrou', (XV, 0, 732), None, UZ)
RA = AXG@Matrix.Identity(4)
B, ph = engrener(AXG, .8, 72, 12, -pi/2, 0.)
with pris(nut):
    nu(roue('Roue_z72', .8, 72, 5., AXG, 'bronze', 0., bras=6, trou=4.5, moyeu=9., k=2))
pig = pivot('pignon_haut', B@V3((0, 0, 0)), None, UZ)
with pris(pig):
    nu(roue('Pignon_z12', .8, 12, 7., B@Matrix.Rotation(ph, 4, 'Z'), 'acier', 0., trou=1.9, k=2))
    L = Lot('Axe_pignon'); L.cyl(B@V3((0, 0, -8)), B@V3((0, 0, 24)), 1.9, 'acier_poli', 10); L.fin()
L = Lot('Ecrou'); L.rev([(8, 0), (8, 8), (6, 10), (6, 13)], (XV, 0, 729), UZ, ('bronze', .3), 8); L.fin()
vis_ = pivot('vis', (XV, 0, 742), None, UZ)
with pris(vis_):
    L = Lot('Vis_vanne'); L.cyl((XV, 0, 640), (XV, 0, 808), 4., ('acier', .2), 10)
    for z in np.arange(742, 806, 5.): L.rev([(3.9, -.9), (5, 0), (3.9, .9)], (XV, 0, z), UZ, 'acier_poli', 8, False)
    for k, z in enumerate((752, 768, 786)): L.rev([(3.6, -1.4), (5.6, 0), (3.6, 1.4)], (XV, 0, z), UZ, 'peinture_rouge' if k else 'email_blanc', 8, False)
    L.rev([(6, 0), (6, 5), (3, 8)], (XV, 0, 806), UZ, 'laiton', 8); L.fin()
P0_ = B@V3((0, 0, 24))                                                     # renvoi d'angle au-dessus du pignon
L = Lot('Renvois')
def boite_renvoi(p): L.boite(p[0]-8, p[0]+8, p[1]-8, p[1]+8, p[2]-8, p[2]+8, ('fonte', .4)); [bout4(L, V3((p[0]+s*5, p[1]-8, p[2]+5)), -UY, 1.2) for s in (-1, 1)]; L.boite(p[0]-10, p[0]+10, p[1]-10, p[1]+10, p[2]-10, p[2]-8, F)
boite_renvoi((XV, P0_.y, 765)); boite_renvoi((XV, -96, 765))
L.cyl((XV, P0_.y-8, 765), (XV, -88, 765), 3., 'acier', 10, False)
L.rev([(2.6, -3), (5.6, 0), (2.6, 3)], (XV, -66, 765), UY, 'laiton_mat', 10, False); L.boite(XV-2, XV+2, P0_.y, -88, 752, 756, F)
for z in (745, 540, 345, 205):                                          # joints de cardan et paliers
    L.rev([(5.6, -5), (6.6, 0), (5.6, 5)], (XV, -96, z), UZ, 'acier', 8, False); L.cyl((XV-7, -96, z), (XV+7, -96, z), 1.6, 'acier_poli', 6)
L.cyl((XV, -96, 175), (XV, -96, 757), 2.8, 'acier', 10, False)
# fourreau de tôle sur la partie basse et poteau porteur
L.boite(XV-3, XV+3, -88, -82, 150, 757, F); L.boite(XV-13, XV+13, -84, -82, 150, 430, ('tole', .5), '-x+x')
for z in (170, 290, 430, 600, 700): L.boite(XV-10, XV+10, -100, -82, z-3, z+3, F); L.rev([(4.6, 0), (4.6, 7)], (XV, -96, z-3.5), UZ, 'bronze', 8)
L.barreau((XV, -82, 430), (XV, -12, 480), 5., 1.4, F, UX); L.barreau((XV, -82, 640), (XV, -40, 692), 5., 1.4, F, UX)
L.fin()
# réducteur au pied : z12 sur le volant, z36 sur la tringle
RED = base3((XV, -104, 115), UX, -UY)                                      # plan XZ, Z local vers -Y
B2, ph2 = engrener(RED, .8, 12, 36, pi/2, 0.)
volp = pivot('volant_red', (XV, -104, 115), None, -UY, x=UX)
redp = pivot('roue_red', B2@V3((0, 0, 0)), None, -UY, x=UX)
with pris(volp):
    nu(roue('Red_z12', .8, 12, 4., RED, 'acier', 0., trou=1.6, k=2))
    L = Lot('Volant_red'); L.cyl((XV, -93, 115), (XV, -124, 115), 2.6, 'acier_poli', 10)
    Q = base3((XV, -124, 115), UX, -UY)
    t = np.linspace(0, 2*pi, 25)[:-1]; L.tube([Q@V3((50*cos(a), 50*sin(a), 0)) for a in t], 3.2, ('peinture_rouge', .35), 6, True)
    for k in range(6): a = k*pi/3+.2; L.barreau(Q@V3((7*cos(a), 7*sin(a), 0)), Q@V3((48*cos(a), 48*sin(a), 0)), 4., 2.4, ('peinture_rouge', .35), -UY)
    L.rev([(8, -4), (9, 0), (8, 4)], (XV, -124, 115), -UY, ('fonte', .4), 10); L.rev([(3, 0), (3, 5), (1.6, 8)], (XV, -128, 115), -UY, 'laiton', 6)
    for a in (rad(112), rad(292)): L.rev([(3.5, -9), (3.6, 0), (3.5, 9)], Q@V3((50*cos(a), 50*sin(a), 0)), Q.to_3x3()@V3((-sin(a), cos(a), 0)), ('acier_poli', .05), 8, False)   # secteurs polis
    L.fin()
with pris(redp):
    nu(roue('Red_z36', .8, 36, 3.4, B2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', 0., bras=5, trou=2.6, moyeu=4., k=2))
    L = Lot('Axe_red'); L.cyl(B2@V3((0, 0, -8)), B2@V3((0, 0, 4)), 2.4, 'acier_poli', 8); L.fin()
L = Lot('Carter')
L.boite(XV-30, XV+30, -96, -94, 72, 162, ('peinture_verte', .5)); 
for x0, x1, z0, z1 in ((XV-30, XV-23, 72, 162), (XV+23, XV+30, 72, 162), (XV-23, XV+23, 72, 80)): L.boite(x0, x1, -112, -96, z0, z1, ('peinture_verte', .5))
L.boite(XV-32, XV+32, -112, -94, 162, 170, ('peinture_verte', .4)); [bout4(L, V3((x, -112, z)), -UY, 1.6) for x in (XV-26.5, XV+26.5) for z in (78, 118, 156)]
L.boite(XV-7, XV+7, -96, -88, 68, 72, F); L.boite(XV-11, XV+11, -96, -74, 0, 6, ('pierre', .5), col=True); L.boite(XV-5, XV+5, -96, -84, 5, 74, F)
for x in (XV-24, XV+24): L.barreau((x, -90, 74), (x+math.copysign(14, x-XV), -90, 6), 4., 1.6, F, UY)
L.col(XV-32, XV+32, -128, -84, 62, 170)
L.fin()
# cliquet et serrure à trois gâches plombées, chaîne passée dans un bras du volant
L = Lot('Serrure')
L.boite(XV+34, XV+56, -108, -101, 128, 142, ('acier', .3)); [L.boite(XV+38+6*k, XV+42+6*k, -109.2, -108, 132, 136, 'trou') for k in range(3)]; [bout4(L, V3((XV+x, -108, z)), -UY, .9) for x in (36, 54) for z in (130, 140)]
P = lissage([V3((XV+52, -106, 128)), V3((XV+48, -120, 106)), V3((XV+32, -128, 98)), V3((XV+20, -126, 108))], 40)
for i, (a, b) in enumerate(zip(P, P[1:])): e = (b-a)*.2; L.barreau(a-e, b+e, 2.3, .9, 'fer_noir', UY if i % 2 else UZ, False)
L.rev([(2.6, -1), (2.6, 1)], (XV+20, -126, 108), UY, ('zinc', .6), 8)
L.barreau((XV-6, -116, 140), (XV+4, -116, 150), 2, 1, 'acier'); L.fin()
affiche(pan((XV+62, -93, 0)), 0, 188, 'cons_volant_vannier', 46, None, y=0)
L = Lot('Affiche_pied'); L.boite(XV+38, XV+86, -92, -90, 186, 214, ('tole', .5)); L.boite(XV-2, XV+42, -95, -85, 196, 204, F); L.fin()

# ================= 8. CHAÎNE DE L'EAU au point bas nord : pot, purgeur, essai, tablette aux burettes
L = Lot('Pot_purge'); XC = 580.; YC = -26.; DZ = 18.
L.rev([(4, -2), (13, 0), (15, 3), (15, 40)], (XC, 0, 455-DZ), UZ, ('fonte', .45), 14, False); L.rev([(17.6, 0), (17.6, 5), (15, 5.4)], (XC, 0, 461-DZ), UZ, ('fonte', .4), 14); [bout4(L, V3((XC+16.2*cos(a), 16.2*sin(a), 461-DZ)), -UZ, 1.1) for a in np.arange(8)*pi/4]
L.cyl((XC, 0, 476), (XC, 0, 500), 8, ('fonte', .4), 10)
def tb(pts, r, m=C, c=8, n=6): L.tube(coudes(pts, c), r, m, n, bouts=True)
tb([(XC, 0, 438), (XC, 0, 410), (XC, YC, 392), (XC, -44, 392), (XC, -44, 172)], 3.)
for z in (384, 290, 200): L.boite(PN[1]+5, XC+4, -46.5 if z < 390 else -46.5, -42.5, z-1.4, z+1.4, F); L.rev([(4.5, -2), (4.5, 2)], (XC, -44, z), UZ, 'laiton_mat', 6)
# purgeur à cloche : corps de fonte, couvercle boulonné
L.rev([(9, 0), (14, 4), (14, 28), (17, 30), (17, 35), (12, 38), (4, 40)], (XC, -44, 120), UZ, ('fonte', .4), 14)
[bout4(L, V3((XC+15*cos(a), -44+15*sin(a), 155)), UZ, 1.3) for a in np.arange(6)*pi/3+.2]
L.cyl((XC, -44, 172), (XC, -44, 160), 4., ('laiton', .3), 8)
L.boite(XC-9, XC+9, -59.4, -58, 131, 139, 'laiton_mat')
tb([(XC, -44, 120), (XC, -44, 76), (XC, -44, 4)], 2.6)
L.rev([(4.6, -2), (4.6, 2)], (XC, -44, 98), UZ, 'laiton', 6)
# robinet d'essai et tablette
tb([(XC, -44, 82), (XC+16, -44, 82), (XC+16, -56, 82), (XC+16, -56, 72)], 1.6, ('laiton', .2), 4, 7)
L.boite(XC-12, XC+22, -66, -40, 40, 43, ('tole_rouillee', .35)); L.barreau((XC-8, -44, 18), (XC-8, -62, 40), 3., 1., F, UX); L.barreau((XC+8, -44, 18), (XC+8, -62, 40), 3., 1., F, UX); L.boite(XC-10, XC+10, -46, -42, 14, 46, F); L.boite(PN[1]+5, XC-9, -45, -41, 30, 34, F)
for k, (x, h) in enumerate(((-6, 15), (6, 19), (14, 12))):
    L.rev([(3.4, 0), (4, 2), (4, h*.6), (1.6, h*.8), (1.3, h)], (XC+x, -56+k*1.5, 43), UZ, ('cuivre', .4) if k != 1 else ('fer_blanc', .5), 8); L.cyl((XC+x, -56+k*1.5, 43+h*.82), (XC+x+5, -58+k*1.5, 43+h*1.1), .45, 'laiton', 5)
L.boite(XC-10, XC+14, -66.3, -65.6, 36, 39, 'laiton_mat')
L.col(XC-17, XC+17, -62, -30, 0, 180)
L.fin()
roulette((XC+16, -56, 87), UZ, 4.6, 'laiton', 4)
L = Lot('Tige_essai'); L.cyl((XC+16, -56, 80), (XC+16, -56, 89), .8, 'acier_poli', 6); L.fin()

# ================= 9. PRESSION : piquage sur la jambe nord, siphon, cadran à hauteur d'yeux
L = Lot('Piquage')
L.rev([(9, 0), (7.6, 9), (11, 10), (11, 13), (6, 15), (5, 20)], (XN, -R0+1, 600), -UY, ('bronze', .35), 10); L.cyl((XN, -R0-18, 600), (XN, -R0-18, 588), 2.4, 'laiton', 6)
L.tube(coudes([(XN, -R0-19, 600), (XN, -62, 600), (XN, -62, 500), (PN[0]-20, -46, 400), (PN[0]-20, -46, 184)], 9), 1.4, C, 6, False, True)
for a in np.linspace(0, 2*pi, 10): pass
L.tube([(PN[0]-20+6*sin(a), -46.5, 195+6*cos(a)) for a in np.linspace(0, 2*pi, 12)], 1.3, C, 6)
for z in (250, 330): L.boite(PN[0]-22, PN[0]-2, -47.5, -40, z-1.2, z+1.2, F)
L.boite(PN[0]-24, PN[0]-4, -45, -38, 138, 170, F); L.boite(PN[0]-6, PN[0]-2, -44, -36, 144, 164, F)
L.fin()
roulette((XN, -R0-20, 588), -UZ, 9, 'peinture_rouge', 4)
CA = base3((PN[0]-20, -47, 154), UX, -UY); cadran(CA, 15, 25, 17, 15.8, 25, animer=(.035, .8))
L = Lot('Ferrures_cad'); L.cyl((PN[0]-20, -47, 169), (PN[0]-20, -46, 184), 1.6, 'laiton', 6); L.fin()

# ================= 10. LUMIÈRE, PLAQUES, SIGNES D'USURE
def applique_(x, y, z, d=-1):
    L = Lot('Applique'); L.tube(coudes([(x, y, z), (x, y+d*16, z), (x, y+d*16, z-6)], 4), 1.2, 'fer_noir', 6, False, True); L.rev([(13, 0), (12, 1.4), (5.5, 6), (3, 9)], (x, y+d*16, z-18), UZ, ('peinture_verte', .45), 12, False); L.rev([(12.4, .1), (5, 5), (.6, 6.4)], (x, y+d*16, z-17.9), UZ, 'email_blanc', 12, False); L.fin()
    A = Lot('Ampoule'); A.rev([(2.4, 0), (2.4, 3)], (x, y+d*16, z-14), UZ, 'laiton', 6); A.rev([(.5, 0), (3.4, 2.5), (3.4, 4.5), (1.6, 7)], (x, y+d*16, z-20), UZ, 'verre_ambre', 7); A.rev([(.9, 0), (.9, 4)], (x, y+d*16, z-18), UZ, 'lampe', 5); A.fin(); lampe((x, y+d*16, z-18), 48., (1., .62, .26), 7.)
applique_(PS[0], -36, 252); applique_(PN[1], -35, 272)
affiche(pan((PN[0]-26, -44.6, 0)), 0, 262, 'prop_artere', 48, None, y=-.2)
L = Lot('Sup_plaques'); L.boite(PN[0]-50, PN[0]-2, -43, -41, 258, 298, ('tole', .5)); L.boite(PN[0]-8, PN[0], -41, -36, 270, 278, F); L.boite(PS[1]+6, PS[1]+58, -40, -38, 148, 184, ('tole', .5)); L.boite(PS[1]+4, PS[1]+10, -38, -31, 160, 170, F); L.fin()
affiche(pan((PS[1]+32, -40, 0)), 0, 150, 'cons_conduite_nuit', 44, None, y=-.2)
L = Lot('Vanne_plaque'); L.boite(XV-10, XV+10, -15, -10.6, 396, 416, ('laiton_mat', .2)); L.fin(); panneau('prop_vanne', (XV, -15.3, 406), -UY, 16)
affiche(pan((PN[1], -YM-6, 0)), 0, 340, 'cons_soupape', 44, None, y=-.2)
# glaçons sous la passerelle et la boucle, coulures
L = Lot('Glacons')
for x, y, l in ((-330, 97, 21), (-190, 97, 36), (-118, 52, 14), (-70, 97, 17), (44, 97, 12), (170, 52, 28), (263, 97, 19), (355, 52, 13)): L.cyl((x, y, 424 if y > 90 else 424), (x+.6, y, 424-l), 1.4+l*.02, 'verre', 5, False, .2)
for x, l in ((-20, 26), (180, 17), (290, 33)): L.cyl((x, 0, ZT-R0+1), (x+.6, 0, ZT-R0-l), 1.2+l*.015, 'verre', 5, False, .15)
L.fin()
# tabouret vissé au massif chaud : on s'y adosse
L = Lot('Siege'); L.boite(XV+56, XV+86, -20, 20, 44, 49, ('tole_rouillee', .3)); [L.boite(x-2, x+2, y-2, y+2, 0, 44, F, '-z') for x in (XV+60, XV+82) for y in (-16, 16)]; [L.boite(XV+50, XV+58, y-1.5, y+1.5, 40, 44, F) for y in (-12, 12)]; L.col(XV+56, XV+86, -20, 20, 0, 49); L.fin()

# ================= 11. COLLISIONS, ÉMETTEURS, ANCRES, CYCLES
L = Lot('Corps'); L.col(X0, X1, YP0, YP1, 424, ZD); L.col(X0, 525, 97.5, 100, ZD, ZD+105); L.col(592, X1, 97.5, 100, ZD, ZD+105); L.col(410, 570, 47, 108, ZP-6, ZP); L.col(410, 414, 47, 108, ZP, ZP+102); L.col(410, 570, 105, 109, ZP, ZP+102)
L.col(X0, -408, -38, 38, 500, 578); L.col(560, X1, -38, 38, 500, 578); L.col(XV-56, XV+56, -56, 56, 500, 680)
L.col(522, 566, 109, 115, 0, ZP+92)
L.fin()
vapeur((XSV, -30, 999), (0, 0, 1), 1.6, .12, 4.2, 'vapeur', .12); vapeur((XV+14, -6, H+165), (.6, -.2, .5), .25, .03, .8, 'vapeur')
vapeur((XC, -44, 4), (0, -.3, -1), .45, .05, .7, 'vapeur', .09); vapeur((XC+16, -56, 70), (0, 0, -1), .3, .02, .4, 'goutte'); vapeur((XN+14, 0, 508), (0, 0, -1), .2, .04, .3, 'goutte'); vapeur((XS-25, -30, H-28), (-.2, -.4, -.3), .25, .06, .5, 'vapeur')
ancre('interaction', (XV, -170, 115), (0, 1, 0), action='manoeuvrer_vanne'); ancre('poste', (XV, -185, 0), (0, 1, 0), metier='vannier')
ancre('interaction', (XC+10, -95, 82), (0, 1, 0), action='purger'); ancre('interaction', (PN[0]-20, -96, 154), (0, 1, 0), action='lire_pression')
ancre('interaction', (544, 145, 0), (0, -1, 0), action='echelle', sens='monter'); ancre('interaction', (544, 85, ZD), (0, 1, 0), action='echelle', sens='descendre')
ancre('interaction', (544, 85, ZD+1), (0, 1, 0), action='echelle', sens='monter'); ancre('poste', (440, 78, ZP+1), (0, -1, 0), metier='vannier')
ancre('chemin', (X0+12, 78, ZD), id='a', liens='b'); ancre('chemin', (-184, 75, ZD), id='b', liens='a,c'); ancre('chemin', (X1-12, 75, ZD), id='c', liens='b')
ancre('assise', (XV+71, 0, 49), (1, 0, 0)); ancre('accroche', (100, -6, 786), (0, 0, -1), sorte='lanterne'); ancre('accroche', (-100, 96, 366), (0, 0, -1), sorte='affiche')

def pose_repos(t):
    u = (t*3) % 1; a = 5.5*math.exp(-((u-.45)/.1)**2)+.7*sin(2*pi*t*6)*(0 if .3 < u < .65 else 1)
    tourner(lev, z=a-(0 if t < 1 else 0))
def pose_travail(t):
    q = .5-.5*cos(2*pi*t)                                     # un quart de tour d'écrou et retour
    tourner(volp, z=360*3*q); tourner(redp, z=-120*3*q/1*1); tourner(pig, z=-120*3*q); tourner(nut, z=20*3*q); placer(vis_, dz=1.2*q*(60*3/360))
cycle('repos', 9., pose_repos)
cycle('travail', 10., pose_travail)
exporter(dict(titre='Artère de 600, lyre de la rue des Chandeliers', resume='Boucle de dilatation en arche, vanne de sectionnement à réducteur au pied, soupape qui souffle', fiche='docs/energie/reseau-vapeur/purges-fuites-et-dilatation.md', pression='16 bar'), taille=(1200, 0, 1000),
    tolerer=('Cadran_encre', 'Cadran_encre_rouge', 'Aiguille', 'Graduation', 'Texte'))
