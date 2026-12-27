"""Pelle du chauffeur : 120 cm, 4 kg à vide, 8 kg de houille par pelletée (132 J).
Poignée en D (main droite, origine), manche de tube Ø 36, gant d'acier poli à la prise gauche, manchon de réparation boulonné,
douille rivée qui file en langue sur le fond. La lame est mangée à droite : le chauffeur jette en tordant le poignet, toujours du même côté.
La broche verrouille le collet dans le poignet à retournement du gabarit (BES-GAB-CHAUF-02). Matricule frappé au fond : III-6158 limé, 0417 dessous.
Origine au centre de la prise droite, lame vers -Y et le bas."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('pelle_charbon', 'objet')
rg = np.random.default_rng(417)

A = math.radians(27.); B = math.radians(10.)
d = V3((0, -math.cos(A), -math.sin(A)))      # axe du manche, vers la lame
n = V3((0, -math.sin(A), math.cos(A)))       # dessus du manche
e = V3((0, -math.cos(B), -math.sin(B)))      # fond de la lame, vers le tranchant
w = V3((0, -math.sin(B), math.cos(B)))       # normale du fond
X = V3((1, 0, 0))
def P(s, h=0., x=0.): return d*s+n*h+X*x
O = P(85.) - w*1.75                          # arrière du fond (dessus de tôle), le tube repose dessus
def W(u, v, h=0.): return O+X*u+e*v+w*h

def marque(o, suie=.3, huile=0.):
    o['suie'] = suie; o['huile'] = huile; return o
def solide(nom, V, F, mat, lisse=40.):
    """maillage fermé ; retourne les faces si le volume sort négatif"""
    V = [V3(v) for v in V]; vol = 0.
    for f in F:
        for i in range(1, len(f)-1): vol += V[f[0]].dot(V[f[i]].cross(V[f[i+1]]))
    if vol < 0: F = [f[::-1] for f in F]
    return maillage(nom, [tuple(v) for v in V], F, mat, lisse=lisse)
def dalle(nom, pts, nrm, ep, mat, lisse=35.):
    """contour plan extrudé de ep le long de nrm"""
    pts = [V3(p) for p in pts]; k = len(pts); V = pts+[p+V3(nrm)*ep for p in pts]
    F = [list(range(k))[::-1], list(range(k, 2*k))]+[[i, (i+1) % k, k+(i+1) % k, k+i] for i in range(k)]
    return solide(nom, V, F, mat, lisse)
def tube(nom, s0, s1, r, mat, n_=10, x=0.):
    return tour(nom, [(0,0), (r-.12,0), (r,.12), (r,s1-s0-.12), (r-.12,s1-s0), (0,s1-s0)], repere(P(s0, 0, x), d), mat, n_)

# ================================ LA LAME : tôle formée, joues qui meurent vers le tranchant
def lisse_(a, b, t): q = max(0., min(1., (t-a)/(b-a))); return q*q*(3-2*q)
def demi(t): return 14.6+1.4*t
def haut(t): return .12+7.8*(1-lisse_(.16, .86, t))
def vmax(u):
    """tranchant : le coin droit est mangé, le gauche à peine arrondi, deux ébréchures"""
    v = 35.6 - 5.8*lisse_(-1., 15., u)**1.35 - 1.6*lisse_(11.5, 16.5, -u)
    v -= 1.1*math.exp(-((u-6.2)/.8)**2) + .6*math.exp(-((u+8.5)/.5)**2)
    return v
def creux(u, v):
    """bosses reçues sur la sole du foyer"""
    return -.45*math.exp(-((u-6)**2+(v-22)**2)/14.) - .3*math.exp(-((u+8)**2+(v-10)**2)/9.) + .25*math.exp(-((u+3)**2+(v-27)**2)/6.)
UU = [-1., -.985, -.93, -.66, -.38, -.1, .2, .42, .62, .80, .93, .985, 1.]     # colonnes en travers ; les trois de chaque bord font la joue
def profil(t):
    a = demi(t); h = haut(t); out = []
    for q in UU:
        s = 1 if q > 0 else -1; m = abs(q)
        if m >= .999: u, z = s*(a+.24*h), h
        elif m >= .98: u, z = s*(a+.10*h), h*.48
        elif m >= .92: u, z = s*(a-.55), .05*h
        else: u, z = q*a, 0.
        out.append((u, z))
    return out
T = [0, .06, .14, .24, .34, .44, .54, .64, .72, .80, .87, .92, .96, 1.]
EP = .38
def point(u, z, t, dz=0., bord=False):
    v = t*vmax(max(-16., min(16., u))); return W(u, v, z+creux(u, v)+dz)
top = []; bot = []
for t in T:
    pr = profil(t)
    for i, (u, z) in enumerate(pr):
        # dessous : décalé vers le dehors, le long de la normale du profil
        a_ = pr[max(i-1, 0)]; b_ = pr[min(i+1, len(pr)-1)]; tx, tz = b_[0]-a_[0], b_[1]-a_[1]; L = math.hypot(tx, tz) or 1; nx, nz = tz/L, -tx/L
        eb = EP if t < .9 else EP*(1-.75*lisse_(.9, 1., t))   # tranchant affûté par le frottement
        top.append(point(u, z, t)); bot.append(point(u+nx*eb, z+nz*eb, t))
NU = len(UU); NT_ = len(T); N0 = NU*NT_
V = top+bot; F_int = []; F_ext = []
for j in range(NT_-1):
    for i in range(NU-1):
        a = j*NU+i; F_int.append([a, a+1, a+NU+1, a+NU]); F_ext.append([N0+a, N0+a+NU, N0+a+NU+1, N0+a+1])
chants = []
for j in range(NT_-1):
    for i in (0, NU-1):
        a = j*NU+i; q = [a, a+NU, N0+a+NU, N0+a]; chants.append(q if i == 0 else q[::-1])
for i in range(NU-1): chants.append([i+1, i, N0+i, N0+i+1])
nez = []
for i in range(NU-1): a = (NT_-1)*NU+i; nez.append([a, a+1, N0+a+1, N0+a])
# sens : on mesure le volume de la coque entière puis on applique à chaque morceau
def vol_(F):
    s = 0.
    for f in F:
        for i in range(1, len(f)-1): s += (V[f[0]]-O).dot((V[f[i]]-O).cross(V[f[i+1]]-O))
    return s
inv = vol_(F_int+F_ext+chants+nez) < 0
def morceau(nom, F, mat, lisse=50.):
    idx = sorted({i for f in F for i in f}); mp = {i: k for k, i in enumerate(idx)}
    F = [[mp[i] for i in (f[::-1] if inv else f)] for f in F]
    return maillage(nom, [tuple(V[i]) for i in idx], F, mat, lisse=lisse)
marque(morceau('Lame_dedans', F_int, 'fer_noir'), .75)
marque(morceau('Lame_dessous', F_ext, 'tole_rouillee'), .5)
morceau('Lame_chants', chants+nez, 'acier', 40.)

from mathutils.bvhtree import BVHTree
_bvh = BVHTree.FromPolygons([tuple(v) for v in V], F_int)
def sol(u, v, h=.025):
    """point posé à h au-dessus de la tôle telle qu'elle est maillée"""
    p = _bvh.ray_cast(W(u, v, 4.), -w)[0]
    return (p+w*h) if p is not None else W(u, v, creux(u, v)+h)
