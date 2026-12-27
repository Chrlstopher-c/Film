"""Rat de laiton (BES-MEN-RAT). Navette basse à ressort : barillet transversal à l'arrière, train 60/12 puis 64/12 à nu sur le flanc droit, galets ventraux,
brosse et incisives sous le museau. Flanc gauche : le remontage, du carré de nez par un arbre flexible, ou par une clé greffée à la main, de travers.
Un ressort ne s'éteint pas : pour s'arrêter, le rat se soulève sur ses crochets et laisse tourner ses galets à vide."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('rat_de_laiton', 'menuaille')
rad = math.radians; pts = lambda f, L: [f(x) for x in L]

# ---------------- petites formes économes (6 500 triangles pour tout le rat)
def nappe(nom, G, mat, vers=None, ferme=False, lisse=50.):
    """quads sur une grille de points [i][j], faces tournées à l'opposé de vers(p)"""
    G = np.array([[tuple(p) for p in l] for l in G]); a, b = G.shape[:2]; F = [[i*b+j, i*b+(j+1) % b, ((i+1) % a)*b+(j+1) % b, ((i+1) % a)*b+j] for i in range(a-1) for j in range(b if ferme else b-1)]; V = G.reshape(-1, 3); s = 0
    if vers is not None:
        for f in F: q = V[f]; s += np.cross(q[2]-q[0], q[3]-q[1])@(q.mean(0)-np.array(vers(q.mean(0))))
        if s < 0: F = [f[::-1] for f in F]
    return maillage(nom, V, np.array(F), mat, lisse=lisse)
def rouage(nom, m, z, ep, Mx, mat, tours, ri=0., bras=0, rm=.22, parent=None):
    """roue dentée allégée : 4 points par dent, couronne en polygone, face visible côté +Z, inscrite au registre de contrôle"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr-.03, rp+m, rp+m, rr-.03), p*(i+np.array((-.3,-.13,.13,.3))))]; n = 4*z; F = []
    for i in range(z): b = 4*i; F += [(b, b+1, b+2, b+3)]+[(b+k, n+b+k, n+b+k+1, b+k+1) for k in range(3)]
    k = 22 if ri else 12; c = len(V); V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), ep/2) for r in ((rr+.012,) if not ri else (rr+.012, ri)) for j in range(k)]
    F += [(c+j, c+(j+1) % k, c+k+(j+1) % k, c+k+j) for j in range(k)] if ri else [tuple(range(c, c+k))]
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V); V += [tuple(u*r+w*e*s+UZ*h) for h in (ep*.4, -ep*.4) for r, e in ((rm*.7, .13), (ri*1.03, .085)) for s in (1,-1)]; F += [(c, c+1, c+3, c+2), (c, c+2, c+6, c+4), (c+1, c+5, c+7, c+3)]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; r = rotor(o, tours, parent=parent); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy()))
    if ri: attacher(tour('Moyeu', [(rm,-ep*.5), (rm,ep*.9), (0,ep*1.1)], Mx, 'bronze', 8), r)
    return r
def clou(P, N, r, mat='bronze'):
    """rivets à cinq pans, une seule pièce"""
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*k*math.cos(a), r*k*math.sin(a), h*r))) for k, h in ((1.05,-.3), (.72,.5)) for a in np.arange(5)*1.2566]+[tuple(M_@V3((0,0,r*.72)))]
        for i in range(5): j = (i+1) % 5; F += [(c+i, c+j, c+5+j, c+5+i), (c+5+i, c+5+j, c+10)]
    return maillage('Rivets', V, F, mat, lisse=80.)
def tete_vis(p, n, r=.2, mat='acier', a=0., rond=True):
    """vis à tête carrée, sur rondelle ou non, version menuaille"""
    F = repere(p, n, a)
    if rond: tour('Rondelle', [(r*1.65,-.03), (r*1.55,r*.3), (0,r*.3)], F, 'fer_noir', 6)
    tour('Vis', [(r*1.25,0), (r*1.15,r*.95), (0,r*1.1)], F, mat, 4)
def baton(nom, a, b, r, mat, n=6, bouts=1, r1=None):
    """arbre ou axe nu : bouts=0 aucun fond, 1 le fond en b, 2 les deux"""
    a, b = V3(a), V3(b); L = (b-a).length; r1 = r1 or r; return tour(nom, ([(0,0)] if bouts > 1 else [])+[(r,0), (r1,L)]+([(0,L)] if bouts else []), repere(a, b-a), mat, n)
def joue(nom, P, ep, Mx, mat, b=.04):
    """plaque dont on ne voit que la face +Z : dessus, chanfrein, chant"""
    n = len(P); c = np.mean(P, 0); q = [np.array(p)-(np.array(p)-c)/np.linalg.norm(np.array(p)-c)*b for p in P]; V = [(x, y, ep/2) for x, y in q]+[(x, y, ep/2-b) for x, y in P]+[(x, y, -ep/2) for x, y in P]
    o = maillage(nom, V, [list(range(n))]+[(k*n+n+i, k*n+n+(i+1) % n, k*n+(i+1) % n, k*n+i) for k in (0,1) for i in range(n)], mat, lisse=35.); o.matrix_world = Mx; return o
def caps(L, r0, r1, n=6): return [(L+r1*math.cos(a), r1*math.sin(a)) for a in np.linspace(-1.5, 1.5, n)]+[(r0*math.cos(a), r0*math.sin(a)) for a in np.linspace(1.62, 4.66, n)]
def loft(nom, S, mat, a0, a1, k, n=8, ferme=False, lisse=60.):
    """peau tendue sur des sections (y, cx, cz, demi-largeur, demi-hauteur, exposant), de l'angle a0 à a1"""
    Y = np.linspace(0, len(S)-1, n); L = [np.array([np.interp(y, range(len(S)), [s[c] for s in S]) for c in range(6)]) for y in Y] if n != len(S) else S
    f = lambda s, t: (s[1]+s[3]*np.sign(math.cos(t))*abs(math.cos(t))**(2/s[5]), s[0], s[2]+s[4]*np.sign(math.sin(t))*abs(math.sin(t))**(2/s[5]))
    T = np.radians(np.linspace(a0, a1, k, endpoint=not ferme)); return nappe(nom, [[f(s, t) for t in T] for s in L], mat, lambda q: (0, q[1], 2.4), ferme, lisse)

