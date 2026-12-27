"""Nef II de la Chaudière-mère : 32 x 48 m, voûte à 45 m. Origine : milieu du portail, au niveau de la chaussée.
Coupe de basilique. Une nef ogivale de 15,8 m entre piliers rivés porte la voûte, le lanterneau et les ponts roulants ; deux bas-côtés plus bas logent les chaudières (autre pièce) sous leurs trémies.
La poussée de la voûte descend par des arcs-boutants de fer jusqu'aux contreforts. Devant : tour à charbon à gauche (47 m), tour du contrepoids de porte à droite (28 m), portail entre les deux, tympan en retrait de 4 m derrière une terrasse où tourne la machine des grilles.
Charbon : benne de la tour -> galerie du toit -> trémies. Vapeur : ballons -> collecteurs -> Artère 3 qui sort à droite du portail. Fumées : carneaux du sol, puis cheminée de 240 m (autre pièce). Eau de pluie : noues, chéneaux, descentes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi, machines as mc
_FA = archi._FA; I4 = Matrix.Identity(4); COTES = (-1, 1)
demarrer('nef_coque', 'structure')
rnd = np.random.default_rng(417)
# loin de l'oeil (au-dessus de 2,3 m pour les rivets, 13 m pour les ronds), les têtes et les facettes sont allégées
_riv, _rev, _tub = archi.Lot.rivets, archi.Lot.rev, archi.Lot.tube
def _hz(s, p): return (s.Mx@V3(p)).z
def _rivets(s, P, n, r, mat='bronze', fin=False):
    P = [p for p in P if _hz(s, p) < 1750]; P = P[::4] if P and _hz(s, P[0]) > 900 else P[::2] if P and _hz(s, P[0]) > 260 else P                      # plus haut, une tête de rivet ne fait plus un point à l'image
    if P: _riv(s, P, n, r, mat, fin or _hz(s, P[0]) > 230)
def _revs(s, prof, o, d, mat, n=10, bouts=True, T=None):
    if 6 < n < 24 and T is None and _hz(s, o) > 1300: n = max(6, n-6)
    elif 8 <= n < 24 and T is None and _hz(s, o) > 100: n = max(7, n-4)
    _rev(s, prof, o, d, mat, n, bouts, T)
def _tubes(s, pts, r, mat, n=6, ferme=False, bouts=False):
    if n > 5 and (_hz(s, pts[0]) > 1300 or r < 16): n = max(5, n-2)
    _tub(s, pts, r, mat, n, ferme, bouts)
_bar, _cyl = archi.Lot.barreau, archi.Lot.cyl
def _barreau(s, a, b, w, e, mat, haut=UZ, bouts=True):                  # en hauteur, les bouts de fers sont pris dans les goussets
    _bar(s, a, b, w, e, mat, haut, bouts and min(_hz(s, a), _hz(s, b)) < 1750 and (mat != 'fer_noir' or (V3(b)-V3(a)).length < 70))
def _cyls(s, a, b, r, mat, n=8, bouts=True, r2=None): _cyl(s, a, b, r, mat, n, bouts and min(_hz(s, a), _hz(s, b)) < 1750 and ((V3(b)-V3(a)).length < 60 or r > 6), r2)
archi.Lot.rivets, archi.Lot.rev, archi.Lot.tube, archi.Lot.barreau, archi.Lot.cyl = _rivets, _revs, _tubes, _barreau, _cyls
# ---------------- cotes
HW, ZS, C_, R_ = 790., 2900., 674.6, 1464.6            # demi-portée, naissance, centre et rayon des deux arcs de l'ogive
XM, YF, YT = 1640., 40., 430.                           # parement des bas-côtés, façade des tours, tympan
YP = [925., 1735., 2545., 3355., 4165.]                 # piliers, dans les 190 cm qui séparent deux chaudières
YC = [520., 1330., 2140., 2950., 3760.]                 # axes des chaudières (pas 8,1 m)
YB = 4700.                                              # paroi du fond
ZL, ZT, ZP, ZR = 1600., 2050., 1400., 2320.             # linteau, terrasse, passerelles, poutres de roulement
def arc(e, n=10, z0=ZS):
    """demi-ogive droite, de la naissance à la clé, dilatée de e"""
    return [(-C_+(R_+e)*math.cos(t), ZS+(R_+e)*math.sin(t)) for t in np.linspace(0, math.acos(C_/(R_+e)), n+1)]
def ogive(e, z0, n=10): a = arc(e, n); return [(-a[0][0], z0), (a[0][0], z0)]+a+[(-x, z) for x, z in a[::-1][1:]]
def large(z, e): return HW+e if z <= ZS else -C_+math.sqrt(max((R_+e)**2-(z-ZS)**2, 0))
XZ = lambda y: Matrix.Translation((0, y, 0))@_FA        # plan de façade à la cote y, épaisseur vers la rue
def cdl(P, r, k=3):
    """tracé de plombier à k facettes par coude"""
    P = [V3(p) for p in P]; out = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        u, w = a-b, c-b; lu, lw = u.length, w.length; u.normalize(); w.normalize(); d = min(r/math.tan(max(u.angle(w), .05)/2), lu*.48, lw*.48); p, q = b+u*d, b+w*d; out += [p*(1-t)**2+b*2*t*(1-t)+q*t*t for t in np.linspace(0, 1, k+(r > 40))]
    return out+[P[-1]]
def bande_c(L, T, y, a, ra, b, rb, l=11.):
    """courroie croisée à plat entre deux poulies d'axe Y (lots légers) : a, b = (x, z)"""
    a, b = V3((a[0], y, a[1])), V3((b[0], y, b[1])); d = (b-a).normalized(); n = d.cross(UY); C = [a+(n*math.cos(t)-d*math.sin(t))*(ra+.9) for t in np.linspace(0, math.pi, 5)]+[b+(-n*math.cos(t)+d*math.sin(t))*(rb+.9) for t in np.linspace(0, math.pi, 5)]; k = len(C); V = [p+UY*q for p in C for q in (-l/2, l/2)]; L.add('mailles', [tuple(v) for v in V], [(2*i, 2*i+1, 2*((i+1) % k)+1, 2*((i+1) % k)) for i in range(k)])
def quad(L, mat, *p): L.add(mat, p, [(0, 1, 2, 3)])
def mailles_mur(L, mat, x0, x1, z0, z1, y, nx, nz, s=1):
    """pan plat subdivisé, dans le plan y"""
    X = np.linspace(x0, x1, nx+1); Z = np.linspace(z0, z1, nz+1); V = [(x, y, z) for z in Z for x in X]; F = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]; L.add(mat, V, F if s < 0 else [f[::-1] for f in F])
def rampe(L, P, pas=420., h=108., col=True, main='laiton_mat'):
    """garde-corps léger : main courante, deux lisses, plinthe, montants"""
    P = [V3(p) for p in P]
    for i, (a, b) in enumerate(zip(P, P[1:])):
        d = b-a; n = max(1, round(d.length/pas)); L.cyl(a+UZ*h, b+UZ*h, 2.3, main, 5)
        for z in ((h*.36, h*.68) if a.z < 600 else (h*.55,)): L.cyl(a+UZ*z, b+UZ*z, 1.3, 'fer_noir', 3, False)
        L.barreau(a+UZ*6, b+UZ*6, .6, 11, 'fer_noir', bouts=False)
        for k in range(n+(i == len(P)-2)): q = a.lerp(b, k/n); L.boite(q.x-1.8, q.x+1.8, q.y-1.8, q.y+1.8, q.z-2, q.z+h, 'fer_noir', '-z+z')
        if col: L.col(0, d.length, -4, 4, 0, h, base3(a, d, UZ))
def treillis(L, a, b, c, d, n, w, e, mat, k=1):
    """deux membrures a-b et c-d, montants et diagonales ; largeur w des membrures"""
    a, b, c, d = map(V3, (a, b, c, d)); h = (c-a).normalized(); L.barreau(a, b, w, e, mat, h); L.barreau(c, d, w, e, mat, h)
    for i in range(n):
        p, q = a.lerp(b, i/n), c.lerp(d, (i+1)/n); r, s = a.lerp(b, (i+1)/n), c.lerp(d, i/n); p, q = (p, q) if (i+k) % 2 else (r, s); L.barreau(p, q, w*.35, e, mat, (b-a).cross(h), False)
        if i: L.barreau(a.lerp(b, i/n), c.lerp(d, i/n), w*.35, e, mat, (b-a).cross(h), False)

# =============================================================== 1. SOL
def sol():
    L = Lot('Sol'); r = rnd; Y = np.linspace(-6, YB, 17); X = np.array([-690, -470, -240, 0, 240, 470, 690.])
    for i in range(6):
        for j in range(16):
            u = r.random(); h = 1+r.uniform(-.15, .25); m = ('plaque_sol', .75) if u > .16 else 'tole_rouillee' if u > .1 else 'fonte'; L.boite(X[i]+.5, X[i+1]-.5, Y[j]+.5, Y[j+1]-.5, .2, h, m, '-z')
    L.boite(-690, 690, -6, YB, -12, .5, 'fer_noir', '-z')
    for s in COTES:
        for y0, y1 in [(190, 830)]+[(a-95, a+715) for a in YP[:-1]]+[(4070, YB)]: L.boite(min(s*690, s*1606), max(s*690, s*1606), y0, y1, -12, .8, ('refractaire', .9), '-z')
        L.boite(min(s*690, s*705), max(s*690, s*705), 190, YB, .1, 1.6, 'fer_noir', '-z')
        for k in COTES: L.boite(s*400+k*30-3.2, s*400+k*30+3.2, -20, 4480, .3, 2.6, 'acier', '-z'); L.boite(s*400+k*24-1.6, s*400+k*24+1.6, -20, 4480, .3, 1.35, 'trou', '-z')      # voies de 60, ornière noire
        L.boite(s*400-45, s*400+45, 4480, 4500, 0, 46, 'fonte'); [L.rev([(11, 0), (11, 5), (6, 7)], (s*400+k*30, 4480, 34), -UY, 'fer_noir', 10) for k in COTES]                              # butoir
        L.col(s*400-45, s*400+45, 4480, 4500, 0, 46)
        L.rev([(88, .3), (88, 2.2), (84, 2.4), (.1, 2.4)], (s*400, 330, 0), UZ, 'fonte', 24, False); [L.boite(s*400+k*30-3.2, s*400+k*30+3.2, 246, 414, 2, 3.2, 'acier_poli', '-z') for k in COTES]     # plaque tournante
        for yc in YC:                                                       # cendrier : fente rouge devant chaque foyer
            a, b = sorted((s*612, s*676)); L.boite(a-5, b+5, yc-255, yc+255, .3, 1.7, 'fonte', '-z'); quad(L, ('braise', .16), (a, yc-250, 1.8), (b, yc-250, 1.8), (b, yc+250, 1.8), (a, yc+250, 1.8))
            for y in np.arange(yc-250, yc+251, 100): L.boite(a-1, b+1, y-30, y+30, 1.6, 3.1, 'fonte', '-z-x+x')
    # pont-bascule du seuil : tout ce qui entre est pesé
    L.boite(-215, 215, 60, 380, .4, 2.6, 'fonte', '-z'); L.boite(-207, 207, 68, 372, 2, 3.2, 'plaque_sol', '-z'); L.couture((-200, 76, 3.2), (200, 76, 3.2), 50, 2.2, 'laiton', UZ, True); L.couture((-200, 364, 3.2), (200, 364, 3.2), 50, 2.2, 'laiton', UZ, True)
    L.boite(-600, 600, -18, 8, .2, 2.4, 'acier', '-z')                       # seuil d'acier poli par les roues
    L.col(-1640, 1640, -6, YB+40, -14, 1); L.fin()
sol()

# =============================================================== 2. OSSATURE
def pilier(L, s, y, k):
    x0, x1 = 695., 815.; X = lambda a, b: tuple(sorted((s*a, s*b))); f = 'fer_noir'
    for a in (x0+7, x1-7):
        for b in (-48, 48): u, v = X(a-7, a+7); L.boite(u, v, y+b-7, y+b+7, 0, ZS, f, '-z+z')
    u, v = X(x0+1.5, x1-1.5); L.boite(u, v, y-52, y+52, 0, 250, ('peinture_verte', .8), '-z'); u, v = X(x0-9, x1+9); L.boite(u, v, y-66, y+66, 0, 9, 'fonte', '-z'); L.boite(u, v, y-62, y+62, 246, 256, f)
    L.rivets([(s*(x0-3), y+b, 9) for b in (-58, 0, 58)], UZ, 4.2, 'acier')
    z = 256; n = 5; h = (ZS-z)/n
    for i in range(n):
        a, b = z+i*h, z+(i+1)*h; t = 1 if i % 2 else -1
        for x in (x0+2, x1-2)[:2 if i < 2 else 1]: L.barreau((s*x, y-46*t, a), (s*x, y+46*t, b), 9, 2, f, UX, False)
        for w in (-53, 53)[:2 if i < 3 else 1]: L.barreau((s*(x0+8 if t > 0 else x1-8), y+w, a), (s*(x1-8 if t > 0 else x0+8), y+w, b), 9, 2, f, UY, False)
        u, v = X(x0-.6, x1+.6); L.boite(u, v, y-56, y+56, b-13, b+13, f, '+z') if i < n-1 else None
        if i < 3: L.rivets([(s*(x0-.6), y+q, b) for q in (-46, 46)], (-s, 0, 0), 2.8, 'fonte', True)
    L.col(*X(x0-3, x1), y-58, y+58, 0, ZS)
def cintre(L, y, e0=-95., e1=0., w=26., n=6, mat='fer_noir', gous=True):
    """ferme en ogive : deux membrures en arc, montants rayonnants, diagonales, goussets"""
    P, Q = arc(e1, n), arc(e0, n)
    for s in COTES:
        p = lambda q: V3((s*q[0], y, q[1]))
        for i in range(n):
            h = (p(P[i])-p(Q[i])).normalized(); L.barreau(p(P[i]), p(P[i+1]), w, 5, mat, h, False); L.barreau(p(Q[i]), p(Q[i+1]), w, 5, mat, h, False)
            a, b = (P[i], Q[i+1]) if i % 2 else (Q[i], P[i+1]); L.barreau(p(a), p(b), 9, 5, mat, UY, False)
            if i % 2: L.barreau(p(P[i]), p(Q[i]), 11, 5, mat, UY, False)
            if gous and i % 3 == 1: q = Q[i]; h2 = -h; T = base3(p(q), p(Q[i+1])-p(q), UY); L.boite(-20, 20, -17 if s < 0 else -9, 9 if s < 0 else 17, -4.5, 4.5, mat, T=T)
    q = (0, y, (P[-1][1]+Q[-1][1])/2); L.boite(-30, 30, y-7, y+7, Q[-1][1]-16, P[-1][1]+2, mat); L.rev([(14, 0), (14, 6), (8, 10)], (0, y-7, q[2]), -UY, 'laiton_mat', 10)
def ossature():
    L = Lot('Ossature')
    for y in YP:
        for s in COTES: pilier(L, s, y, 0)
        cintre(L, y)
    cintre(L, YB-30, gous=False); cintre(L, YT+45, gous=False)
    for s in COTES:                                                         # demi-piliers du fond et du tympan
        for y in (YB-30,): u, v = sorted((s*695, s*800)); L.boite(u, v, y-22, y+22, 0, ZS, 'fer_noir', '-z+z'); L.col(u, v, y-22, y+22, 0, ZS)
        # poutre de roulement et tablier d'arcade : semelles, âme, raidisseurs
        u, v = sorted((s*700, s*716)); L.boite(u, v, 190, YB, ZR, ZR+230, ('fer_noir', .7), '-y+y'); u, v = sorted((s*652, s*765)); L.boite(u, v, 190, YB, ZR+112, ZR+118, 'fer_noir', '-y+y'); u, v = sorted((s*672, s*765)); L.boite(u, v, 190, YB, ZR-5, ZR, 'fer_noir', '-y+y'); L.boite(s*670-3.5, s*670+3.5, 480, YB-20, ZR+118, ZR+128, 'acier_poli', '-y+y-z')
        for y in np.arange(520, YB, 270):
            L.prisme([(0, 0), (28, 0), (28, 6), (48, 110), (0, 110)] if s < 0 else [(0, 0), (0, 110), (-48, 110), (-28, 6), (-28, 0)], 2.4, 'fer_noir', Matrix.Translation((s*700, y, ZR))@_FA, True)
        for y in np.arange(520, YB, 135): L.rivets([(s*699.4, y+20, ZR+z) for z in (222,)], (-s, 0, 0), 2.6, 'fonte', True)
        # pannes de la voûte et entretoises
        for i in (2, 4, 6, 8): x, z = arc(-6, 10)[i]; L.boite(s*x-6, s*x+6, YT+45, YB, z-8, z+4, 'fer_noir', '-y+y')
        for a, b in zip([YT+45]+YP, YP+[YB-30]): P = arc(-14, 10); L.barreau((s*P[1][0], a, P[1][1]), (s*P[4][0], b, P[4][1]), 6, 1.6, 'fer_noir', UX, False); L.barreau((s*P[1][0], b, P[1][1]), (s*P[4][0], a, P[4][1]), 6, 1.6, 'fer_noir', UX, False)
    L.fin()
ossature()

# =============================================================== 3. ENVELOPPE
# ---------------- verrière sale : le ciel du jeu passe à travers le verre, de jour comme de nuit. Tirages à part pour ne rien déplacer ailleurs
rv = np.random.default_rng(1743)
SUIE = ('tole', 1.)
VERRE = ('verre', .95)                      # suie 0,95 : le jeu y ajoute la crasse en coulées
def tache(L, f, n, pts, mat=SUIE, e=1.3):
    """plaquette opaque posée sur la face intérieure d'un vitrage. f(u, v) -> point, n : normale vers la nef, pts : (u, v)"""
    L.add(mat, [tuple(f(u, v)+n*e) for u, v in pts], [tuple(range(len(pts)))])
def feuillard(L, a, b, w, n):
    """fer plat : deux triangles suffisent à cette hauteur"""
    c = n.cross(b-a).normalized()*(w/2); L.add('fer_noir', [tuple(a-c), tuple(b-c), tuple(b+c), tuple(a+c)], [(0, 1, 2, 3)])
def coulure(L, f, n, u, v, lg, w, du, dv):
    """suie qui descend depuis (u, v) : large en tête, déviée, finie en pointe. du, dv : un centimètre en u et en v"""
    a, b = w/2*du, lg*dv; j = rv.uniform(-.3, .3)*a
    tache(L, f, n, [(u-a, v), (u+a, v), (u+j, v-b), (u-a*.45+j, v-b*rv.uniform(.35, .6))])
def carreau(L, f, n, u0, u1, v0, v1, W, H, casse=.08, tole=.14, ambre=.2, coul=.7, mat=None):
    """un carreau de verre armé de la trame : intact, ambré de crasse, cassé, ou remplacé par de la tôle. W, H : taille en cm"""
    du, dv = (u1-u0)/W, (v1-v0)/H; r = rv.random(); C = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    if r < casse:                                                           # il reste des éclats pris dans le mastic
        for k in rv.choice(4, 2, replace=False):
            a, b, c = C[k], C[(k+1) % 4], C[k-1]; t, q = rv.uniform(.3, .8), rv.uniform(.2, .7); L.add(VERRE, [tuple(f(*a)), tuple(f(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)), tuple(f(a[0]+(c[0]-a[0])*q, a[1]+(c[1]-a[1])*q))], [(0, 1, 2)])
        return
    if r < casse+tole:                                                      # rustine de tôle, débordante, un feuillard en travers
        m = ('tole_rouillee', .9) if rv.random() < .4 else ('tole', .9); g = 2.5; T = [(u0-g*du, v0-g*dv), (u1+g*du, v0-g*dv), (u1+g*du, v1+g*dv), (u0-g*du, v1+g*dv)]
        tache(L, f, n, T, m, 1.8); a, b = (0, 2) if rv.random() < .5 else (1, 3); feuillard(L, f(*C[a])+n*2.6, f(*C[b])+n*2.6, 6, n); return
    g = mat or (('verre_ambre', VERRE[1]) if r > 1-ambre else VERRE); L.add(g, [tuple(f(*c)) for c in C], [(0, 1, 2, 3)])
    if rv.random() < coul:
        for _ in range(1+(rv.random() < .2)): coulure(L, f, n, u0+(u1-u0)*rv.uniform(.12, .88), v1, H*rv.uniform(.3, 1.05), rv.uniform(5, 19), du, dv)
    for c, sens in ((u0, 1), (u1, -1)):                                     # la crasse s'entasse dans les coins du bas
        if rv.random() < .18: a, b = rv.uniform(10, .45*W), rv.uniform(8, .4*H); tache(L, f, n, [(c, v0), (c+sens*a*du, v0), (c, v0+b*dv)])
