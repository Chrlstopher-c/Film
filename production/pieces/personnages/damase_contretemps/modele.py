"""Damase Contretemps, qui tient l'horaire des colliers. Calorifugeur de serie V, 1,70 m, 130 kg.
Tonneau etroit emballe comme un tuyau ; genoux, mains et tete nus. Canne d'ecoute volee a un Vannier contre
l'oreille gauche ; oreille droite bouchee. Droite du corps = x < 0. Cotes en cm, avant vers -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim, base, meca
demarrer('damase_contretemps', 'creature', tol=.13)

# visserie allegee
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    tour('Vis', [(r*1.3, -r*.25), (0, r*1.35)], F, mat, 4)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.3), (r*.5, r*.6), (r, r*.8), (r*.6, r*1.5), (0, r*2.6)], repere(p, n), 'laiton', 6)
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); a = V3(axe).normalized(); F = repere(p-a*L/2, a); nn = 11 if r > 3 else 7
    tour('Moyeu', [(0, L*.1), (r*.86, L*.1), (r, L*.2), (r, L*.8), (r*.86, L*.9), (0, L*.9)], F, mat, nn)
    for s in (-1, 1):
        q = p+a*s*L*.4; G = repere(q, a*s); tour('Joue', [(r*.72, 0), (r*.62, L*.09), (r*.3, L*.11), (r*.26, L*.16), (0, L*.17)], G, BZ if mat != BZ else AC, nn)
        if r > 3:
            for k in range(4): e = G.to_3x3()@V3((math.cos(k*1.57+.4), math.sin(k*1.57+.4), 0)); vis(q+e*r*.56+a*s*L*.09, a*s, r*.11, AC)
    if gr and r > 3: graisseur(p+a*L*.57, a, r*.13)
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    tuyau('Gaine', pts, r*.95, mat, n=5)
    P = lissage([V3(q) for q in pts], 12)
    for i in (1, 6, 10):
        d = (P[i+1]-P[i-1]).normalized(); tour('Bague_gaine', [(r*.9, -r*.45), (r*1.28, -r*.2), (r*1.28, r*.2), (r*.9, r*.45)], repere(P[i], d), AC if i in (1, 10) else mat, 6)
def barre(nom, a, b, r, mat, bv=0, n=None):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, min(n or 8, 8))
meca.vis = vis; meca.graisseur = graisseur; meca.barre = barre
rg = np.random.default_rng(1705)
FN, FO, LT, LM, BZ, AC, AP, CU = 'fer_noir', 'fonte', 'laiton', 'laiton_mat', 'bronze', 'acier', 'acier_poli', 'cuivre'
LA, GR, TO, BI = 'beton', 'pierre', 'cendre', 'toile'      # gris de calorifuge : deux gris mats, des rustines sombres
ip = np.interp

# ================= AXES =================
bas = pivot('bassin', (0, 0, 80)); tr_ = pivot('tronc', (0, 1, 87), bas)
cou = pivot('cou', (0, -2, 144), tr_); tete = pivot('tete', (0, -3, 150), cou)
HD, KD, AD = V3((-11.5, 1, 79)), V3((-13.5, -6.5, 46)), V3((-14.5, 2, 12))
HG, KG, AG = V3((11.5, 1, 79)), V3((13.5, -6.5, 46)), V3((14.5, 2, 12))
SD, ED, WD = V3((-25.5, 1, 132)), V3((-33, 5, 103)), V3((-34.5, -5, 77))
SG, EG = V3((25.5, 1, 132)), None
# canne : disque contre l'oreille gauche, 1,5 m
P0 = V3((13.9, -4.5, 158)); CDIR = V3((.215, -.125, -.968)).normalized(); LC = 150.; DG = 71.
GP = P0+CDIR*DG; WG = GP+V3((5.2, 2.6, 4.4))
EG = cinematique2(SG, WG, 30.5, 28.5, (.7, .8, 0)); WG = EG+(WG-EG).normalized()*28.5
GOFF = WG-GP
epD, epG = pivot('epaule_D', SD, tr_), pivot('epaule_G', SG, tr_)
coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG)
pgD, pgG = pivot('poignet_D', WD, coD), pivot('poignet_G', WG, coG)
cuD, cuG = pivot('cuisse_D', HD, bas), pivot('cuisse_G', HG, bas)
tiD, tiG = pivot('tibia_D', KD, cuD), pivot('tibia_G', KG, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)
canne = pivot('canne', P0, tr_)

# ================= EMBALLAGE =================
def quad_mesh(nom, V, F, mat, lisse=55.):
    if F:
        u = sorted({i for f in F for i in f}); m = {a: k for k, a in enumerate(u)}
        return maillage(nom, np.array([V[i] for i in u]), [tuple(m[i] for i in f) for f in F], mat, lisse=lisse)
def brin(p, d, l, r, mat):
    p, d = V3(p), V3(d).normalized()
    if p.z+d.z*l < .4: return
    a = d.orthogonal().normalized(); b = d.cross(a)
    V = [p+a*r, p-a*r*.5+b*r*.87, p-a*r*.5-b*r*.87, p+d*l]
    maillage('Fibre', [list(v) for v in V], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], mat, lisse=20.)
class Manchon:
    """corps emballe : axe brise et sections elliptiques. st : [(t, rx, ry, dx, dy)] ; t de 0 (p) a 1 (q) ; X local = ax"""
    def __init__(c, p, q, st, ax=(1, 0, 0)):
        c.p, c.q = V3(p), V3(q); c.L = (c.q-c.p).length; c.w = (c.q-c.p)/c.L; c.u = V3(ax); c.u = (c.u-c.w*c.u.dot(c.w)).normalized(); c.v = c.w.cross(c.u); c.A = np.array(st, float)
        if c.v.y > 0: c.v = -c.v      # v regarde l'avant : angle 90 = face
    def f(c, t, i): return float(ip(t, c.A[:, 0], c.A[:, i]))
    def pt(c, a, t, h=0.):
        rx, ry = c.f(t, 1)+h, c.f(t, 2)+h; ca, sa = math.cos(a), math.sin(a); e = 2/2.35
        X = math.copysign(abs(ca)**e, ca)*rx+c.f(t, 3); Y = math.copysign(abs(sa)**e, sa)*ry+c.f(t, 4)
        return c.p+c.w*(t*c.L)+c.u*X+c.v*Y
    def n(c, a, t): return (c.pt(a, t, 1.)-c.pt(a, t, 0.)).normalized()
    def ame(c, mat, n=24, k=10, trou=None, h=-.2):
        V = [c.pt(2*math.pi*i/n, j/k, h) for j in range(k+1) for i in range(n)]; F = []
        for j in range(k):
            for i in range(n):
                if trou and trou((i+.5)*2*math.pi/n, (j+.5)/k, c.pt((i+.5)*2*math.pi/n, (j+.5)/k)): continue
                F.append((j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i))
        V += [c.pt(0, 0)*0+c.p, c.q]; a, b = len(V)-2, len(V)-1
        for i in range(n): F.append((a, (i+1) % n, i)); F.append((b, k*n+i, k*n+(i+1) % n))
        quad_mesh('Ame', V, F, mat)
    def bandes(c, w, mats, seg=26, trou=None, t0=0., t1=1., ep=1., sens=1, lambeaux=3, fibres=60):
        pas = w*.8; tours = max(1., (t1-t0)*c.L/pas); N = int(tours*seg)+1
        sec = [(-.55, -.25), (0, .8), (.56, .05)]        # section bombee : un boudin de fibre, pas une laniere
        V, mf = [], {}; col = mats[0]; reste = 0; ph = rg.uniform(0, 6.28); wob = rg.uniform(0, 6.28); prev = None; coupes = []
        for k in range(N+1):
            s = k/N; a = ph+sens*2*math.pi*tours*s; t = t0+(t1-t0)*s
            ww = w*(1+.08*math.sin(k*.37+wob)+rg.uniform(-.04, .04)); dz = .2*w*math.sin(k*.29+wob*2)+.1*w*math.sin(k*.83+wob)
            h = .22*math.sin(k*.53+wob)+rg.uniform(-.1, .1); ligne = []
            for j_, (o, r) in enumerate(sec):
                # bords dechiquetes et bourres de travers : de la fibre collee, pas un cerceau
                jo = rg.uniform(-.14, .14)*(j_ != 1); jr = rg.uniform(-.15, .4)*(j_ == 1)
                tt = min(t1+.02, max(t0-.02, t+((o+jo)*ww+dz)/c.L)); ligne.append(len(V)); V.append(c.pt(a, tt, r*ep+(h+jr)*(r > 0)))
            if prev:
                if reste <= 0:
                    col = mats[rg.integers(len(mats))]; reste = int(rg.uniform(.35, 1.3)*seg); coupes.append((a, t, col))
                reste -= 1
                mid = V[ligne[1]]
                if not (trou and trou(a % (2*math.pi), t, mid)):
                    for j in range(len(sec)-1):
                        f = (prev[j], ligne[j], ligne[j+1], prev[j+1]) if sens > 0 else (prev[j], prev[j+1], ligne[j+1], ligne[j])
                        mf.setdefault(col, []).append(f)
            prev = ligne
        for mat, F in mf.items(): quad_mesh('Bande_'+mat, V, F, mat, 80.)
        for i in rg.choice(len(coupes), min(lambeaux, len(coupes)), replace=False):
            a, t, col = coupes[i]
            if trou and trou(a % (2*math.pi), t, c.pt(a, t)): continue
            n = c.n(a, t); base_ = c.pt(a, t, 1.1); cote = n.cross(UZ).normalized(); L = rg.uniform(4, 8); W = rg.uniform(1.6, 2.8)
            pts = [base_, base_+n*1.2-UZ*L*.35, base_+n*1.0-UZ*L*.75+cote*rg.uniform(-1, 1), base_+n*1.9-UZ*L+cote*rg.uniform(-1.5, 1.5)]
            VV = []; FF = []
            for j, p in enumerate(pts): ww = W*(1-j*.2); VV += [p-cote*ww/2, p+cote*ww/2, p+cote*ww/2-n*.25, p-cote*ww/2-n*.25]
            for j in range(3):
                b = j*4
                for e in range(4): FF.append((b+e, b+(e+1) % 4, b+4+(e+1) % 4, b+4+e))
            FF.append((12, 13, 14, 15)); quad_mesh('Lambeau', VV, FF, col, 30.)
            for _ in range(3): brin(pts[3]+cote*rg.uniform(-1, 1)*W*.25, (rg.uniform(-.3, .3), rg.uniform(-.3, .3), -1), rg.uniform(1, 2.6), .13, col)
        for _ in range(int(fibres*.25)):
            a = rg.uniform(0, 6.28); t = rg.uniform(t0, t1); p = c.pt(a, t, -.45)
            if trou and trou(a, t, p): continue
            nn_ = c.n(a, t); tg = nn_.cross(c.w).normalized()*rg.uniform(-1, 1)+c.w*rg.uniform(-1, .6)
            d = tg.normalized()+nn_*rg.uniform(.35, .65)          # brins couches par la vapeur, qui se decollent du bout
            brin(p, d, rg.uniform(1.8, 3.8), rg.uniform(.11, .18), mats[rg.integers(len(mats))])
    def lien(c, t, mat=AC, rt=.28, h=1.15, a_noeud=None, n=20, trou=None):
        pts = [c.pt(a, t+.6*math.sin(a+t*9)/c.L, h) for a in np.linspace(0, 2*math.pi, n+1)]
        tuyau('Ligature', pts, rt, mat, lisse=False, n=4, bouts=False)
        a = a_noeud if a_noeud is not None else rg.uniform(.6, 2.5); p = c.pt(a, t+.6*math.sin(a+t*9)/c.L, h+.2); d = c.n(a, t)
        for k in (-1, 1): tuyau('Torsade', [p, p+d*1.1+c.u*k*.4, p+d*1.4+c.u*k*1.3-UZ*1.2], rt*.8, mat, lisse=False, n=4)
    def cercle(c, t, larg=3., mat='fer_blanc', h=1.35, a_vis=None, n=20):
        V = []; F = []
        for i in range(n+1):
            a = 2*math.pi*i/n
            for o, r in ((-.5, h-.6), (-.42, h+.1), (.42, h+.1), (.5, h-.6)): V.append(c.pt(a, t+o*larg/c.L, r))
        for i in range(n):
            for j in range(3): F.append((i*4+j, (i+1)*4+j, (i+1)*4+j+1, i*4+j+1))
        quad_mesh('Cerclage', V, F, mat, 40.)
        a = a_vis if a_vis is not None else math.pi/2+rg.uniform(-.6, .6); p = c.pt(a, t, h+.1); d = c.n(a, t)
        boite('Tendeur', p+d*.7, (2.6, 1.6, larg*.9), BZ, .3, None)
        barre('Vis_tendeur', p+d*1.4-c.u*2.2, p+d*1.4+c.u*2.2, .32, AC, .02, 6); vis(p+d*1.4+c.u*2.3, c.u, .5, AC)

# ================= TRONC =================
TRONC = Manchon((0, 0, 79), (0, 0, 146), [(0, 14, 12.5, 0, -1), (.1, 18.5, 16, 0, -1), (.3, 21.5, 19, 0, 0), (.52, 23.5, 21, 0, 0), (.72, 22.2, 18.8, 0, .3), (.86, 19.5, 16, 0, 0), (.95, 14, 12, 0, 1), (1, 9, 8.5, 0, 2)])
def baie(a, t, p): return p.y < -8 and -13.5 < p.x < 6.5 and 99.5 < p.z < 119.5
def dos(a, t, p): return p.y > 14 and -16 < p.x < 15 and 94 < p.z < 136
def trous(a, t, p): return baie(a, t, p) or dos(a, t, p)
def trous_b(a, t, p): return (p.y < -8 and -15 < p.x < 8 and 98 < p.z < 121) or dos(a, t, p)
with pris(tr_):
    TRONC.ame(TO, 17, 11, trous)
    TRONC.bandes(7.4, [GR, GR, LA, GR, GR, TO], 23, trous_b, .02, .99, 1.15, 1, lambeaux=4, fibres=50)
    TRONC.bandes(4.2, [GR, GR, LA, BI], 22, trous_b, .70, .93, 1.6, -1, lambeaux=3, fibres=30)
    TRONC.cercle(.07, 3.2, FN, 1.6, math.pi/2-.7)
    TRONC.cercle(.635, 2.6, 'fer_blanc', 1.9, math.pi/2+.55)
    for t, m in ((.245, AC), (.83, CU)): TRONC.lien(t, m, .3, 2.0, trou=None)
    # piece de tole au flanc droit, rivetee, de travers
    V = []; F = []; na, nz = 8, 6
    for j in range(nz+1):
        for i in range(na+1):
            a = math.radians(4+i*7); t = .27+j*.046+i*.008; V.append(TRONC.pt(math.pi-a+math.radians(18), t, 2.05+.25*(i in (0, na) or j in (0, nz))*-1))
    for j in range(nz):
        for i in range(na): q = j*(na+1)+i; F.append((q, q+na+1, q+na+2, q+1))
    quad_mesh('Rapiece_flanc', V, F, 'tole_rouillee', 45.)
    for k in [i for i in range(na+1)]+[j*(na+1) for j in range(1, nz)]+[j*(na+1)+na for j in range(1, nz)]+[nz*(na+1)+i for i in range(na+1)]:
        if k % 2 == 0: vis(V[k], (V[k]-V3((0, 0, V[k].z))).normalized(), .45, BZ)
    # les trois points a la craie de soufre, en triangle
    for a, z in ((math.radians(55), 129.8), (math.radians(68), 129.4), (math.radians(61.5), 133.8)):
        t = (z-79)/67
        def cr(x, y): return TRONC.pt(a+x/21., t+y/67., 1.55)        # trait a plat sur la laine, sans arete : la craie ne s'use pas en metal
        V_ = []
        for i, (x, y) in enumerate(((-1.5, -.7), (-.2, -1.6), (-1.2, .3), (1.0, -1.3), (-.6, 1.3), (1.5, -.2), (.3, 1.6), (1.3, .9))):
            V_ += [cr(x, y-.34), cr(x+.12, y+.34)]
        maillage('Craie_point', [list(v) for v in V_], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(7)], 'verre_ambre', lisse=30.)

# ---- baie ventrale : cuve, multiplicateur, pompe
def rrect(w, h, r, x=0., y=0.): return rectangle(w, h, r, x, y)
with pris(tr_):
    BM = base3((-3.5, -20.6, 109.5), UX, -UY)
    plaque('Cadre_baie', [rrect(21.5, 21.5, 6.), rrect(17.5, 17.5, 4.6)], 1.6, BM, BZ, .35)
    plaque('Cadre_joint', [rrect(23.4, 23.4, 6.8), rrect(20.8, 20.8, 5.7)], .7, BM@Matrix.Translation((0, 0, -1.1)), FN, .15)
    for x_, y_ in ((-9.7, -5), (-9.7, 5), (9.7, -5), (9.7, 5), (-5, 9.7), (5, 9.7), (-5, -9.7), (5, -9.7)): vis(BM@V3((x_, y_, .95)), -UY, .55, AC)
    V = [(-13, -20, 99), (6, -20, 99), (6, -20, 120), (-13, -20, 120), (-13, -10, 99), (6, -10, 99), (6, -10, 120), (-13, -10, 120)]
    maillage('Caisson', V, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], FN, lisse=20.)
    # cuve de cuivre
    tour('Cuve', arrondir([(0, -10), (3.6, -9.6), (4.4, -8), (4.4, 8), (3.6, 9.6), (0, 10)], .6), Matrix.Translation((-10, -12.4, 109.5)), CU, 20)
    for z in (103, 109, 116): tour('Frette_cuve', [(4.4, -.5), (4.8, -.4), (4.8, .4), (4.4, .5)], Matrix.Translation((-10, -12.4, z)), BZ, 20)
    # train : 14/36 et 14/32, roue qui mene la pompe
    W0 = repere((-4.2, -16.6, 113.6), -UY); axes, w_ = train('Mult', W0, [(.2, 14, 24, math.radians(-25)), (.2, 14, 24, math.radians(-115))], 1.1, ep=.9, pas_z=1.3)
    for a in axes: barre('Palier', a.translation+UY*1.5, V3((a.translation.x, -9.5, a.translation.z)), 1.1, BZ, .1, 8); barre('Arbre_mult', a.translation+UY*2, a.translation-UY*2.8, .55, AP); tour('Chapeau', [(1.1, 0), (.9, .9), (0, 1)], repere(a.translation-UY*2.6, -UY), LT, 8)
    for x_ in (2.6,):
        tour('Cylindre_pompe', arrondir([(0, 0), (2.4, 0), (2.4, 1), (2., 1.3), (2., 7.4), (2.4, 7.7), (2.4, 9), (1, 9.2), (0, 9.2)], .12), Matrix.Translation((x_, -15.6, 100.4)), LT, 16)
        tg = barre('Tige_pompe', (x_, -15.6, 109), (x_, -15.6, 114), .6, AP, .05, 8); piston(tg, 2.4, 1.1)
        boite('Sommier_pompe', (x_, -13, 100.6), (5, 8, 1.8), FO, .4)
    barre('Manivelle', (2.6, -16.6, 115.6), (1.0, -17.4, 116.4), .5, AC, .05, 6)
    conduite([(-10, -15.6, 101), (-6, -17.5, 101.4), (0, -16.5, 101.6), (2.6, -16.4, 101)], .7, CU)
    conduite([(-10, -13, 119), (-10, -14, 121.5), (-5, -13, 121.5)], .6, CU)
    for i, x_ in ((0, -11.6), (3, 3.4), (4, 5.6)): barre('Barreau', (x_, -20.7, 100), (x_+(.5 if i == 3 else 0), -20.7-(.6 if i == 3 else 0), 119), .34, FN, .02, 6)
    lampe((-3.5, -19.8, 112), 14., (1., .55, .2), 1.6, groupe='atelier')
    boite('Lueur_cuve', (-4, -10.3, 101.6), (13, .6, 2.2), 'braise', .1)
    # manometre et soupape de la cuve, sur la poitrine droite
    GM = repere((-10.5, -20.4, 126.5), (-.3, -1, .12)); cadran(GM, 3.6, 16, 13, 9, divisions=20, animer=(.03, 1.7))
    tour('Embase_mano', arrondir([(0, -3), (4.5, -2.6), (4.5, .4), (3.9, .6), (0, .6)], .1), GM, LT, 20); couronne_vis(GM, 4.2, 6, .3, .6)
    conduite([(-10.5, -19, 124), (-11, -18.5, 121), (-10, -15, 119.5)], .55, CU)
    # plaque de serie, limee
    plaque_id(TRONC.pt(math.radians(112), .66, 2.9), TRONC.n(math.radians(112), .66), [('SERIE V', 1.2), ('N° LIME', .7)], 9, 4, LM)
    # prise d'injection, flanc droit bas
    q = V3((-19.5, -6, 97)); d = V3((-1, -.45, .1)).normalized()
    tour('Prise_vapeur', arrondir([(0, -3), (3, -3), (3, 1.4), (2.2, 2), (2.2, 3.6), (1.3, 4), (0, 4)], .2), repere(q, d), LT, 18); couronne_vis(repere(q, d), 2.6, 6, .3, 1.5)
    tour('Bouchon_prise', arrondir([(0, 0), (1.5, 0), (1.7, .9), (0, 1.1)], .1), repere(q+d*4, d), FN, 6)
    tuyau('Chainette', [q+d*4.8, q+d*5-UZ*3, q+d*1.5-UZ*4.5, q+d*.5-UZ*2.6], .18, AC, n=4)
    # echappement : col de cygne derriere l'epaule droite
    conduite([(-14, 12, 134), (-19, 17, 142), (-19.5, 19, 152), (-22.5, 21, 154)], 2.1, 'tole')
    bride((-19.2, 18, 147), (0, .15, 1), 2.2, BZ, 6)
    tour('Pavillon_ech', arrondir([(2.1, -.6), (3.4, 2.4), (2.9, 2.6), (1.8, .2)], .15), repere((-22.3, 20.9, 154), (-.8, .4, .4)), FN, 16)
    vapeur((-24.6, 22, 155.6), (-.6, .3, .8), .45, .07, .6, 'vapeur', .7)

# ---- ceinture et outils
with pris(bas):
    BAS = Manchon((0, 0, 68), (0, 0, 87), [(0, 9, 9, 0, 0), (.35, 15.5, 12.5, 0, 0), (.75, 17.5, 15, 0, -.5), (1, 16.5, 14.5, 0, -.8)])
    BAS.ame(BI, 18, 6); BAS.bandes(6.0, [GR, TO, GR, LA], 17, None, .12, .93, .9, -1, lambeaux=3, fibres=30)
    BAS.cercle(.9, 4.4, BI, 2.2, math.pi/2)
    for k in range(12):
        a = k*math.pi/6+.2; vis(BAS.pt(a, .9, 2.4), BAS.n(a, .9), .5, BZ)
    # cartouche de craie de soufre, devant a droite
    a = math.radians(128); c = BAS.pt(a, .62, 3.6); n = BAS.n(a, .62)
    tour('Cartouche_craie', arrondir([(0, -6), (2.4, -5.6), (2.4, 2.8), (2.7, 3), (2.7, 3.8), (2.0, 3.8), (2.0, 3.2), (0, 3.2)], .2), Matrix.Translation(c), LT, 18)
    for z in (-3.6, 0): tour('Bague_craie', [(2.4, -.3), (2.65, -.2), (2.65, .2), (2.4, .3)], Matrix.Translation(c+UZ*z), BZ, 18)
    for dx, dy, h in ((-.8, .1, 8.4), (.6, -.5, 7.), (.4, .8, 6.2)): barre('Craie', c+V3((dx, dy, 2)), c+V3((dx*1.25, dy*1.25, h)), .68, 'verre_ambre', .15, 8)
    barre('Attache_craie', c+UZ*1-n*2, c+UZ*3.4-n*3.6, .7, BI, .1, 6)
    # mousqueton sans rien au bout
    a = math.radians(64); p = BAS.pt(a, .86, 3.0); n = BAS.n(a, .86)
    tuyau('Mousqueton', [p+V3((0, 0, .6)), p+V3((1.4, 0, -.6)), p+V3((1.5, -.3, -4)), p+V3((0, -.4, -5.4)), p+V3((-1.4, -.3, -4)), p+V3((-1.3, 0, -.8)), p+V3((0, 0, .6))], .42, AP, lisse=False, n=6)
    barre('Passant', p+V3((0, 0, .4))-n*1.8, p+V3((0, 0, .4))+n*.2, .6, BZ, .05, 6)
    # couteau a calorifuge dans sa gaine, et cle carree
    a = math.radians(32); p = BAS.pt(a, .7, 3.3)
    plaque('Gaine_couteau', [[(-1.6, 1), (1.6, 1), (1.1, -11), (-.2, -13)]], 1.3, base3(p, (1, .35, 0), (.6, -1, 0)), FN, .3)
    barre('Manche_couteau', p+UZ*.6, p+V3((.3, -.2, 7)), .9, BZ, .15, 8)
    for k in range(3): tour('Frette_couteau', [(.95, -.25), (1.15, 0), (.95, .25)], repere(p+V3((.08*k, -.05*k, 2+k*1.5)), (.04, -.03, 1)), AC, 8)
    barre('Lien_couteau', p-UZ*1, BAS.pt(a, .86, 1.8), .5, BI, .05, 6)
    # rouleau de fil a ligaturer, a gauche derriere
    a = math.radians(-12); p = BAS.pt(a, .45, 4.0)
    for k in range(3):
        F = repere(p+V3((k*.34, 0, 0)), (1, 0, 0))
        tuyau('Spire', [F@V3((4.6*math.cos(u)+rg.uniform(-.2, .2), (4.6-.1*k)*math.sin(u), rg.uniform(-.2, .2))) for u in np.linspace(0, 6.283, 14)], .27, CU if k % 2 else AC, lisse=False, n=4, bouts=False)
    barre('Crochet_fil', p+UZ*4.5, BAS.pt(a, .9, 1.6), .55, AC, .05, 6)
    # purge
    tour('Purge', arrondir([(0, -2), (1.6, -1.8), (1.8, 0), (1, 1.2), (0, 1.2)], .2), Matrix.Translation((-7, -15.5, 71)), CU, 12)
    volant((-7, -17.6, 71.4), -UY, 1.5, 'peinture_rouge', 4); barre('Tige_purge', (-7, -14, 71.4), (-7, -17.6, 71.4), .35, AP, .02, 6)
    vapeur((-7, -15.5, 68.6), (0, -.2, -1), .2, .03, .4, 'goutte', .5)
    barre('Axe_hanches', (-15, 1, 79), (15, 1, 79), 3.4, FO, .2, 14)

# ================= BATTERIE DORSALE =================
with pris(tr_):
    BY = 26.; cx0, cz0 = -.5, 115.
    boite('Fond_batterie', (cx0, 19.4, cz0), (32, 3, 42), FN, .5)
    for s, m in ((-1, 'tole_rouillee'), (1, 'tole')):
        boite('Joue_batterie', (cx0+s*16, 24.4, cz0), (1.2, 11, 43), m, .25)
        for z in np.arange(97, 135, 6.3): vis((cx0+s*16.7, 21.5, z), (s, 0, 0), .45, BZ); vis((cx0+s*16.7, 27.6, z+1.5), (s, 0, 0), .45, AC)
    for z, m in ((93.4, FO), (136.6, 'tole')):
        boite('Traverse_batterie', (cx0, 24.4, z), (33.4, 11.5, 1.6), m, .3)
    plaque('Capot_batterie', [[(-17, 0), (17, 0), (14.5, 4.6), (-12, 5.4)]], 12.5, base3((cx0, 24.4, 137), UX, -UY), 'tole', .6)
    for x_ in (-11, -3, 5, 12): vis((cx0+x_, 24.4-2, 142.0), UZ, .5, BZ)
    vides = {(0, 4), (3, 1), (3, 0)}; bornes = []
    for j in range(5):
        boite('Tablette', (cx0, 25, 95+j*8.2), (31, 10, .7), BZ, .15)
        for i in range(4):
            x = cx0-11.4+i*7.6; z = 99.2+j*8.2
            if (i, j) in vides:
                plaque('Obturateur', [rrect(6.8, 7.0, .8)], .6, base3((x, 29.6, z), (1, 0, .06*(i-1.5)), UY), 'tole_rouillee' if j else 'zinc', .12)
                for sx in (-1, 1):
                    for sz in (-1, 1): vis((x+sx*2.4, 30.0, z+sz*2.5), UY, .4, AC)
                continue
            m = BI if (i+j*3) % 5 else 'tole'
            boite('Element', (x, 24.8, z-.1), (6.6, 9, 6.9), m, .7)
            boite('Etiquette_el', (x+rg.uniform(-.3, .3), 29.35, z-1.3), (4.4, .3, 1.8), LM if (i+j) % 3 else 'email_blanc', .08)
            for sx, mm in ((-1.7, CU), (1.7, BZ)):
                tour('Borne', [(1.0, -.3), (.6, .5), (.5, 1.6), (0, 1.6)], repere((x+sx, 29.2, z+1.7), UY), mm, 6)
            bornes.append((j, i, x, z))
    prev = None
    for j in range(5):
        L = [b for b in bornes if b[0] == j]; L = L[::-1] if j % 2 else L
        for k, (_, i, x, z) in enumerate(L):
            if prev is not None: tuyau('Barrette', [V3((prev[0]+1.7, 30.3, prev[1]+1.7)), V3(((prev[0]+x)/2, 31.0, (prev[1]+z)/2+2.4)), V3((x-1.7, 30.3, z+1.7))], .34, CU, lisse=False, n=5)
            prev = (x, z)
    for z in (103.4, 127.6): barre('Sangle_batterie', (cx0-17, 31.4, z), (cx0+17, 31.4, z+1.2), .7, FN, .1, 6)
    for x_ in (-17.4, 16.4):
        for z in (103.4, 128): barre('Retour_sangle', (x_, 31.4, z), (x_, 22, z), .7, FN, .1, 6); vis((x_, 31.6, z), UY, .7, BZ)
    plaque_id((cx0+.5, 30.9, 138.3), UY, [('17 EL.', 1.1), ('PROP. FONDERIE', .8)], 15, 3.2, LM)
    boite('Cale_plaque', (cx0+.5, 29.5, 138.3), (15.5, 2.8, 3.4), FN, .2)
    flexible([(12, 29, 134), (15, 22, 143), (10, 11, 145), (4, 4, 147)], .9, FN)
    flexible([(-13, 29, 96), (-18, 24, 92), (-18, 14, 90), (-13, 9, 86)], 1.0, BI)
    tuyau('Cable_oeil', [V3((-2, 27, 137)), V3((-3, 18, 148)), V3((-4, 8, 148)), V3((-4, 3, 150))], .45, CU, n=5)

# ---- compteur d'horaire : moteur sur la batterie, pignon 12, roue 30, came a quatre longs deux brefs, marteau sur la coquille
with pris(tr_):
    CH = V3((-24.5, 10.5, 153.5)); TOURS = 1/4.6
    Mh = repere(CH, -UY)
    Mp_, php_ = engrener(Mh, .8, 22, 12, math.radians(-35))
    roue_h = roue('Roue_horaire', .8, 22, 1.3, Mh, LT, tours=TOURS, trou=1.3, bras=5)
    roue('Pignon_horaire', .8, 12, 1.6, Mp_@Matrix.Rotation(php_, 4, 'Z'), AC, tours=-TOURS*22/12, trou=.6)
    cp = Mp_.translation.copy()
    # came : quatre bossages longs, deux brefs
    prof = []
    for k in range(72):
        d_ = k*5; r_ = 3.6
        if any(a0 <= d_ < a0+35 for a0 in (20, 75, 130, 185)) or any(a0 <= d_ < a0+15 for a0 in (265, 305)): r_ = 5.0
        prof.append((r_*math.cos(math.radians(d_)), r_*math.sin(math.radians(d_))))
    came = plaque('Came_horaire', [prof], 1.3, Mh@Matrix.Translation((0, 0, 1.9)), BZ, .15); anim.rotor(came, TOURS)
    barre('Arbre_horaire', CH+UY*3.6, CH-UY*3.4, .9, AP, .1, 8); tour('Chapeau_horaire', arrondir([(1.7, 0), (1.4, 1.1), (0, 1.3)], .1), repere(CH-UY*3.1, -UY), LT, 8)
    barre('Arbre_pignon_h', cp+UY*3.6, cp-UY*1.6, .5, AP, .05, 6); vis(cp-UY*1.6, -UY, .7, BZ)
    # platine ajouree en deux flasques : l'arriere porte les paliers
    for q in (cp, CH): tour('Palier_horaire', [(2.1, 0), (2.1, 1.8), (0, 1.8)], repere(q+UY*2.2, UY), FN, 10)
    barre('Platine', CH+UY*3.4, cp+UY*3.4, 1.4, FN, .2, 8)
    tour('Moteur_horaire', arrondir([(0, 0), (3.0, 0), (3.2, .6), (3.2, 5.4), (2.0, 6), (0, 6)], .25), repere(cp+UY*3.6, UY), FO, 14)
    for k in range(3): tour('Ailette_moteur', [(3.1, -.25), (3.9, -.15), (3.9, .15), (3.1, .25)], repere(cp+UY*(5+k*1.3), UY), BZ, 14)
    graisseur(CH+V3((0, 3.6, 1.6)), UZ, .8)
    barre('Potence_horaire', (-15.5, 24, 134), (-22, 18, 141), 1.3, FO, .2, 8); barre('Potence_horaire_2', (-22, 18, 141), CH+UY*3.8+V3((0, 0, -1)), 1.3, FO, .2, 8)
    flexible([cp+UY*9, V3((-14, 27, 160)), V3((-9, 28, 147)), V3((-8, 26, 141))], .5, BI)
    tour('Borne_horaire', [(.9, -.6), (.9, 1.4), (0, 1.4)], repere(cp+UY*9.2, UY), CU, 8)
    barre('Palier_levier', (-30, 10, 144), CH+V3((0, 3.4, -1)), .8, FO, .1, 6)
# levier suiveur : galet sur la came, tete de marteau au-dessus de la coquille
levier = pivot('levier_horaire', (-30, 8.6, 145.5), tr_)
with pris(levier):
    barre('Axe_levier', (-30, 7.4, 145.5), (-30, 10.6, 145.5), .9, AP, .1, 8)
    barre('Bras_suiveur', (-30, 8.6, 145.5), (-28.2, 8.6, 152.4), .75, AC, .1, 6)
    tour('Galet', [(1.3, -.7), (1.3, .7), (0, .7)], repere((-28.2, 8.6, 152.4), -UY), LT, 8)
    barre('Manche_marteau', (-30, 8.6, 145.5), (-35.6, 4, 147.5), .55, AC, .1, 6)
    boite('Tete_marteau', (-35.8, 4, 146.6), (2.4, 2.4, 4), BZ, .5)

# ================= COU ET TETE =================
with pris(cou):
    for k in range(4): tour('Soufflet_cou', arrondir([(3, -1), (6.6-.25*k, -.5), (6.6-.25*k, .4), (3, 1)], .15), repere((0, -1.6-k*.35, 144.6+k*1.9), (0, -.2, 1)), FN if k % 2 else BZ, 16)
    barre('Col', (0, -1, 141), (0, -3.5, 153), 3.0, FO, .2, 10)
    for s in (-1, 1): flexible([(s*6, 0, 142), (s*8, -3.5, 146.5), (s*5.5, -6, 151)], .55, FN)
HC = V3((0, -4, 159.5))
with pris(tete):
    # calotte : un coude de fonte, couture rivetee et couvercle de piquage
    tour('Crane', arrondir([(0, -8.6), (7, -8.6), (9.6, -6), (10.4, -1), (10.2, 3), (8.6, 7), (5.4, 9.4), (0, 10.2)], 1.4), Matrix.Translation(HC), FO, 26)
    tour('Cerclage_crane', [(10.3, -1), (10.9, -.7), (10.9, .7), (10.2, 1)], Matrix.Translation(HC+UZ*3.2), BZ, 30)
    for a in np.radians(np.arange(10, 360, 30)): vis(HC+V3((10.9*math.cos(a), 10.9*math.sin(a), 3.2)), (math.cos(a), math.sin(a), 0), .42, AC)
    tuyau('Couture_crane', [HC+V3((-.6, 10.35*math.sin(u), 10.35*math.cos(u)*.99)) for u in np.linspace(-1.0, 1.55, 10)], .55, BZ, n=5)
    F = repere(HC+V3((-3.6, 1.5, 8.8)), (-.4, .15, 1)); tour('Couvercle_piquage', arrondir([(0, -.6), (3.2, -.6), (3.2, .8), (2.4, 1.2), (0, 1.3)], .15), F, LM, 18); couronne_vis(F, 2.5, 5, .4, 1.2); barre('Carre_couvercle', F@V3((0, 0, 1.2)), F@V3((0, 0, 2.4)), .8, AC, .1, 4)
    # masque : plaque de face etroite, menton en coin
    FM = base3((0, -13.6, 158.3), UX, -UY)
    boite('Arriere_face', (0, -11.6, 158), (13.6, 4, 13), FN, 1.2)
    plaque('Plaque_face', [[(-7.6, 6), (7.6, 6), (7.9, 0), (4.6, -6.8), (-4.6, -6.8), (-7.9, 0)]], 1.2, FM, LM, .35)
    plaque('Sourcil', [[(-9, -.6), (-.6, .4), (8.8, -.2), (8.2, 2.3), (-.6, 3.0), (-9.4, 1.6)]], 3.6, base3((0, -14.2, 162.6), UX, -UY), FO, .5)
    for x_ in (-7, -3, 2.6, 6.6): vis((x_, -16.1, 163.8), -UY, .42, AC)
    # deux yeux inegaux : la lentille de droite est la grande, la gauche une loupe etroite rapportee
    for s, r, z_, m in ((-1, 2.55, 159.5, BZ), (1, 1.95, 159.9, LT)):
        c = V3((s*3.6, -14.2, z_)); F = repere(c, -UY)
        tour('Orbite', arrondir([(r*1.35, -.4), (r*1.45, .9), (r*1.15, 1.7), (r*.98, 1.5), (r*.95, .4)], .15), F, m, 18)
        tour('Fond_oeil', [(r, -.2), (r*.9, .12), (0, .15)], F, 'trou', 14)
        tour('Lentille', [(r*.98, .45), (r*.7, 1.0), (r*.35, 1.25), (0, 1.3)], F, 'verre_ambre', 18)
        tour('Iris', [(r*.3, .9), (r*.26, 1.32), (0, 1.42)], F, 'lampe', 14); tour('Cercle_iris', [(r*.56, .95), (r*.5, 1.34), (r*.42, 1.15)], F, BZ, 14)
        couronne_vis(F, r*1.3, 4, .24, 1.2)
    # arete de nez : clavette d'acier
    plaque('Arete', [[(-.8, 3.6), (.8, 3.6), (1.5, -2.6), (0, -3.6), (-1.5, -2.6)]], 1.5, base3((0, -14.6, 156.6), UX, -UY), AC, .35); vis((0, -15.5, 154.6), -UY, .4, BZ)
    # balafres du burin et joue rapportee
    plaque('Joue_rapportee', [[(-2.4, 2), (2.2, 2.4), (2.6, -1), (-.6, -3)]], .5, base3((4.9, -14.35, 155.6), UX, -UY), 'tole_rouillee', .12)
    for x_, z_ in ((3.3, 156.8), (6.7, 156.9), (6.6, 154.6), (4.4, 153.4)): vis((x_, -14.6, z_), -UY, .32, AC)
    for k in range(3): barre('Balafre', (-6.6+k*.8, -14.25, 156.4-k*.3), (-5.2+k*.8, -14.25, 153.9-k*.3), .14, FN, .02, 4)
    ancre('regard', (0, -16, 159.7), -UY)
    lampe((0, -18, 159.6), 5., (1., .6, .2), 1.0, groupe='atelier')
    # oreille gauche : pavillon de laiton, la ou vient le disque de la canne
    FE = repere((9.6, -4.5, 158), UX)
    tour('Conque', arrondir([(0, -.4), (3.2, -.4), (3.0, .8), (4.6, 2.4), (5.0, 3.2), (4.3, 3.3), (2.4, 1.6), (0, 1.2)], .15), FE, LT, 22); tour('Conduit', [(1.2, 1.1), (1.1, 1.5), (0, 1.5)], FE, 'trou', 10)
    couronne_vis(FE, 3.7, 5, .3, .5)
    # oreille droite : bouchee ; calotte boulonnee, meche de laine, tartre des jets
    FB = repere((-10, -4.5, 158), -UX)
    tour('Bouche_oreille', arrondir([(0, -.6), (4.6, -.6), (4.8, .6), (3.6, 1.4), (1.6, 2.2), (0, 2.3)], .2), FB, 'tole_rouillee', 20); couronne_vis(FB, 3.8, 6, .42, 1.2)
    boite('Barre_bouchon', (-12.6, -4.5, 158), (1., 9.6, 1.7), FN, .3, None); [vis((-13.1, -4.5+s*3.9, 158), -UX, .55, AC) for s in (-1, 1)]
    for _ in range(14):
        a = rg.uniform(0, 6.28); p = FB@V3((3.9*math.cos(a), 3.9*math.sin(a), .9)); brin(p, (-.7, math.cos(a)*.6+rg.uniform(-.3, .3), -.4+rg.uniform(-.5, .5)), rg.uniform(1, 2.4), .2, LA)
    for y_, z_, l in ((-6.4, 154.6, 3.4), (-4.6, 153.6, 5.2), (-2.8, 154.2, 2.4)):
        tuyau('Tartre', [V3((-11.1, y_, z_+1)), V3((-10.7, y_, z_-l*.5)), V3((-10.0, y_, z_-l))], .5, 'porcelaine', lisse=False, rayons=[1, .65, .25], n=5)
    # nuque : poincon de cite gratte au burin
    plaque('Plaque_nuque', [rrect(8.6, 6, 1.2)], 1.2, base3((0, 6.1, 156), -UX, UY), LM, .25)
    tour('Poincon', [(2.3, -.1), (2.3, .25), (1.8, .25), (1.6, -.1)], repere((0, 6.75, 156), UY), BZ, 16)
    for k in range(9):
        x_ = rg.uniform(-2.4, 2.4); z_ = 156+rg.uniform(-1.6, 1.6); a = rg.uniform(.4, 1.1)
        barre('Grattage', (x_-math.cos(a)*1.7, 7.05, z_-math.sin(a)*1.7), (x_+math.cos(a)*1.7, 7.05, z_+math.sin(a)*1.7), .17, AP if k % 2 else FN, .02, 4)
    for x_ in (-3.6, 3.6): vis((x_, 6.8, 156), UY, .4, AC)
    # machoire : deux chapes qui portent le soufflet de voix
    for s in (-1, 1): boite('Chape_voix', (s*5.4, -11.5, 151.6), (1.4, 3.6, 3.6), BZ, .3); vis((s*6.2, -11.5, 151.6), (s, 0, 0), .5, AC)
# soufflet de voix, perce et rapiece
souf = pivot('voix', (0, -11.5, 151.6), tete)
with pris(tete):
    boite('Table_voix', (0, -10.4, 151.4), (9.6, 1.4, 5), FO, .3)
with pris(souf):
    for k in range(4):
        y_ = -11.6-k*1.25
        boite('Pli_voix', (0, y_, 151.4), (9.0-(k % 2)*1.8, .7, 4.6-(k % 2)*1.2), BI, .2); boite('Lame_voix', (0, y_-.62, 151.4), (7.8, .5, 3.6), FN, .12)
    boite('Table_bouche', (0, -16.45, 151.4), (9.4, 1.0, 5.0), LT, .3)
    for i in range(5): boite('Ouie_voix', (-2.8+i*1.4, -16.95, 151.4), (.6, .4, 3.2), 'trou', .1)
    for x_ in (-4, 4):
        for z_ in (149.6, 153.2): vis((x_, -17.0, z_), -UY, .36, AC)
    boite('Piece_voix', (4.45, -13.4, 150.8), (.5, 2.6, 2.6), 'tole_rouillee', .12, None)
    vapeur((-4.8, -13, 151), (-1, -.4, .1), .18, .02, .5, 'vapeur', .45)
# volets des yeux
pauD, pauG = pivot('paupiere_D', (-3.6, -15.6, 162.3), tete), pivot('paupiere_G', (3.6, -15.6, 162.3), tete)
for pv, s, w in ((pauD, -1, 6.6), (pauG, 1, 5.2)):
    with pris(pv):
        boite('Volet', (s*3.6, -16.35, 161.6), (w, .6, 1.6), FN, .2); barre('Axe_volet', (s*3.6-w/2-.4, -16.0, 162.4), (s*3.6+w/2+.4, -16.0, 162.4), .35, AP, .02, 6)

# ================= BRAS =================
def emballe_membre(p, q, st, mats, w=5.2, liens=(), cerc=(), fib=12, lamb=1, sens=1, seg=22):
    m = Manchon(p, q, st); m.ame(TO, 10, 3); m.bandes(w, mats, int(seg*.74), None, .03, .97, .9, sens, lambeaux=lamb, fibres=fib)
    for t in liens: m.lien(t, AC if rg.random() < .6 else CU, .25, 1.05, n=9)
    for t in cerc: m.cercle(t, 2.2, 'fer_blanc', 1.45, n=20)
    return m
def bras(s, ep_, co, S, E, W, sens):
    u = (E-S).normalized(); f = (W-E).normalized(); ax = u.cross(f).normalized(); ax = ax if ax.x > 0 else -ax
    with pris(ep_):
        emballe_membre(S+u*1.5, E-u*4.5, [(0, 7.6, 7.6, 0, 0), (.35, 7.8, 8, 0, 0), (1, 6, 6, 0, 0)], [GR, LA, GR], 5.4, (.55,), (), 30, 1, sens)
        tour('Rotule_epaule', arrondir([(0, -6.4), (4.4, -5.6), (6.4, -2.6), (6.8, 0), (6.4, 2.6), (4.4, 5.6), (0, 6.4)], 1.), Matrix.Translation(S), GR, 12)
        for k in range(3):
            F = repere(S+u*(1.5*k-1), u, k); tuyau('Tour_epaule', [F@V3((6.9*math.cos(a), 6.9*math.sin(a), 1.2*math.sin(a+k))) for a in np.linspace(0, 6.283, 11)], .85, (TO, LA, BI)[k], lisse=False, n=5, bouts=False)
        tourillon(E, ax, 4.8, 13, FO, n=8, gr=True)
        flexible([S+V3((s*-3, 6, -6)), S+V3((s*1, 11, -14)), E+V3((s*1, 7, 7)), E+V3((s*0, 6, 0))], .7, BI)
    with pris(co):
        tour('Manchette_coude', arrondir([(0, -5.2), (4.6, -4.6), (5.6, 0), (4.6, 4.6), (0, 5.2)], 1.), repere(E, f), TO, 18)
        emballe_membre(E+f*3.5, W-f*4, [(0, 6.4, 6.4, 0, 0), (.3, 7.2, 7.2, 0, 0), (1, 4.6, 4.6, 0, 0)], [GR, GR, LA, TO], 4.6, (.8,), (.94,), 30, 1, -sens)
        tour('Bride_poignet', arrondir([(0, -2.2), (4.4, -2.2), (4.9, -1.4), (4.9, .2), (3.6, 1), (0, 1)], .2), repere(W-f*2.6, f), BZ, 20); couronne_vis(repere(W-f*2.6, f), 4.1, 7, .34, .9)
        barre('Poignet_arbre', W-f*3, W, 2.2, AC, .2, 10)
    return u, f, ax
uD, fD, axD = bras(-1, epD, coD, SD, ED, WD, 1)
uG, fG, axG = bras(1, epG, coG, SG, EG, WG, -1)
# coquille de calorifuge sanglee sur l'epaule droite : une demi-conduite recuperee
with pris(epD):
    C = SD+V3((-1.2, 0, 2.2)); na, nl = 12, 6; V = []; F = []; ax_ = V3((-.55, 0, -.83)).normalized(); e1 = V3((0, 1, 0)); e2 = ax_.cross(e1).normalized()
    e2 = e2 if e2.z > 0 else -e2
    def pc(i, j, r):
        a = math.radians(-100+200*i/na); t = -7+17*j/nl; rr = r*(1-.02*(j-2)**2*.5)
        return C+ax_*t+e2*(rr*math.cos(a))+e1*(rr*math.sin(a))
    for r in (10.4, 9.3):
        for j in range(nl+1):
            for i in range(na+1): V.append(pc(i, j, r))
    k = (na+1)*(nl+1); idx = lambda i, j, o=0: o+j*(na+1)+i
    for j in range(nl):
        for i in range(na): F.append((idx(i, j), idx(i, j+1), idx(i+1, j+1), idx(i+1, j))); F.append((idx(i, j, k), idx(i+1, j, k), idx(i+1, j+1, k), idx(i, j+1, k)))
    bord = [(i, 0) for i in range(na+1)]+[(na, j) for j in range(1, nl+1)]+[(i, nl) for i in range(na-1, -1, -1)]+[(0, j) for j in range(nl-1, 0, -1)]
    for a_, b_ in zip(bord, bord[1:]+bord[:1]): F.append((idx(*a_), idx(*b_), idx(*b_, o=k), idx(*a_, o=k)))
    maillage('Coquille', [list(v) for v in V], F, 'zinc', lisse=45.)
    for j in (1, 5):
        tuyau('Sangle_coquille', [pc(i, j, 10.8) for i in range(na+1)]+[C+ax_*(-7+17*j/nl)-e2*5+e1*s_ for s_ in (7.5, -7.5)]+[pc(0, j, 10.8)], .7, FN, lisse=False, n=4)
        for i in (3, 9): vis(pc(i, j, 11.4), pc(i, j, 12)-pc(i, j, 10), .65, BZ)
    for i in range(0, na+1, 2): vis(pc(i, 0.35, 10.5), pc(i, .35, 12)-pc(i, .35, 10), .38, AC); vis(pc(i, 5.7, 10.5), pc(i, 5.7, 12)-pc(i, 5.7, 10), .38, AC)
    tuyau('Ourlet_coquille', [pc(i, nl, 10.2) for i in range(na+1)], .65, 'tole', lisse=False, n=5)
    barre('Entretoise_coquille', SD, SD+V3((-2, 0, 10.4)), 1.6, FO, .2, 8)
# noeud a un tour de trop, sur la bague du coude gauche, vers le haut
with pris(epG):
    p = EG+uG*-6; F = repere(p, uG)
    tour('Bague_noeud', [(6.4, -1.2), (7.0, -.9), (7.0, .9), (6.4, 1.2)], F, LT, 18)
    q = p+V3((7.2, -2, 0)); tuyau('Noeud', [q+V3((math.cos(a)*1.1*(1+.05*a), math.sin(a)*1.1, .22*a)) for a in np.linspace(0, 15.7, 34)]+[q+V3((.5, -.5, 6.4))], .34, CU, lisse=False, n=4)

# ================= MAINS NUES =================
def phalange(a, b, r, axe, mat=AC):
    d = (V3(b)-V3(a)).normalized(); barre('Phalange', V3(a)+d*.5, V3(b)-d*.35, r, mat, .15, 7)
    tour('Jointure', [(0, -r*1.45), (r*1.15, -r*1.1), (r*1.15, r*1.1), (0, r*1.45)], repere(a, axe), BZ, 5)
    vis(V3(a)+V3(axe).normalized()*r*1.5, axe, r*.45, AP)
def paume(c, x, z, nom='Paume'):
    """c : centre ; z : direction des doigts ; x : largeur"""
    Mx = base3(c, x, z); w = Mx.to_3x3()
    boite(nom, (0, 0, 0), (8.4, 4.4, 7.6), FO, 1.2, Mx)
    boite('Dos_paume', (0, 2.6, -.2), (7.6, 1.0, 6.6), LM, .4, Mx)
    for dx in (-3, 3):
        for dz in (-2.6, 2.4): vis(Mx@V3((dx, 3.2, dz)), w@UY, .34, AC)
    for i, dx in enumerate((-3, -1, 1, 3)): tuyau('Tendon', [Mx@V3((dx*.45, 3.0, -3.6)), Mx@V3((dx, 3.5, 1)), Mx@V3((dx, 2.0, 4.6))], .24, AP, lisse=False, n=4)
    tour('Poulie', [(.5, -.6), (1.7, -.55), (1.2, 0), (1.7, .55), (.5, .6)], Mx@repere((0, -2.5, -1.4), (1, 0, 0)), LT, 12)
    return Mx
# main droite, pendante, l'index aplati ; les doigts se ferment sur un axe de jointures
hd = V3((-.05, -.18, -1)).normalized(); HX = V3((.25, -1, 0)).normalized(); HX = (HX-hd*HX.dot(hd)).normalized()
PD = WD+hd*5.4+hd*4.2
doigts = pivot('doigts_D', PD, pgD); AXD = HX.copy()
with pris(pgD):
    Mx = paume(WD+hd*5.4, HX, hd); w = Mx.to_3x3(); tourillon(WD, HX, 2.7, 6.4, BZ, n=6)
    barre('Axe_jointures', Mx@V3((-4.2, -.3, 4.2)), Mx@V3((4.2, -.3, 4.2)), .7, AP, .05, 6)
    t0 = Mx@V3((3.8, -1.2, -1.6)); t1 = Mx@V3((5.6, -2.4, 2)); t2 = Mx@V3((5.4, -3.8, 5.2)); phalange(t0, t1, .95, w@UY); phalange(t1, t2, .75, w@UY, AP)
    ancre('main', Mx@V3((0, -3.2, 2)), w@(-UY), parent=pgD, cote='droite')
with pris(doigts):
    Mx = base3(WD+hd*5.4, HX, hd); w = Mx.to_3x3()
    for i, (dx, l, c) in enumerate(((3.1, 1.0, .1), (1.05, 1.06, .28), (-1.05, 1.0, .38), (-3.05, .82, .5))):
        p = V3((dx, -.3, 4.2)); pts = [Mx@p]
        dirs = [(0, -math.sin(c*k), math.cos(c*k)) for k in (.4, 1.3, 2.3)]
        for d, lg in zip(dirs, (4.4, 3.4, 2.8)): p = p+V3(d)*lg*l; pts.append(Mx@p)
        phalange(pts[0], pts[1], .82, w@UX); phalange(pts[1], pts[2], .72, w@UX)
        if i == 0:      # index ecrase par vingt ans de vis de selle : spatule large et polie
            phalange(pts[2], pts[2].lerp(pts[3], .35), .68, w@UX, AP)
            d = (pts[3]-pts[2]).normalized(); q = pts[2]+d*2.6
            plaque('Index_plat', [[(-.9, -1.4), (.9, -1.4), (1.6, .5), (1.2, 1.8), (-1.2, 1.8), (-1.6, .5)]], .7, base3(q, w@UX, d.cross(w@UX)), AC, .2)
        else: phalange(pts[2], pts[3], .62, w@UX, AP)
# main gauche, fermee sur la tige
with pris(pgG):
    A = CDIR; r_ = V3((1, .45, .25)); r_ = (r_-A*r_.dot(A)).normalized(); t_ = A.cross(r_).normalized()
    t_ = t_ if t_.y < 0 else -t_
    PC = GP+r_*3.3
    Mx = base3(PC+t_*-.3, A, t_); w = Mx.to_3x3()
    boite('Paume_G', (0, 0, -.6), (8.4, 4.2, 6.6), FO, 1.2, Mx)
    outw = r_
    plaque('Dos_main_G', [rrect(7.6, 6.2, 1.2)], 1.1, base3(PC+r_*2.5+t_*-.5, A, r_), LM, .3)
    for dx in (-2.8, 2.8):
        for dt in (-2.6, 1.6): vis(PC+r_*3.1+A*dx+t_*dt, r_, .34, AC)
    tourillon(WG, t_, 2.5, 6, BZ, n=6)
    barre('Attache_paume', PC+A*-1+r_*.6, WG, 1.9, AC, .2, 8)
    for i, dx in enumerate((-3.0, -1.0, 1.0, 3.0)):
        base_ = GP+A*dx
        pts = [base_+r_*(3.0*math.cos(a))+t_*(3.0*math.sin(a)) for a in np.radians((42, 100, 160, 218))]
        for j in range(3): phalange(pts[j], pts[j+1], .8-.1*j, A, AC if j < 2 else AP)
    t0 = PC+A*-3.6-t_*2.2; t1 = GP+A*-4.2+r_*.6-t_*3.2; t2 = GP+A*-2.6-r_*2.4-t_*1.8
    phalange(t0, t1, 1.0, A); phalange(t1, t2, .8, A, AP)
    ancre('main', GP, -t_, parent=pgG, cote='gauche')

# ================= CANNE D'ECOUTE =================
with pris(canne):
    FD = repere(P0, -UX)
    tour('Pavillon_canne', arrondir([(0, -2.3), (1.6, -2.2), (2.6, -1.2), (6.4, -.2), (6.9, .5), (6.0, 1.1), (5.3, .3), (0, .1)], .2), FD, LT, 24)
    tour('Membrane', [(5.3, .25), (4.6, .55), (0, .8)], FD, 'fer_blanc', 24)
    tour('Jonc_canne', [(6.4, -.35), (7.3, .1), (7.3, .7), (6.5, .8)], FD, BZ, 24); couronne_vis(FD, 6.85, 6, .3, .75)
    tour('Ressaut', [(1.7, -.9), (1.9, 0), (1.2, .9)], repere(P0+UX*2.2, UX), BZ, 12)
    N0 = P0+UX*2.2; T0 = P0+CDIR*LC
    coude_ = P0+CDIR*7+V3((1.6, 0, 0))
    tuyau('Col_canne', [N0, N0+V3((1.4, -.1, -1)), coude_, P0+CDIR*14], .95, LT, n=7)
    barre('Tige_canne', P0+CDIR*13, T0-CDIR*3, 1.0, AP, .05, 8)
    for d in (13.5, 34, 58, 100, 126): tour('Virole', [(1.0, -.9), (1.7, -.7), (1.7, .7), (1.0, .9)], repere(P0+CDIR*d, CDIR), BZ, 10)
    for k in range(9): tour('Poignee_canne', [(1.0, 0), (1.65, .25), (1.65, 1.25), (1.0, 1.5)], repere(P0+CDIR*(63+k*1.9), CDIR), TO if k % 4 else BI, 7)
    # bout ecrase
    plaque('Bout_ecrase', [[(-.7, -3.4), (.7, -3.4), (1.6, .6), (1.0, 1.8), (-1.2, 1.6), (-1.7, .2)]], .8, base3(T0-CDIR*1.8, (1, 0, .22), CDIR.cross(V3((1, 0, .22)))), AP, .25)
    tour('Cachet_vannier', [(.9, -.2), (.9, .4), (0, .45)], repere(P0+CDIR*40+V3((0, -.9, 0)), -UY), LM, 10)
    tour('Anneau_canne', [(1.4, -.45), (2.4, -.45), (2.4, .45), (1.4, .45)], repere(P0+CDIR*21, V3((0, 1, -.12))), AC, 12)
    ancre('interaction', P0+CDIR*40, -UY, parent=canne, action='ecouter')
# bretelle : chaine a mailles du haut de l'epaule gauche a l'anneau de la canne
with pris(tr_):
    a0 = V3((19, -5, 142.5)); a1 = P0+CDIR*21+V3((1.8, 0, .6))
    for k in range(7):
        p = a0.lerp(a1, k/6)+V3((0, 0, -1.2*math.sin(math.pi*k/6)))
        d = (a1-a0).normalized(); side = d.cross(UZ).normalized() if k % 2 else d.cross(d.cross(UZ)).normalized()
        tuyau('Maille_bretelle', [p+d*(1.1*math.cos(a))+side*(.7*math.sin(a)) for a in np.linspace(0, 6.283, 9)], .24, AC, lisse=False, n=4, bouts=False)
    boite('Agrafe_bretelle', a0, (3, 3, 2), BZ, .4); barre('Pied_agrafe', a0, (17, -3, 138), .8, FO, .1, 6)

# ================= JAMBES =================
PIGNONS = {}
def jambe(s, H, K, A, cu, ti, pi_, mats_c, mats_t):
    u = (K-H).normalized(); v = (A-K).normalized(); ax = V3((1, 0, 0))
    with pris(cu):
        emballe_membre(H+u*1.5, K-u*7.5, [(0, 9.4, 10.4, 0, 0), (.3, 9.6, 10.8, 0, 0), (1, 6.8, 7.6, 0, 0)], mats_c, 6.0, (.86,), (.1,) if s > 0 else (), 34, 2, s, 24)
        longeron(K-u*11, K, ax, 3.0, 4.2, 1.3, s*5.0, BZ if s < 0 else FN, 1); barre('Joue_int', K-u*11-ax*s*4.4, K-ax*s*4.4, 1.5, FN)
        barre('Femur', H, K-u*5, 3.0, AC, .2, 10)
    with pris(ti):
        longeron(K, K+v*11, ax, 4.2, 3.0, 1.3, s*3.2, FN if s < 0 else AC, 1); barre('Joue_int_t', K-ax*s*3.2, K+v*11-ax*s*3.2, 1.5, AC)
        emballe_membre(K+v*7.5, A-v*3.5, [(0, 7.0, 7.8, 0, 0), (.3, 7.8, 9.2, 0, .5), (1, 5.4, 6.2, 0, 0)], mats_t, 5.4, (.7,), (.5,) if s < 0 else (), 34, 2, -s, 24)
        barre('Tibia', K+v*3, A, 2.6, FO, .2, 10); tourillon(A, ax, 4.0, 11, FO, n=6)
        # genou nu : axe, rotule grillagee
        tourillon(K, ax, 5.4, 12.6, FO, n=8)
        F = repere(K+V3((0, -5.6, 0)), (0, -1, .08)); tour('Rotule', arrondir([(0, -.6), (4.4, -.6), (4.6, .4), (3.4, 2.0), (1.6, 2.8), (0, 3)], .3), F, LM, 18); couronne_vis(F, 3.4, 6, .4, 1.4); graisseur(F@V3((0, 0, 3)), F.to_3x3()@UZ, .55)
        barre('Bras_rotule', K, K+V3((0, -5.6, 0)), 1.3, AC, .1, 6)
    # secteur de genou (tibia) et pignon de commande (cuisse), a l'exterieur
    Ma = repere(K+V3((s*7.6, 0, 0)), (s, 0, 0)); up = Ma.to_3x3().inverted()@(-u); ang = math.atan2(up.y, up.x)
    Mp, php = engrener(Ma, .4, 18, 12, ang)
    with pris(ti):
        roue('Secteur_genou', .4, 18, 1.0, Ma, LT, trou=2.6)
        barre('Axe_secteur', K+V3((s*5, 0, 0)), K+V3((s*8.9, 0, 0)), 1.1, AP, .1, 8); vis(K+V3((s*8.9, 0, 0)), (s, 0, 0), .9, BZ)
    c = Mp.translation.copy()
    PIGNONS[cu.name] = pivot('pignon_'+cu.name, c, cu)
    with pris(PIGNONS[cu.name]):
        roue('Pignon_genou', .4, 12, 1.2, Mp@Matrix.Rotation(php, 4, 'Z'), AC, trou=.5)
        barre('Arbre_pignon', c-V3((s*3.4, 0, 0)), c+V3((s*1.2, 0, 0)), .65, AP, .05, 6); vis(c+V3((s*1.2, 0, 0)), (s, 0, 0), .55, BZ); vis(c+V3((s*.8, 0, 2)), (s, 0, 0), .45, BZ)
    with pris(cu):
        tour('Moteur_genou', arrondir([(0, -2), (2.2, -2), (2.5, -1.4), (2.5, 1.6), (1.6, 2), (0, 2)], .2), repere(c-V3((s*3.6, 0, 0)), (s, 0, 0)), FO, 14)
        flexible([c-V3((s*5.4, 0, 0)), c+V3((-s*5, 6, 6)), H+v*0+V3((s*4, 9, -8))], .45, BI)
    verin(H+V3((0, 11.5, -9)), K+v*10+V3((0, 8.6, 0)), 3.6, 1.7, .4, FN, pivots=(cu, ti))
    with pris(cu): barre('Ancrage_verin', H+V3((0, 3, -9)), H+V3((0, 11.5, -9)), 1.3, FO, .1, 8)
    with pris(ti): barre('Ancrage_verin_t', K+v*10, K+v*10+V3((0, 8.6, 0)), 1.2, FO, .1, 8)
    with pris(pi_):
        x0 = A.x
        sole = [(-6.6, -15), (-4.4, -18.4), (4.4, -18.4), (6.8, -14.6), (6.6, 6.4), (4.6, 9.4), (-4.6, 9.4), (-6.6, 6.4)]
        plaque('Semelle', [sole], 2.6, Matrix.Translation((x0, 0, 1.3)), FN, .5)
        plaque('Trepointe', [[(a*1.04, b*1.02) for a, b in sole], [(a*.8, b*.86-.6) for a, b in sole]], .8, Matrix.Translation((x0, 0, 2.9)), BZ if s < 0 else AC, .2)
        for a, b in sole: vis((x0+a*.92, b*.92-.2, 3.3), UZ, .5, AC)
        P = Manchon((x0, 8, 6.2), (x0, -16.6, 5.0), [(0, 5.0, 3.8, 0, 0), (.3, 6.2, 4.4, 0, 0), (.65, 6.0, 3.8, 0, 0), (1, 3.8, 2.2, 0, 0)])
        P.ame(TO, 10, 4); P.bandes(4.6, [GR, TO, GR, BI] if s < 0 else [LA, GR, TO], 18, None, .05, .82, .7, s, lambeaux=0, fibres=14)
        tour('Bout_fer', arrondir([(0, 0), (5.0, 0), (4.8, 1.8), (3.4, 3.4), (0, 4.0)], .5), Matrix.Translation((x0, -13.8, 2.4))@Matrix.Diagonal((1, 1.12, 1, 1)), FO, 20)
        M_ = Manchon((x0, 2, 6), (A.x, A.y, 14), [(0, 6.2, 7, 0, 0), (1, 4.8, 5.4, 0, 0)]); M_.ame(TO, 10, 2); M_.bandes(3.8, [GR, LA, GR], 18, None, .05, .95, .7, -s, lambeaux=0, fibres=10); M_.lien(.55, AC, .25, 1.2, n=18)
        for o in (-6.4, 6.4): tour('Cheville_chapeau', [(2.2, 0), (1.8, 1), (0, 1.2)], repere((x0+o, 2, 11.4), (1 if o > 0 else -1, 0, 0)), BZ, 10)
jambe(-1, HD, KD, AD, cuD, tiD, piD, [LA, GR, GR], [BI, BI, TO, GR])
jambe(1, HG, KG, AG, cuG, tiG, piG, [GR, LA, TO, GR], [GR, LA, GR])

# ================= FUSION =================
def fusion():
    from base import ENGRENAGES as EG_
    garde = {q['o'].name for q in EG_}; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); G = {}
    for o in list(bpy.context.scene.objects):
        if o.type not in ('MESH', 'CURVE', 'FONT') or o.name in garde or o.constraints or o.name.startswith('Graduation') or 'col' in o or o.children: continue
        G.setdefault((o.parent.name if o.parent else '', o.get('lisse', 50.), .08 if o.name.startswith(('Bande_', 'Fibre', 'Lambeau', 'Craie')) else .3), []).append(o)
    for (par, lis, su), L in G.items():
        M = {}
        for o in L:
            e = o.evaluated_get(dg); me = e.to_mesh()
            if len(me.polygons):
                mat = me.materials[0] if len(me.materials) else o.data.materials[0]; mat = mat.get('jeu', mat.name)
                v = np.empty(len(me.vertices)*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); W = np.array(o.matrix_world); v = v@W[:3, :3].T+W[:3, 3]
                li = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', li); ns = np.empty(len(me.polygons), 'i4'); me.polygons.foreach_get('loop_total', ns)
                F = np.split(li, np.cumsum(ns)[:-1])
                if np.linalg.det(W[:3, :3]) < 0: F = [f[::-1] for f in F]
                q = M.setdefault(mat, [[], [], 0]); q[0].append(v); q[1] += [(f+q[2]).tolist() for f in F]; q[2] += len(v)
            e.to_mesh_clear()
        pv = bpy.data.objects.get(par) if par else None
        for mat, (V_, F_, n_) in M.items():
            o = maillage('Lot_'+mat, np.concatenate(V_), F_, mat, lisse=lis); o['suie'] = su; bpy.context.view_layer.update(); attacher(o, pv)
        for o in L: bpy.data.objects.remove(o)
fusion()

# ================= CYCLES =================
rep = anim._repos_monde
def maj(): bpy.context.view_layer.update()
def mw(pv, p): maj(); return pv.matrix_world@rep(pv).inverted()@V3(p)
def pose_main(pg, W0, co, q=None):
    """oriente le pivot du poignet : q = rotation monde depuis le repos (None : suit l'avant-bras)"""
    if q is None: pg.matrix_local = Matrix([list(r) for r in pg['repos']]); maj(); return
    W = mw(co, W0); pg.matrix_world = Matrix.Translation(W)@q.to_matrix().to_4x4()@Matrix.Translation(-V3(W0))@rep(pg); maj()
def bras_vers(S0, E0, W0, ep_, co, W1, pli):
    maj(); S1 = mw(tr_, S0); E1 = cinematique2(S1, W1, (E0-S0).length, (W0-E0).length, pli); d = (V3(W1)-E1).normalized(); W2 = E1+d*(W0-E0).length
    orienter(ep_, S0, E0, S1, E1); orienter(co, E0, W0, E1, W2); return E1, W2
def droite(W1, roule=0., flex=None, pli=(-.6, .8, 0)):
    """main droite en W1 ; flex : rotation (degres) du poignet autour de X monde ; roule : autour de l'avant-bras"""
    E1, W2 = bras_vers(SD, ED, WD, epD, coD, W1, pli)
    pose_main(pgD, WD, coD); f = (W2-E1).normalized()
    W = pgD.matrix_world.copy(); R_ = Matrix.Translation(W2)@Matrix.Rotation(math.radians(roule), 4, f)
    if flex: R_ = R_@Matrix.Rotation(math.radians(flex), 4, 'X')
    pgD.matrix_world = R_@Matrix.Translation(-W2)@W; maj()
def tenir(ear, tip, d=DG, pli=(.7, .8, 0), glisse_disque=0.):
    """canne : disque en ear, bout vers tip ; la main gauche serre la tige a d du disque"""
    maj(); dr = (V3(tip)-V3(ear)).normalized(); orienter(canne, P0, P0+CDIR, ear, V3(ear)+dr)
    q = CDIR.rotation_difference(dr); G = V3(ear)+dr*d; W1 = G+q@GOFF
    E1, W2 = bras_vers(SG, EG, WG, epG, coG, W1, pli); pose_main(pgG, WG, coG, q)
def oreille(): return mw(tete, P0)
def jambes(dz=0., dy=0., dx=0., rz=0.):
    placer(bas, dx=dx, dy=dy, dz=dz, rz=rz); maj()
    for H, K, A, cu, ti, pi_ in ((HD, KD, AD, cuD, tiD, piD), (HG, KG, AG, cuG, tiG, piG)):
        H1 = H+V3((dx, dy, dz)); K1 = cinematique2(H1, A, (K-H).length, (A-K).length, (0, -1, 0)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A); pi_.matrix_world = rep(pi_); maj()
def engrenages_genoux():
    maj()
    for cu, ti in ((cuD, tiD), (cuG, tiG)):
        d = (cu.matrix_world.inverted()@ti.matrix_world)@(rep(cu).inverted()@rep(ti)).inverted()
        tourner(PIGNONS[cu.name], x=-1.5*math.degrees(d.to_euler().x))
def marteau(k): tourner(levier, y=-13*k)       # k = 1 : la tete tombe sur la coquille
def poing(k): p = doigts; p.matrix_local = Matrix([list(r) for r in p['repos']]); maj(); W = p.matrix_world.copy(); a = (pgD.matrix_world@rep(pgD).inverted()).to_3x3()@AXD; c = W.translation.copy(); p.matrix_world = Matrix.Translation(c)@Matrix.Rotation(math.radians(SENS*95*k), 4, a)@Matrix.Translation(-c)@W; maj()
def volets(a, b=None): tourner(pauD, x=-a); tourner(pauG, x=-(a if b is None else b))
def voix(k): placer(souf, dy=2.0*k)       # soufflet : 0 ouvert, 1 comprime
lis = lambda u: u*u*(3-2*u)
def bosse(t, a, b): return math.sin(math.pi*(t-a)/(b-a))**2 if a < t < b else 0.
def cles(t, K_):
    i = 0
    while i < len(K_)-2 and t >= K_[i+1][0]: i += 1
    a, b = K_[i], K_[i+1]; u = lis(min(1, max(0, (t-a[0])/(b[0]-a[0])))); return a[1]+(b[1]-a[1])*u
def repos(t):
    # ecoute un tuyau : il pose le bout, se penche sur le disque, attend, bouge a peine
    br = onde(t, 1); ec = cles(t, [(0, 0), (.08, 0), (.3, 1), (.8, 1), (.97, 0), (1, 0)])
    jambes(-5.5*ec+.25*br, -2.5*ec, 1.0*ec)
    tourner(tr_, x=19*ec+.5*br, z=-8*ec); tourner(cou, x=4*ec, y=6*ec); tourner(tete, x=-5*ec+1.5*onde(t, 1, .3)*(1-ec), y=9*ec+2*bosse(t, .5, .62), z=-9*ec+5*onde(t)*(1-ec))
    voix(.3*max(0, br)*(1-ec)); volets(2+26*ec+40*bosse(t, .88, .94), 2+38*ec+40*bosse(t, .88, .94))
    engrenages_genoux(); marteau(.25*bosse((t*4) % 1, .8, 1.))
    E = oreille(); T = (P0+CDIR*LC).lerp(V3((20, -102+2.5*bosse(t, .55, .68), 36)), ec)
    tenir(E, T, DG-14*ec)
    droite(WD+V3((-1*ec, 2*ec, .6*br)), flex=-6*ec)
def marche(t):
    T = 2*math.pi
    dz = -10.6+1.3*abs(math.sin(T*t-.3)); dx = 1.8*math.sin(T*t-.2)
    D = (dx, 0, dz); placer(bas, dx=dx, dz=dz, rz=4*math.cos(T*t), ry=2*math.sin(T*t-.2)); maj()
    for H, K, A, cu, ti, pi_, ph in ((HD, KD, AD, cuD, tiD, piD, 0.), (HG, KG, AG, cuG, tiG, piG, .375)):
        patte(cu, ti, pi_, H, K, A, t+ph, 76.8, 8.5, .64, bassin=D)
    tourner(tr_, x=7+1.2*math.cos(2*T*t), z=-6*math.cos(T*t), y=-2.5*math.sin(T*t-.5))
    tourner(cou, x=-3); tourner(tete, x=-2+1.4*math.cos(2*T*t-.6), y=4, z=5*math.cos(T*t-.3))
    volets(8); voix(.5*max(0, math.sin(2*T*t))); engrenages_genoux()
    E = oreille(); tenir(E, E+CDIR*LC+V3((0, 7*math.sin(T*t-1.1), 2.5*abs(math.sin(T*t-1.1)))), DG-2)
    droite(mw(tr_, WD)+V3((-1, -15*math.cos(T*t-.4)-3, -1+3*abs(math.sin(T*t)))), flex=-7*math.cos(T*t-.9))
def travail(t):
    # serre une vis de rappel : pince au bout de l'index aplati, quart de tour, reprise
    k = (t*3) % 1.; tourne = cles(k, [(0, -55), (.55, 65), (.72, 68), (1, -55)]); effort = bosse(k, .1, .66); lache = bosse(k, .72, 1.)
    jambes(-7+.4*effort, -1, -1.5, -5)
    tourner(tr_, x=19+2.5*effort, z=9); tourner(cou, x=3); tourner(tete, x=9+1.5*effort, y=8, z=6)
    volets(22+10*effort, 34); voix(.35*effort+.1)
    droite(V3((-13, -40-1.6*effort+1.8*lache, 94+1.2*lache)), roule=tourne, flex=-68, pli=(-1, .4, -.2)); poing(.45*(1-lache)); engrenages_genoux()
    E = oreille(); tenir(E, E+CDIR*LC+V3((2, 4, 6)), DG-4)
def signal(t):
    # quatre coups longs, deux brefs, chacun un demi-temps apres le temps
    lever = 0.; choc = 0.
    for i, (deb, lg) in enumerate(((.13, .12), (.27, .12), (.41, .12), (.55, .12), (.70, .065), (.775, .065))):
        if deb-.075 < t < deb: u = (t-(deb-.075))/.075; lever = max(lever, math.sin(math.pi*u)**.7)
        if deb <= t < deb+lg*.6: choc = max(choc, 1-(t-deb)/(lg*.6))
    u = cles(t, [(0, 0), (.06, 1), (.88, 1), (1, 0)])
    jambes(-7*u, -1.5*u)
    tourner(tr_, x=15*u+2.5*choc, z=8*u); tourner(tete, x=6*u+3*choc, y=10*u, z=4*u)
    volets(4+30*u, 4+50*u); voix(bosse(t, .85, .91)+bosse(t, .92, .98))
    W = V3(WD).lerp(V3((-24, -47, 93+11*lever)), u)
    droite(W, roule=80*u, flex=-62*u-28*lever, pli=(-1, .6, -.3)); poing(u); marteau(choc); engrenages_genoux()
    E = oreille(); tenir(E, E+CDIR*LC+V3((0, -3*u, 3*u)), DG-3)
def parle(t):
    # le soufflet perce siffle deux coups avant chaque phrase
    deux = bosse(t, .02, .11)+bosse(t, .13, .22); ph = 1. if .27 < t < .9 else 0.
    jambes(.25*onde(t, 2), 0)
    tourner(tr_, x=2+1.4*onde(t, 1), z=5*onde(t, 1, .1)); tourner(cou, x=2*deux)
    tourner(tete, x=3*deux-4*ph*bosse(t, .27, .9)+2.2*ph*onde(t, 7), y=8, z=-13*cles(t, [(0, 0), (.2, 0), (.34, 1), (.75, 1), (1, 0)]))
    voix(deux+ph*abs(math.sin(2*math.pi*t*6.5))*.75); volets(6+20*bosse(t, .5, .56), 6+20*bosse(t, .5, .56))
    engrenages_genoux()
    E = oreille(); tenir(E, E+CDIR*LC+V3((0, 2*onde(t), 0)))
    g = cles(t, [(0, 0), (.24, 0), (.4, 1), (.78, 1), (.96, 0), (1, 0)])
    droite(V3(WD).lerp(V3((-33, -24, 100+3*onde(t, 4))), g), roule=-70*g, flex=-28*g)
def froid(t):
    br = onde(t); tr = math.sin(2*math.pi*t*19)*bosse((t*2) % 1, .2, .8)
    jambes(-9+.3*br, 2.5)
    tourner(tr_, x=19+1.2*br+.3*tr); tourner(cou, x=7); tourner(tete, x=13+1.6*onde(t, 1, .2)+.5*tr, y=5, z=3*onde(t, 1, .5))
    volets(46+6*br, 52+6*br); voix(.6+.15*br); engrenages_genoux(); poing(.6)
    droite(V3((-14, -25+.5*tr, 101+.6*br)), roule=40, flex=-55, pli=(-1, .6, -.3))
    E = oreille(); tenir(E, V3((14+.6*tr, -52, 3)), DG-12, (1, .5, -.3))
SENS = 1 if (Matrix.Rotation(math.radians(60), 4, AXD).to_3x3()@hd).dot(base3((0, 0, 0), HX, hd).to_3x3()@(-UY)) > 0 else -1
cycle('repos', 6.0, repos)
cycle('marche', 1.25, marche, avance=1.2)
cycle('travail', 3.0, travail)
cycle('signal', 4.6, signal, boucle=False)
cycle('parle', 3.6, parle)
cycle('froid', 6.0, froid)

ancre('oreille', (12.8, -4.5, 158), UX, parent=tete, cote='gauche')
ancre('prise_vapeur', (-24, -8, 97.4), (-1, -.45, .1), parent=tr_)
ancre('prise_courant', (0, 32, 115), (0, 1, 0), parent=tr_)
ancre('interaction', (0, -24, 140), -UY, parent=tr_, action='parler')
exporter(dict(titre='Damase Contretemps', espece='Ouvre serie V, calorifugeur', metier="tient l'horaire des colliers", resume="Il frappe avec un demi-temps de retard et n'entend plus du cote droit", fiche='docs/societe/factions/souffleurs.md'), taille=(0, 0, 170), tolerer=('Graduation',))