# ---------------- cotes (cm) et cinématique : fiche, partie 4
W = 7.96; WM = -W*12/64; WB = -WM*12/60                       # 0,6 m/s sur galets de 24 mm : essieu, intermédiaire, barillet, en tours/s autour de +X
axe = lambda y, z, x=0.: base3((x, y, z), UY, UX)              # repère d'un arbre transversal : X local vers l'arrière, Y local vers le haut
B0, I0 = (4.2, 2.4), None; a1 = math.atan2(-.45, -1.7428); I0 = (B0[0]+1.8*math.cos(a1), B0[1]+1.8*math.sin(a1)); a2 = math.atan2(1.2-I0[1], -math.sqrt(1.9**2-(1.2-I0[1])**2)); E0 = (I0[0]+1.9*math.cos(a2), 1.2)
C = pivot('corps', (0, E0[0], 1.2)); T = pivot('tete', (0,-3.9,2.75), C); J = pivot('machoire', (0,-5.7,1.75), T)

# ---------------- châssis : deux longerons, traverses, trémie, aimant
with pris(C):
    for x in (-2.62, 2.86): boite('Longeron', (x, 1.35, 1.3), (.24, 11.2, .36), 'fer_noir', .05)
    for y in (-3.9, 6.6): baton('Traverse', (-2.7,y,1.32), (2.94,y,1.32), .17, 'fer_noir', 5, 0)
    nappe('Tremie', [[(sx*w, y, z) for sx, z in ((-1,1.75), (-1,.75), (-.75,.38), (.75,.38), (1,.75), (1,1.75))] for w, y in ((1.2,-3.3), (1.5,-3.0), (1.5,1.75), (1.3,2.0))], 'fer_blanc', lambda q: (0, q[1], 1.6), lisse=30.)
    nappe('Recolte', [[(x, y, 1.5+h*(1-(x/1.5)**2)+.1*math.sin(5*x+7*y)) for x in (-1.53,-.7,.1,.8,1.53)] for y, h in ((-2.9,.05), (-1.7,.75), (-.5,.5), (.6,.7), (1.7,.1))], 'laiton', lambda q: (0, q[1], 0), lisse=80.)    # limaille de laiton triée
    A = axe(-4.35, 1., -1.75); R_ = rotor(tour('Aimant', [(.1,0), (.9,.03), (.9,3.47), (.1,3.5)], A, 'cuivre', 11), 5., C)
    attacher(nappe('Limaille', [[(x+.12*math.sin(9*t), -4.35+.915*math.cos(t), 1+.915*math.sin(t)) for x in (-1.5+.3*math.sin(5*t), .9+.5*math.sin(4*t+1))] for t in np.linspace(.4, 2.6, 6)], 'charbon', lambda q: (q[0],-4.35,1)), R_); baton('Barreau', (-2.6,-4.35,1), (2.86,-4.35,1), .1, 'acier', 4, 0)
    for x in (-2.6, 2.84): joue('Patte_aimant', caps(.6, .2, .2, 2), .1, base3((x,-4.35,1.), V3((0,.9,.32)), UX*x), 'fer_noir', .02)

# ---------------- barillet, train, essieu : le flanc droit à nu
R1 = rouage('Roue_barillet_60', .05, 60, .16, axe(*B0, 2.1), 'laiton', WB, 1.17, 4, .3, C)
with pris(R1):
    tour('Tambour', [(1.72,1.99), (1.96,2.), (2.,1.93), (2.,-1.95)], axe(*B0), 'laiton_mat', 22)
    sp = [(.42+1.28*s**.9, s*2*math.pi*5) for s in np.linspace(0, 1, 41)]; F = axe(*B0); nappe('Lame', [[F@V3(((r+d)*math.cos(a), (r+d)*math.sin(a), h)) for d, h in ((0,1.3), (0,1.93), (.075,1.93))] for r, a in sp], 'acier_poli', lambda q: (q[0]-1, q[1], q[2]), lisse=30.); tour('Fond', [(1.95,1.35), (0,1.35)], F, 'trou', 14)
G1, p1 = engrener(axe(*B0, 2.1), .05, 60, 12, a1); rouage('Pignon_int_12', .05, 12, .2, G1@Matrix.Rotation(p1, 4, 'Z'), 'acier', WM, parent=C)
R2 = rouage('Roue_int_64', .05, 64, .14, axe(*I0, 2.42)@Matrix.Rotation(p1, 4, 'Z'), 'laiton', WM, 1.24, 5, .2, C)
G2, p2 = engrener(axe(*I0, 2.42), .05, 64, 12, a2, p1); R3 = rouage('Pignon_essieu_12', .05, 12, .2, G2@Matrix.Rotation(p2, 4, 'Z'), 'acier', W, parent=C)
a3 = rad(118); G3, p3 = engrener(axe(*I0, 2.42), .05, 64, 12, a3, p1); R4 = rouage('Pignon_frein_12', .05, 12, .2, G3@Matrix.Rotation(p3, 4, 'Z'), 'acier', W, parent=C); fr = G3.translation
with pris(R3):
    baton('Essieu', (-2.75,*E0), (3.04,*E0), .15, 'acier_poli', 7)
    for x in (-1.82, 1.82): tour('Galet', [(q, z if x > 0 else -z) for q, z in ((.1,.1), (.95,.14), (1.03,.24), (1.2,.19), (1.2,-.22))], axe(*E0, x), 'bronze', 16 if x > 0 else 12)