def a_plat(nom, pts, mat):
    q = maillage(nom, [tuple(p) for p in pts], [list(range(len(pts)))], mat, lisse=30.)
    if q.data.polygons[0].normal.dot(w) < 0: q.data.flip_normals()
    return q

# bande décapée par la houille : large du côté mangé, liseré de l'autre
def bande_u(u): return 1.3+4.6*lisse_(-3., 13., u)+.9*math.sin(u*1.7)*math.sin(u*.63+1)
us = [-14.9, -13.3, -11.2, -9, -8.5, -8, -5.5, -3, -.5, 2, 4, 5.4, 6.2, 7, 8.6, 10.5, 12.5, 14, 15.1]
VV = []; FF = []
for u in us:
    vm = vmax(u); b = max(.7, bande_u(u)+float(rg.uniform(-.5, .5)))
    for k, v in enumerate((vm-b, vm-b*.55, vm-.02)): VV.append(sol(u, min(v, vm-.05), (.02, .09, .03)[k]))
for i in range(len(us)-1):
    a = i*3; FF += [[a, a+3, a+4, a+1], [a+1, a+4, a+5, a+2]]
o_ = maillage('Decapage', [tuple(v) for v in VV], FF, 'acier_poli', lisse=60.)
if o_.data.polygons[0].normal.dot(w) < 0: o_.data.flip_normals()
o_['suie'] = .1
# rayures : toutes dans le sens du geste, obliques vers le coin mangé
for k in range(16):
    u = float(rg.uniform(-9, 12)); v = float(rg.uniform(15, vmax(u)-bande_u(u)-1)); L = float(rg.uniform(2.5, 7)); ang = float(rg.uniform(.08, .3)); e_ = float(rg.uniform(.07, .17))
    a_ = np.array((u, v)); dv = np.array((math.sin(ang), math.cos(ang)))*L; pe = np.array((dv[1], -dv[0]))/L*e_
    pts = [a_, a_+dv*.5+pe, a_+dv, a_+dv*.5-pe]
    a_plat('Rayure', [sol(float(p[0]), float(p[1]), -.14 if k_ == 0 else .025) for k_, p in enumerate(pts)], 'tole')['suie'] = .15