def bilin(a, b, c, d):
    a, b, c, d = map(V3, (a, b, c, d)); return lambda u, v: (a.lerp(b, u)).lerp(d.lerp(c, u), v)
def chassis(L, f, n, nu, nv, casse=.08, tole=.14, ambre=.2, coul=.7):
    """panneau vitré : nu x nv carreaux entre petits fers. u de a vers b, v de bas en haut"""
    W = (f(1, 0)-f(0, 0)).length/nu; H = (f(0, 1)-f(0, 0)).length/nv
    for i in range(nu):
        for j in range(nv): carreau(L, f, n, i/nu, (i+1)/nu, j/nv, (j+1)/nv, W, H, casse, tole, ambre, coul)
    for i in range(nu+1): feuillard(L, f(i/nu, 0)+n*1.5, f(i/nu, 1)+n*1.5, 7 if i in (0, nu) else 4, n)
    for j in range(nv+1): feuillard(L, f(0, j/nv)+n*2, f(1, j/nv)+n*2, 9 if j in (0, nv) else 4, n)

def voute():
    """peau de la nef : zinc dehors, tôle noire dedans, bandes vitrées une travée sur deux, joints debout"""
    E = Lot('Voute'); n = 10; ys = [YT-90]+[YT+45]+YP+[YB+40]; Po, Pi, Pg = arc(60, n), arc(12, n), arc(36, n)
    Z = lambda y, q, s: (s*q[0], y, q[1])
    for k, (a, b) in enumerate(zip(ys, ys[1:])):
        m = 1 if k == 0 else 2; Y = np.linspace(a, b, m+1)
        for s in COTES:
            for c, d in zip(Y, Y[1:]):
                for i in range(n-1):                                        # la clé reste ouverte sous le lanterneau
                    vit = k and i in (4, 5) and (k+(s > 0)) % 2 == 0; o = [Z(c, Po[i], s), Z(d, Po[i], s), Z(d, Po[i+1], s), Z(c, Po[i+1], s)]; p = [Z(c, Pi[i], s), Z(d, Pi[i], s), Z(d, Pi[i+1], s), Z(c, Pi[i+1], s)]
                    u = rnd.random(); mo = 'zinc' if u > .16 else 'tole_rouillee' if u > .07 else 'fer_blanc'; mi = ('tole', 1.) if u > .1 else ('tole_rouillee', .9)
                    if not vit:
                        E.add(mo, o if s > 0 else o[::-1], [(0, 1, 2, 3)])
                        if k: E.add(mi, p[::-1] if s > 0 else p, [(0, 1, 2, 3)])
                        continue
                    rnd.random()
                    g = [V3(Z(y, q, s)) for y, q in ((c, Pg[i]), (d, Pg[i]), (d, Pg[i+1]), (c, Pg[i+1]))]; nn = V3((-s*(g[0].x*s+C_), 0, ZS-g[0].z)).normalized()
                    for j in range(4):                                      # tableaux de la baie, entre les deux peaux
                        j2 = (j+1) % 4; E.add('fer_noir', [o[j], o[j2], p[j2], p[j]], [(0, 1, 2, 3)])
                    f = bilin(*g); chassis(E, f, nn, 3, 2, casse=.09, tole=.14, ambre=.18)
                    if i == 4:                                              # la suie passe l'appui et file sur la tôle du dessous
                        h = [V3(Z(y, q, s)) for y, q in ((c, Pi[i-1]), (d, Pi[i-1]), (d, Pi[i]), (c, Pi[i]))]; fb = bilin(*h); W = d-c; H = (h[3]-h[0]).length
                        for t in rv.uniform(.04, .96, 4): coulure(E, fb, nn, t, 1., H*rv.uniform(.3, .97), rv.uniform(6, 22), 1/W, 1/H)
        for s in COTES:
            for y in [a+3]:
                J = [V3(Z(y, q, s)) for q in Po[:n]]; H = [V3((s*(q[0]+C_), 0, q[1]-ZS)).normalized()*8 for q in Po[:n]]; E.add('zinc', [tuple(p+w) for p, h in zip(J, H) for w in (-UY*3, h, UY*3)], [(3*i+k, 3*i+k+1, 3*i+k+4, 3*i+k+3)[::s] for i in range(n-1) for k in (0, 1)])
    q, r = arc(60, n), arc(-20, n)
    for s in COTES:                                                         # rive de tête, épaisse, en avant du tympan
        for i in range(n): E.add('fonte', [Z(ys[0], r[i], s), Z(ys[0], r[i+1], s), Z(ys[0], q[i+1], s), Z(ys[0], q[i], s)][::-s], [(0, 1, 2, 3)]); E.add('fer_noir', [Z(ys[0], r[i], s), Z(YT, r[i], s), Z(YT, r[i+1], s), Z(ys[0], r[i+1], s)][::-s], [(0, 1, 2, 3)])
        E.couture((s*(HW+20), ys[0]-.4, ZT+50), (s*(HW+20), ys[0]-.4, ZS), 45, 3.4, 'fonte', -UY, True); E.rivets([(s*x, ys[0]-.4, z) for x, z in arc(20, 30)], -UY, 3.4, 'fonte', True); E.boite(*sorted((s*(HW-20), s*(HW+60))), ys[0], YT, ZT, ZS, 'fonte', '-z+z')
    # murs hauts de la nef : tôle rivée, deux hublots par travée
    for s in COTES:
        for a, b in zip([YT]+YP, YP+[YB+40]):
            x = s*(HW+60); E.boite(*sorted((s*(HW+14), x)), a, b, ZR+230, ZS+1, ('tole', .8), '-y+y-z+z'); w = b-a
            for t in ((.5,) if w < 600 else (.28, .72)):
                y = a+w*t
                for d, xx, m in ((s, x, ('lueur', .28)), (-s, s*(HW+14), 'verre_ambre')): D = V3((d, 0, 0)); E.rev([(63, -1), (58, 8), (49, 1)], (xx, y, 2735), D, 'fonte', 10, False) if d == s else None; E.add(m, [(xx+d*2, y+51*math.cos(g), 2735+51*math.sin(g)) for g in np.arange(10)*math.pi/5], [tuple(range(10))]); E.boite(*sorted((xx+d*1, xx+d*5)), y-2.5, y+2.5, 2686, 2784, 'fer_noir', '-z+z'+('-x' if d > 0 else '+x')); E.boite(*sorted((xx+d*1, xx+d*5)), y-50, y+50, 2732, 2737, 'fer_noir', '-y+y'+('-x' if d > 0 else '+x'))
            E.boite(*sorted((x, x+s*5)), b-6, b+6, ZR+230, ZS, 'fer_noir', '-z+z')
        E.boite(*sorted((s*(HW+58), s*(HW+80))), YT-90, YB+44, ZS-9, ZS+4, 'zinc')                                   # chéneau de naissance
    E.fin()
def lanterneau():
    L = Lot('Lanterneau'); y0, y1 = 640., 4420.; zb = arc(60, 10)[9][1]; w = 150.
    for s in COTES:
        L.boite(*sorted((s*(w-6), s*w)), y0, y1, zb-20, zb+38, 'zinc', '-z'); 
        for z in (zb+52, zb+78, zb+104): L.boite(-2, 2, 0, y1-y0, -14, 14, ('zinc', .8), '-y+y', T=Matrix.Translation((s*(w-4), y0, z))@Matrix.Rotation(s*.6, 4, 'Y'))
        for y in np.linspace(y0+4, y1-4, 11): L.boite(*sorted((s*(w-9), s*(w+2))), y-5, y+5, zb-20, zb+124, 'fer_noir', '-z+z')
        f = bilin((s*(w+34), y0-30, zb+112), (s*(w+34), y1+30, zb+112), (0, y1+30, zb+196), (0, y0-30, zb+196)); chassis(L, f, V3((-s*84, 0, -184)).normalized(), 24, 2, casse=.07, tole=.13, ambre=.16, coul=.5); L.boite(*sorted((s*(w+28), s*(w+36))), y0-30, y1+30, zb+103, zb+113, 'zinc')
        for y in np.linspace(y0, y1, 9): L.barreau((s*(w+30), y, zb+115), (0, y, zb+199), 4, 7, 'zinc', UZ, False)
        L.boite(*sorted((s*(w-14), s*(w+8))), y0, y1, zb-44, zb-14, 'fer_noir', '-y+y')
    for y in (y0, y1): L.prisme([(-w, zb-20), (w, zb-20), (w, zb+116), (0, zb+190), (-w, zb+116)], 4, 'tole', XZ(y+2), True); L.rev([(34, 0), (34, 4), (26, 5)], (0, y+(-1 if y == y0 else 1), zb+80), (0, -1 if y == y0 else 1, 0), 'fonte', 14)
    L.cyl((0, y0-34, zb+197), (0, y1+34, zb+197), 9, 'zinc', 8); L.fin(); return zb+196
voute(); ZF = lanterneau()