with pris(R4):
    baton('Arbre_frein', (-.4,fr.y,fr.z), (2.97,fr.y,fr.z), .06, 'acier_poli', 4)
    for s in (0, math.pi): D = axe(fr.y, fr.z)@Matrix.Rotation(s+.5, 4, 'Z'); nappe('Ailette', [[D@V3((r, .1*r, x)) for x in (.5+.12*r, 1.7)] for r in (0., .85)], 'laiton')
with pris(C):
    baton('Arbre_barillet', (-3.1,*B0), (3.1,*B0), .19, 'acier_poli', 7); baton('Arbre_int', (1.9,*I0), (3.04,*I0), .1, 'acier_poli', 5)
    d = V3((0, E0[0]-B0[0], E0[1]-B0[1])); joue('Pont', [(-.36,.12), (-.3,-.22), (0,-.36), (1.0,-.17), (1.8,-.33), (2.7,-.15), (3.55,-.27), (3.92,-.08), (3.92,.14), (3.6,.26), (2.7,.05), (1.8,.13), (1.0,.1), (.2,.36), (-.2,.34)], .13, base3((2.92,*B0), d, UX), 'laiton_mat'); d = V3((0, 1.55, -1.1)); joue('Pont_arriere', caps(d.length, .3, .22, 4), .11, base3((2.9,*B0), d, UX), 'laiton_mat')
    d = V3((0, fr.y-I0[0], fr.z-I0[1])); joue('Pont_frein', caps(d.length, .2, .17, 4), .1, base3((2.9,*I0), d, UX), 'laiton_mat', .03)
    tete_vis((2.98,B0[0]+1.5,B0[1]-1.06), UX, .15, a=.4); tete_vis((2.98,E0[0]-.02,1.62), UX, .1, 'laiton', .2)
    baton('Bobine', (-.9,fr.y,fr.z), (-.35,fr.y,fr.z), .42, 'cuivre', 8); baton('Support_bobine', (-.62,fr.y,fr.z), (-.62,fr.y,4.45), .09, 'fer_noir', 3, 0)

# ---------------- demi-coque : tout le dos et le flanc gauche ; à droite elle s'arrête au-dessus du train
SY = [-4.5,-3.6,-2.,.5,3.,5.2,6.3,7.05,7.5]; SW = [1.95,2.42,2.66,2.76,2.8,2.78,2.5,1.8,1.15]; SZ = [3.95,4.3,4.4,4.5,4.72,4.7,4.3,3.5,2.95]; SN = [2.3,2.5,2.8,3.3,4.2,4.2,3.4,2.6,2.2]; SE = [-2,-2,8,50,61,60,42,8,-2]
def peau(u, y):
    w, zt, n, e = (np.interp(y, SY, q) for q in (SW, SZ, SN, SE)); t = rad(180+2-u*(182-e)); c, s = math.cos(t), math.sin(t); return V3((w*np.sign(c)*abs(c)**(2/n), y, 1.22+(zt-1.22)*np.sign(s)*abs(s)**(2/n)))
def normale(u, y): e = 1e-3; return ((peau(u+e,y)-peau(u-e,y)).cross(peau(u,y+.01)-peau(u,y-.01))*(-1)).normalized() if u < .98 else normale(.97, y)
nrm = lambda u, y: (lambda n, p: n if n.dot(V3((p.x*.6, 0, p.z-2.6))) > 0 else -n)(normale(u, y), peau(u, y))
YC = np.r_[-4.5,-3.95,-3.0,-1.7,-.5,.7,2.0,3.4,4.8,5.7,6.35,6.85,7.25,7.5]; UC = np.r_[0,.1,.22,.32,.42,.55,.7,.82,.92,1.]
with pris(C):
    nappe('Coque', [[peau(u, y) for u in UC] for y in YC], 'laiton', lambda q: (0, q[1]*.8, 2.4), lisse=70.)
    nappe('Ourlet', [[peau(1, y), peau(1, y)+nrm(1, y)*.05+V3((.05,0,-.05)), peau(1, y)-nrm(1, y)*.16+V3((.03,0,-.07))] for y in YC], 'laiton', lambda q: (0, q[1], 2.4), lisse=70.)
    nappe('Ourlet_avant', [[peau(u, -4.5), peau(u, -4.5)*.97+V3((0,-.22,.05)), peau(u, -4.5)*.88+V3((0,-.1,.28))] for u in UC], 'laiton_mat', lambda q: (0, -3.5, 2.4), lisse=70.)
    R_ = [(u, -4.15) for u in (.34,.5,.66,.88)]+[(.965, y) for y in (-2.9,-.9,1.1,3.1,5.1)]+[(.035, y) for y in (-2.5,2.4)]; clou([peau(*q) for q in R_], [nrm(*q) for q in R_], .13)
    tour('Collet_queue', [(1.18,-.12), (1.08,.12), (.68,.22), (.6,.52)], repere((0,7.42,2.1), (0,1,-.12)), 'fer_noir', 10)
    V = []; dr = lambda u, y: peau(u, y)+nrm(u, y)*.012                         # un coup de poinçon par passage au moule-nid, en rang sur l'épaule
    for i in range(9): y = -3.55+i*.25; V += [dr(.80,y), dr(.815,y+.1), dr(.845,y+.02), dr(.83,y-.06)]
    maillage('Poincons', [tuple(v) for v in V], np.arange(36).reshape(-1, 4), 'trou')
    # rustine taillée dans une plaque de la Fonderie : on lit encore le milieu du mot
    q = (.24, .2); F = base3(peau(*q)+nrm(*q)*.03, -UY, nrm(*q)); plaque('Rustine', [[(-1.3,-.62), (1.2,-.55), (1.32,.5), (-1.1,.62), (-1.35,.2)]], .1, F, 'cuivre', .03); texte('FONDE', F@Matrix.Translation((.02,0,.054)), .62, 'encre', 0.)
    clou([F@V3((x,y,.05)) for x, y in ((-1.08,-.42), (1.02,-.4), (1.1,.33), (-.95,.44))], [nrm(*q)]*4, .09, 'acier')