# ---------------- dosseret et ourlets roulés
a0 = demi(0); H0 = haut(0)
dos = [(-a0+.55, -.35), (a0-.55, -.35), (a0+.10*H0+.15, H0*.48), (a0+.24*H0, H0), (10, 8.7), (3.5, 9.4), (-3.5, 9.4), (-10, 8.7), (-a0-.24*H0, H0), (-a0-.10*H0-.15, H0*.48)]
marque(dalle('Dosseret', [W(u, -.45, h) for u, h in dos], e, .5, 'fer_noir'), .6)
tuyau('Ourlet_dos', [W(u, -.2, h) for u, h in ((-a0-.24*H0, H0), (-10, 8.75), (-3.5, 9.45), (3.5, 9.45), (10, 8.75), (a0+.24*H0, H0))], .48, 'fer_noir', lisse=False, n=6)
for s in (1, -1):
    pts = [W(s*(demi(t)+.24*haut(t)), t*vmax(s*demi(t)), haut(t)) for t in (0, .14, .26, .36, .46, .56, .66, .76, .87)]
    tuyau('Ourlet_joue', pts, .46 if s < 0 else .42, 'fer_noir', lisse=False, n=6)
    tour('Bout_ourlet', [(0,0), (.55,.1), (.55,.6), (0,.8)], repere(pts[-1]-e*.3, e), 'acier', 6)
for u in (-a0+.9, -9.5, 9.5, a0-.9):
    for h in (1.3,):
        tour('Rivet_dos', [(.5,0), (.46,.22), (.26,.4), (0,.44)], repere(W(u, .03, h), e), 'acier', 6)
# rivets des joues sur le dosseret
for s in (1, -1):
    for h in (2.2, 5.6):
        u = s*(a0+.1*H0-1.0+(h-3.8)*.2); tour('Rivet_joue', [(.5,0), (.46,.22), (.26,.4), (0,.44)], repere(W(u, .03, h), e), 'acier', 6)

