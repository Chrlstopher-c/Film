"""Soutier des nefs, matricule SOUT 2208. Fiches : docs/bestiaire/gabarits/chauffeurs-et-soutiers.md, docs/energie/charbon-eau-cendres/metiers-de-la-suie.md
Forme : cloche basse sur trois pieds-raquettes (deux devant, un derrière) ; trémie évasée pleine de houille qui la coiffe ;
perche télescopique de sonde couchée dans une fourche d'épaule droite, piquée loin devant ; bras gauche fini en griffe à tirer ;
tête = lampe sous double treillis au bout d'un cou coudé ; vis de dosage et train de laiton sur le flanc gauche (seul laiton).
Énergie : cuve à vapeur dorsale (prise au poste) -> multiplicateur sous treillis coupe-flamme -> pompe -> huile à 80 bar -> vérins ;
batterie de reins -> lampe, cou, moteur de la vis. Rejet : tuyère à pare-étincelles. Entretien : graisseurs, robinet de purge."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca, anim, random
demarrer('soutier', 'creature', tol=.24); rd = random.Random(2208)
T = Matrix.Translation; D2R = math.pi/180

# ---------------- budget : profils simples, vis et rivets en facettes ; le laiton est réservé à la vis de dosage et à son train
def seg(r, n=None):
    k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < 1.3 else 7), 36); return max(3, min(k, n) if n else k)
base.seg = meca.seg = seg
_ar, _dv, _pl, _bo = arrondir, meca._developpante, plaque, boite
def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .25 and not ferme else _ar(p, b, 1, ferme)
def _dent(m, z, trou=0., bras=0, **k):
    rp = m*z/2; g = math.pi/z
    L = [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in ((rp-1.16*m, 2*g*i-g), (rp+m, 2*g*i-g*.36), (rp+m, 2*g*i+g*.36), (rp-1.16*m, 2*g*i+g*.8))]]
    if trou: L.append(cercle(0, 0, trou, 8))
    if bras:
        ro = rp-2.6*m; ri = max(trou*2.0, rp*.24); w = .07*rp+.25*m
        for i in range(bras):
            a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    return L
base.arrondir = meca.arrondir = arrondir; meca._developpante = _dent
def plaque(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, 0)
meca.plaque = plaque
def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
    if biseau > .6: return _bo(nom, c, d, mat, biseau, Mx, sans)
    V = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, V, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
_tour = base.tour
def _tour_bronze(nom, profil, Mx, mat, *a, **k): return _tour(nom, profil, Mx, 'bronze' if mat in ('laiton', 'laiton_mat') else mat, *a, **k)
meca.tour = _tour_bronze
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    Q = repere(p, n, (p[0]*7+p[2]*13) % 3.1); V = [tuple(Q@V3((x*r, y*r, z*r))) for x, y, z in ((1.2,0,-.35),(0,1.2,-.35),(-1.2,0,-.35),(0,-1.2,-.35),(1.05,0,1),(0,1.05,1),(-1.05,0,1),(0,-1.05,1))]
    maillage('Vis', V, [[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]], mat, lisse=20)
meca.vis = vis
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    V = []; F = []; a = np.arange(5)*2*np.pi/5
    for p, d in zip(P, N):
        Q = repere(p, d); b = len(V); V += [tuple(Q@V3((r*1.15*math.cos(x), r*1.15*math.sin(x), -r*.25))) for x in a]+[tuple(Q@V3((0,0,r*.65)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]
    return maillage(nom, V, F, mat, lisse=80.) if V else None
base.rivets = rivets
_tx = texte
def texte(txt, Mx, h, mat='encre', ep=.02): o = _tx(txt, Mx@T((0,0,.03)), h, mat, 0); o.data.fill_mode = 'FRONT'; o.data.resolution_u = 2; return o
meca.texte = texte
def graisseur(p, n, r=.45): _tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*1.1), (r*1.05,r*1.4), (r*.8,r*2.5), (0,r*2.7)], repere(p, n), 'bronze', 6)
meca.graisseur = graisseur
def collier(p, d, r, mat='bronze'): _tour('Collier', [(r*1.5,0), (r*1.5,r*1.8), (r*.9,r*2.1)], repere(p, d), 'bronze' if mat == 'laiton' else mat, 6)
meca.collier = collier
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); P = lissage(pts, max(5, int(L/(r*5.4)))*2+1); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .88 for i in range(len(P))], n=5, bouts=False); collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r)
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2; _tour_bronze('Moyeu', [(0,-h), (r*.66,-h), (r*.98,-h+r*.16), (r*.98,-h*.45), (r*.84,-h*.4), (r*.84,h*.4), (r*.98,h*.45), (r*.98,h-r*.16), (r*.66,h), (0,h)], repere(p, ax), mat, 9)
    for s in (1,-1): F = repere(p+ax*s*h, ax*s); _tour('Axe', [(r*.36,-.1), (r*.28,r*.16), (0,r*.16)], F, 'acier', 6); couronne_vis(F, r*.55, 3, max(.3, r*.1), -.02)
    if gr: graisseur(p+(UZ if abs(ax.z) < .8 else -UY)*r*.84, UZ if abs(ax.z) < .8 else -UY, max(.3, r*.11))
meca.tourillon = tourillon
def anneau(nom, c, d, r0, r1, h, mat, b=.15, n=None): return tour(nom, arrondir([(r0,-h/2), (r1,-h/2), (r1,h/2), (r0,h/2), (r0,-h/2)], b), repere(c, d), mat, n)
def disque(nom, c, d, r, h, mat, b=.15, n=None): return tour(nom, arrondir([(0,-h/2), (r,-h/2), (r,h/2), (0,h/2)], b), repere(c, d), mat, n)
def feuille(nom, G, ep, mat, lisse=50.):
    G = np.asarray(G, float); a, b = G.shape[:2]; du = np.gradient(G, axis=0); dv = np.gradient(G, axis=1); n = np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
    V = np.concatenate([G.reshape(-1, 3), (G-n*ep).reshape(-1, 3)]); k = a*b; q = lambda i, j: i*b+j; F = []
    for i in range(a-1):
        for j in range(b-1): F.append([q(i,j), q(i+1,j), q(i+1,j+1), q(i,j+1)]); F.append([k+q(i,j), k+q(i,j+1), k+q(i+1,j+1), k+q(i+1,j)])
    bord = [q(i,0) for i in range(a)]+[q(a-1,j) for j in range(1,b)]+[q(i,b-1) for i in range(a-2,-1,-1)]+[q(0,j) for j in range(b-2,0,-1)]
    for x, y in zip(bord, bord[1:]+bord[:1]): F.append([y, x, x+k, y+k])
    return maillage(nom, V, F, mat, lisse=lisse)
def charbon(c, r, graine):
    g = random.Random(graine); V = [V3(v) for v in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]; F = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; mid = {}; G = []
    def m(a, b):
        k = (min(a,b), max(a,b))
        if k not in mid: mid[k] = len(V); V.append((V[a]+V[b]).normalized())
        return mid[k]
    for a, b, c_ in F: x, y, z = m(a,b), m(b,c_), m(c_,a); G += [(a,x,z), (x,b,y), (z,y,c_), (x,y,z)]
    P = [V3(c)+v*r*g.uniform(.65, 1.25) for v in V]; return maillage('Houille', [tuple(p) for p in P], [list(f) for f in G], 'charbon', lisse=20.)
def treillis(nom, c, d, r, h, nb, nr, fil, mat):
    """toile coupe-flamme en manchon : nb fils droits et nr cercles"""
    F = repere(c, d)
    for i in range(nb): a = 2*math.pi*i/nb; barre(nom, F@V3((r*math.cos(a), r*math.sin(a), 0)), F@V3((r*math.cos(a), r*math.sin(a), h)), fil, mat, 0, n=3)
    for k in range(nr):
        z = h*(k+.5)/nr; tuyau(nom+'_c', [F@V3((r*math.cos(a), r*math.sin(a), z)) for a in np.linspace(0, 2*math.pi, 17)], fil, mat, lisse=False, n=3, bouts=False)
def grille_plane(nom, Mx, w, h, nx, ny, fil, mat):
    for x in np.linspace(-w/2, w/2, nx): barre(nom, Mx@V3((x,-h/2,0)), Mx@V3((x,h/2,0)), fil, mat, 0, n=4)
    for y in np.linspace(-h/2, h/2, ny): barre(nom, Mx@V3((-w/2,y,fil)), Mx@V3((w/2,y,fil)), fil, mat, 0, n=4)

# ================================================================ repères de repos
PHI = {0: 58*D2R, 1: -58*D2R, 2: math.pi}                       # jambes : 0 avant gauche (+X), 1 avant droite (-X), 2 arrière
def radial(a, r, z): return V3((r*math.sin(a), -r*math.cos(a), z))
H_ = {i: radial(a, 22, 66) for i, a in PHI.items()}; K_ = {i: radial(a, 50, 52) for i, a in PHI.items()}; A_ = {i: radial(a, 51, 13) for i, a in PHI.items()}
S_ = {1: V3((37,-12,103)), -1: V3((-37,-6,104))}; E_ = {1: V3((53,-15,83)), -1: V3((-53,-3,82))}
F0 = V3((-42,0,127)); TIP = V3((-52,-108,0)); U = (F0-TIP).normalized(); LP = (F0-TIP).length
GR = F0-U*44
W_ = {1: V3((49,-42,69)), -1: GR+V3((-3.5,1,0))}
TOOL = V3((-.04,-.5,-.86)).normalized()

corps = pivot('corps', (0,0,66)); cou = pivot('cou', (0,-27,114), corps); tete = pivot('tete', (0,-47,137), cou)
volets = {s: pivot('volet_%s' % 'dg'[s>0], (0,-61,128), tete) for s in (-1,1)}
diaph = pivot('diaphragme', (0,-36,96), corps); soup = pivot('soupape', (9,34,112), corps)
jupes = {i: pivot('jupe_%d' % i, radial(a, 43, 52), corps, radial(a+math.pi/2, 1, 0)) for i, a in enumerate((0, 118*D2R, -118*D2R))}
cu = {i: pivot('cuisse_%d' % i, H_[i], corps) for i in H_}; ti = {i: pivot('tibia_%d' % i, K_[i], cu[i]) for i in H_}; pi_ = {i: pivot('pied_%d' % i, A_[i], ti[i]) for i in H_}
ep = {s: pivot('epaule_%s' % 'dg'[s>0], S_[s], corps) for s in S_}; co = {s: pivot('coude_%s' % 'dg'[s>0], E_[s], ep[s]) for s in S_}; mn = {s: pivot('main_%s' % 'dg'[s>0], W_[s], co[s]) for s in S_}
perche = pivot('perche', F0, corps); pointe = pivot('pointe', F0-U*100, perche)

# ================================================================ la cloche
PZ = [52,55,60,67,80,95,105,113,119,123]; PR = [45.5,43,39.5,37.5,36,33.5,30.5,24.5,17,10]
RZ = lambda z: float(np.interp(z, PZ, PR))
def fcl(u, v):
    a = u*2*np.pi; z = 52+71*v; r = np.interp(z, PZ, PR); return np.stack([r*np.sin(a), -r*np.cos(a), z], 1)
with pris(corps):
    P, N, Tr = surface(fcl, 160, 58)
    th = np.degrees(np.arctan2(P[:,0], -P[:,1])); R_ = np.hypot(P[:,0], P[:,1]); Z = P[:,2]
    def secteur(a0, a1):
        c = (a0+a1)/2; d = (th-c+180) % 360-180; return np.minimum(np.minimum(((a1-a0)/2-np.abs(d))*D2R*R_-.15, Z-52.2), 122.5-Z)
    def trou(f, ac, zc, w, h, r=3.):
        d = (th-ac+180) % 360-180; qx = np.abs(d*D2R*R_)-w/2+r; qz = np.abs(Z-zc)-h/2+r; sd = np.hypot(np.maximum(qx,0), np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r; return np.minimum(f, sd)
    tole('Cloche_face', P, N, Tr, trou(secteur(-37, 37), 0, 70, 30, 19, 5), 'peinture_noire', ep=.5, r=.5, riv=(1.3, 5.2, .55), graine=3)
    tole('Cloche_g', P, N, Tr, secteur(37, 104), 'fer_noir', ep=.5, r=.5, riv=(1.3, 6, .55), graine=5, bosse=.35)
    tole('Cloche_gar', P, N, Tr, secteur(104, 157), 'tole_rouillee', base=.25, ep=.5, r=.5, riv=(1.3, 5, .55), graine=7, rmat='bronze')
    tole('Cloche_dar', P, N, Tr, trou(secteur(-157, -100), -129, 82, 24, 28, 6), 'peinture_noire', ep=.5, r=.5, riv=(1.3, 5.5, .55), graine=9)
    tole('Cloche_d', P, N, Tr, secteur(-100, -37), 'peinture_noire', ep=.5, r=.5, riv=(1.3, 6, .55), graine=11, bosse=.3)
    # couvre-joints
    for a in (-100,-37,37,104):
        ar = a*D2R; pts = [radial(ar, RZ(z)+1.0, z) for z in (53,57,64,73,84,95,105,113,119)]; t = radial(ar+math.pi/2, 1, 0)
        balayage('Couvre_joint', pts, [(-1.5,-.3), (-1.2,.45), (1.2,.45), (1.5,-.3)], 'fer_noir' if a in (37,104) else 'bronze', haut=t) if False else tuyau('Couvre_joint', pts, 1.05, 'fer_noir' if a in (37,104) else 'bronze', n=4)
        for z in (59,73,87,103): vis(radial(ar, RZ(z)+1.95, z), radial(ar, 1, 0), .6, 'bronze' if a in (37,104) else 'acier')
    # lèvre de la cloche : bourrelet de bronze poli par le tas
    tuyau('Levre', [radial(a, 45.6, 52.3) for a in np.linspace(0, 2*math.pi, 61)], 1.7, 'bronze', lisse=False, n=8, bouts=False)
    rivets([radial(a, 47.2, 52.8) for a in np.linspace(.06, 2*math.pi+.06, 37)[:-1]], [radial(a, 1, .3) for a in np.linspace(.06, 2*math.pi+.06, 37)[:-1]], .6, 'fer_noir')
    tuyau('Ceinture', [radial(a, RZ(106)+.9, 106) for a in np.linspace(0, 2*math.pi, 49)], 1.1, 'fer_noir', lisse=False, n=6, bouts=False)
    tour('Calotte', arrondir([(10.8,121.5), (12.5,122.6), (12,125), (8,126), (0,126)], .4), Matrix.Identity(4), 'fer_noir', 24); couronne_vis(T((0,0,125.6)), 10.3, 8, .55)
    # ---- diaphragme (voix) : cornet grillagé, au-dessus de la fenêtre
    F = repere((0,-34.6,96), -UY)
    tour('Cornet', arrondir([(8.8,-3), (8.8,2.4), (10.4,3), (10.4,4.4), (8.2,4.8), (7.6,2.6), (6.8,-1), (0,-1)], .3), F, 'bronze', 22); couronne_vis(F@T((0,0,4.6)), 9.4, 8, .45, mat='fer_noir')
    for x in (-4.6,-1.5,1.5,4.6): barre('Lame', (x,-38.3,96-math.sqrt(66-x*x)), (x,-38.3,96+math.sqrt(66-x*x)), .5, 'fer_noir', n=4)
    # ---- fenêtre du bas : train de la pompe à huile derrière une grille coupe-flamme
    boite('Fond_fenetre', (0,-22,70), (36,2,27), 'fer_noir', .4)
    for x in (-15.6,15.6): boite('Joue', (x,-28.5,70), (1.4,13,21), 'fonte', .3)
    for z in (59.6,80.6): boite('Joue_h', (0,-28.5,z), (32.6,13,1.4), 'fonte', .3)
    Mt = base3((-7.5,-26.5,68), UX, -UY)
    axes, wp = train('Pompe', Mt, [(.4,14,32,.12)], 1.1, ('bronze','bronze','bronze'), ep=1.6)
    roue('Pompe_folle', .4, 14, 1.6, engrener(axes[1], .4, 32, 14, -.55, .0)[0], 'acier', wp*-32/14, trou=1.0) if False else None
    for A in axes: p = A.translation; disque('Palier', (p.x,-23.6,p.z), UY, 2.2, 2.4, 'bronze'); vis((p.x,-31.2,p.z), -UY, .7)
    for A in axes: p = A.translation; barre('Tourillon_p', (p.x,-23,p.z), (p.x,-31,p.z), .8, 'acier_poli')
    boite('Bride_pont', (axes[0].translation.x+6.3,-30.4,(axes[0].translation.z+axes[1].translation.z)/2), (19,1,2.4), 'fer_noir', .25, Mx=None)
    frame = [radial(a*D2R, RZ(z)+.8, z) for a, z in ((-21,61),(21,61),(23,70),(21,79),(-21,79),(-23,70),(-21,61))]
    tuyau('Cadre_fenetre', frame, 1.1, 'bronze', lisse=False, n=6)
    for x in (-10,-3.4,3.4,10): tuyau('Barreau', [(x, -math.sqrt(RZ(z)**2-x*x)-.9, z) for z in (60.5,66,73,79.5)], .5, 'bronze', n=5)
    # ---- manomètre et matricule
    Mc = base3(radial(-27*D2R, RZ(90)+1.2, 90), radial(63*D2R, 1, 0), radial(-27*D2R, 1, .06))
    cadran(Mc, 5.6, 16, 12, 8, divisions=20, animer=(.25, 2.1))
    plaque_id(radial(27*D2R, RZ(83)+2.0, 83), radial(27*D2R, 1, .12), [('SOUT 2208', 3.1), ('PROPRIÉTÉ', 1.9), ('DE LA FONDERIE', 1.7)], 16, 9.2, 'peinture_creme')
    rapiece = base3(radial(68*D2R, RZ(70)+1.2, 70), radial(158*D2R, 1, .0), radial(68*D2R, 1, .03))
    plaque('Rapiece', [[(-8,-6), (7,-7.5), (8.5,5), (-6,7)]], .7, rapiece, 'fer_noir', .2)
    for x, y in ((-6.5,-4.6), (5.8,-5.8), (6.8,3.8), (-4.8,5.4), (0,-6.2), (1,6.2)): vis(rapiece@V3((x,y,.4)), rapiece.to_3x3()@UZ, .6, 'acier')

    # ================ châssis intérieur : moyeu des trois hanches, colonne, traverses
    tour('Moyeu_bassin', arrondir([(0,57), (9,57), (11,59), (11,73), (9,75), (0,75)], .8), Matrix.Identity(4), 'fonte', 18)
    tour('Colonne', [(4.5,74), (4.5,118), (6,119), (6,122), (0,122)], Matrix.Identity(4), 'fer_noir', 12)
    for i, a in PHI.items():
        d = radial(a, 1, 0); t = radial(a+math.pi/2, 1, 0)
        for s in (-1,1): barre('Bras_bassin', d*9+t*s*4.4+UZ*66, d*22+t*s*4.4+UZ*66, 2.0, 'fonte')
        tourillon(H_[i], t, 5.6, 11.5, 'bronze')
        barre('Etai', d*3+UZ*105, d*(RZ(105)-.5)+UZ*105, 1.3, 'fer_noir')
        barre('Jambe_force', d*4+UZ*104, d*9+t*0+UZ*75, 1.4, 'acier')
    # ================ dos : cuve à vapeur dans son échancrure, soupape, niveau, purge
    C = V3((0,30,0))
    tour('Cuve', arrondir([(0,62), (8,62), (13,65), (13.6,68), (13.6,100), (12,104), (7,107), (0,108)], 1.2), T(C), 'peinture_noire', 26)
    for z in (70,84,98): anneau('Cercle_cuve', C+UZ*z, UZ, 13.4, 14.5, 2.4, 'bronze', .3, 26)
    for z in (70,84,98):
        aa = np.linspace(-1.3, 1.3, 9); rivets([C+V3((math.sin(a)*14.32, math.cos(a)*14.32, z)) for a in aa], [V3((math.sin(a), math.cos(a), 0)) for a in aa], .55, 'fer_noir')
    for z in (74,100): barre('Patte_cuve', (0,4,z), (0,18,z), 2.0, 'fer_noir')
    barre('Prise', (0,43,77), (0,48.5,77), 2.6, 'bronze'); bride((0,48,77), UY, 2.6, 'fonte', 6); disque('Tape', (0,49.2,77), UY, 3.6, 2, 'fonte')
    plaque_id((0,43.55,91), UY, [('10 BAR', 2.0)], 9, 3.4, 'bronze')
    barre('Col_soupape', (9,34,104), (9,34,112), 1.6, 'bronze'); barre('Axe_levier', (6.8,34,112), (11.2,34,112), .6, 'acier')
    conduite([(-6,39,69), (-6,44,65), (-6,45,61)], .9, 'cuivre'); robinet((-6,45,63), UZ, UY, .9, 'bronze')
    conduite([(-9,38,80), (-15,39,82), (-15,39,96), (-9,38,98)], .5, 'bronze', coude=2)
    barre('Verre_niveau', (-15,39,84), (-15,39,94), 1.0, 'verre', n=8)
    # vapeur vers le multiplicateur arrière droit
    conduite([(-11,36,100), (-19,35,100), (-26,27,92), (-27,20,89)], 1.6, 'cuivre', coude=3.5); bride((-19,35,100), (-1,0,0), 1.6, 'fonte', 6)
    # multiplicateur sous toile coupe-flamme (échancrure -129°)
    a = -129*D2R; d = radial(a, 1, 0); t = radial(a+math.pi/2, 1, 0)
    c = d*26+UZ*82
    tour('Carter_multi', arrondir([(0,-11), (9,-11), (10.5,-9), (10.5,0), (9,2), (0,2)], .6), repere(c, d), 'fonte', 20)
    axm, wm = train('Multi', base3(c+d*4.4+t*(-3.6)-UZ*3.0, t, d), [(.2,14,42,.7)], 1.6, ('bronze','bronze','bronze'), ep=1.4)
    for A in axm: p = A.translation; barre('Arbre_multi', p-d*3, p+d*2.4, .8, 'acier_poli')
    treillis('Toile_multi', c+d*1, d, 11.6, 9.5, 20, 3, .28, 'bronze'); anneau('Bague_toile', c+d*10.5, d, 10.8, 12.4, 1.4, 'bronze', .2, 24)
    grille_plane('Toile_face', repere(c+d*10.9, d), 16, 16, 5, 3, .35, 'fer_noir')
    # pompe et huile : deux clarinettes sous le moyeu
    boite('Pompe_corps', (-15,-19,62), (9,9,10), 'fonte', 1.2); couronne_vis(repere((-15,-23.6,62), -UY), 3.3, 5, .5)
    boite('Clarinette', (0,-10,57.5), (15,5,4), 'bronze', .8)
    flexible([(-15,-19,57.5), (-12,-15,53), (-7,-10,57)], 1.2); flexible([(c.x,c.y,c.z-9), (-21,4,62), (-18,-14,58), (-15,-20,60)], 1.3)
    conduite([(-15,-19,66.5), (-15,-25,69), (-8,-27.5,68.5)], .7, 'cuivre')
    for s in (-1,1): flexible([(s*6,-10,59), (s*16,-20,62), (s*27,-18,86), (S_[s].x*.82, S_[s].y+1, S_[s].z-6)], 1.15)
    # batterie de reins et câbles
    bm = base3(radial(131*D2R, RZ(80)+5.5, 80), radial(221*D2R, 1, 0), UZ)
    bq = radial(131*D2R, RZ(80)+5, 80); bd = radial(131*D2R, 1, 0); bt = radial(221*D2R, 1, 0); MB = Matrix((bt, -bd, UZ)).transposed().to_4x4(); MB.translation = bq
    boite('Batterie', (0,0,0), (17,9,21), 'peinture_noire', 1.0, Mx=MB)
    for x in (-5.5,0,5.5): boite('Sangle', (x,-.2,0), (1.6,9.8,21.8), 'bronze', .2, Mx=MB)
    for x in (-4.5,4.5): tour('Borne', [(1.3,0), (1.3,1.6), (.7,2), (.7,3.4), (0,3.5)], MB@T((x,0,10.4)), 'bronze', 10)
    boite('Console_bat', (0,3.6,-11.4), (18,9,2), 'fer_noir', .3, Mx=MB)
    b1 = MB@V3((-4.5,0,13)); b2 = MB@V3((4.5,0,13))
    flexible([b1, b1+V3((2,0,9)), V3((17,19,113)), V3((8,2,121)), V3((3,-20,120)), V3((2.5,-27,116))], .65)

    # ================ épaules, fourche de perche
    for s in (-1,1):
        q = S_[s]; barre('Console_ep', (s*20,q.y+2,q.z-1), (q.x-s*3,q.y,q.z), 3.0, 'fonte')
        tourillon(q, UY, 6.0, 10, 'bronze')
    t = U.orthogonal().normalized(); tx = U.cross(UZ).normalized()
    pied_f = V3((-31,1,112))
    barre('Pied_fourche', pied_f, F0-UZ*7.5, 2.4, 'fer_noir'); disque('Embase_fourche', pied_f, (-1,0,.8), 5, 2.4, 'bronze')
    up = U.cross(tx).normalized()
    if up.z < 0: up = -up
    for s in (-1,1): tuyau('Dent_fourche', [F0-up*6.5, F0-up*4.2+tx*s*3.6, F0+tx*s*3.9, F0+up*4.4+tx*s*3.4], 1.25, 'fer_noir', n=6)
    for s in (-1,1): disque('Galet', F0+tx*s*2.9, U.cross(tx), 1.3, 2.4, 'bronze', n=10)
    disque('Galet_bas', F0-up*2.9, tx, 1.4, 5, 'bronze', n=10); barre('Axe_galet', F0-up*2.9-tx*4.4, F0-up*2.9+tx*4.4, .6, 'acier'); barre('Col_fourche', F0-UZ*8, F0-up*4.5, 1.8, 'fer_noir')

# ================================================================ la trémie et sa houille
def coin(k, z):
    w = float(np.interp(z, [116,124,157], [13,16,33])); h = float(np.interp(z, [116,124,157], [11,14,27])); sx, sy = ((-1,-1), (1,-1), (1,1), (-1,1))[k % 4]; return V3((sx*w, 7+sy*h, z))
with pris(corps):
    for k in range(4):
        G = [[coin(k, z).lerp(coin(k+1, z), u) for z in (117,124,135,146,157)] for u in np.linspace(0, 1, 6)]
        feuille('Paroi_tremie', G, -1.0, ('peinture_noire', 'peinture_noire', 'tole_rouillee', 'fer_noir')[k], lisse=30.)
        out = (coin(k, 140)+coin(k+1, 140))/2-V3((0,7,140)); out.z = 0; out.normalize(); n_ = (coin(k+1,140)-coin(k,140)).cross(coin(k,157)-coin(k,124)).normalized()
        if n_.dot(out) < 0: n_ = -n_
        tuyau('Arete', [coin(k, z)+(coin(k,z)-V3((0,7,z))).normalized()*.3 for z in (117,124,157.5)], 1.3, 'fer_noir', lisse=False, n=6)
        for u in (.09,.91): rivets([coin(k,z).lerp(coin(k+1,z),u)+n_*.15 for z in (128,135,142,149)], [n_]*4, .6, 'bronze')
        if k in (1, 3):      # flancs raidis : deux montants et une sangle, pas de tôle plate de profil
            for u in (.2, .8): barre('Montant', coin(k,119).lerp(coin(k+1,119),u)+n_*.3, coin(k,156).lerp(coin(k+1,156),u)+n_*.3, 1.1, 'fer_noir', n=4)
            barre('Sangle_t', coin(k,127).lerp(coin(k+1,127),.03)+n_*.3, coin(k,127).lerp(coin(k+1,127),.97)+n_*.3, .9, 'fer_noir', n=4)
        barre('Nervure', coin(k,139).lerp(coin(k+1,139),.03)+n_*.3, coin(k,139).lerp(coin(k+1,139),.97)+n_*.3, .9, 'fer_noir', n=6)
    bord = [coin(k, 157.5) for k in range(4)]
    tuyau('Bord_tremie', coudes(bord+bord[:2], 3)[1:-1], 1.9, 'fer_noir', lisse=False, n=8)
    rivets_ligne(coin(0,153)+V3((3,-.3,0)), coin(1,153)+V3((-3,-.3,0)), -UY, 6, .6, 'bronze')
    # panneau refait, sur la face avant
    A, B, Cc, Dd = coin(0,130).lerp(coin(1,130),.56), coin(0,130).lerp(coin(1,130),.9), coin(0,149).lerp(coin(1,149),.87), coin(0,151).lerp(coin(1,151),.55)
    nf = (B-A).cross(Dd-A).normalized()
    if nf.y > 0: nf = -nf
    feuille('Piece_rapportee', [[A+nf*.7, Dd+nf*.7], [B+nf*.7, Cc+nf*.7]], -.6 if (B-A).cross(Dd-A).dot(nf) > 0 else .6, 'tole_rouillee')
    for q in (A, B, Cc, Dd): vis(q.lerp((A+Cc)/2, .14)+nf*.9, nf, .7, 'acier')
    plaque_id(coin(0,148).lerp(coin(1,148),.28)+nf*1.15, nf, [('NEF 3', 2.6)], 10, 4, 'bronze')
    for k, u0, u1, z0, z1 in ((1, .2, .6, 126, 145), (3, .45, .82, 133, 153)):   # tôles refaites sur les flancs
        Q = [coin(k,z).lerp(coin(k+1,z),u) for u, z in ((u0,z0), (u1,z0+1.5), (u1-.02,z1), (u0+.03,z1-2))]; no = (Q[1]-Q[0]).cross(Q[3]-Q[0]).normalized(); o_ = (Q[0]+Q[2])/2-V3((0,7,(z0+z1)/2))
        if no.dot(o_) < 0: no = -no
        feuille('Flanc_refait', [[Q[0]+no*.7, Q[3]+no*.7], [Q[1]+no*.7, Q[2]+no*.7]], -.6 if (Q[1]-Q[0]).cross(Q[3]-Q[0]).dot(no) > 0 else .6, 'tole_rouillee' if k == 1 else 'fer_noir')
        for q in Q: vis(q.lerp((Q[0]+Q[2])/2, .14)+no*.9, no, .7, 'acier')
    for k in range(4):
        p = coin(k, 124); q = V3((p.x*.5, 7+(p.y-7)*.5, 106)); barre('Contrefiche_t', q, p*.98+V3((0,.14,2.5)), 1.2, 'acier')
    tour('Gorge', [(9,112), (12,117), (13,118)], T((0,4,0)), 'fer_noir', 18)
    boite('Plancher_tremie', (0,7,117), (27,23,2), 'fer_noir', .4)
    # houille : un fond plein et un tas
    G = [[V3((x, y, 150+4.5*math.cos(x/30*1.45)*math.cos((y-7)/25*1.45)+rd.uniform(-1,1))) for y in np.linspace(-17.5,31.5,9)] for x in np.linspace(-30,30,10)]
    feuille('Tas', G, 1.5, 'charbon', lisse=20.)
    k = 0
    for x in np.linspace(-23,23,5):
        for y in np.linspace(-11,25,4):
            h = math.cos((x+5)/32*1.5)*math.cos((y-9)/28*1.5); k += 1
            charbon((x+rd.uniform(-3,3), y+rd.uniform(-3,3), 150+4.5*math.cos((x)/30*1.45)*math.cos((y-7)/25*1.45)+.4+2.6*max(h,0)+rd.uniform(-.5,.5)), rd.uniform(4.4,6.2), k)
    for i, (x, y, z) in enumerate(((-6,8,157), (7,13,155))): charbon((x,y,z), 4.6, 90+i)

# ================================================================ vis de dosage et train de laiton (flanc gauche)
E = V3((55,17,87)); S0 = V3((13,13,114)); dv = (E-S0).normalized(); LV = (E-S0).length
Fv = base3(S0, UY.cross(dv), dv)                  # Z : axe de la vis ; X local vers le haut
if (Fv.to_3x3()@UX).z < 0: Fv = Fv@Matrix.Rotation(math.pi, 4, 'Z')
with pris(corps):
    # auge : demi-manchon ouvert vers le haut, frettes et brides
    G = [[Fv@V3((-math.cos(a)*7.2, math.sin(a)*7.2, z)) for z in np.linspace(9, LV-5, 5)] for a in np.linspace(-1.75, 1.75, 11)]
    feuille('Auge', G, .7, 'fer_noir'); 
    for z in (10, 24, LV-6): anneau('Frette', Fv@V3((0,0,z)), dv, 7.0, 8.4, 1.6, 'bronze', .2, 20); couronne_vis(Fv@T((0,0,z+.9)), 7.7, 5, .4, mat='fer_noir')
    disque('Fond_auge', Fv@V3((0,0,LV-4.6)), dv, 8.0, 1.6, 'fonte', n=20)
    G = [[Fv@V3((-math.cos(a)*7.2, math.sin(a)*7.2, z)) for z in (0,5,9.5)] for a in np.linspace(-math.pi, math.pi, 15)]
    feuille('Manchon_alim', G, .7, 'tole_rouillee')
    # goulotte de sortie
    g0 = Fv@V3((-6.5,0,LV-13))
    tuyau('Goulotte', [g0, g0+V3((2,.5,-7)), g0+V3((3,.5,-14))], 4.4, 'tole', rayons=[1.15,1.0,.86], n=10)
    anneau('Bec', g0+V3((3,.5,-14)), (.1,0,-1), 3.1, 4.4, 1.6, 'bronze', .2, 14)
    for i in range(5): charbon(Fv@V3((-6.0, rd.uniform(-1.5,1.5), 14+i*5.4)), rd.uniform(1.5,2.2), 120+i)
    # train : pignon moteur 14 dents -> roue de vis 26 dents à quatre bras, module 8 mm (laiton, taillé gros : la houille s'y colle)
    Ag = dv; xg = UZ.cross(Ag).normalized(); an = -1.9; dc = .8*(14+26)/2
    Mg = base3(E+Ag*.6, xg, Ag)@T((-dc*math.cos(an), -dc*math.sin(an), 0))
    wm_ = .7; wv = -wm_*14/26
    roue('Dosage_pignon', .8, 14, 2.6, Mg, 'laiton', wm_, trou=1.7)
    Mr_, ph_ = engrener(Mg, .8, 14, 26, an)
    roue('Dosage_roue', .8, 26, 2.2, Mr_@Matrix.Rotation(ph_, 4, 'Z'), 'laiton', wv, trou=1.6, bras=4)
    pts = [Mg.translation.copy(), Mr_.translation.copy()]; Pm = [p - Ag*3.4 for p in pts]
    for i, p in enumerate(pts):
        disque('Palier_d', p-Ag*3.0, Ag, 2.8, 3.2, 'fonte'); disque('Chapeau_d', p+Ag*2.2, Ag, 2.4, 1.6, 'laiton_mat', n=12); vis(p+Ag*3.2, Ag, .9, 'acier')
        barre('Arbre_d', p-Ag*4, p+Ag*2.6, 1.15, 'acier_poli')
    barre('Bati_d', Pm[0], Pm[1], 2.0, 'fer_noir', n=6)
    # moteur de la vis, sous toile coupe-flamme
    m0 = pts[0]-Ag*14
    tour('Moteur_vis', arrondir([(0,0), (4.4,0), (5.4,1), (5.4,9), (4,10.6), (0,10.6)], .4), repere(m0, Ag), 'fonte', 16)
    treillis('Toile_moteur', m0+Ag*1.4, Ag, 6.1, 7.6, 14, 3, .22, 'bronze')
    barre('Console_moteur', m0+Ag*3, V3((23,22,96)), 1.8, 'fer_noir'); barre('Console_auge', Fv@V3((-6,0,26)), V3((30,13,91)), 1.6, 'fer_noir')
    flexible([m0, m0+V3((-6,3,-4)), V3((34,18,68)), radial(131*D2R, RZ(70)+3, 70)+V3((0,0,2))], .6)
    helice = []
    for i in range(int((LV-6)*2.0)+1):
        z = 6+i*.5; a = 2*math.pi*z/8.0; helice.append([(1.2*math.cos(a), 1.2*math.sin(a), z), (5.9*math.cos(a), 5.9*math.sin(a), z)])
    hv = feuille('Vis_de_dosage', helice, .45, 'laiton', lisse=40.)
    ame = tour('Ame_vis', [(0,4), (1.5,4), (1.5,LV+1), (0,LV+1)], Matrix.Identity(4), 'laiton_mat', 10)
    hv.matrix_world = Fv; pv = rotor(hv, wv); attacher(ame, pv) if False else None; ame.matrix_world = Fv; attacher(ame, pv)

# ================================================================ jambes et pieds-raquettes
for i, a in PHI.items():
    H, K, A = H_[i], K_[i], A_[i]; d = radial(a, 1, 0); t = radial(a+math.pi/2, 1, 0)
    with pris(cu[i]):
        for s in (-1,1): longeron(H, K, t, 6.6, 5.6, 1.6, s*4.6, 'fer_noir', 2)
        tourillon(K, t, 5.0, 12, 'bronze')
        barre('Entretoise', H.lerp(K,.45)-t*4.4, H.lerp(K,.45)+t*4.4, 1.3, 'acier')
        dd = (K-H).normalized(); n_ = t.cross(dd).normalized()
        if n_.z < 0: n_ = -n_
        G = [[H.lerp(K, u)+t*s*6.2+n_*(7.8-abs(s)*2.4) for u in (.3,.5,.7,.86)] for s in (-1,-.5,0,.5,1)]
        feuille('Cuissard', G, .7 if (G[1][0]-G[0][0]).cross(G[0][1]-G[0][0]).dot(n_) > 0 else -.7, ('tole_rouillee', 'fer_noir', 'peinture_noire')[i])
        for u in (.36,.8):
            for s in (-.55,.55): vis(H.lerp(K,u)+t*s*6.2+n_*(6.8), n_, .6, 'acier')
        barre('Oreille', H.lerp(K,.6), H.lerp(K,.6)-n_*6, 1.4, 'fer_noir')
    verin(H-d*9-UZ*6.5, H.lerp(K,.6)-n_*5.6, 4.6, 2.0, .42, 'fonte', True, pivots=(corps, cu[i]))
    with pris(corps): barre('Oreille_h', d*9+UZ*60, H-d*9-UZ*6.5, 1.8, 'fonte')
    with pris(ti[i]):
        for s in (-1,1): longeron(K, A, t, 5.4, 4.4, 1.5, s*3.7, 'fer_noir', 2)
        tourillon(A, t, 4.0, 10, 'bronze')
        barre('Entretoise', K.lerp(A,.5)-t*3.6, K.lerp(A,.5)+t*3.6, 1.2, 'acier')
        dd = (A-K).normalized(); n_ = d
        G = [[K.lerp(A, u)+t*math.sin(s)*5.6+d*(math.cos(s)*5.2+.4) for u in (.2,.36,.52,.68)] for s in np.linspace(-1.35,1.35,7)]
        feuille('Greve', G, .7 if (G[1][0]-G[0][0]).cross(G[0][1]-G[0][0]).dot(d) > 0 else -.7, ('fer_noir', 'peinture_noire', 'tole_rouillee')[i])
        for u in (.25,.62):
            for s in (-.8,.8): vis(K.lerp(A,u)+t*math.sin(s)*5.6+d*(math.cos(s)*5.2+.5), t*math.sin(s)+d*math.cos(s), .55, 'acier')
        barre('Oreille', K.lerp(A,.66), K.lerp(A,.66)-d*6.5, 1.2, 'fer_noir')
        # genouillère bombée
        tour('Genouillere', arrondir([(7,0), (6,2.6), (3.4,4.2), (0,4.8)], .5), repere(K+d*2.4, d+UZ*.35), 'fer_noir' if i else 'tole', 16); vis(K+(d+UZ*.35).normalized()*7.0, d+UZ*.35, .9, 'bronze')
    with pris(cu[i]): barre('Oreille_g', K, K+UZ*3-d*9, 1.5, 'fer_noir')
    verin(K+UZ*3-d*9, K.lerp(A,.66)-d*6.5, 3.6, 1.6, .42, 'fonte', False, pivots=(cu[i], ti[i]))
    with pris(cu[i]):
        flexible([H+d*4+t*6+UZ*3, H.lerp(K,.55)+t*8+UZ*3, K+t*7.4+UZ*4, K.lerp(A,.2)+t*5.4], .7)
    with pris(pi_[i]):
        c = V3((A.x, A.y, 0))
        # raquette ajourée Ø 35, bord relevé de 3
        trous = [cercle(0,0,3.4)]
        for k in range(8):
            a0 = 2*math.pi*k/8+.2; a1 = a0+2*math.pi/8-.24
            trous.append([(r*math.cos(q), r*math.sin(q)) for r, q in [(14.6, x) for x in np.linspace(a0,a1,4)]+[(7.4, x) for x in np.linspace(a1-.05,a0+.05,3)]])
        plaque('Raquette', [cercle(0,0,17.0,20)]+trous, 1.2, T((c.x,c.y,1.5)), 'fer_noir' if i != 1 else 'tole_rouillee', .25)
        plaque('Toile_raquette', [cercle(0,0,15.2,16)], .3, T((c.x,c.y,.75)), 'fer_noir', .08)
        tour('Bord_releve', arrondir([(16.0,.9), (16.6,0), (17.4,.2), (18.4,4.6), (17.6,5.0), (16.2,2.2), (16.0,.9)], .2), T(c), 'bronze' if i == 1 else 'fer_noir', 24)
        for k in range(8):
            q = 2*math.pi*k/8+.04; dq = V3((math.cos(q), math.sin(q), 0))
            barre('Rayon', c+dq*3+UZ*2.4, c+dq*16.6+UZ*2.4, .75, 'fer_noir', n=4); vis(c+dq*16.0+UZ*3.0, UZ, .55, 'bronze')
        tour('Douille', arrondir([(0,2), (6.4,2), (6.4,4), (3.6,5), (3.0,7), (0,7)], .4), T(c), 'bronze', 18); couronne_vis(T(c+UZ*4.1), 5.0, 6, .5)
        tour('Rotule', [(0,7), (2.4,7), (4.0,9), (4.2,11), (3.6,13), (0,14)], T(c), 'acier_poli', 14)
        for s in (-1,1): boite('Chape_pied', (0,0,0), (1.6,5.6,8), 'fonte', .4, Mx=base3(c+t*s*4.6+UZ*12, d, UZ))
        barre('Axe_pied', A-t*6, A+t*6, 1.4, 'acier')
        if i == 1:    # raquette réparée : une pièce rivetée en travers
            Mr = base3(c+V3((6,-7,2.6)), (1,.9,0), UZ); plaque('Piece_pied', [rectangle(12,5,1)], .6, Mr, 'fer_noir', .15)
            for x in (-4.6,4.6): vis(Mr@V3((x,0,.4)), UZ, .7, 'acier')

# ================================================================ jupe coupe-poussière : trois pans de mailles entre les jambes
for k, a0 in enumerate((0, 118*D2R, -118*D2R)):
    with pris(jupes[k]):
        w = (.44 if k == 0 else .36)
        G = [[radial(a0+s*w*(1+.06*u), 45.2+2.2*u+.8*math.sin(s*9), 52-u*(13 if k == 0 else 15)-1.6*u*(s*s)) for u in np.linspace(0,1,4)] for s in np.linspace(-1,1,11)]
        feuille('Jupe', G, .45, 'mailles' if k != 2 else 'toile', lisse=40.)
        for s in np.linspace(-.9,.9,4): tuyau('Attache', [radial(a0+s*w, 46.6, 53.2), radial(a0+s*w, 47.4, 50.2), radial(a0+s*w, 45.6, 49.4)], .6, 'acier', lisse=False, n=4)
        for s in (-.8,0,.8): tour('Plomb', [(0,-1.6), (1.1,-.9), (1.1,.6), (0,1.2)], T(radial(a0+s*w*1.05, 47.6+.8*math.sin(s*9), 52-(13 if k == 0 else 15)-1.6*s*s)), 'fonte', 8)

# ================================================================ cou coudé et lampe sous double treillis
with pris(corps):
    for s in (-1,1): boite('Chape_cou', (s*4.4,-27,113), (2,7,8), 'fonte', .5)
    barre('Pied_cou', (0,-19,112), (0,-27,111), 3.2, 'fonte'); barre('Axe_cou', (-6,-27,114), (6,-27,114), 1.4, 'acier')
p0 = V3((0,-27,114)); p1 = V3((0,-47,137)); LC = V3((0,-61,128))
with pris(cou):
    tourillon(p0, UX, 4.2, 7, 'bronze')
    for s in (-1,1): longeron(p0, p1, UX, 3.6, 3.0, 1.0, s*2.6, 'fer_noir', 2)
    tourillon(p1, UX, 3.6, 7.4, 'bronze')
    flexible([p0+V3((0,3.5,2)), p0.lerp(p1,.5)+V3((0,5,3)), p1+V3((0,3,4))], .9)
    for u in (.5,): barre('Entretoise_cou', p0.lerp(p1,u)-UX*2.8, p0.lerp(p1,u)+UX*2.8, .8, 'acier')
verin((0,-30,101), p0.lerp(p1,.45)+V3((0,-1,-1)), 2.8, 1.2, .4, 'fonte', False, pivots=(corps, cou))
with pris(corps): barre('Oreille_cou', (0,-27,99), (0,-31,101), 1.3, 'fonte')
with pris(tete):
    barre('Potence', p1, p1+V3((0,-9,4)), 1.8, 'fer_noir'); tuyau('Crosse', [p1+V3((0,-9,4)), p1+V3((0,-13.5,3)), LC+V3((0,0,9.6))], 1.5, 'fer_noir', n=8)
    flexible([p1+V3((0,2,3)), p1+V3((0,-5,9)), p1+V3((0,-13,7.5)), LC+V3((0,2.5,10))], .55)
    tour('Chapeau_lampe', arrondir([(0,6), (7.6,6), (9.8,6.4), (9.4,7.4), (6,9), (2.4,10.4), (0,10.6)], .4), T(LC), 'fer_noir', 22); couronne_vis(T(LC+UZ*9.25), 5.4, 4, .5, mat='bronze')
    tour('Culot_lampe', arrondir([(0,-10.6), (4,-10.4), (6.8,-8.6), (7,-6.6), (5.4,-6), (0,-6)], .4), T(LC), 'bronze', 22); vis(LC+V3((0,0,-10.8)), -UZ, 1.0, 'acier')
    treillis('Treillis_int', LC+V3((0,0,-6.4)), UZ, 4.6, 12.6, 14, 4, .14, 'bronze')
    treillis('Treillis_ext', LC+V3((0,0,-6.4)), UZ, 6.2, 12.6, 10, 3, .3, 'fer_noir')
    for z in (-5.6,5.6): anneau('Cercle_lampe', LC+UZ*z, UZ, 5.9, 7.0, 1.3, 'bronze', .2, 22)
    tour('Ampoule', [(1.6,-6), (3.3,-3), (3.6,.5), (2.6,3.6), (1.0,5), (0,5.2)], T(LC), 'verre_ambre', 14)
    tour('Filament', [(.2,-6.2), (.3,-3.2), (1.5,-2), (1.5,2), (.3,3.2), (.2,4.8)], T(LC), 'lampe', 8); tour('Douille_l', [(2,4.4), (2,6.2)], T(LC), 'bronze', 10)
    lampe(LC, 32, (1.,.6,.24), 9., ombre=True)
def bande(q0, q1, r, z0, z1, n=11):
    return [[LC+V3((math.sin(q)*r, -math.cos(q)*r, z)) for z in (z0, z1)] for q in np.linspace(q0, q1, n)]
for s in (1,-1):      # paupières : la haute (volet_g) tombe, la basse (volet_d) monte ; l'oeil s'écarquille, cligne, se ferme
    with pris(volets[s]):
        z0, z1 = (2.2, 8.2) if s > 0 else (-10.2, -5.4); rr = 8.1 if s > 0 else 7.8
        feuille('Paupiere', bande(-1.75, 1.75, rr, z0, z1), .7, 'fer_noir')
        ze = z0 if s > 0 else z1
        tuyau('Cil', [LC+V3((math.sin(q)*(rr+.1), -math.cos(q)*(rr+.1), ze)) for q in np.linspace(-1.75, 1.75, 13)], .6, 'acier', lisse=False, n=4)
        for q in (-1.75, 1.75): disque('Coulisseau', LC+V3((math.sin(q)*7.8, -math.cos(q)*7.8, (z0+z1)/2)), UZ, 1.15, 3.0, 'bronze', 0, n=6)
with pris(tete):
    for q in (-1.75, 1.75):
        u = V3((math.sin(q), -math.cos(q), 0)); barre('Tige_paupiere', LC+u*7.7+UZ*-10.6, LC+u*7.7+UZ*8, .55, 'acier_poli', n=5)
        for z in (-8.5, 6.4): barre('Patte_tige', LC+u*5.6+UZ*z, LC+u*7.8+UZ*z, .7, 'fer_noir', n=4)

# ---------------- diaphragme mobile et levier de soupape
with pris(diaph):
    disque('Membrane', (0,-36,96), UY, 7.5, .5, 'cuivre', n=18); disque('Bouton', (0,-36.6,96), UY, 1.8, 1.2, 'bronze', n=10)
with pris(soup):
    barre('Levier_soup', (9,34,112), (9,47,112), .8, 'acier'); disque('Poids_soup', (9,47,111), UZ, 2.6, 4.2, 'fonte'); disque('Clapet_soup', (9,34,112.2), UZ, 2.4, 1.6, 'bronze')
# tuyère à pare-étincelles (arrière droit)
with pris(corps):
    b0 = V3((-18,27,108))
    conduite([(-9,32,101), (-16,30,104), b0], 2.2, 'cuivre')
    cheminee(b0, 34, 3.6, 'fer_noir', 2, False)
    treillis('Pare_etincelles', b0+UZ*34, UZ, 5.2, 8, 12, 2, .24, 'bronze')
    anneau('Siege_pare', b0+UZ*34, UZ, 3.2, 5.6, 1.2, 'bronze', .2, 18); tour('Chapeau_pare', [(5.9,0), (5.6,.8), (2,2.8), (0,3)], T(b0+UZ*41.6), 'fer_noir', 18)
    barre('Hauban', b0+UZ*24, (-19,21,128), .7, 'acier')

# ================================================================ bras
for s in (-1,1):
    S, E_s, W = S_[s], E_[s], W_[s]
    with pris(ep[s]):
        ax = (E_s-S).cross(UY).normalized()
        axb = (E_s-S).cross(W-E_s).normalized()
        for k in (-1,1): longeron(S, E_s, axb, 4.6, 3.8, 1.3, k*3.4, 'fer_noir', 2)
        tourillon(E_s, axb, 4.2, 9.4, 'bronze'); barre('Entretoise', S.lerp(E_s,.55)-axb*3.4, S.lerp(E_s,.55)+axb*3.4, 1.0, 'acier')
        out = V3((s,-.15,.45)).normalized(); tg = out.cross(E_s-S).normalized()
        G = [[S+V3((s*1,0,0))+(out*math.cos(q)+tg*math.sin(q))*(8.6-2.4*u)+(E_s-S)*(u*.52-.1) for u in np.linspace(0,1,4)] for q in np.linspace(-1.5,1.5,8)]
        feuille('Epauliere', G, .8 if (G[1][0]-G[0][0]).cross(G[0][1]-G[0][0]).dot(out) > 0 else -.8, 'tole_rouillee' if s < 0 else 'peinture_noire')
        for q in (-1.15,0,1.15):
            for u in (.12,.82): vis(S+V3((s*1,0,0))+(out*math.cos(q)+tg*math.sin(q))*(8.6-2.4*u-.1)+(E_s-S)*(u*.52-.1), out*math.cos(q)+tg*math.sin(q), .55, 'acier')
        barre('Oreille', S.lerp(E_s,.7), S.lerp(E_s,.7)+V3((0,6,0)), 1.1, 'fer_noir')
    verin(S+V3((-s*4,7,4)), S.lerp(E_s,.7)+V3((0,5.4,0)), 3.6, 1.6, .42, 'fonte', False, pivots=(corps, ep[s]))
    with pris(corps): barre('Oreille_ep', S+V3((-s*7,2,2)), S+V3((-s*4,7.4,4)), 1.5, 'fonte')
    with pris(co[s]):
        axb = (E_s-S).cross(W-E_s).normalized()
        dd = (W-E_s).normalized()
        for k in (-1,1): barre('Radius', E_s+axb*k*2.4+dd*2, W+axb*k*2.0-dd*.8, 1.35, 'acier' if s < 0 else 'fer_noir')
        disque('Plateau_poignet', W-dd*3.6, dd, 4.0, 2.0, 'bronze'); disque('Frette_bras', E_s.lerp(W,.42), dd, 4.0, 2.6, 'bronze' if s < 0 else 'fonte', n=14)
        n1 = V3((s,0,.3)); n1 = (n1-dd*n1.dot(dd)).normalized(); n2 = dd.cross(n1)
        G = [[E_s.lerp(W,u)+(n1*math.cos(q)+n2*math.sin(q))*(4.6-1.0*u) for u in (.45,.62,.8)] for q in np.linspace(-1.4,1.4,7)]
        feuille('Brassard', G, .6 if (G[1][0]-G[0][0]).cross(G[0][1]-G[0][0]).dot(n1) > 0 else -.6, 'tole_rouillee' if s < 0 else 'peinture_noire')
        flexible([E_s+V3((s*2,5,1)), E_s.lerp(W,.45)+V3((s*3,4.5,2)), W-dd*4+V3((s*1,2.6,2))], .6)
    with pris(mn[s]):
        tourillon(W, axb, 2.6, 6.6, 'bronze')
# main droite (-X) : serre la perche
W = W_[-1]; G0 = GR
with pris(mn[-1]):
    t1 = U.cross(UX).normalized(); t2 = U.cross(t1).normalized()
    boite('Paume', (0,0,0), (3,7,10), 'fonte', .8, Mx=base3(G0+V3((-3.0,0,0)), (1,0,0), U))
    barre('Poignet_axe', W, G0+V3((-3,0,0)), 1.8, 'acier')
    for k, off in enumerate((-3.2,0,3.2)):
        c = G0+U*off; tuyau('Doigt', [c+V3((-3,0,0))+t1*2.0, c+t1*2.6+V3((.4,0,0)), c+V3((2.7,0,0)), c-t1*2.6+V3((.4,0,0))], .95, 'fer_noir' if k != 1 else 'acier', n=6)
    tuyau('Pouce', [G0+V3((-3,0,0))-t1*3+U*1.6, G0-t1*2.6+U*4.8, G0+V3((1.6,0,0))+U*4.6], 1.1, 'fer_noir', n=6)
# main gauche (+X) : griffe à tirer le tas
W = W_[1]; d = TOOL; n1 = UX.cross(d).normalized()
if n1.y > 0: n1 = -n1
with pris(mn[1]):
    barre('Manche_griffe', W, W+d*20, 2.0, 'acier'); disque('Virole', W+d*5, d, 3.2, 4, 'bronze', n=12); disque('Virole', W+d*17, d, 2.8, 3, 'bronze', n=12)
    c = W+d*21
    barre('Traverse_griffe', c-UX*10, c+UX*10, 2.0, 'fer_noir')
    for k in range(5):
        x = -9+4.5*k; q = c+UX*x
        tuyau('Dent_griffe', [q, q+d*7+n1*1.6, q+d*13-n1*.6, q+d*14.6-n1*5.6], 1.35, 'fer_noir' if k != 3 else 'acier', rayons=[1.15,1.0,.8,.22], n=6)
        vis(q-n1*2.0, -n1, .6, 'acier')
    lame = base3(c+d*4.5+n1*.9, UX, n1)
    plaque('Lame_griffe', [[(-10,-4.2), (10,-4.2), (10.6,3.6), (-10.6,3.6)]], .8, lame, 'tole_rouillee', .2)
    for x in (-8,-3,3,8): vis(lame@V3((x,-2.8,.45)), n1, .55, 'bronze')

# ================================================================ la perche télescopique : trois tubes d'acier, encoches limées
haut = F0+U*56
with pris(perche):
    barre('Tube_1', haut, F0-U*62, 2.1, 'acier', n=10)
    for u in (44, 2, -30, -59): disque('Manchon', F0+U*u, U, 2.75, 3.4, 'bronze', n=10)
    disque('Talon_perche', haut, U, 3.2, 2.6, 'fonte'); tuyau('Anse', [haut, haut+U*3.6+UX*2.6, haut+U*6.4, haut+U*3.6-UX*2.6, haut], .7, 'fer_noir', n=6)
    for k in range(5): disque('Encoche', F0-U*(8+k*5.2), U, 2.35, .7, 'fer_noir', 0, n=10)
    # pavillon d'écoute : le soutier colle la perche à son oreille mécanique
    ct = U.cross(UX).normalized()
    if ct.z < 0: ct = -ct
    tour('Pavillon_ecoute', [(.9,0), (1.4,3), (3.8,6.2), (4.2,6.4), (3.6,5.8), (1.1,2.8)], repere(F0+U*30, ct), 'bronze', 14); barre('Collier_ecoute', F0+U*28.6, F0+U*31.4, 2.6, 'fonte')
    barre('Tube_2', F0-U*56, F0-U*112, 1.55, 'acier_poli', n=8); disque('Manchon', F0-U*109, U, 2.05, 3, 'bronze', n=8)
with pris(pointe):
    barre('Tube_3', F0-U*92, TIP+U*9, 1.05, 'acier', n=8)
    tour('Pointe', [(0,0), (1.5,7), (1.9,8), (1.9,11), (1.1,11.4)], repere(TIP, U), 'fer_noir', 8)
    for u in (16,23,30,37): disque('Jauge', TIP+U*u, U, 1.3, .6, 'bronze', 0, n=8)

# ================================================================ garnitures noircies : ne restent clairs que les portées polies et la vis
noir = None
for o in list(bpy.data.objects):
    if o.type in ('MESH','CURVE') and o.data.materials and o.data.materials[0].name == 'bronze' and o.name.split('.')[0] in ('Couvre_joint','Rivets','Vis','Cornet','Cadre_fenetre','Barreau','Cercle_cuve','Frette','Sangle','Virole','Manchon','Frette_bras','Plateau_poignet','Toile_multi','Bague_toile','Toile_moteur','Pare_etincelles','Siege_pare','Bras_volet','Embase_fourche','Clarinette','Bord','Douille'):
        noir = noir or bpy.data.materials['fer_noir']; o.data.materials[0] = noir

# ================================================================ lieux d'usure et ancres
for o in list(bpy.data.objects):
    if o.type in ('MESH','CURVE'):
        if o.name.split('.')[0] in ('Cloche_face','Cloche_dar','Paroi_tremie','Raquette','Jupe','Auge','Calotte'): o['suie'] = .95
        elif o.name.split('.')[0] in ('Cloche_g','Cloche_gar','Cloche_d'): o['suie'] = .4
        elif o.name.split('.')[0] in ('Vis_de_dosage','Ame_vis','Dosage_pignon','Dosage_roue'): o['suie'] = .08; o['huile'] = .5
        elif o.name.split('.')[0] in ('Levre','Bord_releve','Bord_tremie','Tube_1','Tube_3'): o['suie'] = .12
        else: o['suie'] = .6
        if o.data.materials and o.data.materials[0].name in ('peinture_noire','fer_noir'): o['suie'] = .92      # la suie couvre la rouille des arêtes : la pièce doit lire charbon, la rouille n'est qu'un accent
ancre('regard', LC+V3((0,-7,0)), (0,-1,-.15), parent=tete)
ancre('main', GR, (0,-1,0), parent=mn[-1], cote='droite')
ancre('main', W_[1]+TOOL*10, (0,-1,0), parent=mn[1], cote='gauche')
ancre('prise_vapeur', (0,51,77), (0,1,0), parent=corps)
ancre('prise_courant', (21,31,93), (.75,.66,0), parent=corps)
ancre('interaction', (0,-22,150), (0,-1,0), parent=corps, action='charger_tremie')
vapeur((-18,27,151), (0,0,1), .3, .1, .5, 'fumee', 0, parent=corps)
vapeur((9,34,115), (0,.3,1), .5, .08, 1.2, 'vapeur', .25, parent=soup)
vapeur((-6,46,59), (0,.3,-1), .2, .03, .3, 'goutte', .4, parent=corps)
vapeur((0,6,168), (0,0,1), .15, .3, .12, 'suie', 0, parent=corps)

# ================================================================ cycles
bpy.context.view_layer.update()
CW0 = corps.matrix_world.copy()
def M_corps(): bpy.context.view_layer.update(); return corps.matrix_world@CW0.inverted()
def corps_(dx=0, dy=0, dz=0, rx=0, ry=0, rz=0): placer(corps, dx, dy, dz, rx, ry, rz)
def jambes(pieds=None, pied_rot=None):
    """pieds : {i: (dx,dy,dz)} déplacement de chaque cheville (monde)"""
    M = M_corps()
    for i in range(3):
        H, K, A = H_[i], K_[i], A_[i]; d = V3((pieds or {}).get(i, (0,0,0))); H1 = M@H; A1 = A+d; K1 = cinematique2(H1, A1, (K-H).length, (A-K).length, radial(PHI[i], 1, .15))
        orienter(cu[i], H, K, H1, K1); orienter(ti[i], K, A, K1, A1)
        W = anim._repos_monde(pi_[i]); r = (pied_rot or {}).get(i, 0)
        pi_[i].matrix_world = T(A1)@Matrix.Rotation(math.radians(r), 4, 'X')@T(-A)@W; bpy.context.view_layer.update()
def bras(s, but, dirm=None, pli=None):
    """but : position voulue du poignet (monde) ; dirm : direction de la main (repos : axe de l'outil)"""
    M = M_corps(); S, E, W = S_[s], E_[s], W_[s]; S1 = M@S; L1, L2 = (E-S).length, (W-E).length
    d = V3(but)-S1
    if d.length > (L1+L2)*.995: but = S1+d.normalized()*(L1+L2)*.995
    E1 = cinematique2(S1, but, L1, L2, pli or (s*.8, .5, -.2)); orienter(ep[s], S, E, S1, E1); orienter(co[s], E, W, E1, but)
    if dirm is not None: orienter(mn[s], W, W+TOOL if s > 0 else W+U, V3(but), V3(but)+V3(dirm).normalized())
    else: W0 = anim._repos_monde(mn[s]); mn[s].matrix_world = T(V3(but)-W)@W0; bpy.context.view_layer.update()
def sonde(tip=None, ext=0., tenir=True):
    """pointe de la perche posée en tip (monde) ; la perche passe toujours par la fourche ; la main droite suit"""
    M = M_corps(); F1 = M@F0; tip = V3(tip) if tip is not None else TIP; u1 = (F1-tip).normalized(); sl = (F1-tip).length-LP-ext
    a = F1-u1*sl; orienter(perche, F0, F0+U, a, a+u1); placer(pointe, *(-U*ext))
    if tenir:
        G1 = F1-u1*44; bras(-1, G1+V3((-3.5,1,0)), u1, pli=(-1,.3,-.3))
    return u1
def gauche(dx=0, dy=0, dz=0, pitch=0., M=None):
    d = Matrix.Rotation(math.radians(pitch), 3, 'X')@TOOL
    bras(1, (M_corps()@W_[1])+V3((dx,dy,dz)), d)
def lampe_(cx=0, cz=0, tx=0, tz=0, v=0.):
    tourner(cou, x=cx, z=cz); tourner(tete, x=tx, z=tz)
    placer(volets[1], dz=-6.4*v); placer(volets[-1], dz=5.4*v)
def divers(j=0., so=0., di=0.):
    for k in jupes: tourner(jupes[k], x=j*(1 if k == 0 else -.7))
    tourner(soup, x=-so); placer(diaph, dy=-di)
def repos(t):
    r = onde(t); corps_(.8*onde(t,1,.25), 0, -1.2+1.2*onde(t,2), .7*r, .8*onde(t,1,.25), 0); jambes()
    bob = max(0, onde(t,1,.6))**4
    sonde((TIP.x+1.2*r, TIP.y, 0)); gauche(0, 1.5*onde(t,1,.3), 1.5*r, 3*r)
    lampe_(2.5*onde(t,2,.1), 17*onde(t,1,.0)+4*onde(t,3), 3*onde(t,2,.3), 8*onde(t,1,.12), max(0, 1-abs(t-.62)/.035))
    divers(2*onde(t,2), 22*bob, .5*max(0,onde(t,5))*bob)
APPUI = .70; FOULEE = 72*APPUI
def marche(t):
    ph = {0: .0, 2: 1/3, 1: 2/3}
    pieds = {}; rot = {}; mx = 0; my = 0; lev = 0
    for i in range(3):
        u = (t+ph[i]) % 1.
        if u < APPUI: pieds[i] = (0, FOULEE*(u/APPUI-.5), 0)
        else:
            s = (u-APPUI)/(1-APPUI); h = math.sin(math.pi*s)**.9; pieds[i] = (0, FOULEE*(.5-anim.lisse_(s)), 13*h); rot[i] = -12*math.sin(2*math.pi*s)
            mx -= h*math.sin(PHI[i])*5.5; my += h*math.cos(PHI[i])*4.5; lev = max(lev, h)
    corps_(mx, my, -4.0+1.6*lev, -my*.55, mx*.55, 2.4*onde(t,1,.1)); jambes(pieds, rot)
    # la perche pique le tas devant chaque pas
    q = (t*1) % 1.; p = max(0, math.sin(2*math.pi*(q-.05)))
    sonde((TIP.x-2, TIP.y+10-18*onde(t,1,.2), 15*max(0,onde(t,1,.45))**.8), 0)
    gauche(2*onde(t,1,.33), 5*onde(t,1,.1), 2+2*lev, 6*onde(t,1,.25))
    lampe_(8+3*onde(t,3), 9*onde(t,1,.3), 6, 4*onde(t,1,.5)); divers(9*onde(t,3,.2), 6*lev, 0)
def _k(t, cles):
    """interpolation lissée entre clés (t, valeurs)"""
    for (t0, v0), (t1, v1) in zip(cles, cles[1:]):
        if t <= t1:
            u = anim.lisse_(min(max((t-t0)/(t1-t0), 0), 1)); return [a+(b-a)*u for a, b in zip(v0, v1)]
    return list(cles[-1][1])
def travail(t):
    # 0-.13 lève la perche ; .13-.20 pique ; .20-.44 écoute (col sur la perche) ; .44-.62 allonge la griffe au sol ; .62-.86 tire ; retour
    X, Y = TIP.x, TIP.y
    tip = _k(t, [(0,(X,Y,0)), (.13,(X-6,Y+30,48)), (.20,(X+2,Y-14,0)), (.44,(X+2,Y-14,0)), (.52,(X,Y+6,14)), (.60,(X,Y,0)), (1,(X,Y,0))])
    ext = _k(t, [(0,(0,)), (.13,(0,)), (.20,(6,)), (.44,(6,)), (.58,(0,)), (1,(0,))])[0]
    cp = _k(t, [(0,(0,0,0)), (.13,(0,5,2)), (.20,(0,-8,-7)), (.40,(-3,-5,-5)), (.52,(0,0,0)), (.64,(2,-9,-13)), (.72,(2,-7,-12)), (.86,(1,7,-3)), (1,(0,0,0))])
    rx = _k(t, [(0,(0,)), (.13,(-6,)), (.20,(8,)), (.44,(3,)), (.64,(13,)), (.86,(-7,)), (1,(0,))])[0]
    corps_(cp[0], cp[1], cp[2], rx, 0, 0); jambes()
    sonde(tip, ext)
    g = _k(t, [(0,(0,0,0,0)), (.44,(0,4,4,8)), (.64,(4,-24,-20,-22)), (.72,(3,-20,-22,-6)), (.86,(-7,20,-4,20)), (1,(0,0,0,0))])
    gauche(g[0], g[1], g[2], g[3])
    l = _k(t, [(0,(0,0,0,0)), (.13,(-12,-12,-6,0)), (.21,(16,-20,8,0)), (.29,(22,-48,8,-18)), (.41,(22,-48,8,-18)), (.53,(6,22,0,8)), (.66,(26,26,14,10)), (.86,(0,10,-4,0)), (1,(0,0,0,0))])
    lampe_(l[0], l[1], l[2], l[3]); divers(12*onde(t,3)*(1 if t > .6 and t < .9 else .2), 34*max(0,onde(t,1,.3))**6, 0)
def parle(t):
    # deux coups de perche (stop), puis la voix au cornet
    b = _k(t, [(0,(0,)), (.1,(16,)), (.17,(0,)), (.26,(16,)), (.33,(0,)), (1,(0,))])[0]
    v = max(0, onde(t,7))*(1 if .38 < t < .92 else 0)
    corps_(0, 0, -1+1.4*v, 1.5*onde(t,2), 0, 3*onde(t)); jambes()
    sonde((TIP.x, TIP.y+b*.4, b))
    gauche(3*onde(t), -4*abs(onde(t,2)), 5*abs(onde(t,2)), -14*abs(onde(t,2)))
    lampe_(-6+5*onde(t,4)*v, 14*onde(t,1), -5*v, 9*onde(t,2), .15+.75*max(0,onde(t,7,.5)) if .38 < t < .92 else .15); divers(3*onde(t,4), 10*v, 2.2*v)
def peur(t):
    r = onde(t, 9); sp = 13+.6*onde(t,2)
    corps_(.35*r, 5, -15+.6*onde(t,13), -8, .4*onde(t,11), 0)
    jambes({i: tuple(radial(PHI[i], sp, 0)) for i in range(3)})
    sonde((TIP.x+10, TIP.y+40, 52+2*r)); gauche(-4, 13+.6*r, 22, 44)
    lampe_(-34+r, 2.5*onde(t,6), 46, 3*onde(t,5), 0 if onde(t,5,.1) < .55 else .9); divers(3*r, 34*max(0,onde(t,3)), 0)
def froid(t):
    r = onde(t); q = .25*onde(t,17)
    corps_(q, 2, -9+.6*r, 5+.6*r, 0, 0); jambes({i: tuple(radial(PHI[i], -3, 0)) for i in range(3)})
    sonde((TIP.x+4, TIP.y+22, 0)); gauche(-6, 8, -6+q, 16)
    lampe_(28+2*r, 3*r, 26, 0, .72+.08*r); divers(q*4, 0, 0)
if not os.environ.get('RAPIDE'):
    cycle('repos', 5.0, repos); cycle('marche', 1.8, marche, avance=.72); cycle('travail', 6.0, travail); cycle('parle', 3.0, parle); cycle('peur', 2.4, peur); cycle('froid', 4.0, froid)
exporter(dict(titre='Soutier', matricule='SOUT 2208', espece='BES-GAB-CHAUF', metier='soutier des nefs', masse_kg=190, resume='Une cloche noire sur trois raquettes, coiffée d’une trémie, qui sonde le tas à la perche et le dose à la vis.', fiche='docs/bestiaire/gabarits/chauffeurs-et-soutiers.md'), taille=(0,0,172), tolerer=('Graduation','Texte','Aiguille'))