# ---------------- remontage, flanc gauche : boîtier de renvoi, arbre flexible du nez, clé greffée
KB, KT = V3((-3.18,4.2,2.4)), V3((-1.35,5.0,6.1)); kd = (KT-KB).normalized(); L = (KT-KB).length
with pris(C):
    tour('Renvoi', [(.74,-.42), (.74,.1), (.52,.34), (0,.4)], repere(KB, -UX), 'laiton_mat', 10)
    P = lissage([(-1.25,-4.25,2.9), (-2.35,-3.9,3.0), (-2.86,-2.6,2.6), (-3.05,0,2.15), (-3.15,2.4,2.2), (-3.18,3.7,2.38)], 21); tuyau('Flexible', P, .2, 'fer_noir', False, [1.15 if i % 2 else .86 for i in range(21)], 4, False); baton('Embout', (-3.18,3.75,2.4), (-3.18,3.1,2.33), .3, 'laiton', 6)
    p = KB+kd*L*.52; baton('Palier_cle', p-kd*.28, p+kd*.28, .3, 'fer_noir', 6, 2); plaque('Patte_palier', [[(-.5,-.3), (.5,-.3), (.4,.45), (-.4,.45)]], .12, base3(p+V3((.2,0,-.1)), UY, V3((-.6,0,.8))), 'fer_noir', 0)
    tete_vis(p+V3((.16,.36,.12)), V3((-.6,0,.8)), .1, a=.3)
K = pivot('cle', KT, C, kd, V3((.62,.78,0)))
with pris(K):
    F = K.matrix_world.copy(); baton('Tige_cle', KB+kd*.5, KT, .16, 'acier_poli', 5, 0); tour('Canon', [(.14,-.8), (.36,-.72), (.36,0), (.2,.12)], F, 'laiton', 7)
    aile = [(.16,-.02), (.62,.05)]+[(1.36+1.02*math.cos(t), .82+1.02*math.sin(t)) for t in np.radians((-118,-82,-46,-10,26,62,98,134))]+[(.42,1.33), (.14,1.24)]; o = aile+[(-x, y) for x, y in aile[::-1]]
    plaque('Cle', [o, cercle(1.36, .82, .52, 11), cercle(-1.36, .82, .52, 11)], .3, F@Matrix.Rotation(math.pi/2, 4, 'X'), 'peinture_rouge', .07)

# ---------------- tête
with pris(T):
    ST = [(-3.75,0,2.8,1.2,.95,2.2), (-4.4,0,2.82,1.62,1.25,2.3), (-5.2,0,2.85,1.86,1.42,2.4), (-6.1,0,2.78,1.78,1.4,2.4), (-6.95,0,2.58,1.36,1.16,2.3), (-7.7,0,2.36,.98,.88,2.2), (-8.35,0,2.22,.76,.72,2.), (-8.75,0,2.2,.7,.68,2.)]
    f = lambda s: nappe
    loft('Crane', ST, 'laiton_mat', -12, 192, 10); loft('Joues', [(s[0], 0, s[2], s[3]*.97, s[4]*.98, s[5]) for s in ST], 'laiton_mat', 190, 350, 6)
    nappe('Crete', [[(x, y, z+h) for x, h in ((-.2,-.06), (-.15,.08), (.15,.08), (.2,-.06))] for y, z in [(s[0], s[2]+s[4]) for s in ST[1:7]]], 'fer_noir', lambda q: (0, q[1], 2), lisse=30.); clou([(0, y, np.interp(-y, [-s[0] for s in ST], [s[2]+s[4] for s in ST])+.08) for y in (-4.9,-6.,-7.1)], [(0,-.1,1), (0,-.3,1), (0,-.4,1)], .1)
    F = repere((0,-8.7,2.2), (0,-1,0)); tour('Collerette', [(.64,-.12), (.78,.16), (.5,.27)], F, 'bronze', 12); tour('Douille', [(.55,.2), (.55,.8), (.46,.865)], F, 'acier_poli', 12)
    c = [(.5*math.cos(a), .5*math.sin(a), .855) for a in np.arange(12)*math.pi/6]; k = [(.25*x, .25*y, z) for z in (.84, .1) for x, y in ((1,1), (-1,1), (-1,-1), (1,-1))]
    maillage('Carre', c+k, [(1,2,12), (2,3,12), (3,4,13), (4,5,13), (5,6,13), (6,7,14), (7,8,14), (8,9,14), (9,10,15), (10,11,15), (11,0,15), (0,1,12), (3,13,12), (6,14,13), (9,15,14), (0,12,15), (12,13,17,16), (13,14,18,17), (14,15,19,18), (15,12,16,19)], 'acier', lisse=20.).matrix_world = F; maillage('Fond_carre', [(x*1.04, y*1.04, .12) for x, y, z in k[4:]], [(0,1,2,3)], 'trou').matrix_world = F
    for s in (1,-1):
        for i, (y, z) in enumerate(((-7.55,2.2), (-7.85,2.05), (-8.1,1.95))): p = V3((s*.6,y,z)); tuyau('Moustache', [p, p+V3((s*1.2,-.35+.3*i,.25-.2*i)), p+V3((s*(2.3-.3*i),-.3+.55*i,-.05-.35*i))], .035, 'laiton', False, [1,.8,.3], 3, False)