# ---------------- douille : collet au dosseret, langue rivée sur le fond
tour('Douille', [(0,0), (1.95,0), (2.05,.4), (2.55,7.5), (2.6,12.4), (3.3,12.6), (3.3,13.7), (2.4,14.0), (1.9,17.6), (0,17.8)], repere(P(73.), d), 'fer_noir', 10)
# fente de la douille et deux goupilles rivées en travers du tube
for s_, r_ in ((75.2, 2.15), (79.4, 2.45)):
    for sx in (1, -1): tour('Goupille', [(.62,0), (.55,.28), (.3,.48), (0,.52)], repere(P(s_, 0, sx*(r_-.12)), X*sx), 'bronze', 7)
tuyau('Fente_douille', [P(73.2, 1.99), P(84.5, 2.6)], .16, 'trou', lisse=False, n=3, bouts=False)
lg = [(-2.6, .4), (2.6, .4), (2.3, 6.5), (1.25, 12.8), (0, 14.3), (-1.25, 12.8), (-2.3, 6.5)]
dalle('Langue', [W(u, v, -.05) for u, v in lg], w, .55, 'fer_noir')
for u, v in ((-1.35, 5.3), (1.35, 5.3), (0, 11.0)):
    tour('Rivet_langue', [(.62,0), (.56,.26), (.32,.46), (0,.52)], repere(W(u, v, .48), w), 'acier_poli' if v > 8 else 'acier', 7)

# ---------------- matricule frappé dans le dosseret : l'ancien limé, le nouveau dessous
def mxt(u, h, v=.07): return Matrix(((1, w.x, e.x, 0), (0, w.y, e.y, 0), (0, w.z, e.z, 0), (0, 0, 0, 1))), W(u, v, h)
def grave(txt, u, h, taille, mat='encre', v=.09):
    R_, p = mxt(u, h, v); o = texte(txt, Matrix.Translation(p)@R_, taille, mat, .02); o.data.offset = taille*.016; return o     # trait gras du poinçon
def meplat(nom, u, h, lx, lh, mat):
    pts = [(u-lx/2+.4, h-lh/2), (u+lx/2-.3, h-lh/2+.1), (u+lx/2, h+.3), (u+lx/2-.6, h+lh/2), (u-lx/2+.2, h+lh/2-.15), (u-lx/2, h-.2)]
    return marque(dalle(nom, [W(a_, 0., b_) for a_, b_ in pts], e, .12, mat), .1)
meplat('Meplat_neuf', 9.0, 4.1, 10.4, 4.6, 'laiton_mat')
grave('0417', 9.0, 4.05, 3.8, v=.14)
meplat('Meplat_lime', -9.2, 4.6, 10.0, 3.6, 'acier')
grave('III-6158', -9.2, 4.7, 2.15, 'trou', v=.13)
# coups de lime en travers de l'ancien : il se lit encore
for k, (u, hh, du) in enumerate(((-13.6, 3.7, 8.6), (-12.7, 5.0, 8.3), (-12.0, 4.2, 7.4))):
    dalle('Trait_lime', [W(u, .125, hh), W(u+du, .125, hh+.55+.1*k), W(u+du, .125, hh+.73+.1*k), W(u, .125, hh+.16)], e, .02, 'acier_poli')
grave('4 KG', -6.0, 1.5, 1.7, 'acier_poli', v=.06)
# au revers, pour le pointeur : la propriété
def grave_dos(txt, u, h, taille, mat):
    R_ = Matrix(((-1, w.x, -e.x, 0), (0, w.y, -e.y, 0), (0, w.z, -e.z, 0), (0, 0, 0, 1)))
    return texte(txt, Matrix.Translation(W(u, -.60, h))@R_, taille, mat, .02)
for u_, t_ in ((8.6, 'FONDERIE'), (-8.6, 'II-3')):
    marque(dalle('Cartouche', [W(u_+a_, -.42, 4.2+b_) for a_, b_ in ((-5.6,-1.6), (5.6,-1.6), (5.6,1.6), (-5.6,1.6))], -e, .18, 'laiton_mat'), .2)
    grave_dos(t_, u_, 4.2, 1.9 if len(t_) > 5 else 2.4, 'encre')