EG, ED = 1640., 1750.                                   # égouts des bas-côtés, gauche et droite
def bas_cotes():
    L = Lot('Bas_cotes'); B = [190.]+YP+[YB]
    for s in COTES:
        D = (s, 0, 0); H = EG if s < 0 else ED
        for k, (a, b) in enumerate(zip(B, B[1:])):
            M_ = pan((s*XM, (a+b)/2, 0), D); l = b-a; bs = [baie(0, H-560, 340, 440, 'cintre')] if k < 5 else [baie(0, 620, 200, 330, 'arc')]
            mur(M_, l, H, bs, ('brique', .8), 34, ('brique', 1.), detail=0, pas=640., chants='')
            for q in bs:
                if (k, s) in ((1, 1), (3, -1)): fenetre_muree(M_, q, graine=k)
                else: fenetre(M_, q, (2, 2), 'fer_noir', allumee=.35, graine=k*3+int(s), detail=0, fond=True, rideau=False, usure=.2)
            C = Lot('Voile', M_)
            for z in (330, 880): C.bande([(-1, z), (7, z), (7, z+16), (-1, z+20)], -l/2, l/2, 'pierre')
            C.bande([(-1, H-50), (10, H-46), (10, H-28), (22, H-20), (22, H), (-1, H+4)], -l/2, l/2, 'pierre')
            if k < 5 and not (k+(s > 0)) % 2:                               # tôle de visite du carneau, reprise en saillie
                C.boite(-170, 170, -34, 1, 20, 300, ('tole', .9), '+y-z'); C.boite(-178, 178, -42, 1, 300, 312, 'fonte', '+y'); [C.boite(x-5, x+5, -39, -33, 20, 300, 'fer_noir', '+y-z') for x in (-164, -56, 56, 164)]; C.boite(-46, 46, -38, -33, 90, 220, 'tole_rouillee', '+y')
                C.rev([(30, 0), (30, 560), (38, 566), (38, 590), (30, 596)], (110, -34, 300), UZ, 'tole_rouillee' if k % 3 else 'tole', 10); [C.boite(76, 144, -36, 1, z, z+8, 'fer_noir', '+y') for z in (480, 760)]
            C.fin()
        for k, y in enumerate([150.]+YP+[YB-20]):                            # contreforts à glacis, pinacle de fonte
            x = lambda q: s*(XM+q); w = 66
            for q, z0, z1 in ((62, 0, 700), (44, 700, 1260), (28, 1260, H+70)):
                L.boite(*sorted((x(-2), x(q))), y-w, y+w, z0, z1, ('brique', .7), '-z'); P = [(x(q+4), y-w-4, z1-6), (x(q+4), y+w+4, z1-6), (x(q-20), y+w+4, z1+16), (x(q-20), y-w-4, z1+16)]; L.add('pierre', P[::s], [(0, 1, 2, 3)]); L.boite(*sorted((x(q-18), x(q+4))), y-w-4, y+w+4, z1-16, z1-6, 'pierre', '+z')
            L.boite(*sorted((x(-70), x(24))), y-52, y+52, H+66, H+112, 'pierre', '-z'); L.col(*sorted((x(0), x(62))), y-w, y+w, 0, 700)
            if k and k < 6:                                                 # arc-boutant : du pinacle à la naissance de la voûte
                a, b, c, d = (s*(XM-50), y, H+80), (s*(HW+62), y, 2762), (s*(XM-50), y, H+190), (s*(HW+62), y, 2890); treillis(L, a, b, c, d, 6, 24, 7, 'fer_noir', k); L.boite(*sorted((s*(HW+58), s*(HW+76))), y-26, y+26, 2730, 2920, 'fonte'); L.boite(*sorted((x(-66), x(-34))), y-30, y+30, H+100, H+212, 'fonte')
            if s > 0: L.rev([(50, 0), (50, 12), (34, 20), (34, 58), (44, 66), (44, 76), (8, 124), (1, 158)], (x(-12), y, H+108), UZ, 'fonte', 8)
            else:                                                           # chevalets de la galerie : deux jambes écartées, croix
                for q in (-46, 46): L.barreau((x(8), y+q, H+108), (-1636, y+q*.8, 2480), 16, 16, 'fer_noir', UY, False); L.barreau((x(-56), y+q, H+108), (-1384, y+q*.8, 2480), 16, 16, 'fer_noir', UY, False); L.barreau((x(8), y+q, H+130), (-1400, y+q*.8, 2470), 9, 5, 'fer_noir', UY, False); L.barreau((-1636, y+q*.8, 2300), (-1440, y+q*.86, 2300), 11, 8, 'fer_noir', UZ, False)
            if k in (1, 3, 5): L.tube(cdl([(x(26), y+84, H-10), (x(12), y+84, H-60), (x(12), y+84, 40), (x(40), y+84, 14)], 12), 8, 'zinc', 7)
    # gauche : un versant raide sous les chevalets de la galerie ; droite : cinq pignons en travers
    l = YB+40-60; pan_zinc(pan((-XM-26, 60+l/2, 0), (-1, 0, 0)), l, XM+26-HW-60, 47.4, EG+8, pas=240., usure=.2, graine=5, faite=False, col=False)
    for k, y in enumerate(YC): T = Matrix.Translation((-1290, y+60, EG+8+376*1.0875))@Matrix.Rotation(math.radians(47.4), 4, 'Y')@Matrix.Rotation(math.pi/2, 4, 'Z')@Matrix.Rotation(math.pi, 4, 'Z'); L.boite(-85, 85, -120, 120, -4, 13, 'fonte', '-z', T); L.boite(-76, 76, -110, 110, 12, 14.5, ('lueur', .22) if k % 2 else 'vitre_sale', '-z', T); [L.boite(q-2.5, q+2.5, -110, 110, 13, 17, 'fer_noir', '-z', T) for q in (-38, 0, 38)]
    x0, x1 = HW+60, XM+30
    for k, (a, b) in enumerate(zip([60.]+YP, YP+[YB+40])):
        w = (b-a)/2; yc = (a+b)/2; h = min(390., w*.96)
        for d in COTES: pan_zinc(pan(((x0+x1)/2, yc+d*w, 0), (0, d, 0)), x1-x0, w, math.degrees(math.atan2(h, w)), ED+12, pas=240., usure=.16, graine=k+7*(d > 0), faite=d > 0, debord=0, col=False)
        L.prisme([(a, ED), (b, ED), (yc, ED+h)], 30, ('brique', .7), Matrix(((0, 0, 1, XM-30), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), True); L.rev([(58, -1), (58, 6), (46, 8), (44, 1)], (XM, yc, ED+h*.4), UX, 'pierre', 12, False); L.rev([(47, -1), (45, 2)], (XM, yc, ED+h*.4), UX, ('lueur', .35 if k % 2 else .1), 12)
        for t in COTES: L.barreau((XM+4, yc+t*(w+4), ED+4), (XM+4, yc, ED+h+12), 26, 9, 'pierre', UX)
        for xx, e, m in ((HW+60, 1, ('tole', .8)), (HW+14, -1, ('tole', 1.))): P = [(xx, a, ED), (xx, yc, ED+h), (xx, b, ED), (xx, b, ZR+232), (xx, a, ZR+232)]; L.add(m, P, [(0, 1, 4), (1, 3, 4), (1, 2, 3)] if e < 0 else [(4, 1, 0), (4, 3, 1), (3, 2, 1)])
        L.boite(x0, x0+7, b-7, b+7, ED, ZR+232, 'fer_noir', '-x-z+z'); [L.boite(x0-1, x0+9, yc-150, yc+150, z, z+16, 'zinc') for z in (2250, 2290, 2330, 2370)] if k % 2 else L.boite(x0-1, x0+4, a, b, 2300, 2316, 'fer_noir', '-x')
    for a, b in zip([YT]+YP, YP+[YB+40]): L.boite(-HW-60, -HW-14, a, b, 2500, ZR+232, ('tole', .8), '-y+y-z+z')
    # soupapes : trois colonnes d'échappement haubanées, à droite, sur le quatrième bas-côté
    for i, (y, h, r) in enumerate(((3215, 3760, 34), (3355, 4080, 40), (3480, 3520, 26))): L.rev([(r*1.5, 1900), (r*1.5, 2250), (r, 2262), (r, h-90), (r*1.25, h-84), (r*1.25, h-60), (r, h-54), (r, h), (r*.8, h), (r*.8, h-40)], (1180+i*10, y, 0), UZ, ('tole_rouillee' if i == 1 else 'tole', .9), 9); [L.rev([(r-1, z-7), (r+5, z-5), (r+5, z+5), (r-1, z+7)], (1180+i*10, y, 0), UZ, 'fer_noir', 9, False) for z in np.arange(2520, h-150, 330)]; vapeur((1180+i*10, y, h+6), (0, 0, 1), 1.8, .55, 2.4, 'vapeur', (.05, .11, 0.)[i]) if i < 2 else None
    for z in (2800, 3350): L.barreau((1180, 3190, z), (1190, 3500, z), 14, 6, 'fer_noir'); L.barreau((1186, 3355, z), (large(z, 60)-6, 3355, z-60), 9, 9, 'fer_noir')
    L.fin()
bas_cotes()

def galerie():
    """galerie à charbon : caisson de tôle posé sur les pinacles, de la tour à la dernière trémie, une goulotte par chaudière"""
    L = Lot('Galerie'); x0, x1, z0, z1 = -XM-8, -1372., 2490., 2790.; y0, y1 = 62., 4330.
    L.boite(x0, x1, y0, y1, z0, z1, ('tole', .7), '+z'); L.boite(x0-14, x1+14, y0-6, y1+8, z0-14, z0, 'fer_noir')
    xm = (x0+x1)/2; pr = [(x0-22, z1-6), (xm, z1+74), (x1+22, z1-6)]
    for a, b in zip(pr, pr[1:]): quad(L, 'tole_rouillee', (a[0], y0-24, a[1]), (b[0], y0-24, b[1]), (b[0], y1+24, b[1]), (a[0], y1+24, a[1]))
    for y in (y0, y1): L.prisme([(x0, z1-4), (x1, z1-4), (xm, z1+66)], 4, 'tole', XZ(y+2), True)
    for k, y in enumerate(np.linspace(y0+6, y1-6, 11)):
        for x, d in ((x0, -1), (x1, 1)): L.boite(*sorted((x, x+d*6)), y-5, y+5, z0, z1, 'fer_noir', '-z+z')
        L.barreau((pr[0][0], y, pr[0][1]+3), (xm, y, pr[1][1]+3), 5, 5, 'fer_noir', UZ, False); L.barreau((xm, y, pr[1][1]+3), (pr[2][0], y, pr[2][1]+3), 5, 5, 'fer_noir', UZ, False)
        if k < 10:
            yc = y+210
            for x, d in ((x0, -1), (x1, 1)):
                if rnd.random() < .7: L.boite(*sorted((x, x+d*3)), yc-52, yc+52, 2640, 2724, 'fonte'); m = ('lueur', .4) if rnd.random() < .5 else 'vitre_sale'; [L.boite(*sorted((x+d*2, x+d*3.6)), yc+a*50+3, yc+a*50+46, 2645, 2719, m) for a in (-1, 0)]
                else: L.barreau((x+d*3, y+6, z0+8), (x+d*3, y+276, z1-14), 9, 3, 'fer_noir', UX, False)
    for k, yc in enumerate(YC):                                             # goulottes vers les trémies de gauche
        L.tube(cdl([(x1-30, yc-90, z0+40), (x1+70, yc-90, z0-20), (-1120, yc-90, 2330), (-1120, yc-90, 1880)], 40), 26, 'tole_rouillee', 9, bouts=True); mc._bride(L, (-1252, yc-90, 2400), (100, 0, -140), 26)
        L.boite(x0+20, x1-20, yc-60, yc+60, z1+30, z1+92, 'tole') if k % 2 else L.rev([(20, 0), (20, 60), (34, 62), (4, 84)], (xm, yc, z1+60), UZ, 'zinc', 9)
    # culbuteur : la bande verse ici, plus haut que le reste
    L.boite(x0-12, x1+12, 2680, 3060, z1-60, 3130, ('tole', .8)); T = [(x0-34, 2656), (x1+34, 2656), (x1+34, 3084), (x0-34, 3084)]; L.add('zinc', [(x, y, 3126) for x, y in T]+[(xm-40, 2830, 3300), (xm+40, 2830, 3300), (xm+40, 2910, 3300), (xm-40, 2910, 3300)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); L.boite(xm-44, xm+44, 2826, 2914, 3296, 3380, 'tole'); L.boite(xm-56, xm+56, 2814, 2926, 3380, 3390, 'zinc')
    for x, d in ((x0-12, -1), (x1+12, 1)): [L.boite(*sorted((x, x+d*6)), y-5, y+5, z1-60, 3126, 'fer_noir', '-z+z') for y in (2686, 2870, 3054)]; quad(L, ('lueur', .4), *[(x+d*2, a, b) for a, b in ((2730, 2930), (2820, 2930), (2820, 3050), (2730, 3050))][::d]); L.boite(*sorted((x-d*1, x+d*5)), 2722, 2828, 2986, 2994, 'fonte')
    # raccord à la tour
    L.boite(x1-4, -1056, 130, 330, z0+10, z1-20, ('tole', .7)); L.boite(x1-4, -1056, 120, 340, z1-22, z1-10, 'zinc'); L.barreau((-1060, 230, 2180), (x1+10, 230, z0+8), 20, 14, 'fer_noir', UY); L.fin()
galerie()

# =============================================================== 4. FAÇADE SUR LA CHAUSSÉE
TG = pan((-830, YF, 0)); TD = pan((800, YF, 0)); XB, XW = -835., -700.      # benne et contrepoids dans la rainure de la tour gauche
def tours():
    s1 = baie(63, 262, 270, 3180, 'droit', nu=True, prof=112.); g1 = [s1]+[baie(-164, z, 62, 190, 'cintre') for z in (980, 1560, 2140)]
    mur(TG, 460, 3550, g1, ('brique', .75), 110, detail=0, pas=640., chants='gd'); [fenetre(TG, b, (2, 3), allumee=.8, graine=i, detail=0) for i, b in enumerate(g1[1:4])]
    s2 = baie(0, 720, 190, 1270, 'droit', nu=True, prof=112.); g2 = [s2]+[baie(-95, 2210, 110, 330, 'cintre'), baie(95, 2210, 110, 330, 'cintre')]
    mur(TD, 400, 2830, g2, ('brique', .75), 110, detail=0, pas=640., chants='gd'); [fenetre(TD, b, (2, 4), allumee=.9, graine=i+4, detail=0) for i, b in enumerate(g2[1:])]
    L = Lot('Tours')
    for x0, x1, zt in ((-1060, -600, 3550), (600, 1000, 2830)):
        L.boite(x0, x1, YF+110, YF+150, 0, zt, ('brique', 1.), '-z')         # fond des rainures, face intérieure de la nef
        L.boite(x0, x1, YF+150, YT+40, ZT-560, ZT+2, ('tole', 1.), '+z'); [L.prisme([(0, 0), (240, 260), (240, 285), (0, 285)], 12, 'fonte', Matrix(((0, 0, 1, x-6), (1, 0, 0, YF+150), (0, 1, 0, ZT-845), (0, 0, 0, 1))), True) for x in np.linspace(x0+60, x1-60, 3)]
    # joues et revers des tours au-dessus de la terrasse et des toits
    for x, d, zt, gr in ((-600, 1, 3550, 1), (-1060, -1, 3550, 2), (600, -1, 2830, 3), (1000, 1, 2830, 4)):
        M_ = pan((x, YF+215, 0), (d, 0, 0)); h = zt-ZT; b = [baie(0, ZT+(90 if gr == 1 else 330), 118, 245, 'arc', passe=False) if gr == 1 else baie(0, ZT+330, 120, 260, 'cintre')]+([baie(0, ZT+820, 120, 300, 'cintre')] if zt > 3000 else [])
        mur(M_, 430, h, b, ('brique', .75), 30, z=ZT, detail=0, pas=600., chants='', col=gr in (1, 3)); [fenetre(M_, q, (2, 3), allumee=.6, graine=gr+i, detail=0) for i, q in enumerate(b)]
    for x, l, zt in ((-830, 460, 3550), (800, 400, 2830)): M_ = pan((x, YT+40, 0), (0, 1, 0)); mur(M_, l, zt-ZT, [], ('brique', .8), 20, z=ZT, detail=0, pas=600., chants='', col=False)
    # corniches et bandeaux, quatre faces
    for x, l, zt in ((-830, 460, 3550), (800, 400, 2830)):
        for k, (M_, w) in faces(l, 430, x, YF).items(): corniche(M_, w, zt-76, 38, 64, onglets='gd', pas=145., detail=0); bandeau(M_, w, zt-330, 'pierre', 'larmier', onglets='gd') if k != 'arriere' else None
        for z in (ZT-8, 1190): bandeau(pan((x, YF, 0)), l, z, 'pierre', 'larmier', [s1 if x < 0 else s2] if x < 0 else [dict(s2, x=0)], 'gd')
        terrasse(x-l/2, x+l/2, YF, YF+430, zt-4, 46, col=False)
    # rainure de la benne : guides, seuil, cadre de fer
    for a, b in ((-902, YF), (-632, YF)): L.boite(a-9, a+9, b-7, b+30, 250, 3452, 'fer_noir', '+y'); L.couture((a, b-7, 270), (a, b-7, 3440), 48, 2.4, 'fonte', -UY, True)
    L.boite(-911, -623, YF-8, YF+30, 3440, 3464, 'fer_noir', '+y'); L.boite(-911, -623, YF-9, YF+108, 246, 264, 'fer_noir', '+y')
    for x in (XB-60, XB+60, XW-60, XW+60): L.boite(x-3, x+3, YF+52, YF+62, 262, 3440, 'acier', '-z+z')
    for z in np.arange(560, 3400, 290): L.boite(-900, -634, YF+84, YF+92, z-7, z+7, 'fer_noir', '-x+x')
    # contrepoids de la porte, à droite : gueuses empilées, chaînes, cadre
    for a in (-95, 95): L.boite(800+a-8, 800+a+8, YF-7, YF+30, 712, 1998, 'fer_noir', '+y'); L.couture((800+a, YF-7, 730), (800+a, YF-7, 1980), 60, 2.4, 'fonte', -UY, True)
    L.boite(697, 903, YF-9, YF+108, 704, 722, 'fer_noir', '+y')
    for i in range(6): w = 78-(i == 5)*14; L.boite(800-w, 800+w, YF+14, YF+92, 790+i*62, 790+i*62+58, ('fonte', .5) if i != 3 else 'tole_rouillee'); L.boite(800-w*.5, 800+w*.5, YF+11, YF+15, 806+i*62, 832+i*62, 'fonte', '+y')
    for a in (-46, 46): L.cyl((800+a, YF+52, 770), (800+a, YF+52, 1200), 4, 'acier', 6); [L.rev([(4.6, 0), (4.6, 9)], (800+a+(1.5 if i % 2 else -1.5), YF+52, 1200+i*13), UZ, 'fer_noir', 4, False) for i in range(60)]
    texte('8 600 KG', base3((800, YF+11, 881), UX, -UY), 22, 'peinture_creme', .3)
    L.fin()
    [garde_corps([(x, YF+3, 0), (x+.1, YF+3, 0)]) for x in ()]
tours()

def molettes():
    """chevalement de la tour : grande molette de 3 m, deux renvois, cabine de treuil. La benne et le contrepoids pendent au même câble"""
    y = YF+57; zm = 4030.; R0 = 150.; xc = (XB+XW)/2; co = 1/70.; am = 1480.; L = Lot('Chevalement'); f = 'fer_noir'
    for q in (y-62, y+62):
        for s in COTES: L.barreau((xc+s*205, q+(q-y)*.35, 3546), (xc+s*42, q, zm+26), 20, 20, f, UY); L.barreau((xc+s*205, q+(q-y)*.35, 3546), (xc-s*110, q+(q-y)*.15, 3546+260), 9, 5, f, UY, False)
        L.boite(xc-150, xc+150, q-7, q+7, 3742, 3760, f); L.boite(xc-104, xc+104, q-6, q+6, 3896, 3912, f); L.boite(xc-60, xc+60, q-12, q+12, zm-14, zm+4, 'fonte'); mc._palier(L, (xc, q, zm+16), UY, 9, 0)
    for z, w in ((3751, 150), (3904, 104)): [L.boite(xc+s*w-7, xc+s*w+7, y-70, y+70, z-8, z+8, f) for s in COTES]
    L.boite(xc-190, xc+190, y-88, y+150, zm+178, zm+186, 'tole_rouillee'); quad(L, 'zinc', (xc-206, y-102, zm+184), (xc+206, y-102, zm+184), (xc+206, y+30, zm+236), (xc-206, y+30, zm+236)); quad(L, 'zinc', (xc+206, y+164, zm+184), (xc-206, y+164, zm+184), (xc-206, y+30, zm+236), (xc+206, y+30, zm+236))
    for s in COTES: [L.barreau((xc+s*(42 if q < 0 else 60), y+q, zm+20), (xc+s*170, y+q*1.2, zm+180), 9, 9, f, UY) for q in (-62, 62)]; L.prisme([(y-102, zm+184), (y+164, zm+184), (y+30, zm+236)], 3, 'tole', Matrix(((0, 0, 1, xc+s*198), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), True)
    L.barreau((xc, y+70, zm-10), (xc-40, YT+20, 3556), 16, 16, f, UX); L.barreau((xc-150, y+60, 3750), (xc-150, YT+20, 3556), 12, 12, f, UX)
    r1 = 34.                                                                 # renvois : ramènent les brins à l'aplomb de la rainure
    for s, xv in ((-1, XB), (1, XW)): xq = xv+(-s)*r1*0; L.cyl((xc+s*R0, y, zm), (xv, y, 3600), 1.8, 'acier', 5, False); L.cyl((xv, y, 3602), (xv, y, 268), 1.8, 'acier', 5, False)
    L.boite(-1040, -930, YF+190, YF+400, 3546, 3800, 'tole'); L.boite(-1048, -922, YF+182, YF+408, 3800, 3812, 'zinc'); L.boite(-932, -927, YF+230, YF+340, 3650, 3740, ('lueur', .6)); L.fin()
    W = Lot('Molette'); mc._jante(W, V3((xc, y, zm+16)), -UY, R0, 16, 14, 'fonte', 28); mc._rayons(W, V3((xc, y, zm+16)), -UY, 12, R0-12, 8, 10, 6, 'peinture_rouge'); W.rev([(20, -26), (20, 26)], (xc, y, zm+16), -UY, 'fonte', 12); W.cyl((xc, y-74, zm+16), (xc, y+74, zm+16), 8, 'acier_poli', 8)
    anime(W.fin(), I4, (xc, y, zm+16), (0, -1, 0), 'bat', co, am/R0, .5, nom='molette')
    for s, xv in ((-1, XB), (1, XW)):
        P = Lot('Renvoi'); P.rev([(r1, -8), (r1, -5), (r1-6, -3), (r1-6, 3), (r1, 5), (r1, 8)], (xv-s*r1*.0, y, 3610), -UY, 'fonte', 16); P.cyl((xv, y-60, 3610), (xv, y+60, 3610), 5, 'acier_poli', 6); anime(P.fin(), I4, (xv, y, 3610), (0, -1, 0), 'bat', co, am/r1, .5, nom='renvoi')
    zc = 1790.
    B = Lot('Benne'); w = 54
    for q in COTES: B.add('tole', [(XB+q*w, y-34, zc-80), (XB+q*w, y+34, zc-80), (XB+q*w, y+34, zc+60), (XB+q*w, y-34, zc+60)][::q], [(0, 1, 2, 3)])
    B.add(('tole_rouillee', .8), [(XB-w, y-34, zc-80), (XB+w, y-34, zc-80), (XB+w, y-34, zc+60), (XB-w, y-34, zc+60)], [(0, 1, 2, 3)]); B.add('tole', [(XB+w, y+34, zc-80), (XB-w, y+34, zc-80), (XB-w, y+34, zc+60), (XB+w, y+34, zc+60)], [(0, 1, 2, 3)]); quad(B, 'fer_noir', (XB-w, y+34, zc-80), (XB+w, y+34, zc-80), (XB+w, y-34, zc-80), (XB-w, y-34, zc-80))
    for z in (-80, -14, 56): B.boite(XB-w-3, XB+w+3, y-38, y-33, zc+z-5, zc+z+5, 'fer_noir', '+y')
    for x in (-w, 0, w): B.boite(XB+x-4, XB+x+4, y-37, y-33, zc-80, zc+60, 'fer_noir', '+y')
    B.rivets([(XB+x, y-38, zc+z) for x in np.linspace(-48, 48, 7) for z in (-80, 56)], -UY, 2.2, 'fonte', True)
    for i in range(9): u, v = rnd.uniform(-38, 38), rnd.uniform(-20, 20); B.rev([(rnd.uniform(14, 24), 0), (rnd.uniform(10, 16), rnd.uniform(10, 20)), (2, rnd.uniform(20, 28))], (XB+u, y+v, zc+48), (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), 1), 'charbon', 6)
    for q in COTES: B.barreau((XB+q*w, y, zc+58), (XB+q*8, y, zc+150), 8, 4, 'acier', UY); B.boite(*sorted((XB+q*(w+1), XB+q*(w+9))), y-8, y+8, zc-60, zc-36, 'bronze'); B.boite(*sorted((XB+q*(w+1), XB+q*(w+9))), y-8, y+8, zc+20, zc+44, 'bronze')
    B.boite(XB-14, XB+14, y-7, y+7, zc+142, zc+160, 'acier'); anime(B.fin(), I4, (XB, y, zc), (0, 0, 1), 'glisse', co, am, 0., nom='benne')
    K = Lot('Contrepoids')
    for i in range(5): K.boite(XW-54, XW+54, y-32, y+34, zc-140+i*56, zc-140+i*56+52, ('fonte', .4)); K.boite(XW-26, XW+26, y-35, y-31, zc-126+i*56, zc-102+i*56, 'fonte', '+y')
    for q in COTES: K.boite(XW+q*40-5, XW+q*40+5, y-37, y-31, zc-146, zc+146, 'acier', '+y'); [K.boite(*sorted((XW+q*54, XW+q*63)), y-8, y+8, zc+z, zc+z+26, 'bronze') for z in (-130, 100)]
    K.boite(XW-46, XW+46, y-10, y+10, zc+138, zc+154, 'acier'); K.rev([(9, 0), (9, 22), (4, 30)], (XW, y, zc+152), UZ, 'acier', 8); anime(K.fin(), I4, (XW, y, zc), (0, 0, 1), 'glisse', co, am, .5, nom='contrepoids')
    B = Lot('Cheminees'); q = V3((-985, YF+110, 0)); B.boite(q.x-66, q.x+66, q.y-66, q.y+66, 3540, 3620, ('brique', 1.)); B.boite(q.x-74, q.x+74, q.y-74, q.y+74, 3616, 3632, 'pierre')
    for i, (u, v, h, r) in enumerate(((-32, 30, 4740, 27), (34, 26, 4330, 23), (2, -34, 4520, 20))):
        p = q+V3((u, v, 0)); B.rev([(r, 3625), (r, h-70), (r*1.3, h-64), (r*1.3, h-46), (r, h-40), (r*1.12, h), (r*.8, h), (r*.8, h-50), (.1, h-50)], (p.x, p.y, 0), UZ, ('tole' if i else 'tole_rouillee', 1.), 11); [B.rev([(r-.3, z-6), (r+4, z-6), (r+4, z+6), (r-.3, z+6)], (p.x, p.y, 0), UZ, 'fer_noir', 11, False) for z in np.arange(3800, h-120, 230)]; vapeur((p.x, p.y, h+4), (0, .2, 1), 2., .6, 2.4, 'fumee') if i < 2 else None
    for z in (3900, 4200): B.boite(q.x-66, q.x+66, q.y-62, q.y-52, z-5, z+5, 'fer_noir'); B.boite(q.x-66, q.x+66, q.y+50, q.y+60, z-5, z+5, 'fer_noir'); [B.boite(q.x+w-5, q.x+w+5, q.y-62, q.y+60, z-5, z+5, 'fer_noir') for w in (-61, 61)]
    [B.cyl((q.x+u*50, q.y+v*50, 4200), (q.x+u*64, q.y+v*(64 if v < 0 else 270), 3556), 1.3, 'acier', 4, False) for u in COTES for v in COTES]; B.fin()
molettes()

def portail():
    """caisson-poutre du linteau, quatre vantaux emboîtés, guides, goussets, chiffre II"""
    L = Lot('Portail'); f = 'fer_noir'; y0 = YF-22
    L.boite(-600, 600, y0, y0+10, ZL, ZT, ('fer_noir', .6), '+y'); L.boite(-600, 600, y0-14, YT, ZL-6, ZL+4, f, '-x+x'); L.boite(-606, 606, y0-14, y0+30, ZT-4, ZT+6, f); L.boite(-600, 600, y0-8, y0+4, ZL+4, ZL+34, f, '+y'); L.boite(-600, 600, y0-8, y0+4, ZT-34, ZT-4, f, '+y')
    X = np.linspace(-585, 585, 11)
    for x in X: L.prisme([(0, 0), (22, 14), (8, 60), (8, 330), (22, 400), (0, 412)], 5, f, Matrix(((0, 0, 1, x-2.5), (-1, 0, 0, y0), (0, 1, 0, ZL+4), (0, 0, 0, 1))), True)
    for z in (ZL+19, ZT-19): L.couture((-590, y0-8, z), (590, y0-8, z), 29, 2.8, 'fonte', -UY, True)
    for i in (1, 2, 7, 8): L.barreau((X[i]+4, y0-2, ZL+40), (X[i+1]-4, y0-2, ZT-40), 11, 3, f, UY, False); L.barreau((X[i]+4, y0-2, ZT-40), (X[i+1]-4, y0-2, ZL+40), 11, 3, f, UY, False)
    # nom de la nef, lettres de bronze d'une hauteur de porte, boulonnées sur l'âme de la poutre
    for x in (215, 335): L.boite(x-22, x+22, y0-22, y0+1, ZL+96, ZT-96, 'laiton_mat', '+y'); [L.boite(x-46, x+46, y0-22, y0+1, z, z+20, 'laiton_mat', '+y') for z in (ZL+84, ZT-104)]
    t = texte('NEF', base3((-150, y0-11, (ZL+ZT)/2+2), UX, -UY), 268, 'laiton_mat', 10); t.data.offset = 5.; t.data.resolution_u = 1
    [setattr(o.data, 'resolution_u', 1) for o in bpy.data.objects if o.type == 'FONT']
    for s in COTES:                                                         # goussets d'angle, cornière d'usure, guides des vantaux
        P = [(0, 0), (0, -230)]+[(210*(1-math.cos(t)), -230+210*math.sin(t)) for t in np.linspace(.2, 1.45, 6)]+[(230, 0)]; L.prisme([(s*(-600+a)*-1, ZL-6+b) for a, b in P][::1 if s < 0 else -1], 9, f, XZ(y0+30), True); L.rivets([(s*(600-13), y0+20.6, ZL-30-i*32) for i in range(6)]+[(s*(600-40-i*32), y0+20.6, ZL-19) for i in range(6)], -UY, 2.6, 'fonte', True)
        a, b = sorted((s*586, s*612)); L.boite(a, b, YF-8, YF+20, 0, ZL-6, f, '-z'); [L.boite(*sorted((s*585.4, s*600)), YF-8.6, YF-7.6, z, z+30, 'peinture_creme' if i % 2 else 'peinture_noire', '+y') for i, z in enumerate(range(20, 200, 30))]
        for y in (195, 296): L.boite(*sorted((s*596, s*634)), y-5, y+5, 0, ZL, f, '-z'); 
        L.boite(*sorted((s*628, s*634)), 195, 296, 0, ZL, 'acier', '-z'); mailles_mur(L, ('brique', .9), s*634, s*634+.01, 0, 1, 0, 1, 1)
        quad(L, ('brique_vernissee', .9), *[(s*600, y, z) for y, z in ((YF+18, 0), (191, 0), (191, 210), (YF+18, 210))][::-s]); quad(L, ('brique', .9), *[(s*600, y, z) for y, z in ((YF+18, 210), (191, 210), (191, ZL), (YF+18, ZL))][::-s]); L.boite(*sorted((s*597, s*601)), YF+20, 190, 206, 214, 'laiton_mat')
        L.col(*sorted((s*600, s*690)), 188, 300, 0, ZL)
    # premier vantail resté à mi-course ; les trois autres emboîtés au-dessus
    za = 1372.; L.boite(-590, 590, 203, 213, za, za+420, ('tole', .9)); L.boite(-592, 592, 198, 218, za-8, za+10, 'acier')
    for x in np.linspace(-560, 560, 9): L.boite(x-5, x+5, 194, 204, za+8, za+300, f, '+y+z')
    for z in (za+22, za+118, za+214): L.boite(-588, 588, 196, 204, z-7, z+7, f, '+y'); L.couture((-580, 196, z), (580, 196, z), 47, 2.6, 'fonte', -UY, True)
    for i in range(12): a = -590+i*98.4; L.add('peinture_creme' if i % 2 else ('peinture_rouge', .8), [(a, 197.6, za-7), (a+98, 197.6, za-7), (a+98, 197.6, za+9), (a, 197.6, za+9)], [(0, 1, 2, 3)])
    for k in range(3): L.boite(-590, 590, 226+k*24, 236+k*24, ZL-26+k*7, ZL+300, ('tole', .9), '+z')
    for s in COTES: L.boite(s*470-14, s*470+14, 190, 206, za+240, za+300, 'bronze'); [L.rev([(5, 0), (5, 11)], (s*470+(1.6 if i % 2 else -1.6), 200, za+290+i*15), UZ, f, 4, False) for i in range(9)]
    # plafond du caisson et mur de fond sous le tympan
    L.boite(-640, 640, YT-4, YT+10, ZL, ZT+80, ('tole', 1.), '-z'); L.col(-640, 640, y0, YT, ZL, ZT); L.col(-640, 640, 203, 213, za, ZL); L.fin()
    # terrasse
    G = Lot('Terrasse'); X = np.linspace(-600, 600, 7)
    for a, b in zip(X, X[1:]): [G.boite(a+.6, b-.6, c+.6, d-.6, ZT+1, ZT+6.4+rnd.uniform(0, .4), 'plaque_sol', '-z') for c, d in ((YF, 235), (235, YT))]
    rampe(G, [(-598, YF-6, ZT+6), (598, YF-6, ZT+6)], 200); G.tube(cdl([(560, YF+30, ZT+6), (560, YF+30, ZT-60), (560, y0-24, ZT-60), (560, y0-24, ZT-130)], 14), 7, 'zinc', 8, bouts=True); G.fin()
portail()

def tympan():
    """verrière ogivale rougeoyante : petits fers, meneaux, manomètre de nef de 4,8 m lu par tout le quartier"""
    L = Lot('Tympan'); y = YT; z0 = ZT+80; e = -62.; f = 'fer_noir'; zg, rg = 3230., 238.
    n = 22; dz = 88.; zt = arc(e, 10)[-1][1]; Z = np.arange(z0, zt, dz).tolist()+[zt]
    U = np.linspace(-1, 1, n+1)*large(ZS, e); fer = Lot('Petits_fers')
    for j, (a, b) in enumerate(zip(Z, Z[1:])):
        wa, wb = large(a, e), large(b, e) if b < zt else 0.
        for i in range(n):
            q = [(max(-w, min(w, U[i+d])), z) for w, z, d in ((wa, a, 0), (wa, a, 1), (wb, b, 1), (wb, b, 0))]
            if abs(q[0][0]-q[1][0])+abs(q[2][0]-q[3][0]) < 2: continue
            m = (sum(p[0] for p in q)/4, (a+b)/2); 
            if math.hypot(m[0], m[1]-zg) < rg-55: continue
            t = (a-z0)/(zt-z0); r = rnd.random(); nu = float(bruit(np.array([[m[0]/260+9, m[1]/330, 1.7]]), 4)[0])     # la lueur monte des foyers : vive et orange en bas, rouge sombre vers la clé, plus terne aux rives
            v = max(0., 1-t*.92)*(1-.35*abs(m[0])/730)*(.86+.34*nu)+rnd.uniform(-.05, .05); v = round(max(.06, min(1., v))*7)/7
            glo = ('lueur', round(v*.3, 3)) if nu > .22 and t < .7 else ('braise', round(v*.62, 3)); p = [(x+.8*(1 if k in (0, 3) else -1), y+rnd.uniform(-.5, .5), z) for k, (x, z) in enumerate(q)]
            if not (r < .075 and r >= .022): rnd.random()
            W = max(abs(p[1][0]-p[0][0]), abs(p[2][0]-p[3][0]), 4.); H = b-a; fc = bilin(*p); nn = V3((0, 1, 0))
            r2 = rv.random(); part = max(0., .62-t*.95)                        # en bas, des vitres si grasses que la lueur des foyers s'y accroche
            if r2 < part: L.add(glo, p, [(0, 1, 2, 3)]); coulure(L, fc, nn, rv.uniform(.2, .8), 1., H*rv.uniform(.3, 1.), rv.uniform(4, 14), 1/W, 1/H) if rv.random() < .6 else None
            elif W > 20: carreau(L, fc, nn, 0., 1., 0., 1., W, H, casse=.05, tole=.07, ambre=.7, coul=.42)
            else: L.add(SUIE, p, [(0, 1, 2, 3)])
        L.boite(-wa, wa, y-4, y+5, a-2.4, a+2.4, f, '-x+x') if j else None
    for i, u in enumerate(U[1:-1], 1):
        x = abs(u); h = zt-1 if x < 1 else (ZS+math.sqrt((R_+e)**2-(x+C_)**2)); fort = i in (3, 7, 15, 19, 11); w, d = (9, 30) if fort else (2.4, 6)
        L.boite(u-w, u+w, y-d, y+d*.6, z0, h, f, '-z+z')
        if fort: L.boite(u-w-6, u+w+6, y-d-3, y-d, z0, h, f, '-z+z+y')
    for z in (z0+dz*4, ZS, ): w = large(z, e); L.boite(-w, w, y-32, y+16, z-9, z+9, f, '-x+x')
    # cadre maçonné et cintre de fer avancé
    P, Q = arc(-8, 12), arc(e-6, 12)
    for s in COTES:
        for i in range(12): p = [(s*P[i][0], P[i][1]), (s*P[i+1][0], P[i+1][1]), (s*Q[i+1][0], Q[i+1][1]), (s*Q[i][0], Q[i][1])]; L.add('refractaire', [(a, y-26, b) for a, b in p][::-s], [(0, 1, 2, 3)]); L.add('refractaire', [(p[3][0], y-26, p[3][1]), (p[2][0], y-26, p[2][1]), (p[2][0], y+8, p[2][1]), (p[3][0], y+8, p[3][1])][::s], [(0, 1, 2, 3)])
        L.boite(*sorted((s*(HW+e-6), s*(HW+14))), y-26, y+20, ZT, ZS, ('brique', .9), '-z')
    L.boite(-800, 800, y-34, y+24, ZT, z0, ('brique', .9), '-z'); L.boite(-800, 800, y-42, y+26, z0-4, z0+9, 'pierre')
    cintre(L, YT-66, -60, -4, 20, 10, 'fonte', False)
    # manomètre de nef : 0 à 20 bar, rouge dès 16
    M_ = base3((0, y-34, zg), UX, -UY); G = Lot('Manometre', M_); G.rev([(rg-14, -26), (rg+8, -26), (rg+14, -8), (rg+14, 10), (rg+4, 22), (rg-8, 24), (rg-13, 12)], (0, 0, 0), UZ, 'laiton', 40, False); G.rev([(rg-10, -26), (rg-10, 2)], (0, 0, 0), UZ, ('email_blanc', .6), 40)
    an = lambda v: math.radians(225-270*v/20); 
    for k in range(41):
        v = k*.5; a = an(v); g = k % 4 == 0; r0, r1, w = rg*(.70 if g else .80), rg*.9, 4.6 if g else 2.; c, s_ = math.cos(a), math.sin(a); G.add('encre_rouge' if v >= 16 else 'encre', [(r0*c+w*s_, r0*s_-w*c, 2.6), (r1*c+w*s_, r1*s_-w*c, 2.6), (r1*c-w*s_, r1*s_+w*c, 2.6), (r0*c-w*s_, r0*s_+w*c, 2.6)], [(0, 1, 2, 3)])
    A = np.linspace(an(16), an(20), 9); G.add(('signal_rouge', .5), [(rg*k*math.cos(t), rg*k*math.sin(t), 3) for t in A for k in (.905, .945)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(8)]); G.rev([(20, 0), (20, 14), (12, 20)], (0, 0, 2), UZ, 'laiton', 14)
    for k in range(8): t = k*math.pi/4+.39; G.boulon((math.cos(t)*(rg+3), math.sin(t)*(rg+3), 20), UZ, 5, 'bronze')
    for t in (0, 1, 2, 3): c = math.pi/4+t*math.pi/2; G.barreau((math.cos(c)*rg, math.sin(c)*rg, -18), (math.cos(c)*(rg+130), math.sin(c)*(rg+130), -18), 12, 12, f, UZ)
    G.fin(); [texte(str(v), M_@Matrix.Translation((rg*.56*math.cos(an(v)), rg*.56*math.sin(an(v)), 2.1)), 40, 'encre_rouge' if v >= 16 else 'encre', .2) for v in (0, 4, 8, 12, 16, 20)]; texte('BAR', M_@Matrix.Translation((0, -rg*.42, 2.1)), 30, 'encre', .2)
    N = Lot('Aiguille', M_); a = an(15.3); c, s_ = math.cos(a), math.sin(a); N.add('encre', [(-60*c+9*s_, -60*s_-9*c, 8), (rg*.86*c, rg*.86*s_, 8), (-60*c-9*s_, -60*s_+9*c, 8)], [(0, 1, 2)]); N.rev([(26, 6), (26, 10)], (-52*c, -52*s_, 0), UZ, 'encre', 10); anime(N.fin(), M_, (0, 0, 8), (0, 0, 1), 'bat', .06, .035, nom='aiguille_nef')
    L.tube(cdl([(rg*.0, y-40, zg-rg-6), (0, y-40, zg-rg-60), (110, y-40, zg-rg-60), (110, y-40, ZT+190)], 14), 4, 'cuivre', 7); L.fin()
    for x in (-150, 150): lampe((x, y-150, zg+110), 260, (1., .72, .4), 7, d=(-x*.4, 90, -60), angle=120, groupe='rue')
    lampe((0, y-60, 2500), 1500, (1., .33, .1), 34, d=(0, -1, -.45), angle=150, groupe='forge')
tympan()

def machine_des_grilles():
    """machine à volant de la terrasse, transmission aux deux lignes d'arbres de la nef, une courroie par chaudière"""
    xe, w, Rm, Rl = -150., .45, 46., 38.; m = machine_a_volant(I4, xe, ZT+6, 165, YT-190, tours=w, cote=1); ax = m['axe']; zc = ax.z; wl = w*Rm/Rl; T = Matrix(((0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))); A = Lot('Arbre_moteur'); yp = (512., 536.)
    A.cyl((xe, YT-160, zc), (xe, 556, zc), 6, 'acier_poli', 8)
    for y in yp: A.rev([(Rm-3, -8), (Rm, -8), (Rm+.8, 0), (Rm, 8), (Rm-3, 8), (Rm-3, -8)], (xe, y, zc), UY, 'fonte', 18, False); mc._rayons(A, V3((xe, y, zc)), UY, 5, Rm-2, 5, 9, 4, 'fonte')
    K = Lot('Paliers'); anime(A.fin(), I4, (xe, 480, zc), (0, -1, 0), 'tourne', w, nom='arbre_moteur'); mc._palier(K, (xe, 490, zc), UY, 7, 40); K.boite(xe-34, xe+34, YT+8, 505, zc-52, zc-38, 'fonte'); K.prisme([(0, 0), (70, 0), (0, -80)], 8, 'fonte', Matrix(((0, 0, 1, xe-4), (1, 0, 0, YT+8), (0, 1, 0, zc-50), (0, 0, 0, 1))), True)
    zl = 2236.
    for s, y in zip(COTES, yp):
        x = s*650.; bande_c(K, T, y, (xe, zc), Rm, (x, zl), Rl, 11); B = Lot('Ligne'); B.cyl((x, 500, zl), (x, 3960, zl), 4.6, 'acier_poli', 8)
        for q, R0 in [(y, Rl)]+[(c+150, 30.) for c in YC]: B.rev([(R0-3, -7), (R0, -7), (R0, 7), (R0-3, 7)], (x, q, zl), UY, 'fonte', 11, False); mc._rayons(B, V3((x, q, zl)), UY, 4, R0-2, 4, 7, 4, 'fonte')
        for q in (1000, 1810, 2620, 3430): B.rev([(11, -11), (11, -1), (8, 0), (11, 1), (11, 11)], (x, q, zl), UY, 'laiton_mat', 8)
        anime(B.fin(), I4, (x, 500, zl), (0, -1, 0), 'tourne', wl, nom='ligne_arbre')
        for q in [560]+YP[:-1]: K.boite(*sorted((s*640, s*700)), q-7, q+7, zl-26, zl-15, 'fonte'); K.barreau((s*698, q, zl-80), (s*650, q, zl-26), 7, 7, 'fonte', UY); K.boite(x-10, x+10, q-7, q+7, zl-16, zl+9, 'fonte'); K.rev([(6.2, -9), (6.2, 9)], (x, q, zl), UY, 'bronze', 8); K.rev([(1.6, 0), (3.2, 3), (3.2, 8), (.2, 9)], (x, q, zl+8), UZ, 'laiton', 6)
        for c in YC:
            P = Lot('Poulie_grille'); P.rev([(27, -7), (30, -7), (30, 7), (27, 7)], (s*770, c+150, 1455), UY, 'fonte', 11, False); mc._rayons(P, V3((s*770, c+150, 1455)), UY, 4, 28, 4, 7, 4, 'fonte'); P.cyl((s*770, c+120, 1455), (s*770, c+180, 1455), 4, 'acier_poli', 6); anime(P.fin(), I4, (s*770, c+150, 1455), (0, -1, 0), 'tourne', wl, nom='poulie_grille'); bande_c(K, T, c+150, (x, zl), 30, (s*770, 1455), 30, 10); [K.boite(s*770-6, s*770+6, c+d-4, c+d+4, 1398, 1462, 'fonte', '-z') for d in (124, 176)]
    K.fin()
    P = Lot('Vapeur_machine'); a = m['admission']; b = m['echappement']; P.tube(cdl([a-UZ*8, a+UZ*60, (a.x, YT+10, a.z+60)], 16), 6, 'cuivre', 8); P.rev([(12, 0), (12, 6)], (a.x, YT+1, a.z+60), -UY, 'fonte', 10); P.tube(cdl([b-UZ*6, b+UZ*14, (556, b.y, b.z+14), (556, YT-60, b.z+14), (556, YT-60, 3300)], 20), 9, 'fer_noir', 9, bouts=True); [P.boite(552, 600, YT-68, YT-52, z-4, z+4, 'fer_noir') for z in (2500, 2790)]; P.rev([(9, 0), (22, 14), (22, 50), (9, 64), (9, 70), (24, 74), (3, 96)], (556, YT-60, 3290), UZ, 'zinc', 10); P.fin(); vapeur((556, YT-60, 3390), (0, 0, 1), 1.6, .5, 2.2, 'vapeur', .9)
machine_des_grilles()

def flancs_avant():
    """tour droite : bâche à condensats sur chaise de fer. Fronts des bas-côtés"""
    B = Lot('Bache', Matrix.Translation((800, YF+215, 2826))); B.rev([(150, 150), (150, 330), (146, 338), (60, 408), (22, 424), (22, 446), (34, 450), (2, 476)], (0, 0, 0), UZ, ('tole', .7), 18); B.rev([(4, 86), (60, 96), (120, 118), (150, 152)], (0, 0, 0), UZ, 'tole_rouillee', 18); [B.rev([(149, z-5), (154, z-5), (154, z+5), (149, z+5)], (0, 0, 0), UZ, 'fer_noir', 18, False) for z in (156, 216, 276, 330)]
    for i in range(4):
        a = math.pi/4+i*math.pi/2; b = a+math.pi/2; p, q = V3((math.cos(a)*158, math.sin(a)*158, 0)), V3((math.cos(b)*158, math.sin(b)*158, 0)); B.barreau(p, p*.9+UZ*170, 16, 16, 'fer_noir', q-p, False); B.barreau(p+UZ*8, q*.92+UZ*140, 7, 4, 'fer_noir', UZ, False); B.barreau(q+UZ*8, p*.92+UZ*140, 7, 4, 'fer_noir', UZ, False)
    B.cyl((0, 0, -4), (0, 0, 92), 11, 'fer_noir', 8); B.tube(cdl([(136, -40, 170), (176, -40, 170), (176, -40, 300), (136, -40, 300)], 10), 3, 'laiton', 5); B.boite(-21, 21, -166, -150, 40, 330, 'fer_noir', '+y') if False else [B.cyl((-20, -158, z), (20, -158, z), 1.6, 'acier', 4, False) for z in range(20, 340, 32)]; [B.boite(x-2, x+2, -161, -155, 0, 344, 'fer_noir', '-z') for x in (-20, 20)]; B.col(-150, 150, -150, 150, 0, 400); B.fin()
    for s in COTES:
        l = 580 if s < 0 else 640; xc = s*(XM-l/2); M_ = pan((xc, 60, 0)); H = EG if s < 0 else ED; b = [baie(0, 520, 330, 900, 'cintre')]; mur(M_, l, H, b, ('brique', .75), 34, detail=1, pas=640., chants='gd'); verriere(M_, b[0], (66, 90), allumee=1., graine=3*s, detail=0); soubassement(M_, l, 110, baies=[], detail=0); bandeau(M_, l, H-130, 'pierre', 'dents'); [pilastre(M_, x, 110, H-140, 62, 16) for x in (-l/2+40, l/2-40)]
    L = Lot('Front_bas_cotes'); L.prisme([(-XM, EG-4), (-1060, EG-4), (-1060, EG+640)], 34, ('brique', .7), XZ(94), True); L.barreau((-XM-20, 74, EG+10), (-1060, 74, EG+668), 44, 10, 'pierre', UZ)
    for x, xb in ((-1628, -1628), (-1384, -1500)): L.boite(x-8, x+8, 66, 82, 2300, 2480, 'fer_noir', '-z'); L.barreau((x, 74, 2310), (xb, 74, EG+10 if x < -1500 else EG+160), 16, 16, 'fer_noir', UY)
    L.barreau((-1628, 74, 2300), (-1384, 74, 2300), 12, 12, 'fer_noir', UZ); L.barreau((-1628, 74, 1900), (-1384, 74, 2300), 9, 5, 'fer_noir', UY)
    # bord des Presses : seuil de tôle et garde-corps, à fleur du plancher voisin
    for a, b in ((-1640, -1060), (1000, 1640)): L.boite(a, b, 2, 64, 2508, 2520, 'plaque_sol', col=True); [L.barreau((x, 60, 2430), (x, 6, 2508), 8, 8, 'fer_noir', UX) for x in np.linspace(a+30, b-30, 4)]; L.boite(a, b, 52, 64, 2410, 2508, 'fer_noir')
    rampe(L, [(-1364, 56, 2520), (-1064, 56, 2520)]); rampe(L, [(1004, 56, 2520), (1636, 56, 2520)]); [L.barreau((x, 58, 2410), (x, 74, ED-20), 14, 14, 'fer_noir', UY) for x in (1060, 1580)]; L.barreau((1060, 62, ED+40), (1580, 58, 2400), 9, 5, 'fer_noir', UY)
    for s in COTES: mailles_mur(L, ('brique', 1.), min(s*1000, s*1606), max(s*1000, s*1606), 0, EG if s < 0 else ED, 191, 3, 5, 1); L.boite(*sorted((s*1000, s*1606)), 94, 190, EG-20, EG, 'fer_noir'); L.col(*sorted((s*600, s*XM)), YF, 190, 0, ZT)
    L.fin()
flancs_avant()

# =============================================================== 5. FOND : PAROI ET HORLOGE DE QUART
def fond():
    M_ = pan((0, YB, 0)); bp = baie_porte(0, 'P5', z=0); mur(M_, 3280, 1400, [bp], ('brique', 1.), 40, ('brique', .8), detail=1, pas=640., chants='h'); porte(M_, bp, 'fermee', 'peinture_rouge', graine=2, detail=1, matricule='II-FOND')
    L = Lot('Fond'); L.prisme(ogive(14, 1396), 40, ('tole', 1.), XZ(YB+40), True)
    for s in COTES: L.boite(*sorted((s*(HW+10), s*XM)), YB, YB+40, 1396, 2090, ('tole', .9)); L.prisme([(s*(HW+10), 2080), (s*XM, 2080), (s*(HW+10), 2520 if s < 0 else 2360)][::s], 40, ('tole', .8), XZ(YB+40), True)
    for x in np.arange(-700, 701, 200): h = min(large(ZS, 0) and ZS+math.sqrt(max(R_**2-(abs(x)+C_)**2, 0)), 4180); L.boite(x-9, x+9, YB-22, YB+1, 1400, h, 'fer_noir', '-z+z+y'); L.boite(x-9, x+9, YB+40, YB+58, 0, h, 'fer_noir', '-z+z-y')
    for z in (1404, 1960, 2900, 3420): w = large(z, 0); L.boite(-w, w, YB-28, YB+1, z-10, z+10, 'fer_noir', '-x+x+y'); L.boite(-w, w, YB+40, YB+60, z-10, z+10, 'fer_noir', '-x+x-y')
    for s in COTES:                                                         # contreventement du revers, amorces de la moitié non bâtie
        L.barreau((s*20, YB+62, 1400), (s*690, YB+62, 2900), 20, 5, 'fer_noir', UY); L.barreau((s*690, YB+62, 1400), (s*20, YB+62, 2900), 20, 5, 'fer_noir', UY); L.boite(*sorted((s*700, s*765)), YB+40, YB+74, ZR, ZR+118, 'fer_noir')
    V = Lot('Revers', pan((0, YB+40, 0), (0, 1, 0))); V.bande([(-1, 0), (9, 0), (9, 90), (-1, 96)], -1640, -190, 'pierre'); V.bande([(-1, 0), (9, 0), (9, 90), (-1, 96)], 190, 1640, 'pierre'); V.bande([(-1, 1370), (8, 1374), (8, 1396), (18, 1402), (18, 1412), (-1, 1416)], -1640, 1640, 'pierre'); V.fin()
    # horloge : cadran annulaire de 6 m, mouvement visible au centre
    zc, R1_, R2_ = 2470., 300., 208.; H = base3((0, YB-46, zc), UX, -UY); G = Lot('Horloge', H); G.rev([(R1_+6, -48), (R1_+16, -4), (R1_+16, 14), (R1_+4, 22), (R1_-5, 10), (R1_-5, -2)], (0, 0, 0), UZ, 'laiton_mat', 36, False); G.rev([(R2_-9, -48), (R2_-9, 12), (R2_, 16), (R2_+7, 8), (R2_+7, -2)], (0, 0, 0), UZ, 'laiton', 30, False); G.rev([(R2_-6, -22), (R2_-6, -19)], (0, 0, 0), UZ, ('lueur', .22), 24)
    t = np.linspace(0, 2*np.pi, 37); G.add(('lueur', .5), [(k*math.cos(a), k*math.sin(a), 1) for a in t for k in (R2_-2, R1_+2)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(36)])
    for k in range(60):
        a = math.pi/2-k*math.pi/30; g = k % 5 == 0; r0, r1, w = (R2_+12, R1_-8, 6.5) if g else (R1_-30, R1_-10, 1.8); c, s = math.cos(a), math.sin(a); G.add('encre_rouge' if k >= 50 else 'encre', [(r0*c+w*s, r0*s-w*c, 2), (r1*c+w*s, r1*s-w*c, 2), (r1*c-w*s, r1*s+w*c, 2), (r0*c-w*s, r0*s+w*c, 2)], [(0, 1, 2, 3)])
    for k in range(6): a = k*math.pi/3+.26; G.barreau((math.cos(a)*30, math.sin(a)*30, -14), (math.cos(a)*(R2_-4), math.sin(a)*(R2_-4), -14), 11, 6, 'fonte', UZ)
    G.fin(); m = 2.; th1, th2 = math.radians(205), math.radians(-28); a1, a2 = m*(12+24)/2, m*(12+36)/2; o = V3((-a1*math.cos(th1)-a2*math.cos(th2), -a1*math.sin(th1)-a2*math.sin(th2), 2)); w0 = -.25
    mc._roue_dentee('Horloge_pignon', H, o, (0, 0, 1), m, 12, 7, 'acier', w0, 0., UX); A = H@Matrix.Translation(o); B, p = engrener(A, m, 12, 24, th1); w1 = -w0*12/24; loc = H.inverted()@B.translation; mc._roue_dentee('Horloge_moyenne', H, loc, (0, 0, 1), m, 24, 6, 'laiton', w1, p, UX)
    B2 = Matrix.Translation((0, 0, 8)); l2 = loc+UZ*9; mc._roue_dentee('Horloge_pignon_2', H, l2, (0, 0, 1), m, 12, 7, 'acier', w1, 0., UX); C2, p2 = engrener(H@Matrix.Translation(l2), m, 12, 36, th2); w2 = -w1*12/36; l3 = H.inverted()@C2.translation; mc._roue_dentee('Horloge_centre', H, l3, (0, 0, 1), m, 36, 6, 'laiton_mat', w2, p2, UX)
    S = Lot('Axes_horloge', H); [S.cyl((q.x, q.y, -48), (q.x, q.y, zz), 3, 'acier_poli', 8) for q, zz in ((o, 12), (loc, 20), (l3, 34), (V3((0, -200, 0)), 4))]; S.fin()
    for nom, L_, w, v, z, a in (('trotteuse', R1_-12, 4, w2, 30, 2.2), ('minutes', R1_-34, 13, -1/3600, 25, .9), ('heures', R2_-6, 18, -1/43200, 21, 2.6)): N = Lot(nom, H); c, s = math.cos(a), math.sin(a); N.prisme([(-70*c+w*s, -70*s-w*c), (L_*.8*c+w*.6*s, L_*.8*s-w*.6*c), (L_*c, L_*s), (L_*.8*c-w*.6*s, L_*.8*s+w*.6*c), (-70*c-w*s, -70*s+w*c)], 3, 'encre', Matrix.Translation((0, 0, z)), True); N.rev([(18, z-1), (18, z+4)], (0, 0, 0), UZ, 'laiton', 10); anime(N.fin(), H, (0, 0, z), (0, 0, 1), 'tourne', v, nom=nom)
    P = Lot('Balancier_horloge', H); P.boite(-4, 4, -470, -R1_-14, -8, -4, 'laiton_mat'); P.rev([(52, -13), (56, -8), (56, -4), (52, 1), (8, 4)], (0, -500, 0), UZ, 'laiton', 24); P.boite(-4, 4, -R1_-20, -194, -8, -4, 'acier'); anime(P.fin(), H, (0, -200, -6), (0, 0, 1), 'bat', .25, .07, nom='balancier_horloge')
    for s in COTES: lampe((s*330, YB-190, zc+250), 260, (1., .74, .42), 12, d=(-s*.5, 1, -.8), angle=110, groupe='atelier'); L.barreau((s*330, YB-190, zc+262), (s*330, YB, zc+262), 5, 5, 'fer_noir'); L.rev([(26, 0), (24, 6), (8, 22), (5, 32)], (s*330, YB-190, zc+246), (s*.4, -.7, .8), 'peinture_verte', 12)
    L.fin()
fond()

# =============================================================== 6. DEDANS, EN HAUTEUR
def tremies():
    L = Lot('Tremies')
    for s in COTES:
        for k, yc in enumerate(YC):
            xc = s*1100.; m = [('tole', .9), ('tole_rouillee', .8), ('tole', .9), ('peinture_noire', .6), ('tole', .9)][(k*2+(s > 0)) % 5]; N = [(230, 225, 1890, xc), (230, 225, 1740, xc), (62, 62, 1560, s*1010), (46, 46, 1530, s*1000)]
            for (a, b, z, x), (c, d, z2, x2) in zip(N, N[1:]): V = [(x-a, yc-b, z), (x+a, yc-b, z), (x+a, yc+b, z), (x-a, yc+b, z), (x2-c, yc-d, z2), (x2+c, yc-d, z2), (x2+c, yc+d, z2), (x2-c, yc+d, z2)]; L.add(m, V, [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)])
            for z in (1880, 1746): L.trajet([(xc-230, yc-225, z), (xc-230, yc+225, z), (xc+230, yc+225, z), (xc+230, yc-225, z)], [(-1, -8), (9, -8), (9, 8), (-1, 8)], 'fer_noir', True)
            for t in (-.6, 0, .6): L.barreau((xc-s*230, yc+225*t, 1740), (s*(1010-62), yc+62*t, 1562), 9, 9, 'fer_noir', UX, False)
            L.boite(s*1000-62, s*1000+62, yc-62, yc+62, 1522, 1542, 'fonte'); L.boite(*sorted((s*900, s*1000)), yc-14, yc+14, 1528, 1536, 'acier'); L.tube(cdl([(s*1000, yc, 1524), (s*1000, yc, 1470), (s*930, yc, 1400)], 30), 30, 'tole_rouillee', 9)
            for d in COTES: L.boite(s*700-4 if s > 0 else -XM+20, XM-20 if s > 0 else -696, yc+d*236-11, yc+d*236+11, 1690, 1726, 'fer_noir')
    L.fin()
def vapeur_vive():
    L = Lot('Collecteurs')
    for s, r in ((1, 42.), (-1, 30.)):
        x, z = s*648., 1716.; L.tube(cdl([(x, 262 if s > 0 else 560, 560 if s > 0 else z), (x, 262, z), (x, 4540, z)] if s > 0 else [(x, 560, z), (x, 4540, z)], 70), r, ('laine_laitier', .8), 11, bouts=True)
        for i, y in enumerate(np.arange(700, 4500, 620)):
            L.rev([(r-.6, -5), (r+2.4, -4), (r+2.4, 4), (r-.6, 5)], (x, y, z), UY, 'laiton_mat' if i % 3 == 0 else 'tole', 11, False)
            if i % 3 == 1: L.rev([(r-.6, -96), (r+2.2, -95), (r+2.2, 95), (r-.6, 96)], (x, y+150, z), UY, 'tole' if i % 2 else 'tole_rouillee', 11, False)
        for y in YP: L.boite(*sorted((s*600, s*700)), y-9, y+9, z-r-20, z-r-6, 'fonte'); L.barreau((s*698, y, z-r-120), (s*612, y, z-r-20), 9, 9, 'fonte', UY); L.boite(x-26, x+26, y-8, y+8, z-r-8, z-r+4, 'bronze')
        for y in (1330+405-60, 2950+405-60): mc._bride(L, (x, y-70, z), UY, r, n=8)
        for k, yc in enumerate(YC):                                         # piquage de chaque chaudière : montée, vanne, retombée
            y = yc-110; L.tube(cdl([(s*880, y, 1398), (s*880, y, 1826), (x, y, 1826), (x, y, z+r-4)], 34)[::1], 17, ('laine_laitier', .7), 6); L.rev([(27, -9), (27, 9)], (s*880, y, 1450), UZ, 'fonte', 8); L.rev([(17, -30), (27, -27), (20, -14), (29, 0), (20, 14), (27, 27), (17, 30)], (s*764, y, 1826), UX, 'laiton', 8, False); L.cyl((s*764, y, 1810), (s*764, y, 1748), 4, 'laiton', 5); L.tube([(s*764+26*math.cos(t), y+26*math.sin(t), 1750) for t in np.arange(7)*math.pi/3.5], 3., 'peinture_rouge', 3, True); [L.barreau((s*764-26*u, y-26*v, 1750), (s*764+26*u, y+26*v, 1750), 4, 3, 'peinture_rouge', UZ, False) for u, v in ((1, 0), (0, 1))]
            if k in (1, 3): L.rev([(7, 0), (7, 18), (11, 20), (11, 30), (4, 34)], (x+s*0, yc+60, z+r-2), UZ, 'laiton', 8); vapeur((x, yc+60, z+r+34), (0, 0, 1), .5, .16, 1.4, 'vapeur', .13+.05*k)
    L.tube(cdl([(-648, 4530, 1716), (-648, 4590, 1716), (-648, 4590, 1960), (648, 4590, 1960), (648, 4590, 1716), (648, 4530, 1716)], 60), 30, ('laine_laitier', .8), 9)
    # descente vers l'Artère 3
    for z in (700, 1040, 1380): L.rev([(43.4, -6), (45, -6), (45, 6), (43.4, 6)], (648, 262, z), UZ, 'laiton_mat', 14, False); L.boite(640, 700, 188, 262, z-5, z+5, 'fonte')
    L.tube(cdl([(648, 262, 600), (648, 262, 540), (660, 182, 540)], 46), 42, ('laine_laitier', .8), 14); mc._vanne(L, (648, 262, 860), UZ, (-1, 0, 0), 30, 74); L.fin()
def passerelles():
    L = Lot('Passerelles'); f = 'fer_noir'
    def tablier(x0, x1, y0, y1, n, my=1):
        X = np.linspace(x0, x1, my+1); Y = np.linspace(y0, y1, n+1); L.boite(x0, x1, y0, y1, ZP-5, ZP-1, f)
        for a, b in zip(X, X[1:]): [L.boite(a+.5, b-.5, c+.5, d-.5, ZP-1.2, ZP+rnd.uniform(0, .3), 'plaque_sol' if rnd.random() > .08 else 'tole_rouillee', '-z') for c, d in zip(Y, Y[1:])]
        L.col(x0, x1, y0, y1, ZP-14, ZP)
    for s in COTES:
        a, b = sorted((s*508, s*690)); tablier(a, b, 330, YB-24, 12)
        for x in (s*510, s*686): L.boite(x-3.5, x+3.5, 330, YB-24, ZP-24, ZP-1, f)
        for y in YP: L.boite(*sorted((s*508, s*697)), y-8, y+8, ZP-36, ZP-6, f); L.barreau((s*697, y, ZP-210), (s*524, y, ZP-34), 14, 12, f, UY); L.boite(*sorted((s*690, s*698)), y-24, y+24, ZP-236, ZP-190, 'fonte')
        for y in [330+8]+[y+405 for y in YP[:-1]]: L.boite(*sorted((s*508, s*690)), y-6, y+6, ZP-24, ZP-5, f); L.cyl((s*516, y, ZP-10), (s*690, y, ZR), 1.7, 'acier', 5, False)
        gi = [(330, 1660), (1810, 4500)]                                    # ouverture vers le pont transversal et le pont du fond
        for c, d in gi: rampe(L, [(s*512, c, ZP), (s*512, d, ZP)])
        rampe(L, [(s*686, 332, ZP), (s*512, 332, ZP)]); A = [332]+[q for y in YP for q in (y-62, y+62)]+[YB-26]
        for c, d in zip(A[::2], A[1::2]):
            if s < 0 and c > 4200: rampe(L, [(-686, c, ZP), (-686, 4376, ZP)])
            else: rampe(L, [(s*686, c, ZP), (s*686, d, ZP)])
    tablier(-508, 508, 1660, 1810, 8); tablier(-508, 508, 4500, YB-24, 8)
    for y in (1664, 1806): treillis(L, (-508, y, ZP-86), (508, y, ZP-86), (-508, y, ZP-6), (508, y, ZP-6), 8, 12, 5, f); rampe(L, [(-512, y, ZP), (512, y, ZP)])
    treillis(L, (-508, 4504, ZP-70), (508, 4504, ZP-70), (-508, 4504, ZP-6), (508, 4504, ZP-6), 9, 12, 5, f); rampe(L, [(-512, 4504, ZP), (512, 4504, ZP)])
    # escalier du fond, quatre étages : il monte vers -X
    x0, W, y0, lg = -960., 280., 4440., 120.
    for k in range(8):
        z = k*175.; v = k % 2; ya = y0+v*140; a = x0-W*v; d = 1 if v else -1
        for i in range(10): u = a+d*28*i; L.boite(*sorted((u-d*2, u+d*29)), ya-60, ya+60, z+(i+1)*17.5-3, z+(i+1)*17.5, 'plaque_sol', '-y+y')
        for q in (-62, 62): L.barreau((a-d*6, ya+q, z+4), (a+d*W, ya+q, z+168), 3, 26, f, UZ); rampe(L, [(a+d*8, ya+q, z+20), (a+d*(W-2), ya+q, z+175)], 140)
        L.pente((a-d*11, ya, z), (a+d*(W-10), ya, z+175), lg)
        c, d_ = (x0-W-130, x0-W) if not v else (x0, x0+130); L.boite(c, d_, y0-63, y0+203, z+171, z+175, 'plaque_sol'); L.boite(c, d_, y0-63, y0+203, z+159, z+171, f); L.col(c, d_, y0-63, y0+203, z+163, z+175); e = c+4 if not v else None
        if not v: rampe(L, [(d_, y0-61, z+175), (c+3, y0-61, z+175), (c+3, y0+201, z+175), (d_, y0+201, z+175)], 140)
        else:
            rampe(L, [(c, y0-61, z+175), (d_, y0-61, z+175)], 140); rampe(L, [(c, y0+201, z+175), (d_, y0+201, z+175)], 140)
            if k < 7: rampe(L, [(d_-3, y0-61, z+175), (d_-3, y0+201, z+175)], 140)
            else: rampe(L, [(c+2, y0-58, z+175), (c+2, y0+76, z+175)], 140)
    for x in (x0-W-122, x0+122):
        for y in (y0-58, y0+198): L.boite(x-7, x+7, y-7, y+7, 0, ZP-4, f, '-z+z')
    tablier(-830, -690, 4377, 4643, 2); rampe(L, [(-830, 4379, ZP), (-688, 4379, ZP)]); rampe(L, [(-830, 4641, ZP), (-688, 4641, ZP)]); L.barreau((-830, 4510, ZP-20), (-690, 4510, ZP-20), 12, 18, f); L.fin()
def pont(yc, amp, co, xt, ph, charge):
    """pont roulant de 13 m : deux poutres en treillis, sommiers à galets, chariot, palan ; celui du fond porte une benne pour les trémies de droite"""
    L = Lot('Pont_roulant'); z = ZR+128; f = ('peinture_creme', .9)
    for d in COTES:
        y = yc+d*78; treillis(L, (-650, y, z+16), (650, y, z+16), (-560, y, z+118), (560, y, z+118), 8, 16, 6, f); [L.barreau((s*650, y, z+16), (s*560, y, z+118), 16, 8, f, UY) for s in COTES]; L.boite(-655, 655, y-4, y+4, z+121, z+129, 'acier', '-x+x')
    for s in COTES:
        L.boite(*sorted((s*640, s*688)), yc-150, yc+150, z+8, z+44, 'fonte'); [L.rev([(17, -5), (17, 3), (21, 7)], (s*663, yc+d*112, z+17), (s, 0, 0), 'acier', 10) for d in COTES]; L.boite(*sorted((s*560, s*600)), yc-74, yc+74, z+20, z+26, 'fer_noir')
    L.boite(xt-85, xt+85, yc-92, yc+92, z+134, z+146, 'fer_noir'); L.rev([(26, -52), (26, 52)], (xt, yc, z+176), UX, 'fonte', 14); L.rev([(38, -4), (38, 4)], (xt+60, yc, z+176), UX, 'laiton_mat', 20); [L.boite(xt+q-5, xt+q+5, yc-26, yc+26, z+144, z+182, 'fonte') for q in (-58, 50)]; [L.rev([(14, -4), (14, 4)], (xt+q, yc+d*78, z+136), UX, 'acier', 8) for q in (-70, 70) for d in COTES]
    zb = 1960.; [L.cyl((xt+q, yc, z+150), (xt+q*.5, yc, zb+60), 1.6, 'acier', 5, False) for q in (-22, 22)]; L.boite(xt-22, xt+22, yc-10, yc+10, zb+14, zb+66, 'peinture_rouge'); L.rev([(20, -4), (20, 4)], (xt, yc-11, zb+42), UY, 'fonte', 12)
    if charge: L.rev([(12, -150), (62, -142), (92, -80), (92, -8), (96, -6), (96, 0), (86, 0), (74, -10), (10, 8)], (xt, yc, zb-60), UZ, 'tole_rouillee', 12, False); L.rev([(80, -12), (40, 14), (4, 24)], (xt, yc, zb-60), UZ, 'charbon', 10); [L.barreau((xt+q*92, yc, zb-66), (xt+q*6, yc, zb+18), 7, 4, 'acier', UY) for q in COTES]
    else: L.tube([(xt, yc, zb+16), (xt, yc, zb-8), (xt+16, yc, zb-22), (xt+18, yc, zb-44), (xt, yc, zb-58), (xt-17, yc, zb-48)], 5, 'acier', 7, bouts=True)
    # cabine suspendue du pontier
    L.boite(-520, -400, yc+92, yc+190, z-150, z-140, 'fer_noir'); L.boite(-519, -401, yc+93, yc+189, z-141, z-80, 'peinture_verte', '+z-z'); L.boite(-520, -400, yc+92, yc+190, z-6, z+2, 'tole'); [L.boite(x-3, x+3, y-3, y+3, z-140, z+16, 'fer_noir') for x in (-517, -403) for y in (yc+95, yc+187)]
    anime(L.fin(), I4, (0, yc, z), (0, 1, 0), 'glisse', co, amp, ph, nom='pont_roulant')
tremies(); vapeur_vive(); passerelles(); pont(1330, 420, 1/96, 180, 0., False); pont(3300, 560, 1/130, -90, .3, True)

# =============================================================== 7. À HAUTEUR D'YEUX
def wagonnet(x, y, plein=True, g=0):
    L = Lot('Wagonnet', Matrix.Translation((x, y, 0))@Matrix.Rotation(g*.0, 4, 'Z')); r = np.random.default_rng(g+3)
    for a in COTES:
        for b in COTES: L.rev([(18, -4), (18, 4), (20.6, 4.5), (20.6, 7), (4, 7)], (a*30, b*45, 20.2), (-a, 0, 0), 'acier', 8)
        L.boite(a*17-4, a*17+4, -88, 88, 26, 40, 'fer_noir'); L.cyl((-32, a*45, 24), (32, a*45, 24), 4.4, 'acier', 6); L.boite(-22, 22, a*88-6, a*88+6, 26, 42, 'fonte'); L.rev([(9, 0), (9, 5), (5, 8)], (0, a*94, 34), (0, a, 0), 'fer_noir', 8)
        L.prisme([(-26, 38), (26, 38), (6, 74), (-6, 74)], 6, 'fonte', XZ(a*74+3), True)
    P = [(-14, 46), (14, 46), (56, 92), (56, 122), (-56, 122), (-56, 92)]; L.prisme(P, 160, ('tole_rouillee' if g % 2 else 'tole', .9), XZ(80), True); L.trajet([(-58, -82, 120), (-58, 82, 120), (58, 82, 120), (58, -82, 120)], [(-2, -5), (3, -5), (3, 5), (-2, 5)], 'fer_noir', True); L.rivets([(q, -80, 98) for q in (-44, -22, 0, 22, 44)], -UY, 2, 'fonte', True)
    if plein: tas(L, 0, 0, 118, 50, 74, 26, g)
    L.col(-60, 60, -90, 90, 0, 124); L.fin()
def tas(L, x, y, z, a, b, h, g=0, mat='charbon'):
    r = np.random.default_rng(g+11); V = []; nr = 3
    for i in range(nr): V += [(x+a*k*math.cos(t)*w, y+b*k*math.sin(t)*w, z+h*(1-k)**.8*w+r.uniform(-.06, .06)*h) for k in (1-i/nr,) for t in np.arange(11)*2*math.pi/11 for w in (r.uniform(.86, 1.1),)]
    V.append((x, y, z+h)); L.add(mat, V, [(i*11+j, i*11+(j+1) % 11, i*11+11+(j+1) % 11, i*11+11+j) for i in range(nr-1) for j in range(11)]+[(22+j, 22+(j+1) % 11, 33) for j in range(11)])
def lampe_mur(L, p, d, h=0, pu=150., po=11., g='atelier'):
    """réflecteur émaillé sur potence, d : direction de sortie du mur"""
    p, d = V3(p), V3(d); q = p+d*62; L.tube(cdl([p, p+UZ*22, q+UZ*22, q-UZ*4], 14), 2.1, 'fer_noir', 5); L.rev([(8, -2), (8, 2), (4, 4)], p, d, 'fonte', 7); L.rev([(27, -13), (10, 1), (1.5, 14)], q, UZ, 'peinture_verte', 10, False); L.rev([(1.5, -1), (25, -11.5)], q, UZ, 'email_blanc', 10, False); L.rev([(1.5, 0), (7, -7), (1, -16)], q, UZ, ('lampe', 1.), 6, False); lampe(q-UZ*16, pu, portee=po, groupe=g)
def _reflecteur(p, chute, pu=230., po=17.):
    L = Lot('Reflecteur', Matrix.Translation(V3(p))); z = -chute; L.rev([(6, 1), (6, -5), (2, -8)], (0, 0, 0), UZ, 'fonte', 7, False); L.cyl((0, 0, 0), (0, 0, z+2), 1.1, 'fer_noir', 5); L.rev([(46, z-16), (40, z-4), (14, z+6), (9, z+20), (1, z+22)], (0, 0, 0), UZ, 'peinture_verte', 14, False); L.rev([(1, z+8), (45, z-15.4)], (0, 0, 0), UZ, 'email_blanc', 14, False); L.rev([(1, z+4), (9, z-6), (9, z-14), (1, z-20)], (0, 0, 0), UZ, ('lampe', 1.), 8, False); L.fin(); lampe(V3(p)+UZ*(z-20), pu, portee=po, groupe='rue')
def equipement():
    L = Lot('Equipement'); T = Lot('Outils')
    ids = ['cons_tete_chaude', 'cons_couronne_8h', 'cons_aiguille', 'cons_crochets', 'cons_soupape', 'cons_je_monte', 'coup_purges', 'sifflets', 'cons_deux_coups', 'graf_tient']
    for k, y in enumerate(YP):
        for j, s in enumerate(COTES):
            M_ = pan((s*696, y, 0), (-s, 0, 0)); i = 2*k+j; lampe_mur(L, (s*694, y, 372), (-s, 0, 0), pu=170, po=12); affiche(M_, 0, 172, ids[i], None if i < 9 else 40, graine=i, y=.8)
            X = lambda u, v, z: M_@V3((u, v, z))                             # u le long du pilier, v négatif vers l'allée
            L.rev([(7, 0), (7, 2)], X(0, -1, 246), (-s, 0, 0), 'laiton', 10); L.boite(*sorted((s*695.5, s*694)), y-22, y+22, 228, 243, 'laiton_mat'); [L.boite(*sorted((s*694.2, s*693.4)), y+u*4-1.2, y+u*4+1.2, 230, 241, 'encre') for u in np.arange(k+1)-k/2]
            if i % 5 == 0:                                                  # manomètre, robinet de barbotage, flexible
                mc._manometre(L, X(-22, -14, 150), (-s, 0, 0), 11); L.cyl(X(-22, 0, 150), X(-22, -10, 150), 2, 'cuivre', 6); L.tube([X(24, -4, z) for z in (250, 90)], 3.4, 'cuivre', 7); mc._vanne(L, X(24, -4, 118), UZ, (-s, 0, 0), 3.6, 9); T.tube(lissage([X(24, -8, 92), X(30, -14, 60), X(8, -18, 22), X(-26, -16, 34), X(-30, -12, 66), X(-6, -14, 74), X(14, -16, 40)], 13), 2.6, 'toile', 5)
            elif i % 5 == 1:                                                # râtelier de ringards
                for z in (70, 160): T.boite(*sorted((s*694, s*680)), y-46, y+46, z-3, z+3, 'fer_noir')
                for q, u in enumerate((-36, -18, 2, 22, 38)): h = 250-q*16; T.cyl(X(u, -9, 3), X(u*.9, -11, h), 1.5, 'acier', 5); T.boite(*sorted((s*680, s*694)), y-s*0+(-s)*u*0+(M_.to_3x3()@UX).y*u-6, y+(M_.to_3x3()@UX).y*u+6, 1, 14+4*q, 'fer_noir') if q % 2 else T.tube([X(u, -9, 4), X(u+8, -12, 5), X(u+11, -14, 18)], 1.6, 'acier', 5)
                L.col(*sorted((s*676, s*696)), y-48, y+48, 0, 230)
            elif i % 5 == 2:                                                # caisse à graisse, burettes, étagère polie
                T.boite(*sorted((s*694, s*654)), y-40, y+40, 88, 91, 'laiton_mat'); [T.boite(*sorted((s*692, s*664)), y+u-1.5, y+u+1.5, 66, 88, 'fonte') for u in (-32, 32)]
                for u, r in ((-26, 9), (-4, 6), (16, 7.5)): T.rev([(r, 0), (r, 10), (r*.4, 17), (r*.25, 22)], (s*674, y+u, 91), UZ, 'laiton' if r < 7 else 'cuivre', 9); T.cyl((s*674, y+u, 111), (s*(674-r*2), y+u+3, 124), .8, 'laiton', 5)
                T.boite(*sorted((s*692, s*650)), y-34, y+30, 1, 52, 'tole_rouillee'); T.boite(*sorted((s*693, s*649)), y-36, y+32, 50, 55, 'fer_noir'); L.col(*sorted((s*650, s*694)), y-40, y+40, 0, 92)
            elif i % 5 == 3:                                                # timbre d'appel et porte-voix vers la passerelle
                L.cyl(X(-14, 1, 150), X(-14, -12, 150), 3, 'acier', 6); L.rev([(20, 0), (19, 7), (12, 14), (2, 17)], X(-14, -6, 150), (-s, 0, 0), 'bronze', 14); L.barreau(X(-14, -10, 118), X(-12, -22, 146), 2.4, 2.4, 'acier'); L.tube([X(26, -5, 1300), X(26, -5, 158), X(26, -12, 146), X(26, -22, 146)], 3.6, 'laiton', 7); L.rev([(3.6, 0), (6, 6), (12, 11)], X(26, -20, 146), (-s, 0, 0), 'laiton', 10, False)
            else:                                                           # tableau de coupe-circuits sous capot relevé
                T.boite(*sorted((s*694, s*684)), y-34, y+34, 96, 162, 'fonte'); T.boite(*sorted((s*684, s*682.5)), y-29, y+29, 101, 157, 'peinture_noire'); [T.rev([(4.6, 0), (4.6, 5), (3, 8)], (s*682.5, y+u, z), (-s, 0, 0), 'porcelaine', 7) for u in (-20, 0, 20) for z in (114, 142)]; [T.boite(*sorted((s*681, s*678)), y+u-1, y+u+1, 112, 144, 'cuivre') for u in (-20, 0, 20)]; T.cyl((s*689, y, 162), (s*689, y, 1300), 2.2, 'bitume', 5, False)
    # tas, pelles
    for x, y, a in ((-560, 1010, 80), (575, 1830, 74), (-570, 2650, 86), (560, 3440, 90)): tas(T, x, y, 1, a, a*1.05, a*.62, int(y)); s = 1 if x > 0 else -1; L.col(x-a*.7, x+a*.7, y-a*.7, y+a*.7, 0, 45); T.cyl((x-s*10, y-a*.7, 30), (x-s*52, y-a-46, 118), 1.9, 'acier', 6); T.boite(-15, 15, -20, 20, -1, 1, 'fer_noir', T=repere((x-s*4, y-a*.62, 24), (-s*.5, -.2, .8)))
    L.fin(); T.fin()
    wagonnet(-400, 1500, True, 1); wagonnet(-400, 1702, True, 2); wagonnet(400, 2560, True, 4) if False else None
def entree():
    """les deux piles du portail, vues à 50 cm : treuil de porte, tableau de quart, départ de l'Artère, banc tiède"""
    g = dec(TG, 0); d = TD
    for M_, l in ((TG, 460), (TD, 400)): soubassement(M_, l, 62, 8, 'pierre', detail=2, onglets='gd')
    # gauche : trappe de charge de la benne, treuil à engrenages sous grille
    L = Lot('Entree'); L.boite(-905, -628, YF-26, YF+2, 64, 78, 'fonte'); L.boite(-905, -628, YF-6, YF+2, 78, 244, 'fer_noir', '+y'); quad(L, 'trou', (-890, YF-6.6, 84), (-782, YF-6.6, 84), (-782, YF-6.6, 206), (-890, YF-6.6, 206)); [L.boite(x-1.3, x+1.3, YF-11, YF-8, 80, 210, 'acier') for x in np.linspace(-888, -784, 9)]; L.boite(-896, -776, YF-14, YF-5, 206, 218, 'laiton_mat'); tas(L, -836, YF-22, 1, 66, 34, 40, 5); L.couture((-896, YF-6.4, 236), (-636, YF-6.4, 236), 26, 1.8, 'fonte', -UY)
    train_mural(TG, 128, 152, (14, 34), (62.,), .22, 2., ('acier', 'laiton'), True, 9.); L.tube(lissage([(-660, YF-4, 58), (-655, YF-34, 34), (-690, YF-30, 14), (-730, YF-40, 8)], 12), 2.4, 'toile', 6)
    # tableau de quart sur le jambage gauche, seize jetons, sous sa lampe
    J = pan((-600, 112, 0), (1, 0, 0)); B = Lot('Tableau_quart', J); B.boite(-47, 47, -5, 1, 128, 192, 'fonte', '+y'); B.suit([(-47, 128), (47, 128), (47, 192), (-47, 192)], [(0, 0), (4, 0), (4, 4), (0, 4)], 'laiton_mat', True, y=-4)
    for i in range(16):
        x, z = -36+(i % 8)*10.3, 172-(i//8)*22; B.boite(x-3.8, x+3.8, -6, -4.6, z-8, z-6, 'acier_poli', '+y')
        if i != 11: B.rev([(2.6, 0), (2.6, .5), (.1, .5)], (x, -4.8, z-3), -UY, 'laiton' if i not in (3, 9) else ('laiton_mat', .9), 9, False)
    B.fin(); texte('ÉQUIPE 4', J@Matrix.Translation((0, -5.3, 185))@_FA, 7, 'laiton', .1); lampe_mur(L, (-598, 112, 262), (1, 0, 0), pu=110, po=7)
    # peson du pont-bascule, sur le jambage droit
    K = pan((600, 118, 0), (-1, 0, 0)); mc._manometre(L, (596, 118, 168), (-1, 0, 0), 25); L.boite(588, 601, 90, 146, 1, 138, 'fonte'); L.boite(585, 601, 87, 149, 132, 140, 'laiton_mat'); L.rivets([(587.6, y, z) for y in (95, 141) for z in (12, 122)], (-1, 0, 0), 2, 'laiton'); lampe_mur(L, (598, 118, 276), (-1, 0, 0), pu=110, po=7); affiche(K, 0, 58, 'cons_entree_porte', graine=2, y=-13)
    # droite : bride de l'Artère, vanne d'isolement à chaîne, manomètre, banc
    L.rev([(76, 0), (76, 7), (66, 9), (66, 14), (46, 15), (46, 2)], (660, YF+2, 540), -UY, 'fonte', 22, False); [L.boulon((660+math.cos(t)*71, YF-5, 540+math.sin(t)*71), -UY, 4, 'acier') for t in np.arange(12)*math.pi/6]; L.cyl((660, YF+4, 540), (660, YF-14, 540), 44, ('laine_laitier', .8), 18); L.tube(cdl([(744, YF-14, 540), (744, YF-14, 252), (744, YF-14, 226)], 8), 3.4, 'cuivre', 8); L.cyl((704, YF-14, 540), (746, YF-14, 540), 3.4, 'cuivre', 8)
    mc._manometre(L, (744, YF-15, 196), -UY, 26); L.boite(726, 762, YF-12, YF+2, 178, 214, 'fonte', '+y'); affiche(TD, -120, 420, 'prop_artere', graine=3); affiche(TD, -128, 150, 'cons_aiguille', graine=4); L.tube(cdl([(744, YF-14, 170), (744, YF-14, 96), (820, YF-14, 96), (820, YF+4, 96)], 8), 2.6, 'cuivre', 7); mc._vanne(L, (744, YF-14, 124), UZ, -UY, 3.4, 10)
    banc_veine(TD, 118, 150, graine=3); applique(TD, 60, 330, 'gaz', graine=3); purge(TD, -168, 118, 60, graine=4, debit=.7); compteur(TD, 120, 160, .7, graine=5)
    applique(TG, -112, 352, 'abat', graine=2, puissance=110); affiche(TG, -172, 150, 'rec_on_demande', 74, graine=5); affiche(TG, -172, 215, 'coup_quartier', 62, graine=6); boite_livrets(TG, -112, 118)
    affiche(dec(TD, y=-1), 0, 560, 'aff_devise', 190, graine=7, x=0) if False else affiche(TD, 60, 618, 'aff_devise', 180, graine=7)
    [chasse_roue((s*572, YF-34, 0)) for s in COTES]; rapiecage(TD, 150, 260, 52, 40, graine=3); rapiecage(TG, -176, 330, 66, 48, graine=4)
    L.fin()
    for x in (-420, 420): _reflecteur((x, YF+12, ZL-5), 170)
    # niveau des Presses, 25,2 m : porte de la galerie et portillon de tour, à fleur du plancher voisin
    G = pan((-1500, 62, 0)); b = baie_porte(0, 'P3', z=2520); P = Lot('Porte_galerie', G); P.boite(-60, 60, -5, 1, 2518, 2756, 'fonte', '+y'); P.boite(-48, 48, -8, -4, 2521, 2742, 'peinture_verte', '+y'); [P.boite(-44, 44, -10, -7, z, z+8, 'fer_noir', '+y') for z in (2560, 2650)]; P.rev([(15, 0), (15, 3), (11, 4)], (0, -8, 2700), -UY, 'laiton_mat', 12); P.rev([(11.5, 0), (11.5, 4.4)], (0, -8, 2700), -UY, ('lueur', .5), 12); P.boite(32, 36, -13, -7, 2612, 2650, 'laiton'); P.fin(); archi._ancre('porte', (-1500, 50, 2520), (0, -1, 0), classe='P3', largeur=96, vers='interieur', etat='fermee'); applique(G, 0, 2800, 'abat', graine=8); affiche(TG, -164, 2600, 'cons_controle', 84, graine=8, y=0)
equipement(); entree()

def banc_et_registre():
    """fond de nef : banc des clés, treuil du registre et sa règle de laiton"""
    M_ = pan((0, YB, 0)); L = Lot('Banc_cles', dec(M_, -400)); L.boite(-150, 150, -48, -2, 42, 50, 'fer_noir'); L.boite(-150, 150, -28, -23, 50, 122, 'fer_noir'); L.boite(-146, 146, -29, -22, 100, 120, 'acier_poli')
    for x in (-140, 0, 140): L.boite(x-4, x+4, -46, -4, 0, 42, 'fonte', '-z'); L.boite(x-4, x+4, -30, -2, 110, 116, 'fonte')
    for i in range(7): x = -126+i*42; L.cyl((x, -31, 116), (x, -31, 92), .7, 'fer_noir', 5); L.boite(x-1.4, x+1.4, -33, -30, 74, 93, 'laiton'); L.boite(x-6, x+6, -33, -30, 70, 75, 'laiton')
    L.col(-150, 150, -50, 0, 0, 122); L.fin(); [ancre('assise', (-400+x, YB-40, 50), (0, -1, 0), metier='banc_des_cles') for x in (-100, 0, 100)]
    D = pan((1080, YB, 0)); train_mural(D, 0, 175, (14, 34), (115.,), .05, 2., ('acier', 'laiton'), True, 12.); R = Lot('Registre', D); R.boite(96, 110, -9, 1, 60, 330, 'laiton', '+y'); [R.boite(97, 103 if k % 5 else 109, -10, -8.6, 70+k*12, 71.6+k*12, 'encre', '+y') for k in range(21)]; R.boite(88, 118, -16, -8, 214, 222, 'peinture_rouge'); R.cyl((92, -12, 222), (92, -12, 1390), 1.3, 'acier', 5, False); [R.cyl((x, -26, 262), (x, -26, 1390), 1.6, 'fer_noir', 5, False) for x in (-24, 24)]; R.rev([(20, -34), (20, 34)], (0, -26, 262), UX, 'fonte', 12); R.fin()
    affiche(M_, -400, 180, 'aff_quarante', 90, graine=3); affiche(M_, 330, 190, 'cons_essieu', 60, graine=4); suspension((-400, YB-120, ZP-5.4), 940, 150, 11); suspension((-760, 4500, ZP-5.4), 960, 120, 10); Q = Lot('Lampe_registre'); lampe_mur(Q, (1160, YB, 400), (0, -1, 0), pu=150, po=11); Q.fin()
    ancre('interaction', (1080, YB-90, 0), (0, 1, 0), action='registre'); ancre('poste', (1080, YB-95, 0), (0, 1, 0), metier='tireur_de_registre')
banc_et_registre()

def banc_leger(M_, x, l):
    """banc à Veine en fonte : conduite tiède sous l'assise, creux polis"""
    B = Lot('Banc_poste', dec(M_, x)); B.cyl((-l/2-24, -14, 26), (l/2+24, -14, 26), 12, 'laine_laitier', 8)
    for u in (-l/2+8, 0, l/2-8): B.boite(u-3, u+3, -44, -2, 0, 45, 'fonte', '-z'); B.boite(u-3, u+3, -8, -2, 45, 112, 'fonte')
    B.boite(-l/2, l/2, -48, -4, 45, 50, 'fonte')
    for q in (68, 90, 108): B.boite(-l/2, l/2, -9, -3, q-4, q+4, 'fonte')
    for u in (-l*.24, l*.24): B.boite(u-19, u+19, -45, -10, 50, 50.6, 'acier_poli', '-z')
    B.col(-l/2, l/2, -48, 0, 0, 50); B.fin(); D = M_.to_3x3()@V3((0, -1, 0)); [ancre('assise', M_@V3((x+u, -28, 51)), D, dossier=True, chaleur=35) for u in (-l*.24, l*.24)]
def pompes_et_postes():
    """fond : pompes alimentaires à piston sous la bâche, qui refoulent l'eau vers les chaudières. Dernière travée : les deux postes de recharge de l'équipe, sur la Veine"""
    L = Lot('Pompes'); f = 'fer_noir'; yb = YB-70.; D = pan((0, YB, 0))
    # bâche alimentaire couchée sur trois consoles, au-dessus de la porte
    L.rev([(2, -12), (34, 0), (46, 8), (46, 992), (34, 1000), (2, 1012)], (-500, YB-62, 850), UX, ('tole_rouillee', .8), 12)
    for x in (-420, -150, 150, 420): L.rev([(45, -7), (50, -5), (50, 5), (45, 7)], (x, YB-62, 850), UX, f, 12, False); L.boite(x-9, x+9, YB-90, YB, 798, 812, f); L.barreau((x, YB-90, 804), (x, YB-4, 700), 12, 10, f, UX)
    L.cyl((380, YB-112, 830), (380, YB-112, 885), 3, 'verre', 6); L.tube([(380, YB-100, 830), (380, YB-112, 830)], 2.5, 'laiton', 5); L.tube([(380, YB-100, 885), (380, YB-112, 885)], 2.5, 'laiton', 5)
    L.tube(cdl([(500, YB-62, 870), (640, YB-62, 870), (640, YB-62, 1400)], 24), 9, 'cuivre', 8)                      # arrivée des condensats par la passerelle
    for i, px in enumerate((470, 730)):
        L.boite(px-52, px+52, yb-46, yb+44, 0, 26, 'fonte', '-z'); L.col(px-52, px+52, yb-46, yb+70, 0, 380)
        L.rev([(30, 26), (38, 30), (38, 40), (31, 44), (31, 140), (40, 146), (40, 158), (12, 166), (7, 172)], (px, yb, 0), UZ, ('peinture_verte', .7), 10)
        for u in (-34, 34): L.cyl((px+u, yb, 150), (px+u, yb, 262), 3.6, 'acier', 7); L.boite(px+u-6, px+u+6, yb-6, yb+6, 146, 154, 'fonte')
        L.rev([(38, 258), (46, 262), (46, 272), (40, 276), (40, 350), (46, 354), (46, 364), (24, 372), (5, 378)], (px, yb, 0), UZ, ('laine_laitier', .7) if i else ('tole', .8), 10)
        L.couture((px-32, yb-40, 290), (px+32, yb-40, 290), 16, 2.2, 'laiton', -UY, True)
        L.boite(px-9, px+9, yb+36, YB, 200, 214, f); L.boite(px-9, px+9, yb+36, YB, 314, 328, f)
        M = Lot('Tige_pompe'); M.cyl((px, yb, 150), (px, yb, 258), 3.2, 'acier_poli', 8); M.boite(px-40, px+40, yb-9, yb+9, 200, 214, 'bronze'); M.rev([(8, 0), (8, 24)], (px, yb, 196), UZ, 'laiton', 8); anime(M.fin(), I4, (px, yb, 207), (0, 0, 1), 'glisse', .45, 24., .25*i, nom='tige_pompe_%d' % i)
        L.tube(cdl([(px-30, yb, 90), (px-95, yb, 90), (px-95, yb+30, 850)], 24), 9, 'cuivre', 8); L.rev([(14, -14), (18, 0), (14, 14)], (px-95, yb, 190), UZ, 'laiton', 8, False); L.tube([(px-95+17*math.cos(t), yb-30, 190+17*math.sin(t)) for t in np.arange(6)*math.pi/3], 2.6, 'peinture_rouge', 4, True); L.cyl((px-95, yb, 190), (px-95, yb-30, 190), 2.4, 'acier', 5); [L.barreau((px-95-17*a, yb-30, 190-17*b), (px-95+17*a, yb-30, 190+17*b), 3, 2, 'peinture_rouge', UY, False) for a, b in ((1, 0), (.5, .87), (.5, -.87))]
        L.tube(cdl([(px+30, yb, 120), (px+66, yb, 120), (px+66, yb+40, 640), (-640 if i else -560, yb+40, 640)], 20), 7, 'fer_noir', 7)
        L.rev([(15, 0), (15, 5), (12, 6)], (px+66, yb+28, 196), -UY, 'laiton', 9); L.rev([(12, 0), (12, .6)], (px+66, yb+22, 196), -UY, 'email_blanc', 9); L.boite(px+65, px+67, yb+20.6, yb+21.6, 196, 207, 'encre'); L.cyl((px+66, yb+28, 182), (px+66, yb+40, 140), 1.6, 'cuivre', 5)
        L.tube(cdl([(px+44, yb, 340), (px+90, yb, 340), (px+90, yb, 540), (px+90, YB+2, 540)], 16), 6, 'cuivre', 7)          # vapeur vive
        vapeur((px+34, yb-12, 372), (0, -.3, 1), .5, .18, 1.2, 'vapeur', .45+.1*i)
    vapeur((515, yb-40, 26), (0, 0, -1), .2, .05, .2, 'goutte')
    Q = Lot('Lampes_pompes'); [lampe_mur(Q, (x, YB, 560), (0, -1, 0), pu=130, po=10) for x in (330, 870)]; Q.fin()
    affiche(D, 600, 460, 'cons_soupape', 70, graine=5)
    ancre('interaction', (600, yb-90, 0), (0, 1, 0), action='pompe_alimentaire'); ancre('poste', (600, yb-110, 0), (0, 1, 0), metier='gardien_d_eau')
    L.fin()
    for s in COTES:
        x = s*(XM-34); M_ = pan((x, 4420, 0), (-s, 0, 0)); banc_leger(M_, -110 if s > 0 else 110, 190)
        P = Lot('Poste_%d' % (s > 0), M_); u = 80 if s > 0 else -80
        P.boite(u-28, u+28, -40, 0, 0, 18, 'fonte', '-z'); P.boite(u-20, u+20, -34, 0, 18, 170, ('peinture_verte', .7), '+y'); P.boite(u-25, u+25, -38, 0, 170, 182, 'laiton_mat', '+y'); P.col(u-28, u+28, -40, 0, 0, 182)
        mc._manometre(P, (u, -35, 144), (0, -1, 0), 13); P.tube([(u, -20, 180), (u, -20, 250), (u, -20, 1300)], 5, 'cuivre', 7); P.rev([(8, -9), (10, 0), (8, 9)], (u, -20, 216), UZ, 'laiton', 8, False); P.tube([(u+14*math.cos(t), -38, 216+14*math.sin(t)) for t in np.arange(6)*math.pi/3], 2, 'peinture_rouge', 4, True); P.cyl((u, -20, 216), (u, -38, 216), 2, 'acier', 5); [P.barreau((u-14*a, -38, 216-14*b), (u+14*a, -38, 216+14*b), 2.6, 2, 'peinture_rouge', UY, False) for a, b in ((1, 0), (.5, .87), (.5, -.87))]
        for q, col_ in ((-12, 'toile'), (12, 'bitume')): P.tube(lissage([(u+q, -36, 100), (u+q*2.4, -58, 78), (u+q*2.6, -62, 40), (u+q*1.6, -52, 62), (u+q*3, -42, 108)], 7), 3, col_, 4, bouts=True); P.rev([(5, 0), (5, 14), (2.5, 20)], (u+q*3, -42, 108), UZ, 'laiton', 8); P.boite(u+q*3-3, u+q*3+3, -42, -34, 118, 124, 'fonte')
        P.fin(); affiche(M_, u, 200, 'tarif_poste_0112', 46, graine=2); affiche(M_, -u*1.9, 232, 'coup_poste_plein', 40, graine=3)
        lampe_mur(R_ := Lot('Lampe_poste'), (x, 4420, 352), (-s, 0, 0), pu=120, po=9); R_.fin()
        for q in ('prise_vapeur', 'prise_courant'): ancre(q, M_@V3((u+(-36 if q == 'prise_vapeur' else 36), -42, 120)), M_.to_3x3()@V3((0, -1, 0)))
        ancre('poste', M_@V3((u, -90, 1)), M_.to_3x3()@V3((0, 1, 0)), metier='recharge')
pompes_et_postes()

def flancs_longs():
    """flancs vus de loin et depuis les Presses : conduite de retour d'eau sur consoles, et à l'ouest la chaîne à cendre qui monte ses godets"""
    L = Lot('Flancs'); B = [190.]+YP+[YB]
    for s in COTES:
        x = s*(XM+34); z = 935. if s < 0 else 318.
        L.tube(cdl([(s*(XM+2), 200, z), (x, 200, z), (x, 4640, z), (s*(XM+2), 4640, z)], 30), 15, ('laine_laitier', .8), 8)
        for y in np.arange(700, 4600, 780): L.boite(*sorted((s*XM, x+s*14)), y-7, y+7, z-24, z-16, 'fer_noir'); L.rev([(15.4, -4), (17, -3), (17, 3), (15.4, 4)], (x, y, z), UY, 'fer_noir', 8, False)
        mc._vanne(L, (x, 1330 if s < 0 else 2950, z), UY, (0, 0, 1), 12, 22)
        vapeur((x, 2150, z-20), (0, 0, -1), .25, .05, .2, 'goutte')
    # trappes de cendrier au ras du sol, une par travée : cadre de fonte, fente rouge, loquet de laiton ; plaques rapportées au-dessus
    B = [190.]+YP+[YB]
    for s in COTES:
        for k, (a, b) in enumerate(zip(B, B[1:])):
            if s < 0 and k == 2: continue
            y = (a+b)/2+(-190 if k % 2 else 170); X = lambda u, v: tuple(sorted((s*(XM+u), s*(XM+v))))
            L.boite(*X(-2, 7), y-55, y+55, 25, 108, 'fonte'); L.boite(*X(7, 11), y-44, y+44, 36, 96, ('tole_rouillee', .9)); L.boite(*X(11, 12), y-30, y+30, 46, 50, ('braise', .22)); L.boite(*X(11, 16), y+22, y+32, 64, 72, 'laiton')
            if (k+(s > 0)) % 2: rapiecage(pan((s*XM, y+260 if k % 2 else y-260, 0), (s, 0, 0)), 0, 190+30*(k % 3), 90, 70, graine=k+int(s)+4)
    # chaîne à cendre : deux guides, quatre godets, tête à rochet, wagonnet au pied
    xg, yg = -(XM+26), 2140.
    for q in (-58, 58): L.boite(xg-5, xg+5, yg+q-5, yg+q+5, 0, 1130, 'fer_noir', '-z'); [L.boite(xg-4, -XM, yg+q-4, yg+q+4, z, z+9, 'fer_noir') for z in (300, 620, 900)]
    L.boite(xg-22, -XM, yg-72, yg+72, 1130, 1146, 'fonte'); L.col(xg-20, -XM, yg-66, yg+66, 0, 300)
    L.boite(xg-30, -XM+2, yg-50, yg+50, 0, 12, 'fonte', '-z'); L.boite(xg-34, xg+14, yg-46, yg+46, 24, 100, ('tole_rouillee', .8), '+z'); L.boite(xg-26, xg+6, yg-38, yg+38, 80, 92, 'charbon', '-z')
    T = Lot('Tete_cendre'); T.cyl((xg-30, yg, 1100), (xg+30, yg, 1100), 4, 'acier', 7); T.rev([(34, -4), (34, 4), (28, 5)], (xg-18, yg, 1100), UX, 'fonte', 14); [T.boite(xg-22, xg-14, yg-3, yg+3, 1100-30, 1100+30, 'laiton_mat')]; anime(T.fin(), I4, (xg-18, yg, 1100), (1, 0, 0), 'tourne', .2, nom='tete_cendre')
    for i, (q, ph) in enumerate(((-28, 0.), (28, .5))):
        G = Lot('Godets'); G.boite(xg-1.6, xg+1.6, yg+q-1.6, yg+q+1.6, 150, 1094, 'acier', '-z+z')
        for z in (260, 540): G.prisme([(q-22, z), (q+22, z), (q+17, z-48), (q-17, z-48)], 34, ('tole', .7), Matrix(((0, 0, 1, xg-18), (1, 0, 0, yg), (0, 1, 0, 0), (0, 0, 0, 1))), True)
        anime(G.fin(), I4, (xg, yg+q, 600), (0, 0, 1), 'glisse', .08, 150., ph, nom='godets_%d' % i)
    L.fin()
flancs_longs()

# =============================================================== 7 bis. DEHORS, À HAUTEUR D'YEUX : flancs et dos
def roue_f(nom, c, axe, R, n, vit, mat='peinture_rouge', ep=16.):
    """volant léger à n rayons, animé autour de son axe"""
    W = Lot(nom); c = V3(c); a = V3(axe); u = a.orthogonal().normalized(); w = a.cross(u)
    P = lambda t, r: c+(u*math.cos(t)+w*math.sin(t))*r
    for i in range(12): t, t2 = i*math.pi/6, (i+1)*math.pi/6; W.barreau(P(t, R), P(t2, R), ep, ep*.7, 'fonte', a, False)
    for i in range(n): W.barreau(c, P(i*2*math.pi/n+.2, R-ep*.4), ep*.6, ep*.45, mat, a, False)
    W.cyl(c-a*ep, c+a*ep, ep*.9, 'acier_poli', 8); anime(W.fin(), I4, tuple(c), tuple(a), 'tourne', vit, nom=nom)
def manivelle_vanne(L, c, a, r=16.):
    c = V3(c); a = V3(a); u = a.orthogonal().normalized(); w = a.cross(u)
    Q = [c+(u*math.cos(t)+w*math.sin(t))*r for t in np.arange(6)*math.pi/3]; L.tube(Q, 2.6, 'peinture_rouge', 3, True)
    L.barreau(Q[0], Q[3], 3.5, 2, 'peinture_rouge', a, False); L.cyl(c-a*14, c+a*2, 2.6, 'acier', 3, False)
def flancs_habilles():
    """un poste par travée et par flanc, jamais deux fois le même : outils de chauffe, coffre à vannes, maison de la soufflante, trémie à cendre, bâche, échelle, ventilateur de tirage"""
    L = Lot('Postes_flancs')
    for s in COTES:
        D = V3((s, 0, 0)); P = lambda v, y, z: (s*(XM+v), y, z)
        def B(v0, v1, y0, y1, z0, z1, mat, f=''):
            L.boite(*sorted((s*(XM+v0), s*(XM+v1))), y0, y1, z0, z1, mat, f)
        def sol_(v1, y0, y1, h=300): L.col(*sorted((s*XM, s*(XM+v1))), y0, y1, 0, h)
        def ratelier(y0, y1):                                   # ringards, râbles et pelles à long manche, sous deux lisses
            B(-2, 8, y0-6, y1+6, 60, 292, ('tole', .7), '-z'); B(-2, 30, y0-14, y1+14, 292, 302, 'zinc')
            for z in (120, 232): B(-2, 16, y0, y1, z, z+9, 'fer_noir')
            for i, y in enumerate(np.arange(y0+18, y1-10, 46.)):
                h = 250+(i*37 % 60); L.cyl(P(24, y, 24), P(17, y, h), 2.2, 'acier', 5, False)
                if i % 3 == 0: B(14, 40, y-12, y+12, 8, 34, 'tole_rouillee')
                elif i % 3 == 1: B(16, 32, y-15, y+15, 14, 22, 'fonte'); L.cyl(P(17, y, h), P(30, y, h+16), 2.2, 'acier', 5, False)
                else: L.barreau(P(22, y-11, h), P(22, y+11, h+4), 5, 5, 'laiton_mat', D)
            B(-2, 52, y0, y1, 0, 10, 'fonte', '-z'); sol_(46, y0, y1, 260)
        def coffre(y0, y1):                                     # collecteur de purge : quatre volants, deux manomètres, descentes
            L.cyl(P(34, y0, 150), P(34, y1, 150), 10, 'cuivre', 7)
            for i, y in enumerate(np.linspace(y0+22, y1-22, 4)):
                manivelle_vanne(L, P(62, y, 150), D, 15+3*(i % 2)); L.cyl(P(34, y, 150), P(34, y, 8), 4.5, 'fer_noir', 5, False); B(22, 46, y-9, y+9, 0, 14, 'fonte', '-z')
            for y in (y0+50, y1-50): L.cyl(P(34, y, 158), P(34, y, 196), 2.4, 'laiton', 5, False); L.rev([(17, 0), (17, 7), (13, 9)], P(30, y, 208), D, 'laiton', 10); L.rev([(13.4, 0), (13.4, .8)], P(39, y, 208), D, 'email_blanc', 10); L.barreau(P(40.4, y, 208), P(40.4, y+9, 214), 2, 1, 'encre', D, False)
            L.cyl(P(34, y1, 150), P(-2, y1, 150), 10, 'cuivre', 7); sol_(66, y0, y1, 180)
        def bache(y0, y1):                                      # bâche à eau couchée sur berceaux, niveau de verre, robinet
            L.rev([(8, -14), (40, 0), (48, 10), (48, y1-y0-10), (40, y1-y0), (8, y1-y0+14)], P(52, y0, 122), UY, ('tole', .8), 10)
            for y in (y0+36, y1-36): B(10, 94, y-14, y+14, 0, 84, ('brique', .7), '-z'); L.rev([(49, -5), (52, -3), (52, 3), (49, 5)], P(52, y, 122), UY, 'fer_noir', 10, False)
            L.cyl(P(102, y0+60, 96), P(102, y0+60, 150), 2.6, 'verre', 6); [L.cyl(P(94, y0+60, z), P(102, y0+60, z), 2.4, 'laiton', 5) for z in (96, 150)]
            L.tube([P(52, (y0+y1)/2, 168), P(52, (y0+y1)/2, 290), P(-2, (y0+y1)/2, 290)], 8, 'zinc', 7); manivelle_vanne(L, P(52, (y0+y1)/2+40, 196), D, 14); L.cyl(P(52, (y0+y1)/2, 196), P(52, (y0+y1)/2+40, 196), 3, 'laiton', 5)
            sol_(100, y0, y1, 175)
        def echelle_(y, z1):
            for q in (-22, 22): L.cyl(P(24, y+q, 30), P(24, y+q, z1), 2.6, 'fer_noir', 5, False)
            for z in np.arange(56, z1, 40): L.cyl(P(24, y-22, z), P(24, y+22, z), 1.6, 'acier', 4, False)
            for z in np.arange(100, z1, 190): [B(-2, 24, y+q-2.5, y+q+2.5, z-3, z+3, 'fer_noir') for q in (-22, 22)]
        def benne(yc):                                          # trémie à cendre sur quatre pieds, goulotte à levier, auge dessous
            for dy in (-120, 120):
                for v in (14, 92): B(v-6, v+6, yc+dy-6, yc+dy+6, 0, 330, 'fer_noir', '-z')
                L.barreau(P(92, yc+dy, 40), P(92, yc, 232), 7, 4, 'fer_noir', D, False)
            V = [P(v, yc+y, z) for v, y, z in ((2, -150, 420), (100, -150, 420), (100, 150, 420), (2, 150, 420), (30, -48, 235), (78, -48, 235), (78, 48, 235), (30, 48, 235))]
            F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; L.add('tole_rouillee', V, F if s > 0 else [f[::-1] for f in F])
            for a, b in ((0, 1), (1, 2), (2, 3)): L.barreau(V[a], V[b], 9, 9, 'fer_noir', UZ, False)
            B(36, 72, yc-30, yc+30, 196, 236, 'fonte'); L.cyl(P(76, yc+30, 216), P(96, yc+112, 186), 3, 'acier', 5); L.rev([(6, 0), (6, 16)], P(96, yc+112, 186), UY, 'laiton_mat', 7)
            B(14, 96, yc-90, yc+90, 34, 108, ('tole', .7), '+z'); B(20, 90, yc-84, yc+84, 84, 96, 'charbon', '-z')
            for dy in (-62, 62): L.rev([(22, -6), (22, 6)], P(98, yc+dy, 24), D, 'fonte', 10)
            sol_(104, yc-150, yc+150, 420)
        def maison(yc, nom, vit):                               # la soufflante : appentis de fonte à toit de zinc, volant et bielle à l'air
            y0, y1 = yc-265, yc+265
            for y in (y0, y1):
                B(-2, 96, y-9, y+9, 0, 390, 'fer_noir', '-z'); L.barreau(P(96, y, 290), P(20, y, 390), 9, 7, 'fer_noir', UY, False)
            B(-2, 100, y0-9, y1+9, 0, 56, ('brique', .7), '-z'); B(-2, 6, y0, y1, 56, 390, ('tole', .9), '-z')
            Q = [P(-2, y0-30, 520), P(104, y0-30, 394), P(104, y1+30, 394), P(-2, y1+30, 520)]; L.add('zinc', Q if s > 0 else Q[::-1], [(0, 1, 2, 3)])
            for y in np.linspace(y0-24, y1+24, 6): L.barreau(P(-2, y, 523), P(104, y, 397), 5, 5, 'zinc', UZ, False)
            B(98, 106, y0-30, y1+30, 384, 396, 'fer_noir'); B(86, 98, y0, y1, 372, 386, 'fer_noir')
            roue_f(nom, P(62, yc-120, 210), D, 138, 6, vit)
            B(30, 56, yc-130, yc-110, 56, 210, 'fonte')                                                  # palier
            B(8, 76, yc+90, yc+220, 56, 150, 'fonte'); L.rev([(36, 0), (36, 150), (28, 158)], P(44, yc+70, 196), UY, ('laine_laitier', .7), 10)
            for y in (yc+74, yc+214): L.rev([(40, -5), (40, 5)], P(44, y, 196), UY, 'laiton_mat', 10)
            M = Lot(nom+'_bielle'); M.cyl(P(86, yc-90, 196), P(86, yc+52, 196), 4.5, 'acier_poli', 7); M.boite(*sorted((s*(XM+74), s*(XM+92))), yc+40, yc+62, 184, 208, 'bronze'); anime(M.fin(), I4, P(86, yc, 196), (0, 1, 0), 'glisse', abs(vit), 26., nom=nom+'_bielle')
            L.cyl(P(44, yc+62, 196), P(86, yc+52, 196), 5, 'acier', 6)
            L.tube([P(44, yc+150, 230), P(44, yc+150, 360), P(22, yc+150, 420), P(22, yc+150, 760), P(-2, yc+150, 800)], 14, 'cuivre', 8)
            L.tube([P(50, yc+190, 510), P(50, yc+190, 610)], 11, 'fer_noir', 7); L.rev([(17, 0), (6, 16)], P(50, yc+190, 608), UZ, 'zinc', 8)
            sol_(108, y0, y1, 390); vapeur(P(50, yc+190, 632), (s*.3, 0, 1), .35, .2, 1., 'vapeur', .2)
        def ventilo(yc, nom):                                   # ventilateur de tirage : volute, ouïe grillée, hélice, gaine vers le mur
            L.rev([(96, 0), (96, 60), (88, 66), (74, 62), (74, 40)], P(14, yc, 190), D, ('tole', .8), 14, False)
            L.rev([(76, 0), (.1, 0)], P(30, yc, 190), D, 'fer_noir', 14, False)
            for q in (-48, -16, 16, 48): h = math.sqrt(74**2-q*q); L.cyl(P(78, yc+q, 190-h), P(78, yc+q, 190+h), 1.6, 'fer_noir', 4, False)
            roue_f(nom, P(54, yc, 190), D, 62, 5, 1.1, 'acier', 9)
            B(10, 70, yc-80, yc+80, 0, 100, ('brique', .7), '-z'); B(6, 58, yc+60, yc+170, 150, 250, 'tole'); L.tube([P(32, yc+150, 250), P(32, yc+150, 520), P(-2, yc+150, 560)], 28, 'tole_rouillee', 8)
            sol_(84, yc-100, yc+170, 290)
        if s > 0:
            ratelier(240, 690); coffre(720, 850)
            coffre(1000, 1140); bache(1520, 1668)
            maison(2140, 'soufflante_est', .35)
            echelle_(2650, 700); ratelier(3140, 3290)
            bache(3450, 3760); coffre(3800, 4070)
            ventilo(4370, 'tirage_est')
        else:
            ratelier(240, 370); echelle_(800, 700)
            benne(1330)
            coffre(1810, 2030); ratelier(2260, 2470)
            maison(2950, 'soufflante_ouest', -.3)
            coffre(3420, 3560); echelle_(4040, 700)
            bache(4250, 4590)
        for y in [150.]+YP+[YB-20]:                             # numéro de contrefort et crochet à lanterne
            B(60, 67, y-30, y+30, 168, 206, 'laiton_mat'); B(66, 68, y-20, y+20, 180, 194, 'encre'); B(60, 84, y-3, y+3, 262, 268, 'fer_noir'); B(78, 90, y-6, y+6, 236, 262, ('lueur', .3))
    # les pignons de l'est ne se ressemblent plus : turbine d'air, potence à benne, cheminée de forge
    yc = [(a+b)/2 for a, b in zip([60.]+YP, YP+[YB+40])]; h = lambda k: ED+min(390., (([925.]+YP[1:]+[YB+40])[k]-([60.]+YP)[k])/2*.96)
    a, z = yc[1], h(1)-30; L.rev([(56, 0), (56, 150), (104, 170), (112, 270), (54, 320), (3, 334)], (XM-110, a, z), UZ, 'zinc', 10); [L.barreau((XM-110+math.cos(t)*113, a+math.sin(t)*113, z+170), (XM-110+math.cos(t+.5)*113, a+math.sin(t+.5)*113, z+270), 14, 6, 'fer_noir', UZ, False) for t in np.arange(8)*math.pi/4]
    a, z = yc[3], h(3)-130; L.boite(XM-90, XM+100, a-11, a+11, z, z+22, 'fer_noir'); L.barreau((XM, a, z-150), (XM+80, a, z), 11, 11, 'fer_noir', UY); L.rev([(24, -7), (24, 7)], (XM+86, a, z-10), UY, 'fonte', 10)
    M = Lot('Benne_potence'); M.cyl((XM+86, a, z-12), (XM+86, a, 760), 2.2, 'acier', 5, False); M.prisme([(-40, 0), (40, 0), (48, 80), (-48, 80)], 60, 'tole_rouillee', Matrix(((0, 0, 1, XM+56), (1, 0, 0, a), (0, 1, 0, 640), (0, 0, 0, 1))), True); [M.barreau((XM+86, a+q, 720), (XM+86, a, 790), 4, 4, 'fer_noir', UX, False) for q in (-44, 44)]; anime(M.fin(), I4, (XM+86, a, z-12), (1, 0, 0), 'bat', .12, .02, nom='benne_potence')
    a, z = yc[4], h(4)-60; L.rev([(62, 0), (56, 640), (74, 652), (74, 690), (48, 700), (48, 790)], (XM-90, a, z), UZ, ('brique', .7), 9); vapeur((XM-90, a, z+795), (0, 0, 1), .6, .3, 1.4, 'fumee')
    L.fin()
flancs_habilles()

def dos():
    """mur arrière dehors : la moitié de la nef qui n'est pas bâtie. Pieds des poteaux boulonnés, fers en attente sur tréteaux, chèvre de levage, ventilateurs d'extraction, bâches, échelle"""
    L = Lot('Dos'); y = YB+40.; f = 'fer_noir'
    for x in np.arange(-700, 701, 200):
        if x == -100 or x == 100: continue
        L.boite(x-34, x+34, y, y+74, 0, 34, ('pierre', .9), '-z'); L.boite(x-22, x+22, y+8, y+66, 34, 42, 'fonte', '-z'); [L.boite(x+a-4, x+a+4, y+b-4, y+b+4, 42, 56, 'acier', '-z') for a in (-15, 15) for b in (16, 56)]; L.col(x-34, x+34, y, y+74, 0, 200)
    for x in (-1340, -900, 900, 1340): L.boite(x-42, x+42, y-2, y+26, 90, 1340, ('brique', .65), '-z'); L.boite(x-54, x+54, y-2, y+36, 1340, 1372, 'pierre')
    # fers en attente : deux tréteaux, poutres marquées à la craie
    for x0, x1 in ((180, 620),):
        for x in (x0+40, x1-40): [L.barreau((x+a, y+90, 0), (x, y+90, 74), 9, 9, f, UY, False) for a in (-30, 30)]; L.boite(x-6, x+6, y+66, y+136, 70, 82, f)
        for i, (v, z, dx) in enumerate(((78, 82, 0), (104, 82, 26), (90, 108, -18))): L.boite(x0+dx, x1+dx, y+v-10, y+v+10, z, z+4, 'tole_rouillee'); L.boite(x0+dx, x1+dx, y+v-3, y+v+3, z+4, z+22, 'tole_rouillee', '-z+z'); L.boite(x0+dx, x1+dx, y+v-10, y+v+10, z+22, z+26, 'tole_rouillee'); L.boite(x0+dx+60, x0+dx+84, y+v+2.6, y+v+4, z+5, z+21, 'email_blanc', '-y')
        L.col(x0, x1+26, y+60, y+136, 0, 140)
    # chèvre : deux jambes, treuil à main, poutre pendue
    a = V3((-420, y+120, 940))
    for q in ((-600, y+70, 0), (-240, y+70, 0)): L.barreau(q, a, 34, 34, 'tole_rouillee', UY, False)
    L.barreau((-420, y+60, 960), (-420, y+190, 940), 16, 16, f, UX, False); L.barreau((-420, y+60, 960), (-420, y, 1010), 9, 9, f, UX, False); L.rev([(22, -8), (22, 8)], (-420, y+170, 915), UX, 'fonte', 10)
    L.cyl((-420, y+192, 915), (-420, y+192, 430), 2.4, 'acier', 5, False); L.cyl((-420, y+150, 915), (-520, y+92, 130), 1.8, 'acier', 5, False)
    for x in (-520, -320): L.cyl((x, y+192, 310), (-420, y+192, 430), 2, 'acier', 4, False)
    L.boite(-560, -280, y+180, y+204, 290, 312, 'tole_rouillee'); L.boite(-570, -470, y+60, y+120, 40, 130, f); L.rev([(18, -46), (18, 46)], (-520, y+92, 130), UX, 'tole', 8); [L.boite(x-6, x+6, y+60, y+120, 0, 160, 'fonte', '-z') for x in (-572, -468)]; L.col(-600, -240, y+50, y+130, 0, 200)
    manivelle_vanne(L, (-452+-140, y+92, 130), (-1, 0, 0), 26)
    for s in COTES:
        x = s*1180.
        L.rev([(112, 0), (112, 26), (100, 34), (90, 28), (90, 8)], (x, y, 470), UY, 'fonte', 16, False); L.rev([(91, 10), (.1, 10)], (x, y, 470), UY, 'trou', 16, False); [L.barreau((x, y+12, 470), (x+92*a_, y+12, 470+92*b_), 8, 5, f, UY, False) for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        roue_f('extracteur_%d' % (s > 0), (x, y+18, 470), (0, 1, 0), 76, 5, .8*s, 'acier', 11)
        for q in (-54, -18, 18, 54): h = math.sqrt(92**2-q*q); L.cyl((x+q, y+32, 470-h), (x+q, y+32, 470+h), 2, f, 4, False)
        L.tube([(x, y+8, 590), (x, y+46, 640), (x, y+46, 1100), (x, y-2, 1140)], 26, ('tole_rouillee', .9), 8)
        # bâche dressée et descente
        x = s*1450.; L.rev([(8, 0), (56, 18), (56, 250), (8, 270)], (x, y+60, 130), UZ, ('tole', .8), 10); [L.rev([(57, z-5), (60, z-3), (60, z+3), (57, z+5)], (x, y+60, 130), UZ, f, 10, False) for z in (60, 210)]
        for a_, b_ in ((-40, 22), (40, 22), (-40, 98), (40, 98)): L.boite(x+a_-6, x+a_+6, y+b_-6, y+b_+6, 0, 150, f, '-z')
        manivelle_vanne(L, (x, y+132, 180), (0, 1, 0), 18); L.tube([(x, y+60, 398), (x, y+60, 470), (x, y-2, 470)], 9, 'zinc', 7); L.col(x-60, x+60, y, y+120, 0, 400)
        L.tube([(s*190, y+14, 210), (s*1400, y+14, 210)], 9, 'cuivre', 7)
        for q in (300, 660, 940): manivelle_vanne(L, (s*q, y+42, 210), (0, 1, 0), 15); L.boite(s*q-9, s*q+9, y-2, y+22, 198, 222, 'fonte')
    for q in (-22, 22): L.cyl((860+q, y+22, 30), (860+q, y+22, 1400), 2.8, f, 5, False)
    for z in np.arange(56, 1400, 42): L.cyl((838, y+22, z), (882, y+22, z), 1.6, 'acier', 4, False)
    for z in np.arange(100, 1400, 260): [L.boite(860+q-2.5, 860+q+2.5, y-2, y+22, z-3, z+3, f) for q in (-22, 22)]
    L.fin()
dos()

def croisees_dedans():
    """revers des baies hautes des bas-côtés : croisillons de fer devant la lueur, appui de pierre"""
    L = Lot('Croisees_dedans'); Bs = [190.]+YP+[YB]; H0 = {-1: EG, 1: ED}
    for s in COTES:
        for k, (a, b) in enumerate(zip(Bs, Bs[1:])):
            if k >= 5: continue
            yc = (a+b)/2; z0 = H0[s]-560; x = s*(XM-37)
            for d in (-60, 60): L.boite(x-2.5, x+2.5, yc+d-3, yc+d+3, z0, z0+270+math.sqrt(170**2-d*d), 'fer_noir', '-z+z')
            for z in (z0+180,): L.boite(x-2.5, x+2.5, yc-170, yc+170, z-3, z+3, 'fer_noir', '-y+y')
            Q = [(x, yc-170*math.cos(t), z0+270+170*math.sin(t)) for t in np.linspace(0, math.pi, 6)]
            for p, q in zip([(x, yc-170, z0)]+Q, Q+[(x, yc+170, z0)]): L.barreau(p, q, 14, 9, 'fonte', UX, False)
            L.boite(*sorted((s*(XM-52), s*(XM-30))), yc-190, yc+190, z0-18, z0, 'pierre')
    L.fin()
croisees_dedans()

# =============================================================== 8. LUMIÈRE DU JOUR, FUMÉES, ANCRES
for y in (1000, 2140, 3280, 4200): lampe((0, y, ZF-150), 2600, (.62, .74, .95), 48, d=(.05, -.04, -1), angle=64, groupe='secours', ombre=y == 2140)
for s, y in ((-1, 2140), (1, 1330), (1, 2950)): lampe((s*560, y, 3700), 700, (.6, .72, .95), 34, d=(-s*.5, 0, -1), angle=60, groupe='secours')
for y in (1330, 2950): lampe((0, y, 1900), 420, (1., .42, .16), 22, groupe='forge')      # rougeoiement renvoyé par la voûte
for y in (900, 2500, 4100): vapeur((0, y, ZF+20), (0, .2, 1), 2.2, 1.5, 1.6, 'fumee')
for x, y in ((-900, 4350), (900, 4300)): vapeur((x, y, 1500), (0, 0, 1), 1.4, 1.2, .7, 'fumee')
vapeur((0, 3000, 2900), (0, .1, 1), 1.1, 1.8, .4, 'suie'); vapeur((XB, YF+40, 3440), (0, -.4, 1), .4, .3, .5, 'suie', .2)
for j, s in enumerate(COTES):
    for k, y in enumerate(YC): ancre('poste', (s*700, y, 1), (-s, 0, 0), metier='chaudiere', rang=k+1+5*j, largeur=620, profondeur=900, hauteur=1400)
for m, p, n in (('chef_de_feu', (-60, 1500, 1), (0, -1, 0)), ('pointeur', (120, 2700, 1), (1, 0, 0)), ('soutier', (-600, 1330, ZP), (-1, 0, 0)), ('soutier', (600, 2950, ZP), (1, 0, 0)), ('gardien_d_eau', (600, 1330, ZP), (1, 0, 0)), ('decrasseur', (-300, 3000, 1), (-1, 0, 0))): ancre('poste', p, n, metier=m)
for a, p, n in (('tableau_quart', (-530, 112, 1), (-1, 0, 0)), ('peser', (520, 118, 1), (1, 0, 0)), ('treuil_porte', (-690, YF-90, 1), (0, 1, 0)), ('horloge', (0, 4300, 1), (0, 1, 0)), ('vanne_artere', (590, 330, 1), (1, 0, 0))): ancre('interaction', p, n, action=a)
N = [('e', (0, -150, 1), 'a0')]+[(f'a{i}', (0, 420+i*810, 1), ','.join(q for q in (f'a{i-1}' if i else 'e', f'a{i+1}' if i < 5 else 's0') if q)) for i in range(6)]+[('s0', (-780, 4440, 1), 'a5,s1'), ('s1', (-895, 4440, ZP), 's0,g5'), ('g5', (-600, 4510, ZP), 's1,g1,d5'), ('g1', (-600, 1735, ZP), 'g5,g0,d1'), ('g0', (-600, 420, ZP), 'g1'), ('d1', (600, 1735, ZP), 'g1,d0,d5'), ('d0', (600, 420, ZP), 'd1'), ('d5', (600, 4600, ZP), 'd1,g5')]
for i, p, l in N: ancre('chemin', p, (0, 0, 1), UY, id='nef_'+i, liens=','.join('nef_'+q for q in l.split(',')))
for s in COTES: ancre('accroche', (s*640, 1735, 1290), (-s, 0, 0), usage='lanterne')
exporter(dict(titre='Nef II de la Chaudière-mère', resume='Cathédrale de fer et de feu : dix emplacements de chaudières, 34 tonnes de houille à l\'heure, une horloge qui ne compte que les quarts', fiche='docs/energie/chaudiere-mere/README.md'), taille=(3280, 4800, 4500),
         tolerer=('Horloge_encre', 'Horloge_encre_rouge', 'Manometre_encre', 'Manometre_encre_rouge', 'Manometre_signal_rouge', 'Fenetre_lueur', 'Fenetre_trou'))   # encres et émaux posés à plat, lueurs derrière vitre