PAU = {}
for s, r, m in ((1, .82, 'acier'), (-1, .66, 'bronze')):                       # l'œil droit, plus gros, vient d'un autre rat
    n = V3((s*.72,-.62,.3)).normalized(); p = V3((s*1.36,-6.55,3.2)); tx = UZ.cross(n).normalized(); F = base3(p, tx, n)
    with pris(T):
        tour('Monture', [(r*1.08,-.5), (r*1.18,.1), (r*.94,.17)], F, m, 13)
        nl = 9; da = 2*math.pi/nl; pt = lambda q, a, z: (r*q*math.cos(a), r*q*math.sin(a), z)              # diaphragme : neuf lames qui se recouvrent, la braise n'en sort que par la pupille
        maillage('Lames_iris', [v for i in range(nl) for v in (pt(.98,i*da,.05), pt(.98,(i+1.3)*da,.0), pt(.6,(i+1.75)*da,.05), pt(.56,(i+.55)*da,.13))], np.arange(4*nl).reshape(-1, 4), 'bronze' if s > 0 else 'acier', lisse=15.).matrix_world = F
        tour('Iris', [(r*.66,.035), (r*.36,.03)], F, 'braise', 9)['intensite'] = .42 if s > 0 else .3; tour('Pupille', [(r*.4,.05), (0,.16)], F, 'peinture_noire', 9)
        tour('Oeil', [(r*.95*math.cos(t), .1+r*.62*math.sin(t)) for t in (0,.65,1.571)], F, 'verre', 10)
    P_ = pivot(f'paupiere_{"droite" if s > 0 else "gauche"}', p+n*.06, T, n, tx); PAU[s] = P_; Rl = r*1.02
    with pris(P_): Fp = P_.matrix_world.copy(); nappe('Paupiere', [[Fp@V3((Rl*math.sin(l), Rl*math.cos(l)*math.sin(f), .8*Rl*math.cos(l)*math.cos(f))) for l in np.radians((-84,-50,-17,17,50,84))] for f in np.radians((38,82,126))], 'cuivre' if s < 0 else 'laiton_mat', lambda q: p)
ORE = {}
for s in (1,-1):                                                              # cornets d'écoute : une membrane qui sent le bourdonnement des arbres
    p = V3((s*1.3,-4.75,3.9)); n = V3((s*.5,-.62,.5)).normalized(); O = pivot(f'oreille_{"droite" if s > 0 else "gauche"}', p, T); ORE[s] = O; k = 1.18 if s > 0 else 1.05
    with pris(O):
        c = p+V3((s*.42,.05,.82)); F = repere(c, n); tour('Cornet', [(.12*k,-.42), (.66*k,-.27), (1.08*k,.2), (1.0*k,.32), (.9*k,.12)], F, 'laiton' if s > 0 else 'cuivre', 16, None if s > 0 else (lambda a, j: -.2*np.exp(-((a-1.9)/.38)**2)*(j > 1))); tour('Membrane', [(1.05*k,.17), (.34*k,-.03), (0,.1)], F, 'laiton_mat', 8)
        baton('Pied_cornet', p-UZ*.25, c-n*.35, .2, 'acier', 5, 0, .14)

# ---------------- mâchoire : brosse balayeuse et incisives de raclage
BR = (-7.25, .78)
with pris(J):
    for s in (1,-1): joue('Bras_brosse', caps(1.83, .27, .22, 3), .1, base3((s*2.02,-5.7,1.75), V3((0,BR[0]+5.7,BR[1]-1.75)), UX*s), 'fer_noir', .03); tete_vis((s*2.06,-5.7,1.75), UX*s, .11, a=.5)
    baton('Axe_machoire', (-2.02,-5.7,1.75), (2.02,-5.7,1.75), .1, 'acier', 4, 0)
    nappe('Capot_brosse', [[(x, BR[0]+.86*math.cos(t), BR[1]+.86*math.sin(t)) for x in (-1.96,1.96)] for t in np.radians((12,45,80,115,150))], 'cuivre', lambda q: (q[0],*BR), lisse=70.)
    nappe('Porte_dents', [[(x, -7.95, 1.5), (x, -8.2, 1.62), (x, -8.42, 1.5), (x, -8.4, 1.25)] for x in (-.5,.5)], 'fer_noir', lambda q: (0,-7.9,1.2), lisse=30.)
    for x, h in ((.24,.3), (-.24,.38)): maillage('Incisive', [(x+a, y, z) for z, y0, y1, w in ((1.45,-8.38,-8.12,.19), (h,-8.5,-8.44,.17)) for a, y in ((-w,y0), (w,y0), (w,y1), (-w,y1))], [(0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0), (4,7,6,5)], 'acier_poli', lisse=20.)
RB = rotor(tour('Brosse', [(.4,-2.0), (.4,2.0)], axe(*BR), 'laiton_mat', 12, lambda a, j: .07*np.cos(6*a)), W, J)
with pris(RB):
    V = []; Fb = []; H_ = lambda i, k: (math.sin(i*12.9898+k*78.233)*43758.5453) % 1.                           # huit rangs de brins en hélice, écartés par l'usage
    for k in range(8):
        c = len(V); q = lambda x, r, e=0.: V3((x,*BR))+V3((0, math.cos(k*.7854+x*.28+e), math.sin(k*.7854+x*.28+e)))*r
        for i in range(22): x = -1.9+3.8*i/21; V.append(tuple(q(x, .33))); V.append(tuple(q(x+.09+.34*(H_(i,k)-.5), .7+.1*H_(k,i), -.12-.32*H_(i+k,3))))
        Fb += [(c+2*i, c+2*i+2, c+2*i+1) for i in range(21)]
    maillage('Fils', V, np.array(Fb), 'laiton', lisse=20.)