# ---------------- réparation : joue gauche fendue, doublée d'une chute de porte de foyer, six rivets dont trois de laiton
def joue(t, f, ec):
    """point sur la joue gauche : t le long, f de 0 (pli) à 1 (rive), ec : écart vers le dehors"""
    a = demi(t); h = haut(t); u = -((a-.55)+(.55+.10*h)*min(1., f/.48)+.14*h*max(0., (f-.48)/.52))-ec; return W(u, t*vmax(-a), f*h)
ts = (.08, .2, .32, .44)
VV = [joue(t, f, EP+.04+k*.3) for k in (0, 1) for t in ts for f in (.06, .48, .9)]
idx = lambda k, i, j: k*12+i*3+j; FF = []
for i in range(3):
    for j in range(2):
        FF += [[idx(1,i,j), idx(1,i+1,j), idx(1,i+1,j+1), idx(1,i,j+1)], [idx(0,i,j), idx(0,i,j+1), idx(0,i+1,j+1), idx(0,i+1,j)]]
    FF += [[idx(0,i,0), idx(0,i+1,0), idx(1,i+1,0), idx(1,i,0)], [idx(0,i,2), idx(1,i,2), idx(1,i+1,2), idx(0,i+1,2)]]
for j in range(2):
    FF += [[idx(0,0,j), idx(1,0,j), idx(1,0,j+1), idx(0,0,j+1)], [idx(0,3,j), idx(0,3,j+1), idx(1,3,j+1), idx(1,3,j)]]
solide('Doublante', VV, FF, 'tole', 45.)
for i, t in enumerate((.11, .25, .41)):
    for j, f in enumerate((.2, .76)):
        p = joue(t, f, EP+.3); tour('Rivet_doublante', [(.6,0), (.54,.26), (.3,.45), (0,.5)], repere(p, -X+w*.25), 'laiton' if (i+j) % 2 else 'acier', 7)
# la fente qui dépasse de la doublante, percée d'arrêt au bout ; on la voit dedans
fen = [(-15.6, 13.6), (-13.8, 14.6), (-12.7, 16.3), (-11.4, 17.0), (-10.9, 18.4)]
for (u0, v0), (u1, v1) in zip(fen, fen[1:]):
    pe = V3((u1-u0, v1-v0, 0)).normalized(); px, py = -pe.y*.16, pe.x*.16
    a_plat('Fente_fond', [sol(a_, b_) for a_, b_ in ((u0+px, v0+py), (u0-px, v0-py), (u1-px, v1-py), (u1+px, v1+py))], 'trou')
tour('Trou_arret', [(.75,0), (.75,.14), (.45,.16), (0,.1)], repere(sol(-10.8, 18.8, -.04), w), 'acier', 8)

# ---------------- houille restée dans les angles du fond
def grain(p, r):
    fr = (1+5**.5)/2; S = [V3(q).normalized() for q in ((-1,fr,0), (1,fr,0), (-1,-fr,0), (1,-fr,0), (0,-1,fr), (0,1,fr), (0,-1,-fr), (0,1,-fr), (fr,0,-1), (fr,0,1), (-fr,0,-1), (-fr,0,1))]
    Fi = [[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]]
    return marque(solide('Houille', [p+q*r*float(rg.uniform(.55, 1.35)) for q in S], Fi, 'charbon', 5.), .6)
for u, v, r in ((-12.6, 1.8, 1.7), (-10.4, 2.6, 1.0), (-12.9, 4.8, 1.1), (-9.0, 1.3, .7), (-13.3, 8.0, .7), (12.4, 1.7, 1.3), (11.0, 3.4, .75), (13.4, 4.6, .85), (-5.6, 1.1, .55), (7.3, 1.4, .5), (-11.2, 6.4, .55), (4.5, 14.0, .5), (-6.8, 11.5, .4)):
    grain(W(u, v, r*.55+creux(u, v)), r)
