"""Porteuse de vapeur (BES-ROUL-PORT). Poste de recharge sur quatre roues : une cuve couchée museau bas, la lance de cuivre repliée en Z sur le dos.
Énergie : col de recharge (prise de croupe) -> cuve 1 000 kg à 20 bar -> détente dans deux cylindres sous la croupe, pignon z20 -> roue z60 (module 4) sur l'essieu arrière.
Huile : multiplicateur 10:1 sur le dos -> vérin de levée et deux vérins à chaîne aux rotules. Perte : chaleur de la cuve (laine crevée), purges, soupape.
Entretien : graisseurs, tresses des rotules, robinet de purge au museau, bouchon rouge de la prise.
marche : un cycle = un tour de roue = trois tours de vilebrequin. avance = durée en mètres et secondes, soit la référence à 1 m/s des rotors."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
import base, meca
demarrer('porteuse_de_vapeur', 'vehicule', tol=.17)

# ---------------- visserie allégée (budget : 65 000 triangles)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    m = 3 if r < 1.2 else 4          # les petites têtes en pyramide à trois pans
    a = np.arange(m)*2*np.pi/m; r_ = r*(1.15 if m == 3 else 1.)
    B = np.r_[np.c_[r_*np.cos(a), r_*np.sin(a), 0*a-.5], np.c_[.6*r_*np.cos(a), .6*r_*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 2*m*i; Ff += [[k+j, k+(j+1) % m, k+m+(j+1) % m, k+m+j] for j in range(m)]+[[k+m+j for j in range(m)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    n = max(4, int(n*.5)); d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (0,r*2.6)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .012; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
def volant(p, n, r, mat='peinture_rouge', bras=3, tige=None, pivot=None):
    F = repere(p, n); tour('Volant', [(r*.86,-r*.09), (r*1.08,-r*.09), (r*1.08,r*.09), (r*.86,r*.09), (r*.86,-r*.09)], F, mat, 12)
    for i in range(3): a = 2.094*i; boite('Rayon_volant', (0,0,0), (r*.95, r*.14, r*.12), mat, .001, F@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((r*.46,0,0)))
    tour('Moyeu_volant', [(r*.24,-r*.14), (r*.24,r*.14), (0,r*.22)], F, 'laiton', 8)
    if tige: tour('Tige_vanne', [(r*.09,-tige), (r*.09,0)], F, 'acier_poli', 6)
def robinet(p, d, n, r, mat='laiton'):
    tour('Corps_vanne', [(r*1.4,-r*2.2), (r*1.15,-r*1.7), (r*1.65,0), (r*1.15,r*1.7), (r*1.4,r*2.2)], repere(p, d), mat, 10)
    tour('Chapeau_vanne', [(r*1.1,r*.5), (r*1.1,r*2.2), (r*.5,r*2.6), (r*.5,r*3.4), (0,r*3.4)], repere(p, n), mat, 8)
    volant(V3(p)+V3(n).normalized()*r*4.6, n, r*2., tige=r*1.6)
def lampe_ampoule(p, d, r=2.2, puissance=60., portee=9.):
    F = repere(p, d); tour('Culot', [(r*.8,-r*.2), (r*.8,r*.8), (r*.5,r*.9)], F, 'laiton', 10); tour('Ampoule', [(r*.5,r*.9), (r*.9,r*1.8), (r*.6,r*2.6), (0,r*2.8)], F, 'verre_ambre', 10)
    tour('Filament', [(r*.05,r*1.1), (r*.3,r*1.7), (r*.05,r*2.3)], F, 'lampe', 6)
    for k in range(4): a = k*math.pi/2+.78; tube([F@V((r*q*math.cos(a), r*q*math.sin(a), r*z)) for q, z in ((.82,.4), (1.15,1.7), (.1,3.15))], r*.06, 'fer_noir', 'Grille_fanal', 4, k=5)
    lampe(F@V((0,0,r*1.8)), puissance, (1.,.62,.26), portee)
V = V3
def anneau(nom, c, axe, r0, r1, ep, mat, bv=.3, n=None):
    return tour(nom, [(r0,-ep/2), (r1-bv,-ep/2), (r1,-ep/2+bv), (r1,ep/2-bv), (r1-bv,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def disque(nom, c, axe, r, ep, mat, bv=.3, n=None):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=6): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def tube(pts, r, mat='cuivre', nom='Tube', n=6, k=None):
    P = [V(p) for p in pts]
    if len(P) > 2: P = lissage(P, k or (len(P)-1)*4+1)
    return tuyau(nom, P, r, mat, lisse=False, n=n)
def tetes(pts, n, r=.55, mat='bronze'): return rivets(pts, [V(n)]*len(pts), r, mat)

# ================= pivots
ZA, YAR, YAV = 40., 95., -98.                 # hauteur des essieux, essieu arrière, essieu avant
CAISSE = pivot('caisse', (0, YAR, ZA))       # tout le châssis suspendu bascule autour de l'essieu arrière
# repère de la cuve : museau bas de 4 degrés
TA = math.radians(4); AX = V((0, math.cos(TA), math.sin(TA))); HAUT = V((0, -math.sin(TA), math.cos(TA))); C0 = V((0, -6, 123)); RC = 55.
def P(s, th, r=RC): return C0+AX*s+(UX*math.cos(th)+HAUT*math.sin(th))*r
def N(th): return UX*math.cos(th)+HAUT*math.sin(th)
def zc(y): return C0.z+(y-C0.y)*math.tan(TA)
SA, SB = -108., 108.

# ================= roues : bandage d'acier, huit rais, moyeu de laiton
RR = 40.; W = 1./(2*math.pi*RR*.01)          # tours/s à 1 m/s
def roue_route(c, cote):
    c = V(c); F = repere(c, UX)
    m = tour('Moyeu', [(0,-6.5), (4.5,-6.5), (5.4,-5.4), (8,-4.6), (8,4.6), (5.4,5.4), (4.5,6.5), (0,6.5)], F, 'laiton', 14); r = rotor(m, W)
    with pris(r):
        tour('Bandage', [(36.6,-4.4), (39,-4.8), (RR,-3.6), (RR,3.6), (39,4.8), (36.6,4.4), (36.6,-4.4)], F, 'acier', 20)
        tour('Jante', [(32.6,-3.0), (36.8,-3.6), (36.8,3.6), (32.6,3.0), (32.6,-3.0)], F, 'fer_noir', 20)
        tour('Filet', [(33.4,2.9), (34.4,3.9), (34.4,3.0)] if cote > 0 else [(34.4,-3.0), (34.4,-3.9), (33.4,-2.9)], F, 'peinture_rouge', 18)
        for i in range(8):
            a = 2*math.pi*i/8+.2; d = V((0, math.cos(a), math.sin(a)))
            tuyau('Rai', [c+d*6, c+d*20, c+d*33.4], 1.9, 'peinture_rouge' if (i != 3 or cote < 0) else 'acier', lisse=False, rayons=[1.35, 1.0, .85], n=5)
            if i % 2: boite('Sabot', (0,0,0), (3.6, 4.6, 2.4), 'fer_noir', .4, Matrix.Translation(c)@Matrix.Rotation(a-math.pi/2, 4, 'X')@Matrix.Translation((0, 0, 32.4)))
        for s in (1,-1):
            tetes([F@V((38.0*math.cos(a), 38.0*math.sin(a), s*4.5)) for a in np.arange(8)*2*math.pi/8+(.1 if s > 0 else .33)], UX*s, .9, 'fer_noir')
        couronne_vis(repere(c+UX*cote*5.2, UX*cote), 6.4, 6, .7, 0., 'acier')
        tour('Chapeau', [(3.4,0), (3.4,2.0), (2.0,3.2), (0,3.4)], repere(c+UX*cote*6.4, UX*cote), 'bronze', 8)
    return r
for y in (YAV, YAR):
    for s in (1,-1): roue_route((s*68, y, ZA), s)
# essieux
tige((-76, YAV, ZA), (76, YAV, ZA), 3.2, 'acier_poli', 'Essieu_avant', 10); tige((-76, YAR, ZA), (76, YAR, ZA), 3.4, 'acier_poli', 'Essieu_arriere', 10)

# ================= châssis : longerons, traverses, ressorts à lames, berceaux
with pris(CAISSE):
    for s in (1,-1):
        balayage('Longeron', [V((s*32, y, z)) for y, z in ((-138,56), (-118,60), (-80,60), (60,60), (110,58), (150,56), (162,52))], [(-2.4,-4), (2.4,-4), (2.4,4), (-2.4,4)], 'fer_noir')
        tetes([V((s*34.5, y, 60)) for y in np.arange(-110, 150, 17)], UX*s, 1.0)
    for y in (-134, -88, -30, 30, 82, 140): tige((-33, y, 59), (33, y, 59), 2.6, 'fer_noir', 'Traverse')
    # berceaux : deux selles sous la cuve, la selle arrière glisse
    for s_, glisse in ((-56, False), (58, True)):
        y = (C0+AX*s_).y; z = zc(y)
        arc = [(math.cos(a)*(RC+1.5), z+math.sin(a)*(RC+1.5)) for a in np.linspace(math.radians(222), math.radians(318), 10)]
        plaque('Berceau', [[(-44,62), (44,62)]+arc[::-1]], 7, base3((0, y, 0), UX, -UY) if False else Matrix(((1,0,0,0),(0,0,1,y),(0,1,0,0),(0,0,0,1))), 'fonte', .4)
        for x in (-30, -15, 15, 30): vis((x, y-3.7, 66), -UY, 1.1); vis((x, y+3.7, 66), UY, 1.1)
        if glisse:
            for x in (-32, 32):
                boite('Glissiere', (x, y, 63), (9, 17, 1.6), 'acier_poli', .3); tige((x, y-8, 62.6), (x, y+8, 62.6), .7, 'bronze'); graisseur((x, y-6, 63.6), UZ, 1.0)
# avant-train : lames empilées sur l'essieu, jumelles au longeron
for s in (1,-1):
    for i in range(4):
        L = 30-i*5.5
        balayage('Lame', [V((s*32, YAV+t*L, 49.5-i*1.7+4.2*(t*L/30)**2)) for t in (-1,-.55,0,.55,1)], [(-2.8,-.8), (2.8,-.8), (2.8,.8), (-2.8,.8)], 'acier')
    boite('Bride_ressort', (s*32, YAV, 44), (8, 8, 11), 'fonte', .8); couronne_vis(repere((s*36, YAV, 44), UX*s), 3.2, 4, .6)
    for y in (-30, 30): tige((s*32, YAV+y, 53), (s*32, YAV+y*.92, 60), 1.3, 'fer_noir', 'Jumelle')
    boite('Palier_arriere', (s*32, YAR, 46), (8, 14, 18), 'bronze', 1.6); graisseur((s*32, YAR-7.4, 46), -UY, 1.2); couronne_vis(repere((s*36.2, YAR, 46), UX*s), 5.4, 4, .8, a0=.78)

# ================= cuve : chemise de tôle crème rivetée, viroles, fonds bombés ; laine crevée au flanc rue
def trou_crevure(y, z):
    u = (y-20)/36.; v = (z-116)/22.
    return math.hypot(u, v)-1+.28*math.sin(3*math.atan2(v, u)+1.3)+.17*math.sin(7*math.atan2(v, u))
def fchemise(u, v):
    th = u*2*math.pi; s = SA+v*(SB-SA); c = np.array(C0); ax = np.array(AX); h = np.array(HAUT)
    return c+np.outer(s, ax)+RC*(np.outer(np.cos(th), [1,0,0])+np.outer(np.sin(th), h))
with pris(CAISSE):
    Ps, Ns, Ts = surface(fchemise, 36, 22)
    f = np.full(len(Ps), 9.)
    for i, p in enumerate(Ps):
        if p[0] > 20:
            f[i] = trou_crevure(p[1], p[2])*24
    tole('Chemise', Ps, Ns, Ts, f, 'peinture_creme', base=0., ep=.9, r=.8, riv=None, bosse=.45, graine=5)
    # laine de laitier : matelas capitonné, un coussin bombé entre quatre piqûres
    def flaine(u, v):
        ys = -22+u*84; th = math.radians(-24)+v*math.radians(48)
        deg = np.degrees(th); ga = np.abs(np.sin(math.pi*(ys-12-.827*deg)/18)*np.sin(math.pi*(ys-12+.827*deg)/18))**.45
        out = []
        for y, t, g in zip(ys, th, ga):
            sy = (y-C0.y)/math.cos(TA); r = 52.6+3.3*g+.7*float(fbm(np.array([[y*.2, t*30, 0.]]), 3, 2)[0])
            out.append(tuple(P(sy, t, min(r, 56.2))))
        return np.array(out)
    nu, nv = 43, 25; u, v = np.meshgrid(np.linspace(0,1,nu), np.linspace(0,1,nv), indexing='ij'); Q = flaine(u.ravel(), v.ravel())
    F_ = [[i*nv+j, (i+1)*nv+j, (i+1)*nv+j+1, i*nv+j+1] for i in range(nu-1) for j in range(nv-1)]
    def vu(c): return trou_crevure(c[1], c[2]) < .12
    def dechire(f): c = Q[f].mean(0); return math.hypot((c[1]-30)/11., (c[2]-108)/6.5)+.22*math.sin(c[1]*.55+c[2]*.3) < 1
    for mat_, d_, nom in (('email_blanc', False, 'Matelas'), ('laine_laitier', True, 'Creux')):
        fs = [f for f in F_ if dechire(f) == d_ and vu(Q[f].mean(0))]; ids = sorted({i for f in fs for i in f}); re_ = {i: k for k, i in enumerate(ids)}
        maillage(nom, Q[ids], [[re_[i] for i in f] for f in fs], mat_, lisse=80.)
    # piqûres : ficelles noires en losange, un bouton de bronze à chaque croisement
    for d0 in (-48, -30, -12, 6, 24, 42, 60):
        for pente in (1, -1):
            seg = []
            for k in range(17):
                t = math.radians(-24+k*3.0); y = d0+12+pente*.827*(-24+k*3.0)
                q_ = V(flaine(np.array([(max(-22, min(62, y))+22)/84.]), np.array([(t+math.radians(24))/math.radians(48)]))[0]); sy = (y-C0.y)/math.cos(TA); q_ += (q_-P(sy, t, 0.)).normalized()*.35
                if -22 < y < 62 and trou_crevure(y, q_.z) < -.06 and math.hypot((y-30)/14., (q_.z-108)/8.) > 1.1: seg.append(q_)
                else:
                    if len(seg) > 2: tuyau('Piqure', seg, .6, 'toile', lisse=False, n=3)
                    seg = []
            if len(seg) > 2: tuyau('Piqure', seg, .6, 'toile', lisse=False, n=3)
    BT = []
    for i in range(-6, 9):
        for j in range(-6, 9):
            a_ = 12+18*i; b_ = 12+18*j; y = (a_+b_)/2; deg = (b_-a_)/1.654
            if not (-20 < y < 60 and -23 < deg < 23): continue
            t = math.radians(deg); sy = (y-C0.y)/math.cos(TA); q_ = P(sy, t, 53.6)
            if trou_crevure(y, q_.z) < -.1 and math.hypot((y-30)/14., (q_.z-108)/8.) > 1.1: BT.append((q_, (q_-P(sy, t, 0.)).normalized()))
    rivets([q for q, n_ in BT], [n_ for q, n_ in BT], 1.4, 'bronze')
    # fibres arrachées qui moussent autour de la déchirure
    rf = np.random.default_rng(7); Fv = []; Ff = []
    for k in range(180):
        a_ = rf.uniform(0, 2*math.pi); w_ = rf.uniform(.8, 1.15); y = 30+11*w_*math.cos(a_); z = 108+6.5*w_*math.sin(a_)
        y = max(-18, min(56, y)); sy = (y-C0.y)/math.cos(TA); t = math.asin(max(-.38, min(.38, (z-zc(y))/RC)))
        p = P(sy, t, 54.8); q = P(sy+rf.uniform(-4,4), t+rf.uniform(-.09,.05), 56+rf.uniform(0,3.5)); c = (q-p).normalized().cross(N(t))*.55
        m_ = len(Fv); Fv += [p+c, p-c, q]; Ff.append([m_, m_+1, m_+2])
    maillage('Fibres', Fv, Ff, 'email_blanc')
    rg = np.random.default_rng(23)
    for k in range(15):   # touffes qui sortent par la déchirure
        a = rg.uniform(0, 2*math.pi); y = 20+30*math.cos(a)*rg.uniform(.7,1); z = 116+18*math.sin(a)*rg.uniform(.7,1); y = max(-14, min(54, y)); s = (y-C0.y)/math.cos(TA); t = math.asin(max(-.33, min(.33, (z-zc(y))/RC)))
        p = P(s, t, 49.5); q = P(s+rg.uniform(-4,4), t+rg.uniform(-.06,.05), 57.5+rg.uniform(0,2.5))
        tuyau('Touffe', [p, (p+q)/2+V((0,0,-1.5)), q], 3.0, 'email_blanc', rayons=[1.2, .8, .15], n=5, lisse=False)
    # mèches qui pendent sous la déchirure
    for k in range(16):
        y = rg.uniform(-4, 46); z = 101+rg.uniform(-4, 5)+5*abs(y-20)/26; s = (y-C0.y)/math.cos(TA); t = math.asin(max(-.37, min(.6, (z-zc(y))/RC)))
        p = P(s, t, RC-6); q = P(s, t, RC+1.0)+V((rg.uniform(.5,2), rg.uniform(-2,2), -rg.uniform(6,13)))
        if k != 2: tuyau('Meche', [p, P(s, t, RC+1.4), q], .7, 'email_blanc', rayons=[1.0, .6, .08], n=3, lisse=False)
    # tôle arrachée qui pend
    for y0, t0, l, a in ((-6, .34, 19, -.5), (48, .22, 14, .7)):
        s = (y0-C0.y); p = P(s, t0, 55.3); n = N(t0)
        maillage('Lambeau', [p+AX*-6, p+AX*6, p+AX*(3+a*5)+n*5-HAUT*l, p+AX*(-4+a*4)+n*6-HAUT*(l*.8)], [[0,1,2,3]], 'peinture_creme')
        for d in (-4, 4): vis(p+AX*d+n*.6, n, .9, 'acier')
    # viroles : cerclages d'acier boulonnés, rivets au pas de 60 mm sur deux rangs
    for s in (SA+2, -36, 38, SB-2):
        anneau_pts = [P(s, t, RC+1.4) for t in np.linspace(0, 2*math.pi, 31)]
        if s == 38: anneau_pts = [P(s, t, RC+1.4) for t in np.linspace(math.radians(28), math.radians(332), 44)]
        balayage('Virole', anneau_pts, [(-3.2,-1), (3.2,-1), (3.2,1), (-3.2,1)], 'tole', haut=AX)
        for ds in (-1.9, 1.9):
            ths = [t for t in np.arange(0, 2*math.pi, 2*math.pi/21) if not (s == 38 and (t < math.radians(30) or t > math.radians(330)))]
            rivets([P(s+ds, t, RC+2.4) for t in ths], [N(t) for t in ths], 1.1, 'bronze')
    # deux larges bandes rouges de vendeuse, repeintes à des années différentes
    for s_, w_ in ((SA+13, 8.0), (SB-15, 6.5)):
        balayage('Bande_rouge', [P(s_, t, RC+.5) for t in np.linspace(0, 2*math.pi, 29)], [(-w_,-.6), (w_,-.6), (w_,.6), (-w_,.6)], 'peinture_rouge', haut=AX)
    # couvre-joints longitudinaux
    for t, a, b in ((math.radians(118), SA+5, -40), (math.radians(62), -32, 34), (math.radians(205), 42, SB-5), (math.radians(242), SA+5, -40), (math.radians(8), SA+5, -40)):
        balayage('Couvre_joint', [P(a, t, RC+.9), P(b, t, RC+.9)], [(-2.6,-.6), (2.6,-.6), (2.6,.6), (-2.6,.6)], 'tole', haut=N(t))
        rivets([P(x, t+.022*k, RC+1.6) for x in np.arange(a+3, b-2, 9) for k in (-1,1)], [N(t)]*len([1 for x in np.arange(a+3, b-2, 9) for k in (-1,1)]), .9, 'bronze')
    # plaque rapportée rouillée, de travers, sur la virole avant (greffe)
    for t0, s0, mat in ((.55, -76, 'tole_rouillee'), (2.55, 70, 'tole')):
        pts = [P(s0+ds, t0+dt, RC+.9) for ds, dt in ((-15,-.2), (16,-.17), (13,.2), (-13,.17))]
        nth = N(t0); maillage('Rapiece', pts+[p+nth*1.2 for p in pts], [[4,5,6,7], [0,1,5,4], [1,2,6,5], [2,3,7,6], [3,0,4,7]], mat)
        rivets([pts[i].lerp(pts[(i+1) % 4], k)+nth*1.3 for i in range(4) for k in (.08, .38, .68)], [nth]*12, 1.0, 'acier')
    # fonds bombés
    def fond(s0, sens, mat):
        F = repere(C0+AX*s0, AX*sens)
        tour('Fond', [(RC,0), (RC-1,5), (RC-6,11), (RC-16,17), (RC-32,21.5), (0,23)], F, mat, 26)
        tour('Bride_fond', [(RC-.5,-1.5), (RC+2.4,-1), (RC+2.4,2.4), (RC-.8,3.4)], F, 'fer_noir', 26)
        couronne_vis(F, RC+1, 16, 1.1, 2.6, 'bronze')
        return F
    FA = fond(SA, -1, 'peinture_creme'); FB = fond(SB, 1, 'peinture_creme')
    anneau('Couture_fond', FB@V((0,0,18.6)), AX, 35.0, 38.4, 1.2, 'tole', .2, 24)
    rivets([FB@V((36.7*math.cos(a), 36.7*math.sin(a), 19.3)) for a in np.arange(18)*2*math.pi/18+.11], [AX]*18, .95, 'bronze')
    def FR(x, z, d=0.):   # point sur le fond arrière : x latéral, z au-dessus de l'axe
        r = math.hypot(x, z); dz = float(np.interp(r, [0, RC-32, RC-16, RC-6, RC-1, RC], [23, 21.5, 17, 11, 5, 0])); return C0+AX*(SB+dz+d)+UX*x+HAUT*z
    for k in range(6):
        a_ = math.radians(30+60*k); c_, s_ = math.cos(a_), math.sin(a_)
        balayage('Joint_petale', [FR(r_*c_, r_*s_, .4) for r_ in (37, 43, 49, 53.5)], [(-2.0,-.5), (2.0,-.5), (2.0,.5), (-2.0,.5)], 'tole', haut=AX)
        rivets([FR(r_*c_, r_*s_, 1.2) for r_ in (39, 44.5, 50)], [AX]*3, 1.3, 'bronze')
    L_ = FR(30, -24, 0.)
    boite('Patte_lanterne', L_+AX*2, (3, 7, 4), 'fer_noir', .4)
    tour('Lanterne', [(5.2,-6), (6.2,-5), (6.2,-3.6), (0,-3.6)], Matrix.Translation(L_+AX*9), 'fer_noir', 10)
    tour('Verre_rouge', [(4.6,-3.6), (5.4,0), (4.6,3.6)], Matrix.Translation(L_+AX*9), 'signal_rouge', 10)
    tour('Toit_lanterne', [(6.6,3.6), (4,5.8), (1.4,6.6), (0,7)], Matrix.Translation(L_+AX*9), 'laiton', 10)
    for k in range(4): a_ = k*math.pi/2+.4; tige(L_+AX*9+V((5.6*math.cos(a_), 5.6*math.sin(a_), -4)), L_+AX*9+V((5.6*math.cos(a_), 5.6*math.sin(a_), 4)), .45, 'fer_noir', 'Grille_lanterne', 4)
    tige(L_+AX*3, L_+AX*9+V((0,0,-5)), 1.0, 'fer_noir')
    lampe(L_+AX*16, 8, (1.,.12,.06), 2.5)
    for x in (-30, 30):
        o_ = FR(x, 8, 1.6); disque('Platine_halage', o_-AX*1.0, AX, 4.6, 2.0, 'fonte', .4, 10)
        tuyau('Anneau_halage', [o_+UX*5*math.cos(a_)+HAUT*(5*math.sin(a_)-4.4)+AX*.5 for a_ in np.linspace(0, 2*math.pi, 13)], 1.1, 'acier', lisse=False, bouts=False, n=5)
    plaque_id(FB@V((-24, 1, 22.1)), AX, [('CUVE 0023', 3.0), ('ÉPROUVÉE À 30', 2.2)], 26, 9, 'laiton_mat', haut=HAUT)

# ================= museau : trou de visite, deux yeux-lanternes sous volet, purge, butoir
def FM(x, z, d=0.):  # point sur le fond avant : x latéral, z au-dessus de l'axe
    r = math.hypot(x, z); prof = [(0,23), (RC-32,21.5), (RC-16,17), (RC-6,11), (RC-1,5), (RC,0)]
    dz = float(np.interp(r, [p[0] for p in prof], [p[1] for p in prof]))
    return C0+AX*(SA-dz-d)+UX*x+HAUT*z
AVANT = -AX
with pris(CAISSE):
    # œil maître : gros hublot à tube de laiton, lentille d'ambre
    E = FM(-15, 10, -2); F = repere(E, AVANT)
    tour('Orbite', [(17.5,0), (17.5,4), (15.6,6), (15.6,8), (13.2,8.4)], F, 'fer_noir', 28); couronne_vis(F, 16.4, 8, 1.1, 6.2, 'laiton')
    tour('Tube_oeil', [(13.6,4), (13.6,13), (14.8,13.5), (14.8,16), (11.8,16.5), (11.2,12)], F, 'laiton', 28)
    tour('Fond_oeil', [(13.7,8.5), (0,8.5)], F, 'trou', 20)
    tour('Reflecteur', [(11.4,13), (9,10.5), (0,9.4)], F, 'laiton_mat', 20)
    tour('Iris', [(1.4,9.2), (1.4,11), (5.2,11.2), (4.2,11.8), (0,11.8)], F, 'lampe', 16)
    tour('Lentille', [(11.6,13.2), (8,15), (4,16.2), (0,16.6)], F, 'verre', 24)
    for a in (-.6, .6, math.pi-.6, math.pi+.6): tige(F@V((13*math.cos(a), 13*math.sin(a), 16)), F@V((6*math.cos(a), 6*math.sin(a), 19.4)), .45, 'fer_noir', n=6)
    tour('Croix', [(6.4,19), (6.4,19.9), (5.4,19.9), (5.4,19)], F, 'fer_noir', 16)
    lampe(F@V((0,0,19)), 45, (1.,.66,.28), 5.0, d=tuple(AVANT), angle=110)
    ancre('regard', F@V((0,0,17)), tuple(AVANT))
    # petit œil de service, plus haut, côté rue
    E2 = FM(24, 20, -1); F2 = repere(E2, AVANT)
    tour('Orbite2', [(8.6,0), (8.6,4), (7,5.4), (7,9), (7.8,9.4), (7.8,11), (5.8,11.2)], F2, 'laiton_mat', 20); couronne_vis(F2, 7.6, 5, .7, 4.4)
    tour('Iris2', [(.9,6), (.9,8), (2.2,8), (0,8.6)], F2, 'lampe', 10); tour('Lentille2', [(7.9,10.5), (3,11.8), (0,12.2)], F2, 'verre', 16); tour('Fond2', [(7.1,6), (0,6)], F2, 'trou', 14)
    lampe(F2@V((0,0,13)), 14, (1.,.7,.34), 3.0, d=tuple(AVANT), angle=90)
# volet à charnière au-dessus de l'œil maître : son seul clin
VOLET = pivot('volet', FM(-15, 27, 5), CAISSE, None)
with pris(VOLET):
    H0 = FM(-15, 27, 5); F = repere(E, AVANT)
    pts = []; 
    for d in (5, 21):
        pts.append([F@V((19.6*math.cos(a), 19.6*math.sin(a), d-(2.5 if d > 10 else 0)*abs(math.cos(a)))) for a in np.linspace(math.radians(14), math.radians(166), 13)])
    if (pts[0][5]-E).dot(HAUT) < 0: pts = [[F@V((19.6*math.cos(a), 19.6*math.sin(a), d)) for a in np.linspace(math.radians(194), math.radians(346), 13)] for d in (5, 21)]
    n = len(pts[0]); maillage('Volet', pts[0]+pts[1], [[i, i+1, n+i+1, n+i] for i in range(n-1)], 'fer_noir')
    for i in (0, n-1): tige(pts[0][i], pts[1][i], .8, 'fer_noir')
    tube([pts[1][i] for i in range(n)], 1.3, 'laiton', 'Ourlet', 6)
    tige(pts[0][0], pts[0][n-1], 1.0, 'acier', 'Axe_volet')
with pris(CAISSE):
    # trou de visite au flanc d'entretien, joint boulonné, coulures de tartre : le visage reste libre
    tv, sv = math.radians(166), -70.; nv_ = N(tv); G = repere(P(sv, tv, RC-.3), nv_)
    tour('Visite', [(16,0), (16,3.0), (14.4,4.2), (11.6,4.2), (11,3.0), (6,3.8), (0,5.0)], G, 'tole', 22); couronne_vis(G, 13, 12, 1.2, 4.2, 'acier')
    tige(P(sv-9, tv, RC+5.4), P(sv+9, tv, RC+5.4), 1.3, 'fonte', 'Poignee_visite'); [tige(P(sv+d, tv, RC+2), P(sv+d, tv, RC+6), 1.1, 'fonte') for d in (-8, 8)]
    for ds, l in ((-8, .42), (1, .6), (9, .3)):
        tuyau('Tartre', [P(sv+ds, tv+.3, RC+.2), P(sv+ds+1.6, tv+.3+l*.3, RC+.2), P(sv+ds-.4, tv+.3+l*.65, RC+.2), P(sv+ds+.8, tv+.3+l, RC+.2)], 1.3, 'pierre', rayons=[1.5, .9, .7, .1], n=4, lisse=False)
    # museau : bouche de boues à ouïes, sous les yeux, d'où part la purge
    Mu = FM(0, -23, -1); Fm_ = repere(Mu, AVANT)
    tour('Museau', [(15,-1), (15,2), (12.6,4), (11.4,9), (13.6,11), (13.6,14), (11,15.6), (9.8,12)], Fm_, 'cuivre', 24); couronne_vis(Fm_, 13.8, 10, 1.1, 2.4, 'laiton')
    tour('Fond_museau', [(10,12), (0,12)], Fm_, 'trou', 16)
    for dz in (-6, -2, 2, 6): w = math.sqrt(11**2-dz**2); tige(Fm_@V((-w, dz, 14.4)), Fm_@V((w, dz, 14.4)), .8, 'fer_noir')
    vapeur(Fm_@V((0,-7,16)), tuple(AVANT+V((0,0,-.3))), debit=.12, taille=.05, vitesse=.4, rythme=.25)
    # greffe sur le fond : pièce de tôle rivetée de travers, et le numéro d'épreuve frappé dessus
    G_ = [FM(x, z, .25) for x in np.linspace(19, 39, 5) for z in np.linspace(-13, 5, 5)]
    maillage('Greffe_front', G_, [[i*5+j, (i+1)*5+j, (i+1)*5+j+1, i*5+j+1] for i in range(4) for j in range(4)], 'tole_rouillee')
    bord = [FM(x, z, .6) for x, z in [(19+5*i, -13) for i in range(4)]+[(39, -13+4.5*i) for i in range(4)]+[(39-5*i, 5) for i in range(4)]+[(19, 5-4.5*i) for i in range(4)]]
    rivets(bord, [AVANT]*len(bord), 1.1, 'bronze')
    plaque_id(FM(27, 33, 1.2), AVANT, [('ÉPR 30 B', 2.4)], 17, 5, 'laiton_mat', haut=HAUT)
    # purge du museau : robinet au point bas, bec coudé
    B = FM(0, -43.5, 2)
    conduite([B, B+AVANT*10, B+AVANT*16+V((0,0,-6)), B+AVANT*16+V((0,0,-20))], 2.4, 'cuivre', coude=4)
    robinet(B+AVANT*6, AVANT, -UX, 1.9, 'bronze')
    vapeur(B+AVANT*16+V((0,0,-22)), (0,-.5,-1), debit=.35, taille=.08, vitesse=.8, rythme=.35)
    tour('Gobelet', [(0,0), (4,0), (4.6,7), (4,7), (3.4,1)], Matrix.Translation(B+AVANT*16+V((0,0,-26.5))), 'cuivre', 14); tige(B+AVANT*16+V((4,0,-22)), (-12, -162, 62), .9, 'fer_noir')
    # butoir de museau : lame de fer sur deux bras, anneau de remorque
    for s in (1,-1):
        tube([(s*32, -134, 58), (s*34, -154, 58), (s*34, -162, 62)], 2.8, 'fer_noir', 'Bras_butoir', 8)
        disque('Tampon', (s*34, -166, 63), UY, 7, 5, 'fonte', 1.2, 14); couronne_vis(repere((s*34, -168.6, 63), -UY), 4.4, 4, .8)
    tige((-42, -162, 62), (42, -162, 62), 3.0, 'fer_noir', 'Lame_butoir', 10)
    tuyau('Anneau_remorque', [V((6*math.cos(a), -168+6*math.sin(a), 56)) for a in np.linspace(0, 2*math.pi, 17)], 1.4, 'acier', lisse=False, bouts=False, n=7)
    tige((0, -162, 62), (0, -163, 56), 1.8, 'fer_noir')
    # fanal de route sous le museau, sa batterie sur le châssis
    lampe_ampoule((-20, -150, 75), (0,-1,-.15), 3.2, puissance=55., portee=8.0); tige((-20, -151.5, 75), (-28, -134, 59), 1.2, 'fer_noir')
    tour('Siege_ampoule', [(0,2.6), (2.2,2.6), (2.2,3.3), (0,3.3)], repere((-20,-150,75), (0,-1,-.15)), 'laiton', 10)
    boite('Accu', (-22, -112, 52), (14, 18, 10), 'peinture_noire', .8); tetes([V((x, -121.2, 55)) for x in (-27,-17)], -UY, 1.2, 'laiton')
    flexible([(-17, -121, 54), (-12, -138, 64), (-20, -147, 73)], .7, 'fer_noir')

# lèvre basse : une mâchoire de fer sous la bouche de boues, elle claque quand la porteuse parle
LEVRE = pivot('levre', Mu+AVANT*9, CAISSE, UX)
with pris(LEVRE):
    A_ = np.linspace(math.radians(202), math.radians(338), 9)
    R_ = [[Mu+AVANT*d_+(UX*math.cos(a_)+HAUT*math.sin(a_))*r_ for a_ in A_] for d_, r_ in ((9, 16.8), (17, 16.4))]
    maillage('Levre', R_[0]+R_[1], [[i, i+1, 10+i, 9+i] for i in range(8)], 'laiton_mat')
    tube(R_[1], 1.5, 'laiton', 'Ourlet_levre', 6, k=17)
    for i in (1, 3, 5, 7): tige(R_[1][i], R_[1][i]+HAUT*3.2+AVANT*.3, .9, 'acier_poli', 'Dent')
    for i in (0, 8):
        c_ = R_[0][i]; tige(c_, Mu+AVANT*9+(c_-(Mu+AVANT*9))*.6, 1.0, 'fer_noir', 'Bras_levre'); disque('Axe_levre', c_, UX, 2.4, 2.6, 'laiton', .4, 8)

# paupière du petit œil : sourcil asymétrique
PAUP = pivot('paupiere', E2+AVANT*4+HAUT*8.8, CAISSE, None)
with pris(PAUP):
    A_ = np.linspace(math.radians(20), math.radians(160), 9)
    R_ = [[E2+AVANT*d_+(UX*math.cos(a_)+HAUT*math.sin(a_))*r_ for a_ in A_] for d_, r_ in ((4, 9.6), (13, 10.6))]
    maillage('Paupiere', R_[0]+R_[1], [[i, i+1, 10+i, 9+i] for i in range(8)], 'fer_noir')
    tube(R_[1], 1.0, 'laiton', 'Ourlet_paupiere', 5, k=13)
    for i in (0, 8): tige(R_[0][i], R_[1][i], .7, 'fer_noir')
    tige(R_[0][0], R_[0][8], .7, 'acier', 'Axe_paupiere')

# ================= manomètre Ø 250 au flanc rue, 22 entailles, aiguille indépendante
TH_M = math.radians(14); SM = -68.
NM = (N(TH_M)+V((0,-.28,0))).normalized(); CM = P(SM, TH_M, RC+9)
with pris(CAISSE):
    tour('Col_cadran', [(10,-13), (9,-8), (9,-2), (12,0)], repere(CM, NM), 'bronze', 20)
    couronne_vis(repere(P(SM, TH_M, RC+.6), N(TH_M)), 12, 6, 1.0); tour('Fond_cadran', [(0,-1.5), (13.6,-1.5), (13.6,-.4), (0,-.4)], repere(CM, NM), 'laiton_mat', 24)
    FC = repere(CM, NM)
    tour('Platine_cadran', [(0,-.6), (18,-.6), (18,1.0), (16.6,2.2), (15.4,2.2), (14.6,.8), (0,.8)], FC, 'fer_noir', 8)
    couronne_vis(FC, 16.2, 8, 1.2, 2.0, 'laiton', a0=.4)
    av = set(bpy.data.objects)
    cadran(FC, 12.5, 25, 16.3, 19.4, divisions=25)
    needle = [o for o in set(bpy.data.objects)-av if o.name.startswith('Aiguille')]
    for o in set(bpy.data.objects)-av: o['suie'] = .02   # la face est essuyée chaque matin
    for o in needle: o.data.materials.clear(); o.data.materials.append(M['peinture_rouge']); o.scale = (1.15, 4.0, 1.3)
    # entailles : une par injection, de 16,3 à 20 bar, sur la lunette
    up = FC.to_3x3().inverted()@UZ; au = math.atan2(up.y, up.x)
    for k in range(22):
        v = 16.3+k*3.7/21; a = au+math.radians(135-270*v/25)
        Mk = FC@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((13.4, 0, 7.95))
        maillage('Entaille', [Mk@V((x_, y_, 0)) for x_, y_ in ((-.8,-.22), (.8,-.22), (.8,.22), (-.8,.22))], [[0,1,2,3]], 'encre')
    couronne_vis(FC, 14.6, 4, .8, 6.0, 'laiton', a0=.78)
    plaque_id(P(SM, math.radians(-8), RC+1.2), N(math.radians(-8)), [('PV 0023', 2.6)], 20, 5.6)
    tube([P(SM-6, math.radians(34), RC), P(SM-10, math.radians(30), RC+7), CM-NM*7+HAUT*6], 1.0, 'cuivre', 'Prise_bourdon', 6)
AIG = pivot('aiguille', CM, CAISSE, NM)
for o in needle: attacher({o}, AIG)

# ================= minuterie de dosage au flanc rue : barillet, deux étages de multiplication, moulinet-frein.
# Elle ouvre le pointeau pendant les 150 s d'une injection : le train se voit, à hauteur d'œil d'enfant de forge.
XT = 58.; MD = .8
def axe_x(nom, F, mat, z_, m=MD, ep=2.6, tours=0., k_={}):
    return roue(nom, m, z_, ep, F, mat, 0, **k_)
F1 = base3((XT, -29, 83), UY, UX)
F2, ph2 = engrener(F1, MD, 40, 14, math.radians(6))
F2b = Matrix.Translation((3.6, 0, 0))@F2
F3, ph3 = engrener(F2b, MD, 30, 12, math.radians(-52))
C1, C2, C3 = (F.to_translation() for F in (F1, F2, F3))
MIN_ = [pivot(f'minuterie_{i}', c, CAISSE, UX) for i, c in enumerate((C1, C2, C3))]
with pris(MIN_[0]):
    roue('Barillet_40', MD, 40, 3.6, F1, 'laiton', 0, trou=2.6, bras=5, moyeu=5.0, k=1)
    disque('Barillet', C1+UX*3.8, UX, 7.6, 4.2, 'cuivre', .8, 16); anneau('Carre_remontoir', C1+UX*6.8, UX, 0, 2.4, 2.8, 'acier_poli', .3, 4); couronne_vis(repere(C1+UX*5.9, UX), 5.4, 10, .9, 0., 'laiton')
with pris(MIN_[1]):
    roue('Pignon_14', MD, 14, 3.4, F2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', 0, trou=.9, k=2)
    roue('Roue_30', MD, 30, 3.0, F2b, 'laiton', 0, trou=2.0, bras=4, moyeu=3.6, k=1)
    disque('Ecrou_30', C2+UX*5.6, UX, 2.8, 2.2, 'laiton_mat', .3, 6)
with pris(MIN_[2]):
    roue('Pignon_12', MD, 12, 3.4, F3@Matrix.Rotation(ph3, 4, 'Z'), 'acier', 0, trou=.9, k=2)
    for a_ in (0, math.pi):   # ailettes du moulinet : l'air freine le train
        d_ = V((0, math.cos(a_), math.sin(a_))); tige(C3+UX*4.2, C3+UX*4.2+d_*9, .5, 'acier', 'Bras_moulinet')
        boite('Ailette', (0,0,0), (.8, 6, 4.4), 'cuivre', .2, Matrix.Translation(C3+UX*4.2+d_*8)@Matrix.Rotation(a_, 4, 'X'))
    disque('Moyeu_moulinet', C3+UX*4.2, UX, 1.8, 2.4, 'laiton', .3, 8)
with pris(CAISSE):
    # platine découpée, portée par deux potences sur le longeron ; arbres traversants
    contour = [(-49, 68), (-20, 63), (-2, 58), (19, 64), (19, 76), (10, 98), (-6, 104), (-34, 104), (-50, 90)]
    plaque('Platine_minuterie', [contour], 1.6, Matrix(((0,0,1,XT-5.2),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'fer_noir', .3)
    for i in range(len(contour)): tige((XT-4.6, *contour[i]), (XT-4.6, *contour[(i+1) % len(contour)]), .8, 'laiton', 'Jonc_platine')
    for y, z in contour: vis((XT-4.4, -14+(y+14)*.9, 83+(z-83)*.9), UX, 1.3, 'laiton')
    for c in (C1, C2, C3): anneau('Cercle_arbre', V((XT-4.2, c.y, c.z)), UX, 3.6, 5.0, .8, 'laiton_mat', .2, 10); tige(V((XT-6, c.y, c.z)), c+UX*5.6, .9, 'acier_poli', 'Arbre_minuterie'); disque('Coussinet', V((XT-4, c.y, c.z)), UX, 2.2, 1.6, 'bronze', .3, 8)
    for y in (-40, -16): tube([V((32, y, 62)), V((46, y, 64)), V((XT-5.6, y, 72))], 1.6, 'fer_noir', 'Potence_minuterie', 6)
    # sortie : came et tringle vers le câble du pointeau
    tube([V((XT-5.6, -8, 102)), V((53, 2, 126)), P(SM+44, math.radians(40), RC+3), V((-6, 0, zc(0)+RC+5)), V((-25, -14, zc(-14)+RC+4))], 1.1, 'cuivre', 'Cable_minuterie', 5)
def minuterie(a):
    """a : angle du barillet en degrés"""
    tourner(MIN_[0], x=a); tourner(MIN_[1], x=-a*40/14); tourner(MIN_[2], x=a*40/14*30/12)

# ================= flanc rue : plaque du tarif et tringle de rang au-dessus de la laine
with pris(CAISSE):
    th = math.radians(36); s0 = 14.
    Pp = P(s0, th, RC+5.6); plaque_id(Pp, N(th), [('1 TH LE KILO.', 8.6), ('0,4 LE DÉPLACEMENT.', 5.4)], 84, 24, 'laiton_mat', haut=HAUT)
    for ds in (-37, 37):
        for dt in (-.11, .11): tige(P(s0+ds, th+dt, RC-.5), P(s0+ds, th+dt, RC+5.8), 1.1, 'fer_noir')
    th2 = math.radians(19)
    tige(P(-12, th2, RC+6), P(48, th2, RC+6), 1.2, 'fer_noir', 'Tringle')
    for x in (-13, 49):
        tige(P(x, th2, RC-.5), P(x, th2, RC+7), 1.5, 'fer_noir'); disque('Butee', P(x, th2, RC+6), AX, 2.4, 2.2, 'fonte', .4, 8)
    for i, x in enumerate((-7, 4, 24, 35)):
        c = P(x, th2, RC+6); disque('Jeton', c, AX, 4.0, 1.6, 'laiton' if i == 0 else 'fer_noir', .3, 14); anneau('Bague_jeton', c, AX, 1.3, 2.2, 2.6, 'bronze', .2, 10)

# ================= dôme de vapeur, soupape double, multiplicateur d'huile
def top(y, r=RC): s = (y-C0.y)/math.cos(TA); return P(s, math.pi/2, r)
YD = 74.
with pris(CAISSE):
    D = top(YD, RC-1)
    tour('Dome', [(22,0), (22,3), (18.5,5), (18.5,12), (15,17), (8,20), (0,21)], repere(D, HAUT), 'cuivre', 28)
    couronne_vis(repere(D, HAUT), 20.4, 14, 1.1, 3.4, 'laiton')
    tour('Cercle_dome', [(19,9), (19.8,9.4), (19.8,11), (19,11.4)], repere(D, HAUT), 'laiton', 28)
    # soupapes jumelles à ressort, leviers
    SOUP = []
    for k, x in enumerate((-31, -17)):
        b = top(46, RC-2)+UX*x*.55
        b = V((x*.9, 46, zc(46)+math.sqrt(max(RC**2-(x*.9)**2, 0))-2))
        tour('Siege_soupape', [(5.5,0), (5.5,3), (3.6,4), (3.6,11), (4.8,12), (4.8,14), (2,15)], Matrix.Translation(b), 'laiton', 16); couronne_vis(repere(b+V((0,0,3)), UZ), 4.5, 4, .7)
        ressort(b+V((0,0,15)), b+V((0,0,24)), 2.4, .55, 4); tige(b+V((0,0,13)), b+V((0,0,27)), .8, 'acier_poli')
        tige(b+V((0,8,3)), b+V((0,8,26)), 1.1, 'fer_noir', 'Potence'); 
        SOUP.append((b, k))
    vapeur(V((-22, 46, 215)), (-.2,0,1), debit=.25, taille=.07, vitesse=1.1, rythme=.4)
    # multiplicateur d'huile 10:1 : gros cylindre vapeur, petit cylindre huile, couché sur l'épaule avant
    M0 = V((-26, -66, zc(-66)+49))
    tour('Cyl_multi', [(0,0), (11,0), (12,2), (12,4), (10,5), (10,24), (12,25), (12,28), (0,28)], repere(M0, UY), 'fonte', 20); couronne_vis(repere(M0+UY*28, UY), 9, 8, .9)
    couronne_vis(repere(M0, -UY), 9, 8, .9)
    tour('Cyl_huile', [(5,28), (6,30), (4.4,31), (4.4,46), (6,47), (6,50), (0,50)], repere(M0, UY), 'laiton', 16)
    for y in (6, 22): boite('Selle_multi', M0+V((2, y, -11)), (18, 5, 8), 'fonte', .8)
    conduite([M0+V((0,4,10)), M0+V((0,4,17)), M0+V((8,34,17)), V((-12, -22, zc(-22)+52))], 1.6, 'cuivre', coude=4)
    bride(M0+V((0,4,13)), UZ, 1.6, n=4)
    tour('Godet_huile', [(3,0), (3,6), (4,7), (4,9), (0,10)], Matrix.Translation(M0+V((0,38,4))), 'verre_ambre', 12)
    ORIG_H = M0+V((0,50,0))

# ================= lance : trois segments de 140 cm repliés en Z, sur une tourelle
XL = 6.; FOOT = V((XL, YD, zc(YD)+RC+14))
L = 140.
TOUR_L = pivot('tourelle_lance', (XL, YD, FOOT.z-6), CAISSE)
S1 = pivot('lance_1', FOOT, TOUR_L)
E1 = V((XL, YD-L, FOOT.z+1))                     # rotule de coude
S2 = pivot('lance_2', (XL, E1.y, E1.z+6), S1)
W2 = V((XL, YD-4, FOOT.z+13))
S3 = pivot('lance_3', (XL, W2.y, W2.z+6), S2)
BOUT = V((XL, W2.y-L+10, W2.z+9))
TETE = pivot('tete_bec', BOUT, S3)
BAGUE = pivot('bague', BOUT+V((0,-8,7)), TETE, (0,-.6,.8))
def segment(a, b, cote=1, r=2.3):
    a, b = V(a), V(b); d = (b-a).normalized(); h = d.orthogonal(); h = (UZ-d*d.z).normalized()
    L_ = (b-a).length; g0, g1 = a+d*14, b-d*14
    tube([a, b], r, 'cuivre', 'Lance_tube', 8, k=2)
    tour('Calorifuge', [(r,0), (r+1.6,1.5), (r+1.6,(g1-g0).length-1.5), (r,(g1-g0).length)], repere(g0, d), 'email_blanc', 10)
    for t in (.08, .5, .92):
        anneau('Collier_lance', g0.lerp(g1, t), d, r+1.0, r+2.2, 3.0, 'peinture_rouge' if t != .5 else 'laiton', .3, 8)
    flexible([a+d*8+UX*cote*5.2, a.lerp(b,.33)+UX*cote*5.4, a.lerp(b,.66)+UX*cote*5.2, b-d*8+UX*cote*5.2], .85, 'fer_noir', pas=18)
def rotule(c, r=6.4, n_vis=6):
    c = V(c)
    tour('Rotule', [(0,-7), (r*.7,-7), (r*.8,-5.6), (r,-4.6), (r,4.6), (r*.8,5.6), (r*.7,7), (0,7)], repere(c, UX), 'bronze', 14)
    for s in (1,-1):
        couronne_vis(repere(c+UX*s*7, UX*s), r*.55, n_vis, .7); tour('Presse_etoupe', [(3,0), (3,1.8), (2,3), (0,3.2)], repere(c+UX*s*6.6, UX*s), 'laiton', 6)
    graisseur(c+UX*4+UZ*(r-.6), UZ, 1.0)
# tourelle : couronne dentée z36 sur le pied, pignon z12 d'orientation
with pris(TOUR_L):
    z0 = FOOT.z-6
    tour('Pivot_lance', [(11,-9), (11,-4), (7,-2), (7,3), (8.4,4), (8.4,6), (0,6)], Matrix.Translation((XL, YD, z0)), 'fonte', 20)
    roue('Couronne_orient', .4, 36, 3.0, Matrix.Translation((XL, YD, z0-1.0)), 'laiton', 0, trou=7.2, k=1)
    for s in (1,-1):
        boite('Joue_pied', (XL+s*8, YD, FOOT.z-1), (2.6, 9, 14), 'fer_noir', .8); couronne_vis(repere((XL+s*9.4, YD, FOOT.z), UX*s), 3.4, 4, .7)
PIGN = pivot('pignon_orient', (XL-9.6, YD, FOOT.z-7), CAISSE, UZ)
with pris(PIGN):
    roue('Pignon_orient', .4, 12, 3.4, Matrix.Translation((XL-9.6, YD, FOOT.z-7)), 'acier', 0, trou=.9)
    tige((XL-9.6, YD, FOOT.z-14), (XL-9.6, YD, FOOT.z-3), 1.0, 'acier_poli')
with pris(CAISSE):
    boite('Moteur_orient', (XL-13, YD, FOOT.z-14), (9, 11, 7), 'fonte', 1.2); graisseur((XL-13, YD-6, FOOT.z-13), -UY, .9)
    boite('Socle_orient', (XL-9, YD, FOOT.z-18), (12, 8, 6), 'fonte', 1.0)
with pris(S1):
    rotule(FOOT, 7.2)
    segment(FOOT+V((0,-4,0)), E1+V((0,4,0)), -1, 2.5)
    rotule(E1+V((0,0,3)), 7.2)
    boite('Corne_1', FOOT+V((0,-30,-5)), (3, 7, 7), 'fer_noir', .8)
with pris(S2):
    rotule((XL, E1.y, E1.z+9), 5.4)
    segment((XL, E1.y+3.5, E1.z+9.5), (XL, W2.y-3.5, W2.z+1), 1)
    rotule((XL, W2.y, W2.z+2), 6.4)
with pris(S3):
    rotule((XL, W2.y, W2.z+9), 5.0)
    a = V((XL, W2.y-3.5, W2.z+9)); segment(a, BOUT, -1, 2.1)
    # bec levé : coude vers le ciel, corps du pointeau
with pris(TETE):
    tube([BOUT, BOUT+V((0,-6,1.5)), BOUT+V((0,-9,8))], 2.3, 'cuivre', 'Col_de_bec', 10)
    disque('Rotule_bec', BOUT, UX, 4.4, 8, 'bronze', .8, 12); couronne_vis(repere(BOUT+UX*4, UX), 2.8, 4, .6); couronne_vis(repere(BOUT-UX*4, -UX), 2.8, 4, .6)
with pris(BAGUE):
    F = repere(BOUT+V((0,-7,5)), (0,-.6,.8))
    tour('Tete_baionnette', [(2.6,0), (5.6,.5), (5.6,6), (4.4,7), (4.4,9), (6.2,9.5), (6.2,13), (4.6,14), (3.2,14)], F, 'acier', 20)
    tour('Cone_bec', [(3.6,12), (2.4,18), (1.4,19), (1.2,14)], F, 'laiton', 16); tour('Bouche_bec', [(1.3,17.6), (0,17.6)], F, 'trou', 10)
    for k in range(3):
        a = k*2.094; tige(F@V((4.4*math.cos(a), 4.4*math.sin(a), 11)), F@V((7.4*math.cos(a), 7.4*math.sin(a), 11)), 1.0, 'acier_poli', 'Ergot', 8)
        tige(F@V((6.2*math.cos(a+1), 6.2*math.sin(a+1), 2)), F@V((6.2*math.cos(a+1), 6.2*math.sin(a+1), 8)), .8, 'peinture_rouge', 'Poignee_bague', 6)
    couronne_vis(F, 4.6, 6, .5, 6.0)
    BOUCHE = F@V((0,0,19))
# vérin de levée (entre dôme et premier segment)
with pris(CAISSE): boite('Chape_levee', (XL+10, YD-8, FOOT.z-15), (6, 9, 8), 'fonte', 1.0)
with pris(S1): boite('Chape_lance', (XL+7, YD-34, FOOT.z-1), (6, 6, 5), 'fer_noir', .8)
pr = verin((XL+10, YD-8, FOOT.z-12), (XL+9.4, YD-34, FOOT.z-1), 6.4, 2.6, .35, pivots=(CAISSE, S1))
# vérins à chaîne des rotules : pignon calé sur le segment aval, vérin couché sur l'amont, la tige tire la chaîne
def verin_chaine(joint, amont, aval, sens):
    j = V(joint); x = XL+9.4*sens; r = None
    with pris(aval):
        o, r = pignon_chaine((x, j.y, j.z), UX, 14, pas=2.54, ep=1.3, mat='acier'); couronne_vis(repere((x+.7*sens, j.y, j.z), UX*sens), 3.0, 5, .6)
        tige((XL, j.y, j.z), (x+1.2*sens, j.y, j.z), 1.4, 'acier_poli')
    return x, r
for joint, amont, aval, sens, dirn, lg in (((XL, E1.y, E1.z+6), S1, S2, 1, 1, 42), ((XL, W2.y, W2.z+6), S2, S3, -1, -1, 40)):
    x, r = verin_chaine(joint, amont, aval, sens)
    jy, jz = joint[1], joint[2]; y0 = jy+dirn*16; y1 = y0+dirn*lg
    COUL = pivot(f'coulisseau_{sens}', (x, y0, jz-r), amont)
    with pris(amont):
        F = repere((x, y0+dirn*6, jz-r), (0, dirn, 0))
        tour('Fut_chaine', [(0,0), (3.4,0), (4,1), (4,3), (3,3.6), (3,lg-9), (4,lg-8), (4,lg-6), (0,lg-5)], F, 'fer_noir', 14); couronne_vis(F, 2.6, 4, .6, 3.2)
        for d in (10, lg-6): boite('Patte_fut', (x-4*sens, y0+dirn*d, jz-r), (8, 3, 4), 'fer_noir', .4)
        tube([(x, y0+dirn*9, jz-r+3.4), (x-3*sens, y0+dirn*6, jz-r+8), (XL+3.6*sens, y0+dirn*3, jz-r+6)], .7, 'fer_noir', 'Huile', 6)
        chaine([(x, jy-dirn*r*.0, jz+r), (x, jy-dirn*r*.72, jz+r*.72), (x, jy-dirn*r, jz), (x, jy-dirn*r*.72, jz-r*.72), (x, jy, jz-r)], pas=2.54, w=1.5, ferme=False, mat='fer_noir')
        tige((x, jy, jz+r), (x, y0+dirn*lg*.7, jz+r), .5, 'fer_noir', 'Ancre_chaine', 6)
        tige((x, y0+dirn*lg*.7, jz-r), (x, y0+dirn*lg*.7, jz+r+.6), .8, 'fer_noir', 'Etrier_chaine', 6)
    with pris(COUL):
        tige((x, jy, jz-r), (x, y0+dirn*10, jz-r), .9, 'acier_poli', 'Tige_chaine'); disque('Chape_chaine', (x, y0-dirn*2, jz-r), UX, 2.0, 2.6, 'acier', .4, 10)
    globals()['COUL_%d' % (1 if sens > 0 else 2)] = (COUL, dirn, r)
# fourches de repos sur le dos, et cales entre segments
with pris(CAISSE):
    for y in (-42, 16):
        zt = FOOT.z-3.4; b = top(y, RC-1)
        tige(b, V((XL, y, zt-7)), 2.4, 'fer_noir', 'Pied_fourche', 10); disque('Semelle', b+HAUT*1.2, HAUT, 7, 2.6, 'fonte', .6, 14); couronne_vis(repere(b+HAUT*2.5, HAUT), 5, 4, .8)
        tube([(XL-10, y, zt+6), (XL-9, y, zt-4), (XL, y, zt-7), (XL+9, y, zt-4), (XL+10, y, zt+6)], 1.7, 'fer_noir', 'Fourche', 8)
        anneau('Garniture', (XL-10, y, zt+6), UZ, 0, 2.6, 2.0, 'laiton', .4, 8); anneau('Garniture', (XL+10, y, zt+6), UZ, 0, 2.6, 2.0, 'laiton', .4, 8)
with pris(S1):
    for y in (-30, 40): tige((XL, y, FOOT.z+1.4), (XL, y, FOOT.z+9), 1.1, 'fer_noir', 'Cale_1')
with pris(S2):
    for y in (-24, 34): tige((XL, y, FOOT.z+10), (XL, y, FOOT.z+19), 1.1, 'fer_noir', 'Cale_2')
# conduite souple de vapeur : du dôme au pied de lance, vanne d'isolement, pointeau au volant Ø 70
with pris(CAISSE):
    q = V((XL-16, YD+17, zc(YD+17)+RC+2))
    tube([V((XL-8, YD+8, zc(YD)+RC+16)), V((XL-18, YD+19, FOOT.z-4)), V((XL-14, YD+14, FOOT.z+3)), FOOT+V((-7,4,1))], 2.6, 'cuivre', 'Pied_vapeur', 10)
    bride(V((XL-17.6, YD+18.6, FOOT.z-5)), (0,.2,1), 2.6, n=6)
    volant((XL-27, YD+19, FOOT.z-4), (-1,0,0), 4.6, 'peinture_rouge', 3, tige=9); disque('Corps_pointeau', (XL-18.5, YD+19, FOOT.z-4), UX, 4.2, 5, 'bronze', .8, 14)
    robinet((XL-20, YD+20, FOOT.z-18), UZ, -UX, 1.5, 'laiton'); conduite([(XL-18, YD+19, FOOT.z-7), (XL-20, YD+20, FOOT.z-13), (XL-20, YD+20, FOOT.z-28)], 1.5, 'cuivre', coude=3)
    vapeur((XL-20, YD+20, FOOT.z-30), (-.3,0,-1), debit=.12, taille=.03, vitesse=.4, genre='goutte', rythme=.6)
    # câble de commande du pointeau jusqu'au treuil de manœuvre
    tube([(XL-27, YD+19, FOOT.z-8), (XL-32, YD-4, FOOT.z-12), (-24, 16, zc(16)+RC+4), (-26, -16, zc(-16)+RC+3)], .45, 'acier', 'Cable_pointeau', 6)
    tour('Treuil', [(0,0), (5,0), (5,2), (2.6,3), (2.6,8), (5,9), (5,11), (0,11)], repere((-32, -16, zc(-16)+RC+1), UX), 'laiton_mat', 14); boite('Console_treuil', (-27, -16, zc(-16)+RC-3), (9, 7, 6), 'fonte', .8)
    conduite([ORIG_H, ORIG_H+V((0,6,0)), V((-14, 8, zc(8)+RC+10)), V((-8, 40, zc(40)+RC+12)), V((XL-4, YD-16, FOOT.z-16))], .8, 'laiton', coude=3, ecrous=False)

# ================= croupe : prise de vapeur au col, niveau à verre, marchepied
with pris(CAISSE):
    PR = FB@V((0, -8, 19)); d = (AX+V((0,0,.25))).normalized(); F = repere(PR, d)
    tour('Col_prise', [(12,-2), (12,2), (8,3.4), (8,12), (10,13), (10,16), (7,16.5), (7,15)], F, 'laiton', 24); couronne_vis(F, 10, 8, 1.0, 2.2); couronne_vis(F, 8.6, 6, .8, 16.2)
    tour('Bouchon_rouge', [(7.6,15), (7.6,20), (5,21.4), (0,21.8)], F, 'peinture_rouge', 8)
    tuyau('Chainette', [F@V((8,0,18)), F@V((13,0,13))+V((0,0,-4)), F@V((9,0,3))], .5, 'acier', n=5)
    ancre('prise_vapeur', F@V((0,0,23)), tuple(d))
    # niveau à verre
    a = FB@V((26, 8, 17)); b = FB@V((26, -20, 17))
    zz = sorted((a, b), key=lambda p: p.z); a, b = zz
    for p in (a, b): tige(p-AX*9, p+AX*1, 1.5, 'laiton'); disque('Ecrou_niveau', p, AX, 2.6, 2.4, 'laiton', .4, 8)
    tige(a, b, 1.4, 'verre_ambre', 'Verre_niveau'); tige(a+UX*3, b+UX*3, .4, 'fer_noir'); tige(a-UX*3, b-UX*3, .4, 'fer_noir')
    for p in (a, b): tige(p-UX*3, p+UX*3, .5, 'fer_noir')
    boite('Marchepied', (-20, 164, 38), (30, 12, 2.4), 'plaque_sol', .4)
    for x in (-32, -8): tige((x, 164, 38), (x, 156, 54), 1.1, 'fer_noir')

# ================= moteur : deux cylindres sous la croupe, bielles, manivelles, pignon z20 / roue z60 m4
ECART = 16.; MV = .4
YV, ZV = YAR+ECART, ZA                        # vilebrequin derrière l'essieu
RM = 5.; LB = 22.                             # manivelle (course 100 mm), bielle
XC = (-17., 9.)                               # plans des deux cylindres
XG = 44.                                      # plan des engrenages, côté rue, derrière les rais
F_GR = base3((XG, YAR, ZA), UY, UX)
rg_ = roue('Roue_60', MV, 60, 3.4, F_GR, 'laiton', W, trou=3.5, bras=6, moyeu=5.4, k=1)
with pris(rg_): anneau('Moyeu_60', (XG, YAR, ZA), UX, 3.2, 6.0, 5.6, 'fonte', .6, 16); couronne_vis(repere((XG+2.8, YAR, ZA), UX), 4.8, 6, .7)
F_P, ph = engrener(F_GR, MV, 60, 20, 0.)
with pris(CAISSE):
    pg = roue('Pignon_20', MV, 20, 4.2, F_P@Matrix.Rotation(ph, 4, 'Z'), 'acier', -3*W, trou=1.4, k=2)
    tige((-30, YV, ZV), (XG+4.5, YV, ZV), 1.9, 'acier_poli', 'Vilebrequin', 10)
    disque('Ecrou_pignon', (XG+4.6, YV, ZV), UX, 2.8, 2.4, 'laiton', .5, 6)
    for x in (-27, 26):
        boite('Palier_vil', (x, YV, ZV+3), (5, 9, 13), 'bronze', 1.0); graisseur((x, YV, ZV+9.4), UZ, 1.1); boite('Chaise_vil', (x*1.14, YV, ZV+13), (5, 9, 14), 'fonte', .8)
MAN = []
for k, x in enumerate(XC):
    ph0 = k*math.pi/2
    mv = pivot(f'manivelle_{k}', (x, YV, ZV), CAISSE, None)
    pin = V((x, YV+RM*math.cos(ph0), ZV+RM*math.sin(ph0)))
    with pris(mv):
        for dx in (-3.2, 3.2):
            c0 = V((x+dx, YV, ZV)); d = pin-V((x, YV, ZV))
            plaque('Flasque_manivelle', [capsule(RM, 4.2, 2.8)], 2.2, base3(c0, d, UX), 'acier', .3)
            tour('Contrepoids', [(0,-1.3), (4.6,-1.3), (5,-.6), (5,.6), (4.6,1.3), (0,1.3)], repere(c0-d.normalized()*3.6, UX), 'fonte', 14)
        tige((x-4.6, pin.y, pin.z), (x+4.6, pin.y, pin.z), 1.5, 'acier_poli', 'Maneton')
    ych = pin.y+math.sqrt(LB**2-(pin.z-ZV)**2)     # crosse
    cr = pivot(f'crosse_{k}', (x, ych, ZV), CAISSE, None)
    bl = pivot(f'bielle_{k}', (x, pin.y, pin.z), CAISSE, None)
    with pris(bl):
        bielle(pin, (x, ych, ZV), UX, 3.0, 2.3, 3.4, 'acier')
    with pris(cr):
        boite('Crosse', (x, ych+1, ZV), (5.4, 5.6, 6), 'acier', .8); disque('Axe_crosse', (x, ych, ZV), UX, 1.3, 7.2, 'laiton', .3, 8)
        tige((x, ych+2, ZV), (x, ych+17, ZV), 1.3, 'acier_poli', 'Tige_piston')
    MAN.append((mv, cr, bl, ph0, pin, ych))
    with pris(CAISSE):
        y0 = YV+LB+10
        F = repere((x, y0, ZV), UY)
        tour('Cylindre', [(0,0), (5,0), (7.2,.6), (7.2,3), (5.6,3.4), (5.6,19), (7.2,19.4), (7.2,22), (4,23.4), (0,23.8)], F, 'fonte', 20)
        tour('Chemise_cyl', [(5.4,6), (5.9,6.3), (5.9,16.1), (5.4,16.4)], F, 'laiton', 16); couronne_vis(F, 5.8, 6, .8, 22.2); couronne_vis(repere((x, y0+.5, ZV), -UY), 6.1, 4, .8, a0=.78)
        tour('Presse_et', [(2.6,-2), (2.6,0), (1.4,0)], F, 'laiton', 8)
        for dz in (6.8, -6.8):
            for dx in (-4.5,): tige((x+dx, YV+10, ZV+dz*.45), (x+dx, ych+14, ZV+dz*.45), .7, 'acier', 'Glissiere_crosse', 6)
        boite('Tiroir', (x, y0+10, ZV+7.6), (7, 12, 5), 'bronze', 1.0); couronne_vis(repere((x, y0+10, ZV+11), UZ), 3.4, 4, .7)
        boite('Attache_cyl', (x, y0+12, ZV+13.5), (6, 8, 8), 'fonte', .8)
        conduite([(x, y0+12, ZV+10), (x+6, y0+14, ZV+16), (x+5, y0+10, 64)], 1.4, 'cuivre')
with pris(CAISSE):
    tige((-30, YV+LB+22, 55), (30, YV+LB+22, 55), 2.4, 'fer_noir', 'Traverse_moteur')
    boite('Bati_moteur', (-4, YV+44, 56), (44, 10, 4), 'fonte', .8)
    # admission : du dôme de vapeur, le long de la croupe, au régulateur puis aux tiroirs
    tube([V((14, YD+10, zc(YD)+RC+12)), V((30, 118, zc(118)+RC-2)), V((38, 142, 150)), V((34, 154, 92)), V((14, 156, 66)), V((9, 152, 60))], 2.4, 'cuivre', 'Admission', 10)
    bride(V((37.4, 144, 135)), (-.05,.1,-1), 2.4, n=6); robinet((35, 151.5, 108), (-.1,.15,-1), UX, 2.0, 'bronze')
    conduite([(9, 152, 60), (0, 156, 62), (-17, 152, 62)], 1.6, 'cuivre')
    # échappement : collecteur et tuyau qui remonte à la croupe, quatre coups par tour
    conduite([(-17, YV+LB+30, ZV+7), (-30, YV+LB+34, ZV+9), (-42, 152, 58), (-48, 148, 80)], 2.6, 'fer_noir')
    conduite([(9, YV+LB+30, ZV+7), (-4, YV+LB+36, ZV+10), (-30, YV+LB+34, ZV+9)], 2.0, 'fer_noir')
    tour('Pot_echap', [(2.6,0), (6,3), (6,14), (4,17), (4,20), (5,21)], repere((-48, 148, 79), (-.12,.15,1)), 'tole_rouillee', 16)
    vapeur((-51, 152, 103), (-.2,.4,1), debit=.7, taille=.1, vitesse=1.1, rythme=4.8)
    tige((-42, 150, 68), (-32, 140, 60), 1.0, 'fer_noir')

# ================= détails d'entretien et d'usure
with pris(CAISSE):
    # burette, seau de tresses de rechange
    tour('Burette', [(0,0), (4.6,0), (4.8,9), (2,12.4), (1.3,14), (1.9,14.4), (0,16)], Matrix.Translation((24, -128, 63)), 'cuivre', 14); tube([(24,-128,77), (25,-133,82), (27,-138,80)], .6, 'laiton', 'Bec_burette', 6); boite('Panier', (24, -128, 62), (13, 12, 2), 'fer_noir', .4); tige((24,-128,62), (32,-126,59), 1.2)
    for k in range(2): tuyau('Tresse_rechange', [V((-48-k*.8, 112+9*math.cos(a), 91+9*math.sin(a))) for a in np.linspace(0, 2*math.pi, 15)], 1.1, 'mailles', lisse=False, n=6, bouts=False)
    tige((-48, 112, 100), (-46, 112, zc(112)-22), 1.2, 'fer_noir', 'Patere'); tige((-52, 112, 100), (-42, 112, 100), 1.0, 'fer_noir')
    # râtelier côté entretien : deux tresses et une tête à baïonnette de rechange
    th_ = math.radians(163)
    for dt_ in (0,):
        tige(P(-8, th_, RC+4), P(52, th_, RC+4), 1.3, 'fer_noir', 'Ratelier')
        for s_ in (-6, 50): tige(P(s_, th_, RC-.5), P(s_, th_, RC+4.6), 1.3, 'fer_noir'); disque('Patte_ratelier', P(s_, th_, RC+.6), N(th_), 3.6, 1.4, 'fonte', .3, 8)
    for k, (s_, rr) in enumerate(((6, 11.), (20, 9.))):
        c_ = P(s_, th_, RC+4)-HAUT*(rr-1.2)+N(th_)*(2.2+k)
        tuyau('Tresse_flanc', [c_+AX*rr*math.sin(a)+HAUT*rr*math.cos(a)+N(th_)*(1.0*math.sin(2*a)+5*(1-math.cos(a))*.5) for a in np.linspace(0, 2*math.pi, 15)], 1.1, 'mailles', lisse=False, n=5, bouts=False)
        collier(c_+HAUT*rr, AX, 1.7, 'laiton')
    q_ = P(38, th_, RC+5.6)
    tige(q_, q_-HAUT*8, .6, 'acier'); tour('Tete_rechange', [(0,0), (4.4,0), (4.4,5), (3.2,6), (3.2,8), (5,8.5), (5,12), (2.4,15), (0,15.4)], repere(q_-HAUT*7.4, -HAUT), 'acier', 12)
    for d_ in (-1, 1): tige(q_-HAUT*18+AX*d_*3, q_-HAUT*18+AX*d_*7.4, .9, 'laiton', 'Ergot_rechange', 6)
    # marchepied latéral côté entretien
    balayage('Lisse_flanc', [P(x, math.radians(198), RC+6) for x in (-96, -40, 30, 92)], [(-1.2,-1.2), (1.2,-1.2), (1.2,1.2), (-1.2,1.2)], 'laiton_mat')
    for x in (-92, -30, 36, 88): tige(P(x, math.radians(198), RC-.5), P(x, math.radians(198), RC+6), 1.0, 'fer_noir')
    # coulures de tartre sous le dôme
    for t, s0, l in ((.95, 76, .5), (2.2, 66, .6), (1.15, -52, .35)):
        sgn = 1 if t < math.pi/2 else -1
        tuyau('Tartre_dos', [P(s0, t, RC+.2), P(s0+2.6, t-sgn*l*.34, RC+.2), P(s0+.4, t-sgn*l*.67, RC+.2), P(s0+1.6, t-sgn*l, RC+.2)], 1.3, 'pierre', rayons=[1.6, .9, .6, .1], n=4, lisse=False)
vapeur(tuple(P(18, 0, 56)), (1,0,.3), debit=.15, taille=.25, vitesse=.25, genre='chaleur', parent=CAISSE)

# ================= ancres
for i, y in enumerate((20, 66, 112, 158)): ancre('file', (222, y, 0), (-1,0,0), rang=i)
ancre('interaction', (212, 12, 132), (1,0,0), action='injection')
ancre('assise', (64, 2, 100), (1,0,0)); ancre('assise', (64, 42, 102), (1,0,0))

# ================= cycles
def ss(x): x = max(0., min(1., x)); return x*x*(3-2*x)
LEV = []
for b, k in SOUP:
    p = pivot(f'levier_{k}', b+V((0,8,26)), CAISSE, None)
    with pris(p):
        tige(b+V((0,11,26)), b+V((0,-13,27)), .8, 'acier', 'Levier'); disque('Poids_levier', b+V((0,-13,24)), UZ, 3.4 if k == 0 else 2.6, 5, 'fonte', .8, 12)
        tige(b+V((0,-13,24)), b+V((0,-13,27)), .5, 'acier'); disque('Axe_levier', b+V((0,8,26)), UX, 1.4, 3.6, 'laiton', .3, 8)
    LEV.append(p)
def lance(y=0., a1=0., a2=0., a3=0., bague=0., a4=0.):
    """y : orientation de la tourelle vers la rue ; a1 : levée du 1er segment ; a2, a3 : ouverture des rotules"""
    tourner(TOUR_L, z=y); tourner(PIGN, z=-y*3); tourner(S1, x=-a1); tourner(S2, x=a2); tourner(S3, x=a3); tourner(BAGUE, z=bague); tourner(TETE, x=a4)
    for (p, d, r), ang in ((COUL_1, a2), (COUL_2, -a3)):
        placer(p, dy=d*r*math.radians(ang)*(1))
def moteur(a):
    """a : angle de vilebrequin en radians"""
    for mv, cr, bl, ph0, pin, ych in MAN:
        t = a+ph0; py = YV+RM*math.cos(t); pz = ZV+RM*math.sin(t); yc = py+math.sqrt(LB**2-(pz-ZV)**2)
        tourner(mv, x=math.degrees(a)); placer(cr, dy=yc-ych)
        ang = math.atan2(ZV-pz, yc-py); ang0 = math.atan2(ZV-pin.z, ych-pin.y)
        placer(bl, dy=py-pin.y, dz=pz-pin.z, rx=math.degrees(ang-ang0))
def leviers(a, b): tourner(LEV[0], x=a); tourner(LEV[1], x=b)
def repos(t):
    tourner(CAISSE, x=.35*onde(t)+.15*onde(t, 2, .2)); lance(a1=.6*max(0, onde(t, 1, .3)))
    tourner(BAGUE, z=14*onde(t, 1, .1)*ss(math.sin(math.pi*t)*2))
    leviers(-9*max(0, onde(t, 3))**8*(1 if .1 < t < .45 else 0), -6*max(0, onde(t, 3, .5))**8*(1 if .55 < t < .9 else 0))
    cl = ss((t-.62)/.04)*(1-ss((t-.69)/.06)); tourner(VOLET, x=30*cl+4*onde(t, 1, .2)); tourner(PAUP, x=34*cl-14*ss((t-.18)/.08)*(1-ss((t-.45)/.1))); tourner(LEVRE, x=4+4*onde(t, 2)); tourner(AIG, z=.8*onde(t, 5)); moteur(0.); minuterie(3*onde(t, 2))
def marche(t):
    tourner(CAISSE, x=.5*onde(t, 3)+.25*onde(t, 2, .3)); moteur(-6*math.pi*t)
    lance(a1=.5*abs(onde(t, 3, .15))); leviers(-2.5*abs(onde(t, 3)), -2*abs(onde(t, 3, .2))); tourner(AIG, z=2*onde(t, 6)); tourner(BAGUE, z=6*onde(t, 3, .25)); tourner(VOLET, x=6+3*onde(t, 3, .4)); tourner(PAUP, x=8+4*onde(t, 3, .55)); tourner(LEVRE, x=4+4*abs(onde(t, 3, .1))); minuterie(2*onde(t, 3))
TB = -72.
def travail(t):
    s = t*14                        # 0-6 déplie, 6-7,6 emboîte, 7,6-10 injecte, 10-10,6 déboîte, 10,6-14 replie
    u = ss(s/6) if s < 10.6 else 1-ss((s-10.6)/3.4)
    lev = ss(u/.3); yaw = ss((u-.18)/.5); o2 = ss((u-.22)/.68); o3 = ss((u-.4)/.6)
    over = 4*math.sin(math.pi*min(1, max(0, (s-5.4)/1.2)))*(1 if s < 7 else 0)
    bag = 60*(ss((s-6.4)/.25)*.34+ss((s-6.8)/.25)*.33+ss((s-7.2)/.25)*.33)*(1-ss((s-10)/.5))
    lance(y=72.6*yaw, a1=20*lev+over*.5, a2=200*o2+over, a3=-50*o3, bague=bag, a4=TB*ss((u-.55)/.45))
    inj = ss((s-7.6)/.4)*(1-ss((s-9.8)/.4))
    tourner(AIG, z=-6.5*ss((s-9)/.6)*(1-ss((s-13.2)/.6))+1.5*inj*math.sin(s*38))
    tourner(CAISSE, x=.9*ss((s-2)/3)*(1-ss((s-11)/2.5))+.12*inj*math.sin(s*26)); leviers(0, -3*inj*abs(math.sin(s*9))); foc = ss(s/2)*(1-ss((s-12)/2)); tourner(VOLET, x=22*foc); tourner(PAUP, x=-20*foc+44*inj); tourner(LEVRE, x=2+10*inj*abs(math.sin(s*9))); moteur(0.); minuterie(-144*max(0, min(1, (s-7.6)/2.4))+144*ss((s-10.6)/.8))
def parle(t):
    k = sum(math.exp(-((t-c)/.035)**2) for c in (.14, .3, .66))
    leviers(-24*k, -14*sum(math.exp(-((t-c)/.035)**2) for c in (.18, .34, .7))); tourner(CAISSE, x=-.8*ss(t/.1)*(1-ss((t-.8)/.2))+.3*k)
    lance(a1=1.5*k); tourner(BAGUE, z=34*onde(t, 2)*ss(math.sin(math.pi*t)*2)); tourner(VOLET, x=-22*k+4*(1-min(1,k))); tourner(PAUP, x=-24*min(1,k)+10*onde(t, 2)); tourner(LEVRE, x=21*min(1,k)); tourner(AIG, z=k*3); moteur(0.); minuterie(6*k)
def froid(t):
    tourner(CAISSE, x=2.0+.15*onde(t)); lance(a1=-.3); tourner(VOLET, x=30+1*onde(t)); tourner(PAUP, x=34+1*onde(t, 1, .2)); tourner(LEVRE, x=.5*onde(t)); tourner(AIG, z=-78+.6*onde(t, 2)); tourner(BAGUE, z=-25)
    leviers(3, 3); moteur(.6); minuterie(0.)
cycle('repos', 6, repos); cycle('marche', 2*math.pi*RR*.01, marche, avance=2*math.pi*RR*.01); cycle('travail', 14, travail); cycle('parle', 2.8, parle); cycle('froid', 8, froid)
exporter(dict(titre='Porteuse de vapeur', espece='Rouleur', metier='poste de recharge ambulant', resume='Une cuve de mille kilos d’eau à vingt bar sur quatre roues, la lance repliée sur le dos, qui vend une injection au corps qui ne peut pas aller au poste.',
    fiche='docs/bestiaire/rouleurs/porteuse-de-vapeur.md'), taille=(150, 340, 240), tolerer=('Graduation', 'Filament'))