with pris(C): baton('Poulie', (-2.2,*E0), (-2.36,*E0), .42, 'laiton', 9)
with pris(J): baton('Poulie_brosse', (-2.12,*BR), (-2.3,*BR), .34, 'laiton', 8)
a, b = V3((-2.28,*E0)), V3((-2.21,*BR)); viser([baton('Courroie', a+UZ*k*.42, b+UZ*k*.34, .06, 'acier', 3, 0) for k in (1,-1)], C, a, J, b)

# ---------------- pattes à crochet
PAT = {}; NOMP = {(1,0): 'avant_droite', (-1,0): 'avant_gauche', (1,1): 'arriere_droite', (-1,1): 'arriere_gauche'}
for (s, ar), nom in NOMP.items():
    dx = .12 if s > 0 else 0; H, G_, A = ((V3((s*2.72,-3.3,1.95)), V3((s*2.95,-2.05,1.2)), V3((s*3.1,-3.45,.42))) if not ar else (V3((s*(2.84+dx*2),6.0,1.75)), V3((s*(3.0+dx*2),4.45,1.2)), V3((s*(3.1+dx*2),5.95,.42))))
    cu = pivot('cuisse_'+nom, H, C); ti = pivot('tibia_'+nom, G_, cu); pi = pivot('pied_'+nom, A, ti); av = s < 0 and ar
    with pris(cu): d = G_-H; joue('Cuisse', caps(d.length, .62 if ar else .46, .26, 5), .24, base3(H, d, UX*s), 'cuivre' if av else 'laiton', .06); tete_vis(H+UX*s*.1, UX*s, .17, a=s*.3+ar); baton('Genou', G_-UX*s*.24, G_+UX*s*.22, .17, 'acier', 5, 1)
    with pris(ti): tuyau('Tibia', [G_, G_.lerp(A, .45), A], .18, 'acier', False, [1.,.95,.5], 4, False)
    with pris(pi):
        for e in (-.17,.17): tuyau('Crochet', [A+V3((0,.1,.06)), A+V3((e*1.4,-.42,-.06)), A+V3((e*1.7,-.44,-.42))], .11, 'acier_poli', False, [1.1,.9,.25], 3, False)
    PAT[(s, ar)] = (cu, ti, pi, H, G_, A)

# ---------------- queue-jauge : vingt anneaux sur un tendon, dix articulations de deux anneaux
QN = [-22,-30,-24,-10,0,6,14,28,48,72]; QUE = []; p = V3((0,7.75,2.05)); par = C; dq = .92
for i, g in enumerate(QN):
    q = pivot(f'queue_{i}', p, par); u = V3((0, math.cos(rad(g)), math.sin(rad(g)))); par = q; QUE.append(q)
    with pris(q):
        for k in (0,1):
            t = (i*2+k)/20; r = .46*(1-t)+.17*t; F = repere(p+u*dq*(k*.5-.05), u); tour('Anneau', [(r*.62,-.06), (r*1.12,.0), (r*1.0,dq*.42), (r*.5,dq*.5)] if (i*2+k) % 5 == 0 else [(r*1.1,-.04), (r*.86,dq*.5)], F, ('bronze','laiton','laiton_mat','laiton','cuivre')[(i*2+k)*3 % 5] if t < .85 else 'acier_poli', 7 if t < .5 else 6)
        if i == 9: tour('Bout', [(.16,0), (.1,.16), (0,.2)], repere(p+u*dq*.9, u), 'acier_poli', 6)
    p = p+u*dq

# ---------------- ancres et lueur
ancre('regard', (0,-7.2,3.3), (0,-1,.1), parent=T); ancre('interaction', KT+kd*.8, kd, parent=K, action='remonter'); ancre('interaction', (0,-9.6,2.2), (0,-1,0), parent=T, action='atteler'); ancre('main', (0,1.2,4.6), UZ, parent=C, cote='dos')
lampe((0,-7.6,3.5), 1.2, (1.,.55,.2), .8, d=(0,-1,-.35), angle=110, parent=T, groupe='signal')

vapeur((2.75,-4.35,.7), (1,0,-.6), .06, .012, .25, 'suie', .4, C)                 # le fer refusé par l'aimant tombe de côté, grain à grain
vapeur((2.95,4.2,1.9), (0,0,-1), .05, .006, .1, 'goutte', .04, C)                # palier de barillet : une goutte d'huile noire de temps en temps

# ---------------- poses
bosse = lambda t, a, b, m=.03: lisse01(a, a+m, t)*(1-lisse01(b-m, b, t))          # 0 hors de [a, b], 1 dedans, transitions franches
def queue(P, Z=None):
    """angles absolus de la queue : P tangage, Z lacet"""
    P = np.interp(np.linspace(0, 1, 10), np.linspace(0, 1, len(P)), P); Z = np.zeros(10) if Z is None else np.interp(np.linspace(0, 1, 10), np.linspace(0, 1, len(Z)), Z); e = 0; z0 = 0
    for q, p, n, z in zip(QUE, P, QN, Z): d = p-n; tourner(q, x=d-e, z=z-z0); e = d; z0 = z