# poussier tassé contre le dosseret
for s, ext in ((-1, 9.5), (1, 6.5)):
    pts = [(s*12.7, .05), (s*12.7, ext), (s*11.9, ext*.7), (s*10.0, ext*.42), (s*8.3, 2.6), (s*4.4, 1.4), (s*3.0, .05)]
    # éventail : chaque sommet suit la tôle, le centre aussi
    c_ = (s*11.8, 2.4); R_ = [sol(u, v, .008) for u, v in pts]; C_ = sol(*c_, .12)
    for k in range(len(pts)):
        if not (s > 0 and k == 1): a_plat('Poussier', [C_, R_[k], R_[(k+1) % len(pts)]], 'charbon')

# ================================ LE MANCHE : tube Ø 36
marque(tube('Manche', 12.5, 74.5, 1.75, 'acier', 12), .45)
# prise gauche : douze ans de paume, le calaminé est parti
tour('Prise_gauche', [(1.76,0), (1.8,1.6), (1.8,5.4), (1.74,7.0), (1.8,8.4), (1.8,13.0), (1.76,15.5)], repere(P(36.), d), 'acier', 12)['suie'] = .08
for s_, L_ in ((37.4, 3.6), (46.2, 2.6)): tour('Lustre', [(1.79,0), (1.84,L_*.3), (1.84,L_*.7), (1.79,L_)], repere(P(s_), d), 'acier_poli', 12)['suie'] = .05
# bague émaillée de la façade, écaillée par la prise
tour('Bague_rouge', [(1.72,0), (1.86,.2), (1.86,4.4), (1.72,4.6)], repere(P(20.), d), 'peinture_rouge', 12)
for k, (s_, a_, r_) in enumerate(((21.0, .3, .75), (22.6, -.5, .5), (23.8, .9, .4))):
    p = P(s_)+(n*math.cos(a_)+X*math.sin(a_))*1.8; tour('Eclat', [(r_,0), (r_*.6,.1), (0,.12)], repere(p, n*math.cos(a_)+X*math.sin(a_)), 'tole_rouillee', 6)
# manchon de réparation : deux coquilles serrées sur le tube fendu, quatre boulons
tour('Manchon', [(1.7,0), (2.2,.25), (2.2,9.2), (1.7,9.45)], repere(P(57.), d), 'tole', 12)
for sx in (1, -1): dalle('Levre', [P(57.3, -.3, sx*1.9), P(66.2, -.3, sx*1.9), P(66.2, -.3, sx*3.2), P(57.3, -.3, sx*3.2)], n, .6, 'tole')
for i, s_ in enumerate((58.8, 64.7)):
    for sx in (1, -1):
        vis(P(s_, .32, sx*2.7), n, .52, 'laiton' if (i, sx) != (1, -1) else 'fer_noir', 'carree' if (i, sx) != (1, -1) else 'fendue', rondelle=False)
for s_ in (56.4, 66.45):
    tour('Frette', [(1.7,0), (2.05,.15), (2.05,.75), (1.7,.9)], repere(P(s_), d), 'bronze', 12)

# ================================ COLLET ET BROCHE : ce qui verrouille la pelle au poignet à retournement
tour('Collet', [(0,0), (1.7,0), (2.45,.8), (2.45,5.6), (2.0,6.0), (1.9,7.0), (0,7.0)], repere(P(9.6), d), 'bronze', 12)
tour('Gorge', [(2.47,0), (2.2,.35), (2.2,1.05), (2.47,1.4)], repere(P(12.9), d), 'acier_poli', 12)     # mâchoire du poignet
graisseur(P(10.9, 2.3), n, .42)
br = P(12.0, 0, 0)
barre('Broche', br-X*3.3, br+X*3.3, .55, 'acier_poli', .1, 8)
tour('Tete_broche', [(0,0), (.95,0), (.95,.55), (.6,.8), (0,.8)], repere(br-X*3.9, X), 'acier', 8)
tuyau('Clip', [br+X*2.85+n*.75, br+X*2.85-n*.2+d*.55, br+X*2.85-n*.75, br+X*2.85-n*.2-d*.55, br+X*2.85+n*.75], .14, 'acier', lisse=False, n=4)
def maillon(c, a, b, R_=.62, r_=.16):
    a = V3(a).normalized(); b = V3(b); b = (b-a*b.dot(a)).normalized()
    pts = [c+a*(R_*1.45*math.cos(t))+b*(R_*math.sin(t)) for t in np.linspace(0, 2*math.pi, 9)]
    tuyau('Maillon', pts, r_, 'acier', lisse=False, n=4, bouts=False)