def pattes(but, bas=()):
    """pose les quatre crochets ; but[(cote, arriere)] = (dx, dy, dz, tangage du pied) depuis l'appui de repos ; bas : pattes qui suivent la caisse"""
    bpy.context.view_layer.update(); M_ = C.matrix_world@_inv
    for k, (cu, ti, pi, H, G_, A) in PAT.items():
        d = but.get(k, (0,0,0)); A1 = V3((*(M_@A).xy, A.z))+V3(d[:3]) if k in bas else A+V3(d[:3]); H1 = M_@H; K1 = cinematique2(H1, A1, (G_-H).length, (A-G_).length, V3((k[0]*.25, -1 if k[1] else 1, .15))); cu.matrix_world = base3(H1, K1-H1, M_.to_3x3()@V3((k[0],0,0)))@base3(H, G_-H, UX*k[0]).inverted()@_rep[cu.name]; bpy.context.view_layer.update()    # la joue garde sa face dehors
        orienter(ti, G_, A, K1, A1)
        pi.matrix_world = Matrix.Translation(A1-A)@Matrix.Translation(A)@Matrix.Rotation(rad(d[3] if len(d) > 3 else 0), 4, 'X')@Matrix.Translation(-A)@_rep[pi.name]
bpy.context.view_layer.update(); _inv = C.matrix_world.inverted(); _invJ = J.matrix_world.inverted(); _rep = {q.name: q.matrix_world.copy() for v in PAT.values() for q in (v[0], v[2])}
def tete(x=0., y=0., z=0., m=0., pd=0., pg=0., od=0., og=0.):
    """tangage (négatif : nez haut), roulis, lacet, mâchoire, paupières (0 ouvertes, 75 closes), oreilles"""
    tourner(J, x=m)
    for _ in range(4):                                                        # brosse et incisives touchent le sol, ne le traversent pas
        tourner(T, x=x, y=y, z=z); bpy.context.view_layer.update(); M_ = J.matrix_world@_invJ; bas = min(min((M_@V3((e,*BR))).z-.76 for e in (-1.9,1.9)), min((M_@V3((e,-8.47,.32))).z for e in (-.3,.3)))
        if bas > -.005: break
        x += bas/.075
    tourner(PAU[1], x=pd); tourner(PAU[-1], x=pg); tourner(ORE[1], x=od, z=od*.6); tourner(ORE[-1], x=og, z=-og*.6)

def repos(t):
    """5 s : soulevé sur ses crochets, il flaire deux fois, essuie son gros œil, puis gratte la limaille prise dans son train"""
    fl = bosse(t,.04,.3,.05); es = bosse(t,.36,.58,.04); gr = bosse(t,.66,.9,.04); s1 = onde(t,30)*fl; f = 1+onde(t,2)*.0
    placer(C, dz=.42+.05*onde(t,3)-.12*gr, dx=.35*gr*-1, rx=-3.5*fl+2.*es, ry=-3*gr+2.5*es, rz=3*es+4*gr)
    tete(x=-15*fl+1.8*s1+3*es+3*gr, y=-7*fl*onde(t,2)+9*es+6*gr, z=14*onde(min(t/.34,1),1)*(t < .34)+25*es+16*gr, m=-3+5*max(0,s1)*1, pd=12+58*bosse(t,.31,.345,.012)+52*es+10*gr, pg=16+56*bosse(t,.31,.345,.012)+20*gr+50*bosse(t,.945,.975,.01), od=-10*fl+14*es+8*onde(t,14)*bosse(t,.6,.66,.01), og=-14*fl+9*onde(t,16)*bosse(t,.2,.26,.01)-8*gr)
    e2 = onde(t,14); g2 = onde(t,22); queue([-15,-34,-18,2+8*fl,30+14*fl,80+18*fl,130+20*onde(t,1,.2)], [0,6*onde(t,1),14*onde(t,1,-.08),24*onde(t,1,-.16)+12*gr*g2])
    pattes({(1,0): (.62*es, (-2.0-.12*e2)*es, (2.75+.5*e2)*es, -48*es), (1,1): (.25*gr, (-2.3+.42*g2)*gr, (1.1+.3*g2)*gr, -20*gr), (-1,0): (0,0,0), (-1,1): (0,0,0)}); tourner(K, z=2.5*onde(t,2))
DEP = .66
def avance_(t):
    """course saccadée : deux élans à 0,6 m/s, deux arrêts nets"""
    x = np.linspace(0, 1, 241); v = np.maximum(lisse01(.03,.08,x)*(1-lisse01(.42,.47,x)), lisse01(.555,.605,x)*(1-lisse01(.965,1.,x))); s = np.r_[0, np.cumsum((v[1:]+v[:-1])/2)]; return np.interp(t, x, s/s[-1]), np.interp(t, x, v)
def marche(t):
    s, v = avance_(t % 1.); s += t//1.; ar = 1-v; k1 = bosse(t,.03,.12,.035); k2 = bosse(t,.555,.645,.035); el = k1+k2; fr_ = bosse(t,.41,.53,.03); lac = 7*v*onde(t,2,.05)
    placer(C, dx=1.1*onde(t,1,.1)*v, dy=-(s-t)*DEP*100, dz=.4*ar+.05*abs(onde(t,7))*v, rx=-3.5*el+3.5*fr_, rz=lac, ry=2.5*onde(t,2)*v)
    tete(x=6*v-14*fr_*1.2+1.5*onde(t,9)-5*el, z=-lac*.8+24*fr_*onde((t-.41)/.12), m=-2+3*v*onde(t,6), pd=30*v+8, pg=34*v+8, od=26*v-8*ar, og=30*v-8*ar)
    queue([-8,-14,-6+10*fr_,4+20*ar,10+34*ar,20+50*ar], [0,-10*v*onde(t,2,-.05),-22*v*onde(t,2,-.12),-34*onde(t,2,-.2)*(.4+.6*v)])
    b = {}
    for i, k in enumerate(PAT): e = el*(1 if i % 2 else .8); b[k] = (-.05*k[0]*v, (1.5 if k[1] else 1.7)*v+.9*e, (.95 if k[1] else 1.05)*v*(1-.75*e)-.0, 38*v)
    pattes(b, bas=PAT); tourner(K, z=6*onde(t,4)*v)
def travail(t):
    """2 s : nez au sol, il ronge en trois assauts, brosse la limaille, recule, secoue la tête"""
    p = bosse(t,.05,.72,.06); r = onde(t,12)*p; se = bosse(t,.8,.97,.03); av_ = .7*onde(t,3)*p
    placer(C, dy=-.5*p+av_*.55, dz=.42+.12*p, rx=5.2*p-2*se+.6*r, ry=1.6*onde(t,3)*p, rz=3*onde(t,1)*p)
    tete(x=-2.*p-9*se+4.5*r, y=5*onde(t,3)*p+9*onde(t,10)*se, z=6*onde(t,1,.1)*p+7*onde(t,10,.2)*se, m=-4+2*p+5*r-5*se, pd=34*p+45*se+8, pg=38*p+45*se+8, od=12*p+5*r, og=16*p-5*r)
    queue([-10,-20,0,30,64,96+10*onde(t,3)], [0,-6*onde(t,3),-14*onde(t,3,-.1),-24*onde(t,3,-.2)]); pattes({(1,0): (.12*p,-.25*p,0), (-1,0): (-.12*p,.25*p,0), (1,1): (.1,0,0), (-1,1): (-.1,0,0)}); tourner(K, z=3*r)
def froid(t):
    """6 s : lame détendue. Il pèse sur ses galets, queue à plat ; un dernier cran lâche et la paupière du gros œil se rouvre un instant"""
    c = math.exp(-((t-.42)/.025)**2)+.6*math.exp(-((t-.5)/.02)**2); h = .5+.5*onde(t)
    placer(C, dz=.02+.03*c, rx=-1.6+.3*h-1.*c, ry=3.4+.5*h, rz=1.5*c); tete(x=8+.8*h-5*c, y=13+1.5*h, z=17+2*h-4*c, m=-8+c, pd=66-34*bosse(t,.4,.6,.06), pg=74, od=46-22*c+2*h, og=56+3*h-6*c)
    queue([-30,-42,-24,-3,2,1,0,1+5*c], [0,4,14,30,42,50+8*c]); pattes({(1,0): (.75,-.7,0), (-1,0): (-.55,.7,0), (1,1): (.7,1.1,0), (-1,1): (-.6,-.4,0)}); tourner(K, z=38-9*c)
def recharge(t):
    """2 s bouclées : nez emboîté sur un arbre d'atelier à 120 tr/min, la clé tourne à l'envers, la queue se roule"""
    placer(C, dz=.5+.02*onde(t,8), dy=.06*onde(t,8), rx=-4, rz=1.*onde(t,4)); tete(x=-1+.6*onde(t,8), y=2.5*onde(t,4), m=-6, pd=48+6*onde(t,2), pg=56, od=-8+4*onde(t,8), og=-8-4*onde(t,8))
    e = 6*onde(t,8); queue([0,24,80,150,225,300+e,370+e], [0,4*onde(t),8,10]); pattes({(1,0): (-.3,-.7,.0), (-1,0): (.3,-.7,0), (1,1): (0,.4*max(0,onde(t,4)),.5*max(0,onde(t,4,.25))), (-1,1): (0,.4*max(0,-onde(t,4)),.5*max(0,-onde(t,4,.25)))}); tourner(K, z=-(t % 1.)*4*360)
def peur(t):
    """1,6 s bouclées : came de fuite déclenchée, queue raide, cornets couchés ; il s'écrase, volte à droite, volte à gauche, crochets qui dérapent"""
    v = .55*lisse01(.0,.07,t)*(1-lisse01(.42,.47,t))-.75*lisse01(.47,.53,t)*(1-lisse01(.93,.99,t)); tr = onde(t,26); ec = bosse(t,.4,.56,.05)
    placer(C, dz=.30+.05*tr-.16*ec, dy=.5+.25*tr*(1-ec), rx=2.5+1.2*ec, ry=-4*v, rz=13*v+.8*tr); tete(x=-5+9*ec+tr, y=-10*v, z=15*v, m=-3+2.5*tr, pd=2, pg=4, od=-34, og=-38)
    queue([-6,18,48,72,82,84+2*tr], [0,-6*v,-14*v,-20*v+3*tr]); g = lambda p: (1-ec)*max(0,onde(t,8,p)); h = lambda p: (1-ec)*onde(t,8,p+.25)
    pattes({(1,0): (.35,.45*h(0),.35*g(0)), (-1,1): (-.35,.55*h(0),.4*g(0)), (-1,0): (-.35,.45*h(.5),.35*g(.5)), (1,1): (.35,.55*h(.5),.4*g(.5))}); tourner(K, z=8*tr*.5+20*v)
cycle('peur', 1.6, peur)
cycle('repos', 5., repos); cycle('marche', 1.5, marche, avance=DEP); cycle('travail', 2., travail); cycle('froid', 6., froid); cycle('recharge', 2., recharge)

exporter(dict(titre='Rat de laiton', resume="Trieur de limaille à ressort : il boit aux arbres d'atelier et ne s'arrête qu'en se soulevant de ses galets.", espece='BES-MEN-RAT', metier='trier la limaille', fiche='docs/bestiaire/menuaille/rats-de-laiton.md'), taille=(0, 26, 0), tolerer=('Anneau', 'Bout', 'Texte', 'Poincons'))    # anneaux enfilés sur le tendon ; texte gravé à fleur