# chaînette de la broche à l'étrier : elle pend
ch = [br-X*3.9+V3((0,0,-.6)), V3((-4.9, 0, 0))+P(11.0)+V3((0,0,-2.6)), P(9.0, 0, -5.0)+V3((0,0,-3.9)), P(6.4, 0, -5.9)+V3((0,0,-3.2)), P(4.6, 0, -6.5)+V3((0,0,-1.3))]
Q = lissage(ch, 60); acc = [0.]
for a_, b_ in zip(Q, Q[1:]): acc.append(acc[-1]+(b_-a_).length)
nb = int(acc[-1]/1.35)
for i in range(nb+1):
    t = acc[-1]*i/nb; p = V3([float(np.interp(t, acc, [q[k] for q in Q])) for k in range(3)])
    t2 = min(acc[-1], t+.5); t1 = max(0, t-.5); ta = V3([float(np.interp(t2, acc, [q[k] for q in Q])-np.interp(t1, acc, [q[k] for q in Q])) for k in range(3)])
    s1 = ta.orthogonal().normalized(); s2 = ta.cross(s1).normalized(); maillon(p, ta, (s1+s2) if i % 2 else (s1-s2))

# ================================ ÉTRIER EN D : la main droite (origine)
for sx in (1, -1):
    pts = [P(-1.1, 0, sx*6.9), P(3.2, 0, sx*6.9), P(5.6, 0, sx*5.6), P(9.2, 0, sx*2.6), P(11.0, 0, sx*1.9), P(14.8, 0, sx*1.75)]
    balayage('Etrier', pts, [(-.42,-1.2), (.42,-1.2), (.55,-.7), (.55,.7), (.42,1.2), (-.42,1.2), (-.55,.7), (-.55,-.7)], 'fer_noir', haut=n)
    tour('Ecrou_axe', [(1.05,0), (1.05,.4), (.75,.65), (0,.65)], repere(P(0, 0, sx*7.3), X*sx), 'bronze', 8)
    vis(P(14.0, 0, sx*2.3), X*sx, .4, 'acier', 'fendue', rondelle=False)
barre('Axe_poignee', P(0, 0, -7.6), P(0, 0, 7.6), .6, 'acier', .08, 8)
# fourreau tournant sur son axe, lustré et creusé par quatre doigts
tour('Poignee', [(.6,0), (1.5,0), (1.85,.35), (1.85,1.4), (1.58,2.3), (1.78,3.3), (1.55,4.3), (1.75,5.4), (1.52,6.5), (1.72,7.6), (1.6,8.6), (1.85,9.8), (1.85,11.9), (1.5,12.3), (.6,12.3)], repere(P(0, 0, -6.15), X), 'acier_poli', 12)['suie'] = .05

# ================================ le jeu
ancre('main', (0, 0, 0), tuple(n), cote='droite')
ancre('main', tuple(P(43.)), tuple(n), cote='gauche')
ancre('interaction', tuple(P(25.)), (0, 0, 1), action='prendre')
ancre('accroche', tuple(P(-1.3)), tuple(-d), sorte='pelle')
exporter(dict(titre='Pelle du chauffeur', resume="Pelle à étrier, lame mangée à droite, matricule III-6158 limé et 0417 frappé dessous", masse_kg=4, fiche='docs/bestiaire/gabarits/chauffeurs-et-soutiers.md'), au_sol=False)
