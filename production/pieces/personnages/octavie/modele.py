"""Octavie Brasure, souffleuse clandestine (REC-ARC-06, SOC-FACT-SOUF). Elle rebouche les trous de livret au chalumeau.
Parti de forme. Silhouette : une cloche voûtée de sacoches, capuche haute, chalumeau tendu, trois miroirs en crosse au-dessus de la tête.
Masses : manteau lourd et ourlet long derrière, jambes minces aux pieds emmaillotés, petite tête rentrée.
Asymétrie : volet de capuche sur la moitié gauche (x > 0) du visage, loupe sur l'oeil droit, crosse à miroirs plantée à gauche.
Énergie : accumulateur volé au dos, soufflet de hanche mené par train d'engrenages, bouteille à gaz, échappement étouffé à la laine de laitier.
Visage : émail crème, paupière et sourcil mobiles, mâchoire articulée ; le grand train de hanche est à nu entre les pans.
Geste : le livret serré contre soi, la flamme qui s'approche, un regard par-dessus l'épaule."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('octavie', 'creature', tol=.12)

# ---------- visserie et tubes allégés (budget d'un gabarit : 62 000)
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    a = np.linspace(0, 2*np.pi, 5, endpoint=False); B = np.array([[0, 0, r*h]]+[[r*math.cos(x), r*math.sin(x), -r*.25] for x in a]); F = [(0, 1+j, 1+(j+1) % 5) for j in range(5)]; VV, FF = [], []
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [tuple(k+i*len(B) for k in f) for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); s = r*1.0; maillage('Vis', [F@V3((a, b, -r*.2)) for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))]+[F@V3((a*.8, b*.8, r*.9)) for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=20.)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.25), (r, r*.9), (0, r*2.6)], repere(p, n), 'laiton', 6)
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur
HQ = [False]
def _seg(r, n=None):
    if HQ[0]: k = int(min(max(r*6, 10), 20)); return min(k, n) if n else k
    k = int(min(max(4+r*.7, 4 if r < .7 else 5 if r < 1.6 else 6), 14)); return max(3, min(k, n) if n else k)
base.seg = _seg; meca.seg = _seg
_arr = base.arrondir
def arrondir(pts, b=.05, s=None, ferme=False): return _arr(pts, b, s or 1, ferme)
base.arrondir = arrondir; meca.arrondir = arrondir
_txt = base.texte
def texte(txt, Mx, h, mat='encre', ep=.02): o = _txt(txt, Mx, h, mat, .03); o.data.resolution_u = 1; return o
base.texte = texte; meca.texte = texte
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); k = max(8, int(min(L/(r*2.6), 30)))|1
    P = lissage(pts, k); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=5)
    if colliers:
        for a, b in ((P[0], P[2]), (P[-1], P[-3])): tour('Collier', [(r*1.5, 0), (r*1.5, r*1.8), (r*.9, r*2.0)], repere(a, b-a), 'laiton', 6)
meca.flexible = flexible
def tourillon(p, axe, r, L, mat, n=6, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.7, -h), (r*.98, -h+r*.2), (r*.98, h-r*.2), (r*.7, h), (0, h)], repere(p, ax), mat)
    for s_ in (1, -1):
        F = repere(p+ax*s_*h, ax*s_); tour('Axe', [(r*.34, -.1), (r*.3, r*.16), (0, r*.16)], F, 'acier', 8)
        couronne_vis(F, r*.55, 3, max(.28, r*.09), -.02)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.3, r*.11))
meca.tourillon = tourillon
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=1):
    p, q = V3(p), V3(q); L = (q-p).length; a, b = r0*1.3, L-r1*1.3
    return plaque('Longeron', [capsule(L, r0, r1), [(a, -r0*.4), (b, -r1*.4), (b, r1*.4), (a, r0*.4)]], ep, base3(p+V3(axe).normalized()*dec, q-p, axe), mat, 0.)
_dev = meca._developpante
meca._developpante = lambda m, z, **k: _dev(m, z, k=2, **k)
FN, FO, LA, LM, BZ, AC, AP, CU, ZN = 'fer_noir', 'fonte', 'laiton', 'laiton_mat', 'bronze', 'acier', 'acier_poli', 'cuivre', 'zinc'
TO, BI, VE, CR, RO, TR, LL = 'toile', 'bitume', 'peinture_verte', 'peinture_creme', 'peinture_rouge', 'tole_rouillee', 'laine_laitier'
rng = np.random.default_rng(1130)
def rond(nom, profil, p, n, mat, k=None): return tour(nom, arrondir(profil, .2), repere(p, n), mat, k)
def anneau(c, r, rt, mat, n=(1, 0, 0), k=8, m=3):
    F = repere(c, n); tuyau('Anneau', [F@V3((r*math.cos(a), r*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, k+1)], rt, mat, lisse=False, n=m, bouts=False)
def grille(nom, P, mat, ep=.5, lisse=60.):
    """nappe épaisse : P tableau (lignes, colonnes, 3) ; les deux faces et les quatre chants"""
    P = np.array(P, float); l, c = P.shape[:2]; d1 = np.gradient(P, axis=0); d2 = np.gradient(P, axis=1); N = np.cross(d2, d1); N /= (np.linalg.norm(N, axis=2, keepdims=True)+1e-9)
    V = np.concatenate([(P+N*ep/2).reshape(-1, 3), (P-N*ep/2).reshape(-1, 3)]); m = l*c; F = []
    for i in range(l-1):
        for j in range(c-1):
            q = (i*c+j, i*c+j+1, (i+1)*c+j+1, (i+1)*c+j); F += [q, tuple(k+m for k in q[::-1])]
    B = list(range(c))+[i*c+c-1 for i in range(1, l)]+[(l-1)*c+j for j in range(c-2, -1, -1)]+[i*c for i in range(l-2, 0, -1)]
    F += [(a, a+m, b+m, b) for a, b in zip(B, B[1:]+B[:1])]; return maillage(nom, V, F, mat, lisse=lisse)

# ================= OSSATURE ET PIVOTS =================
HD, KD, AD = V3((-11, 3, 72)), V3((-12.5, -3, 41)), V3((-13.5, 3, 11))
HG, KG, AG = V3((11, 3, 72)), V3((12.5, -3, 41)), V3((13.5, 3, 11))
SD, ED, WD = V3((-25, 2, 129)), V3((-36, -1, 104)), V3((-26, -25, 101))
SG, EG, WG = V3((25, 2, 129)), V3((35, -3, 103)), V3((17, -26, 108))
HC = V3((0, -13, 152))                                                      # centre de tête
bas = pivot('bassin', (0, 3, 74)); tr_ = pivot('tronc', (0, 4, 92), bas)
man = pivot('manteau', (0, 4, 128), tr_)
cou = pivot('cou', (0, -4, 139), tr_); tete = pivot('tete', (0, -10, 147), cou)
epD, epG = pivot('epaule_D', SD, tr_), pivot('epaule_G', SG, tr_)
coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG)
pgD, pgG = pivot('poignet_D', WD, coD), pivot('poignet_G', WG, coG)
cuD, cuG = pivot('cuisse_D', HD, bas), pivot('cuisse_G', HG, bas); tiD, tiG = pivot('tibia_D', KD, cuD), pivot('tibia_G', KG, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)

# ================= JAMBES : minces, pieds emmaillotés pour marcher sans bruit =================
with pris(bas):
    tour('Bassin', arrondir([(0, 66), (11, 66), (15, 71), (14, 80), (10, 85), (0, 85)], 2), Matrix.Translation((0, 3, 0))@Matrix.Diagonal((1, .8, 1, 1)), FO, 14)
    for s, H in ((-1, HD), (1, HG)): tourillon(H, UX, 5.6, 9, BZ)
def jambe(s, H, K, A, cu, ti, pi_):
    with pris(cu):
        for o in (-3.6, 3.6): longeron(H, K, UX, 4.6, 4.0, 1.2, o, FO)
        barre('Femur', H, K, 2.4, FN, .2); tourillon(K, UX, 4.4, 9.6, LM if s > 0 else BZ)
        d = (K-H).normalized(); tour('Guetre_cuisse', [(4.6, 5), (5.6, 8), (5.0, 24), (4.0, 25)], repere(H, d), TO, 10)
        for k in (9, 21): anneau(H+d*k, 5.6, .55, LM, d, 10)
    verin(H+V3((0, 6, -1)), K+V3((0, 5, -5)), 3.4, 1.6, .4, FN, False, pivots=(cu, ti))
    with pris(ti):
        for o in (-3.3, 3.3): longeron(K, A, UX, 4.0, 3.2, 1.1, o, FO)
        barre('Tibia', K, A, 2.1, FN, .2); tourillon(A, UX, 3.4, 8.8, FO)
        d = (A-K).normalized()
        if s < 0:
            tour('Jambiere', [(4.6, 6), (6.2, 8), (5.0, 22), (3.9, 23)], repere(K, d), LM, 12)
            for k in (9, 20): anneau(K+d*k, 6.0-.04*k, .5, BZ, d, 12)
        else:
            tour('Bandage', [(4.3, 4), (5.4, 6), (5.8, 14), (4.6, 24), (4.0, 24.4)], repere(K, d), TO, 10)
            for k, m_ in ((7, CR), (11.4, TR), (16, CR), (20, BI)): anneau(K+d*k, 5.7 if k < 15 else 5.2, .7, m_, d+V3((.12, 0, 0)), 10)
        rond('Genouillere', [(0, -1), (4.4, -1), (4.8, .4), (3, 2.2), (0, 2.6)], K+V3((0, -5.0, 0)), -UY, CU if s > 0 else LM, 12); barre('Axe_genou', K, K+V3((0, -5.6, 0)), 1.2, AC)
    with pris(pi_):
        x0 = A.x; sole = [(-6.5, -12), (-4.5, -16), (4.5, -16), (6.5, -12), (7, 7), (4.5, 10), (-4.5, 10), (-7, 7)]
        plaque('Semelle', [sole], 2.6, Matrix.Translation((x0, 0, 1.3)), BI, .4)
        plaque('Semelle_fer', [sole], 1.0, Matrix.Translation((x0, 0, 3.0))@Matrix.Diagonal((.92, .94, 1, 1)), FN, .2)
        tour('Chausson', arrondir([(0, 0), (6.4, 0), (6.2, 2.4), (4.4, 4.6), (0, 5.6)], .8), Matrix.Translation((x0, -5, 3.3))@Matrix.Diagonal((1., 1.6, 1., 1.)), TO, 12)
        boite('Talon', (x0, 4, 6.5), (10, 10, 6.6), FO, 1.8)
        for y_ in (-9, -2, 5): tuyau('Ficelle', [V3((x0+6.6*math.cos(a), y_, 3.4+(6.2 if y_ > -6 else 4.8)*math.sin(a))) for a in np.linspace(0, math.pi, 7)], .5, CR if y_ != -2 else TR, lisse=False, n=3)
        for o in (-4.6, 4.6): plaque('Chape_pied', [[(-4, 0), (4, 0), (2.4, 8.6), (-2.4, 8.6)]], 1.0, base3((x0+o, 3, 4), UY, UX), FN, .2)
        rivets([V3((x0+a*.94, b*.95, 3.6)) for a, b in sole], [UZ]*8, .55, BZ)
jambe(-1, HD, KD, AD, cuD, tiD, piD); jambe(1, HG, KG, AG, cuG, tiG, piG)

# ================= CHÂSSIS, TRAIN ET SOUFFLET (visibles par la fente du manteau) =================
with pris(tr_):
    barre('Colonne', (0, 6, 78), (0, 4, 138), 3.4, FO)
    for z in (90, 96, 102, 108): rond('Vertebre', [(0, -1.3), (4.6, -1.3), (5.4, 0), (4.6, 1.3), (0, 1.3)], (0, 6-(z-90)*.04, z), UZ, FN if z % 12 else BZ, 10)
    plaque('Platine_ventre', [[(-12, -20), (12, -20), (15, 6), (10, 22), (-10, 22), (-15, 6)], cercle(-8, 14, 2.4), cercle(-9, -13, 2.2)], 1.4, base3((0, -9, 100), UX, -UY), FN, .3)
    for x_, m_ in ((-7.6, CU), (-4.2, LA)): conduite([(x_, -10.4, 89), (x_, -11.4, 97), (x_+2, -11.2, 108), (x_+1, -9.4, 118)], .95, m_)
    for z_ in (94, 111): tuyau('Nervure', [V3((-12, -9.6, z_)), V3((0, -10.4, z_+1.5)), V3((12, -9.6, z_))], .7, FO, lisse=False, n=4)
    rivets([V3((x_, -9.8, z_)) for x_ in (-10, -1, 6, 11) for z_ in (91, 108)], [-UY]*8, .7, LA)
    for x_, z_ in ((-11, 82), (11, 82), (-9, 120), (9, 120)): vis((x_, -9.8, z_), -UY, .7, BZ)
    barre('Entretoise_b', (0, -9, 84), (0, 5, 82), 1.8, FN); barre('Entretoise_h', (0, -9, 118), (0, 5, 116), 1.8, FN)
    boite('Thorax', (0, -1, 127), (30, 16, 20), FN, 3)
    boite('Pont_epaules', (0, 2, 130), (50, 6, 6), FO, 1.5)
    # corset de laiton dans le haut de la fente
    for z_, w_ in ((123, 11), (129.5, 9.5)):
        tuyau('Corset', [V3((-w_, -8.6, z_+1.2)), V3((0, -10.6, z_-1)), V3((w_, -8.6, z_+1.2))], .85, LA, lisse=False, n=5); vis((0, -11.3, z_-1), -UY, .7, AC)
    # moteur de hanche : grand train module 4 mm, 16:40 puis 14:34, à nu entre les pans du manteau
    plaque('Platine_hanche', [[(-15.5, -13), (10, -14), (17.5, -7), (17.5, 8), (11, 11), (-10, 11), (-15.5, 6)], cercle(-11, 7, 1.8), cercle(13, 6, 1.6), cercle(-11, -9, 2)], 1.2, base3((0, -12.2, 79), UX, -UY), FN, .3)
    tuyau('Cadre_hanche', [V3((x_, -12.9, 79+z_)) for x_, z_ in ((-15.5, -13), (10, -14), (17.5, -7), (17.5, 8), (11, 11), (-10, 11), (-15.5, 6), (-15.5, -13))], .7, LA, lisse=False, n=5)
    rivets([V3((x_, -12.75, 79+z_)) for x_, z_ in ((-13, -11), (-3, -12), (8, -12), (15.5, -5), (15.5, 7), (9, 9), (-4, 9), (-13, 4))], [-UY]*8, .75, LA)
    for z_ in (70, 87): barre('Entretoise_hanche', (0, -12, z_), (0, 5.5, z_+1), 1.6, FN)
    W0 = base3(V3((-10.5, -14.4, 80)), UX, -UY)
    axes, wfin = train('Train_soufflet', W0, [(.4, 16, 40, math.radians(-8)), (.4, 14, 34, math.radians(12))], 1.6, mats=(LA, LA, LA), ep=1.2, pas_z=1.35)
    for i, a in enumerate(axes):
        q = a.translation; barre('Palier', (q.x, -12.4, q.z), (q.x, -16.2-i*1.35, q.z), 1.0, AP); rond('Chapeau_axe', [(0, 0), (1.8, 0), (1.3, 1), (0, 1.2)], (q.x, -16.0-i*1.35, q.z), -UY, AC, 8)
    rond('Moteur_vap', [(0, 0), (4.4, 0), (4.8, 1), (4.8, 4), (3, 4.6), (0, 4.6)], (-10.5, -7.6, 80), -UY, CU, 14)
    conduite([(-10.5, -8.5, 82), (-15, -5, 92), (-12, 4, 112), (-8, 12, 118)], .9, CU)
    Qf = axes[-1].translation
    came = rond('Came', [(0, -.7), (2.6, -.7), (2.6, .7), (0, .7)], (Qf.x+.9, -18.4, Qf.z), -UY, AC, 12)
    # l'excentrique est calé sur la dernière roue et tourne avec elle
    attacher(came, next(o for o in bpy.data.objects if o.name.startswith('Train_soufflet_1_menee')).parent)
    barre('Arbre_came', (Qf.x, -16, Qf.z), (Qf.x, -18.8, Qf.z), .9, AP)
    # soufflet à plis d'amiante sous le plateau poussé par la came
    SX, SZ = Qf.x, Qf.z-11.6
    boite('Sommier', (SX, -18.6, SZ-4.8), (10, 6, 2), FO, .5); barre('Patte_sommier', (SX, -17, SZ-4.8), (SX, -12, SZ-4.8), 1.2, FO)
    for k in range(5): boite('Pli', (SX, -18.6, SZ-3.4+k*1.6), (9.4 if k % 2 else 7.6, 5.6 if k % 2 else 4.4, 1.7), TO if k % 2 else TR, .5)
    pl = boite('Plateau', (SX, -18.6, SZ+4.6), (10.4, 6.4, 1.3), LA, .35)
    tige = barre('Tige_came', (SX, -18.6, SZ+4.6), (SX, -18.6, Qf.z-3.4), .7, AP)
    galet = rond('Galet_came', [(0, -.7), (1.2, -.7), (1.2, .7), (0, .7)], (SX, -18.4, Qf.z-3.6), -UY, BZ, 8)
    e_ = piston(pl, 1.8, abs(wfin)); bpy.context.view_layer.update(); attacher([tige, galet], e_)
    rond('Clapet', [(0, 0), (1.6, 0), (1.6, .8), (.6, 1.2), (0, 1.3)], (SX+2.6, -21.4, SZ-4.8), -UY, CU, 8)
    conduite([(SX-3, -19, SZ-4.8), (SX-9, -17, SZ-5.6), (-17, -12, SZ-2), (-21, -2, 96)], .85, CU)
    # manomètre et plaque de fonderie limée
    gp = V3((8.6, -12, 114)); barre('Piquage', (8.6, -8, 114), gp+V3((0, -2, 0)), 1.3, LA); cadran(repere(gp, -UY), 4.2, 16, 12, 9.5, divisions=20, animer=(.05, 1.7))
    conduite([(8.6, -10, 111), (10, -12, 103), (7, -12, 93), (2, -10, 86), (-2, -2, 82)], .7, CU)
    plaque_id((0, -10, 120.5), -UY, [('E ----  SERIE VII', 1.15)], 16, 3.2, LM)
    for k in range(4): barre('Trait_lime', (-6.6+k*1.3, -10.12, 119.4), (-4.8+k*1.3, -10.12, 121.8), .16, AP, 0, n=4)
    lampe_ampoule((-3, -11.9, 89.2), (0, -.6, -1), 1.3, puissance=30., couleur=(1., .6, .24), portee=1.8)
with pris(tr_):
    # étrier qui retient la grille de la lampe de hanche à la platine
    for dx_ in (-1.0, 1.0): barre('Etrier_lampe', (-3+dx_*.4, -12.2, 89), (-3+dx_*1.2, -14.0, 86.6), .28, AC, 0, n=4)
    barre('Etrier_bas', (-4.4, -14.0, 86.8), (-1.6, -14.0, 86.8), .25, AC, 0, n=4)

# ================= MANTEAU DE TOILE GOUDRONNÉE =================
def rz(z):                                                                  # demi-largeur, demi-profondeur, centre y
    return (np.interp(z, [20, 40, 70, 98, 116, 132, 142], [43, 40, 31, 27, 28.5, 25, 13]),
            np.interp(z, [20, 40, 70, 98, 116, 132, 142], [34, 31, 24, 21, 20.5, 17, 11]),
            np.interp(z, [20, 40, 70, 98, 116, 132, 142], [10, 8, 4, 2, 2, 2, -1]))
def manteau(a, z, extra=0.):
    """a : angle (0 = dos en +Y, pi = devant), z : hauteur ; surface avec plis qui s'ouvrent vers le bas"""
    rx, ry, cy = rz(z); pli = 1+.075*np.clip((100-z)/70, 0, 1)*np.sin(9*a+.6)+.02*np.sin(5*a+z*.09)
    s, c = np.sin(a), np.cos(a); e = .86
    return np.array((np.sign(s)*abs(s)**e*(rx*pli+extra), cy+np.sign(c)*abs(c)**e*(ry*pli+extra), z))
def normale(a, z):
    p = manteau(a, z); d = np.cross(manteau(a+.02, z)-p, manteau(a, z+.5)-p); d /= np.linalg.norm(d)
    if d[:2]@(p[:2]-np.array((0, rz(z)[2]))) < 0: d = -d
    return V3(d)
def ourlet(a): return float(np.interp(abs(a), [0, .8, 1.6, 2.3, 2.9], [21, 27, 38, 49, 56]))+2.6*math.sin(a*11)+1.4*math.sin(a*23)
def fente(z): return float(np.interp(z, [20, 60, 90, 112, 124, 140], [.70, .68, .74, .56, .34, .1]))   # demi-angle d'ouverture devant
with pris(man):
    na, nz = 44, 17
    for s in (1, -1):
        G = []
        for j in range(nz):
            row = []
            for i in range(na//2+1):
                t = i/(na//2); z0 = None
                zt = 133; a_ = t*(math.pi-.4); zb = ourlet(a_); z = zb+(zt-zb)*j/(nz-1); a = t*(math.pi-fente(z))
                row.append(manteau(s*a, z, .25*(s > 0)))
            G.append(row)
        G = np.array(G)
        if s < 0: G = G[:, ::-1]
        grille('Manteau_pan', G, BI, .9)
        # liserés : ourlet et bords de la fente, piqués
        bord = [V3(manteau(s*t*(math.pi-fente(ourlet(t*(math.pi-.4)))), ourlet(t*(math.pi-.4)), .5)) for t in np.linspace(0, 1, 26)]
        tuyau('Ourlet', bord, .85, TO, lisse=False, n=4)
        devant = [V3(manteau(s*(math.pi-fente(z)), z, .5)) for z in np.linspace(ourlet(math.pi-.4), 133, 16)]
        tuyau('Bord_fente', devant, .9, TO if s > 0 else TR, lisse=False, n=4)
        rivets([devant[i]+normale(s*(math.pi-fente(devant[i].z))-s*.05, devant[i].z)*.7 for i in range(1, 16)], [normale(s*(math.pi-fente(devant[i].z)), devant[i].z) for i in range(1, 16)], .7, LM)
    # coutures de rapiéçage à gros points clairs
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update()
    pans = [o for o in bpy.data.objects if o.name.startswith('Manteau_pan')]
    VV, FF = [], []
    for o in pans:
        k = len(VV); VV += [o.matrix_world@v.co for v in o.data.vertices]; FF += [[k+i for i in f.vertices] for f in o.data.polygons]
    ARBRE = BVHTree.FromPolygons(VV, FF)
    def colle(a, z, lift=.15):
        q = V3(manteau(a, z, 2.5)); loc = ARBRE.find_nearest(q)[0]; return loc+(q-loc).normalized()*lift
    for a0, z0, a1, z1 in ((.3, 46, .5, 104), (-1.2, 52, -.9, 96), (1.9, 60, 2.2, 112), (-2.1, 66, -2.3, 104), (-.2, 30, .9, 36)):
        for k in range(11):
            t = (k+.5)/11; a = a0+(a1-a0)*t; z = z0+(z1-z0)*t; d = (V3(manteau(a+.04, z))-V3(manteau(a-.04, z))).normalized(); d = (d+UZ*.4).normalized()*.022
            barre('Point', colle(a-d.length, z-.5), colle(a+d.length, z+.5), .32, CR, 0, n=3)
    # pièces rapportées
    for a, z, w, h, m in ((.55, 62, 13, 11, VE), (-1.55, 84, 11, 13, TO), (2.15, 78, 9, 12, TR), (-.35, 44, 14, 9, TO), (-2.25, 52, 9, 8, VE)):
        G = [[manteau(a+(u-.5)*w/28+.03*(v-.5), z+(v-.5)*h+(u-.5)*2, .65) for u in np.linspace(0, 1, 5)] for v in np.linspace(0, 1, 4)]
        grille('Piece', G, m, .55)
        cs = [(a-w/62, z-h/2+1.4), (a+w/62, z-h/2+1.6), (a+w/62, z+h/2-1), (a-w/62, z+h/2-1.2), (a, z-h/2+1.2), (a, z+h/2-.9)]
        rivets([V3(manteau(x, y, 1.05)) for x, y in cs], [normale(x, y) for x, y in cs], .6, BZ)

# ---------- sacoches : le manteau en est fait
def sacoche(a, z, w, h, d, mat, rabat, boucle=True, tang=0., extra=0.):
    p = V3(manteau(a, z, extra)); n = normale(a, z); x = UZ.cross(n).normalized(); up = n.cross(x).normalized()
    x, up = x*math.cos(tang)+up*math.sin(tang), up*math.cos(tang)-x*math.sin(tang)
    F = Matrix((x, up, n)).transposed().to_4x4(); F.translation = p
    P = lambda a_, b_, c_: F@V3((a_, b_, c_))
    # poche : dos plat, ventre bombé, fond arrondi
    lignes = [(h*.5, .94, .42), (h*.22, 1.0, .9), (-h*.12, 1.05, 1.08), (-h*.38, 1.0, .9), (-h*.52, .8, .35)]
    G = []
    for y_, fw, fd in lignes:
        hw = w*.5*fw; G.append([P(-hw, y_, -.6), P(-hw*.96, y_, d*fd*.62), P(-hw*.55, y_, d*fd), P(0, y_, d*fd*1.04), P(hw*.55, y_, d*fd), P(hw*.96, y_, d*fd*.62), P(hw, y_, -.6)])
    V = [q for r_ in G for q in r_]; FF = []
    for i in range(4):
        for j in range(6): q = i*7+j; FF.append((q, q+7, q+8, q+1))
    FF += [(0, 1, 2, 3, 4, 5, 6), (34, 33, 32, 31, 30, 29, 28)]
    maillage('Sacoche', V, FF, mat, lisse=55.)
    # rabat en langue
    R_ = [(h*.56, .9, -.3, 0), (h*.52, 1.02, d*.7, 0), (h*.24, 1.07, d*1.08, 0), (-h*.04, 1.04, d*1.22, 0), (-h*.2, .34, d*1.24, 0)]
    G = []
    for y_, fw, zz, _ in R_:
        hw = w*.5*fw; G.append([P(-hw, y_, zz*.6), P(-hw*.55, y_, zz), P(0, y_-(.06*h if fw < .5 else 0), zz*1.04), P(hw*.55, y_, zz), P(hw, y_, zz*.6)])
    grille('Rabat', G, rabat, .42)
    bz = d*1.22+.1
    if boucle:
        barre('Languette', P(0, h*.2, d*1.1+.3), P(0, -h*.36, d*1.22+.2), .55, BI if mat != BI else TO, 0, n=4)
        c = P(0, -h*.18, bz+.15); Fc = F.to_3x3()
        tuyau('Boucle', [c+Fc@V3((a_, b_, 0)) for a_, b_ in ((-1.5, -1.2), (1.5, -1.2), (1.5, 1.2), (-1.5, 1.2), (-1.5, -1.2))], .32, LA if rabat != TR else LM, lisse=False, n=4, bouts=False)
        barre('Ardillon', c+Fc@V3((-1.4, 0, .2)), c+Fc@V3((1.0, 0, .3)), .22, AC, 0, n=4)
    rivets([P(s_*w*.36, h*.3, d*.9) for s_ in (-1, 1)], [n]*2, .55, BZ)
    # passant cousu en haut
    barre('Passant', P(-w*.3, h*.55, 0), P(w*.3, h*.55, 0), .8, BI, .2, n=5)
    return F
with pris(man):
    spec = [  # angle, z, l, h, prof, mat, rabat : toile brune sur manteau noir, un seul rappel vert
        (.0, 66, 17, 21, 6.6, TO, TO), (.52, 90, 12, 14, 5.0, TO, BI), (-.5, 88, 9, 11, 4.0, BI, TO), (.02, 101, 14, 11, 4.6, TR, TR),
        (.95, 70, 12, 17, 5.4, TO, TO), (-.92, 62, 15, 14, 6.0, TO, TR), (1.42, 86, 9, 10, 3.8, BI, TO), (-1.45, 68, 9, 17, 4.6, TO, TO),
        (1.62, 60, 9, 9, 3.6, TR, BI), (-1.75, 96, 13, 10, 4.4, TO, BI), (2.1, 93, 10, 14, 4.4, TO, TO), (-2.12, 80, 12, 16, 5.4, VE, TO),
        (.46, 46, 12, 10, 4.0, TO, BI), (-.55, 43, 8, 13, 3.6, TO, TO), (-2.45, 100, 7, 9, 3.4, TO, BI),
        (1.95, 112, 9, 9, 3.4, TO, BI), (-.3, 116, 8, 7, 3.0, TO, TO)]
    for k, (a, z, w, h, d, m, r_) in enumerate(spec): sacoche(a, z, w, h, d, m, r_, k % 5 != 3, tang=float(rng.uniform(-.13, .13)))
    # fioles et tubes d'étain glissés dans des passants
    for a, z, m in ((1.28, 108, 'verre_ambre'), (1.14, 107, FN), (1.42, 109, 'fer_blanc'), (-2.04, 70, CU), (-2.16, 69, 'fer_blanc')):
        p = V3(manteau(a, z, 2.0)); rond('Fiole', [(0, -5), (1.7, -5), (1.8, -4), (1.8, 2), (.8, 3.4), (.8, 4.6), (1.1, 5), (0, 5.2)], p, UZ, m, 8)
        anneau(p+UZ*-1, 2.0, .45, BI, UZ, 8)
    for a0, a1, z in ((1.05, 1.5, 107), (-1.97, -2.23, 69)):
        tuyau('Porte_fiole', [V3(manteau(a, z-1, .6+1.6*math.sin((a-a0)/(a1-a0)*math.pi))) for a in np.linspace(a0, a1, 7)], .7, BI, lisse=False, n=4)
    # ceinture : sangle, boucle, mousqueton vide, craie de soufre, trois points
    cein = [V3(manteau(a, 105+1.5*math.sin(a*2), 1.3)) for a in np.linspace(-(math.pi-.6), math.pi-.6, 34)]
    balayage('Ceinture', cein, [(-.6, -2.2), (.6, -2.2), (.6, 2.2), (-.6, 2.2)], BI)
    rivets([p+normale(a, p.z)*.7 for p, a in zip(cein[1::2], np.linspace(-(math.pi-.6), math.pi-.6, 34)[1::2])], [normale(a, 105) for a in np.linspace(-(math.pi-.6), math.pi-.6, 34)[1::2]], .75, LM)
    for i in (0, -1):
        p = cein[i]; n = normale((-1 if i == 0 else 1)*(math.pi-.6), p.z); anneau(p+n*.8, 2.4, .6, LA, n, 10, 4)
    p = cein[5]; n = normale(-(math.pi-.6)+5*(2*math.pi-1.2)/33, p.z); anneau(p+n*1.4+UZ*-3.6, 2.6, .55, AC, n, 10, 4); anneau(p+n*1.4+UZ*-1.0, 1.2, .4, AC, n.cross(UZ), 8)
    q = V3(manteau(-2.3, 119, 1.0)); nn = normale(-2.3, 119)
    for o, m_ in ((0, CR), (1.5, LM)): barre('Craie', q+UZ*-3+nn*o*.3+UZ.cross(nn).normalized()*o, q+UZ*3.4+UZ.cross(nn).normalized()*o, .6, m_, .1, n=6)
    anneau(q, 1.6, .5, BI, UZ, 8)
    for da, dz in ((0, 3), (-.045, -.4), (.045, -.4)):
        a = -.62+da; z = 58+dz; p = V3(manteau(a, z, .7)); rond('Point_soufre', [(0, -.4), (1.0, -.4), (.8, .3), (0, .45)], p, normale(a, z), CR, 8)

with pris(man):
    # carquois de baguettes de brasure, cousu sur la hanche gauche
    q = V3(manteau(2.12, 68, 2.6)); nq = normale(2.12, 68); ax = (UZ+nq*.18).normalized()
    tour('Carquois', [(0, -9), (3.6, -8.6), (4.2, 6), (4.6, 7.4), (3.8, 7.6)], repere(q, ax), TO, 10)
    for h in (-5, 3): anneau(q+ax*h, 4.3, .65, LA, ax, 10)
    for k in range(6):
        o = V3((math.cos(k*1.05)*2.2, math.sin(k*1.05)*2.2, 0)); barre('Baguette', q+o*.8-ax*8.9, q+o*1.5+ax*(17+rng.uniform(0, 5)), .55, CU if k % 3 else LA, 0, n=5)
# ---------- pèlerine d'épaules, courte, déchiquetée d'un côté
with pris(tr_):
    def pel(a, t, s):
        z_b = 117+(5 if s < 0 else -4)*math.sin(min(abs(a), 3)*.9)+1.6*math.sin(a*13)
        z = 141+(z_b-141)*t; rx = 13+(32-13)*math.sin(t*math.pi/2); ry = 11+(23.5-11)*math.sin(t*math.pi/2)
        k = 1+.04*t*math.sin(8*a); return V3((rx*k*math.sin(a), 2+(-3 if t < .3 else 0)+ry*k*math.cos(a), z))
    for s in (1, -1):
        G = [[pel(s*a, t, s) for a in np.linspace(0, math.pi-.42, 18)] for t in np.linspace(0, 1, 6)]
        if s < 0: G = [r_[::-1] for r_ in G]
        grille('Pelerine', G, TO, 1.0)
        tuyau('Pel_bord', [pel(s*a, 1, s)+V3((0, 0, .2)) for a in np.linspace(0, math.pi-.42, 24)], .75, TR if s < 0 else BI, lisse=False, n=4)
        aa = np.linspace(.15, math.pi-.5, 9); pts = [pel(s*a, .86, s) for a in aa]; nn = [(p-V3((0, 2, p.z-14))).normalized() for p in pts]
        rivets([p+n*.6 for p, n in zip(pts, nn)], nn, .75, BZ)
    # fermoir de la pèlerine : chaînette et deux médaillons de laiton
    for s in (-1, 1): p = pel(s*(math.pi-.5), .62, s); rond('Fermoir', [(0, -.5), (2.6, -.5), (2.8, .3), (1.6, 1.2), (0, 1.4)], p, (s*.3, -1, .25), LA, 12)
    a_, b_ = pel(math.pi-.5, .62, 1)+V3((0, -1, 0)), pel(-(math.pi-.5), .62, -1)+V3((0, -1, 0))
    tuyau('Ame_chaine', [a_.lerp(b_, t)+V3((0, -1.5*math.sin(t*math.pi), -4.2*math.sin(t*math.pi))) for t in np.linspace(0, 1, 15)], .42, LM, lisse=False, n=4)
    for k in range(14):
        t = (k+.5)/14; p = a_.lerp(b_, t)+V3((0, -1.5*math.sin(t*math.pi), -4.2*math.sin(t*math.pi))); anneau(p, 1.45, .38, LM, UY if k % 2 else V3((0, .6, .8)), 8)

# ================= DOS : accumulateur, bouteille à gaz, batterie, silencieux =================
with pris(tr_):
    for x_ in (-10, 10):
        tuyau('Chassis_dos', [V3((x_, 6, 88)), V3((x_, 24, 92)), V3((x_*1.1, 27, 108)), V3((x_*1.1, 25, 134)), V3((x_*.9, 8, 136))], 1.6, FN, lisse=False, n=6)
    for z_ in (96, 118, 132): barre('Traverse_dos', (-11, 25.6, z_), (11, 25.6, z_), 1.3, FN)
    # accumulateur vertical à gauche du dos
    A = V3((7.5, 32, 94))
    tour('Accumulateur', arrondir([(0, 0), (5.6, .2), (8, 3), (8, 31), (5.6, 34), (0, 34.4)], 1), Matrix.Translation(A), CU, 14)
    for h in (5, 17, 29): anneau(A+UZ*h, 8.2, .75, BZ, UZ, 16, 4)
    rivets([A+V3((7.95*math.cos(a), 7.95*math.sin(a), h)) for h in (7, 27) for a in np.arange(8)*math.pi/4], [V3((math.cos(a), math.sin(a), 0)) for h in (7, 27) for a in np.arange(8)*math.pi/4], .55, AC)
    plaque_id((7.5, 40.3, 108), UY, [('PESE 7 KG', 1.3), ('SANS POINCON', 1.0)], 10, 4.6, ZN)
    cadran(repere((11.5, 39, 121), (.45, 1, .1)), 3.6, 16, 12, 7, divisions=20, animer=(.06, 2.1))
    rond('Soupape', [(0, -1), (2, -1), (2, 3), (1.2, 3.5), (1.2, 6), (0, 6.4)], A+UZ*34, UZ, LA, 8); ressort(A+UZ*40, A+UZ*45, 1.2, .24, 4); barre('Levier_s', A+V3((-4, 0, 45.4)), A+V3((5, 0, 45.4)), .4, AC); rond('Contrepoids', [(0, -1.2), (1.4, -1.2), (1.4, 1.2), (0, 1.2)], A+V3((5.4, 0, 45.4)), UX, BZ, 8); barre('Bras_s', A+V3((-4, 0, 45.4)), A+V3((-4, 0, 32)), .35, AC)
    vapeur(A+V3((0, 0, 47)), (.3, .5, .8), .25, .05, .5, 'vapeur', .2)
    robinet((-.5, 30, 126), UX, UY, 1.0); conduite([(-8, 12, 118), (-8, 24, 126), (-2, 30, 126), (4, 31, 126)], 1.0, CU)
    rond('Prise_vapeur', [(0, -1), (3, -1), (3, 2), (2.2, 2.4), (2.2, 4.4), (1.2, 4.8), (0, 4.8)], (7.5, 40, 100), UY, LA, 12); couronne_vis(repere((7.5, 40, 100), UY), 2.6, 4, .34, 2.2)
    # bouteille de gaz à droite, couchée en biais, chapeau et détendeur
    B0, B1 = V3((-15, 30, 93)), V3((-7, 30, 133)); d = (B1-B0).normalized(); L = (B1-B0).length
    tour('Bouteille', arrondir([(0, 0), (5.4, 0), (6.4, 2), (6.4, L-6), (4.6, L-1.6), (1.8, L), (1.8, L+2), (0, L+2)], 1), repere(B0, d), 'tole', 14)
    for h in (6, L*.5, L-9): anneau(B0+d*h, 6.6, .7, FN if h != L*.5 else LM, d, 14, 4)
    anneau(B0+d*(L*.3), 6.5, .9, RO, d, 14, 4)
    robinet(B0+d*(L+3.3), d, UY, .75)
    for h in (6, L-9): barre('Patte_bout', B0+d*h+V3((3, -3, 0)), (-10, 25, B0.z+d.z*h), 1.2, FN)
    # batterie nickel-fer sous le dos (lampe de la crosse)
    boite('Batterie', (0, 27, 86), (17, 9, 11), FN, .8); barre('Sangle_bat', (0, 25, 90), (0, 25.6, 97), 2.2, FO)
    for i in range(4): rond('Borne', [(0, 0), (1, 0), (1, .8), (.5, 1.6), (0, 1.7)], (-6+i*4, 28, 91.4), UZ, 'porcelaine' if i % 2 else CU, 8)
    for x_ in (-4.3, 0, 4.3): boite('Cannelure', (x_, 31.6, 86), (1.2, .8, 9), FO, .2)
    plaque_id((0, 31.9, 82.4), UY, [('2 x 8 W', 1.2)], 9, 2.4, LM)
    # échappement étouffé : gaine calorifugée à la laine de laitier, qui souffle au ras de l'ourlet
    ech = [V3((3, 33, 96)), V3((-2, 35, 82)), V3((-9, 40, 62)), V3((-12, 43, 44)), V3((-13, 46, 34))]
    tuyau('Echap', ech, 2.1, FN, n=8)
    ep_ = lissage(ech, 30)
    tuyau('Calorifuge', ep_[6:22], 3.6, LL, lisse=False, n=8, rayons=[.82]+[1.0 if i % 2 else 1.1 for i in range(14)]+[.82])
    for i in (6, 11, 16, 21): anneau(ep_[i], 3.6, .55, BI, ep_[i+1]-ep_[i-1], 8)
    rond('Pot_silencieux', [(0, -5), (2.4, -5), (4.2, -3), (4.2, 3), (2.8, 5), (2.4, 5)], ep_[-3], ep_[-1]-ep_[-6], TR, 10)
    vapeur(ep_[-1]+V3((0, 1, -2)), (0, .5, -.8), .35, .08, .6, 'vapeur', .5)
    flexible([(B1+d*7), V3((-16, 30, 146)), V3((-27, 18, 134)), V3((-33, 10, 118)), V3((ED.x-1, ED.y+7, ED.z+4))], 1.0, BI)
    flexible([(12, 30, 92), (20, 22, 104), (22, 12, 122), (14, 6, 142), (7, 2, 141)], .7, FN)

# ================= CROSSE À MIROIRS ET LOUPES =================
P0, P1, P2, P3 = V3((17, 16, 136)), V3((27, 17, 172)), V3((14, -6, 190)), V3((-6, -27, 181))
mir = pivot('miroir_bras', P1, tr_); mir2 = pivot('miroir_coude', P2, mir); mir3 = pivot('miroir_bout', P3, mir2)
def rotule(p, r=2.4, m=LA):
    rond('Rotule', [(0, -r), (r*.72, -r*.7), (r, 0), (r*.72, r*.7), (0, r)], p, UZ, m, 10); anneau(p, r*1.04, r*.2, BZ, UX, 10); rond('Molette', [(0, -.7), (r*.62, -.7), (r*.62, .7), (0, .7)], p+V3((r*1.2, 0, 0)), UX, AC, 8)
def miroir(c, n, r, piv_p, mat='acier_poli', verre_=False):
    n = V3(n).normalized(); F = repere(c, n); HQ[0] = True
    tour('Cadre_mir', [(r*.86, -.9), (r*1.08, -.6), (r*1.1, .6), (r*.94, .9), (r*.9, .2)], F, LA, 20)
    if verre_:
        tour('Loupe', [(r*1.0, .4), (r*.6, .62), (0, .74)], F, 'verre', 18); tour('Loupe_dos', [(0, -.4), (r*.98, -.1)], F, 'verre', 18)
    else:
        tour('Face_mir', [(0, .34), (r*.92, .5)], F, mat, 20); tour('Dos_mir', [(0, -1.8), (r*.45, -1.6), (r*1.0, -.4)], F, LM, 20)
    HQ[0] = False; couronne_vis(F, r*1.0, 4 if r > 3 else 2, max(.3, r*.07), .7, BZ)
    u = V3(piv_p)-V3(c); u = (u-n*u.dot(n)).normalized(); barre('Col_mir', V3(c)+u*r*.95, piv_p, .65, LA, .1, n=6)
with pris(tr_):
    rond('Collier_crosse', [(0, -3), (3.4, -3), (3.6, -1), (2.4, .6), (2.0, 3), (0, 3)], P0, (P1-P0), BZ, 12); couronne_vis(repere(P0, P1-P0), 2.6, 4, .45, -.6)
    barre('Pied_crosse', (10.8, 25, 130), P0, 1.7, FO)
    barre('Tige_1', P0, P1, 1.25, LA, .2, n=8); graisseur(P0.lerp(P1, .5)+V3((1.2, 0, 0)), UX, .5)
    cable = [P0+V3((2, 2, 0)), P0.lerp(P1, .5)+V3((4, 2, 0)), P1+V3((3, 1, 0))]; tuyau('Cable_1', [V3((3, 30, 92)), V3((14, 27, 118))]+cable, .45, BI, n=4)
with pris(mir):
    rotule(P1); barre('Tige_2', P1, P2, 1.1, LA, .2, n=8); tuyau('Cable_2', [P1+V3((3, 1, 0)), P1.lerp(P2, .5)+V3((1, 2, 4)), P2+V3((0, 1, 2.4))], .45, BI, n=4)
    miroir(V3((31, 14, 185)), (-.6, -.7, -.3), 8.0, P1+V3((1, 0, 2)))
with pris(mir2):
    rotule(P2, 2.2, CU); barre('Tige_3', P2, P3, .9, LA, .2, n=8); tuyau('Cable_3', [P2+V3((0, 1, 2.4)), P2.lerp(P3, .5)+V3((0, 0, 4)), P3+V3((0, 0, 2.6))], .4, BI, n=4)
    miroir(V3((2, -7, 195)), (-.2, -.45, -.87), 5.2, P2+V3((0, 0, 1)))
    # fil de fortune qui retient la rotule molle
    for k in range(3): anneau(P2+(P3-P2).normalized()*(3.2+k*.8), 1.0, .24, AC, P3-P2, 8)
with pris(mir3):
    rotule(P3, 1.9)
    miroir(V3((-13, -31, 172)), (.3, -.75, -.6), 4.4, P3, verre_=True)
    bras_l = P3+V3((3, -4, -5)); barre('Tige_lampe', P3, bras_l, .6, LA, .1, n=6)
    rond('Abat', [(.8, 0), (1.4, -.2), (3.6, -3.4), (3.9, -3.4), (1.6, .6), (0, 1)], bras_l, (-.0, .45, .9), VE, 12)
    d_ = V3((0, -.45, -.9)).normalized()
    barre('Col_lampe', bras_l+V3((0, .7, 1.5)), bras_l+d_*.8, .6, AC, 0, n=6)
    rond('Douille', [(.4, .7), (1.15, .7), (1.15, 1.45), (.4, 1.45)], bras_l+d_*.4, d_, BZ, 8)
    barre('Support_fil', bras_l+d_*.8, bras_l+d_*3.2, .12, AC, 0, n=3)
    lampe_ampoule(bras_l+d_*.4, d_, 1.15, cage=False, puissance=26., couleur=(1., .72, .38), portee=2.6)

# ================= ÉPAULES ET BRAS =================
for s, S, ep_ in ((-1, SD, epD), (1, SG, epG)):
    with pris(tr_): barre('Arbre_ep', S, S-UX*s*10, 3.0, AC); rond('Platine_ep', [(0, -1.6), (5.4, -1.6), (6, -.6), (6, .4), (0, 1)], S-UX*s*4.6, UX*s, BZ, 14)
    with pris(ep_): tourillon(S, UX, 5.6, 9.6, FO)
    with pris(ep_):
        F = repere(S+V3((s*1.5, 0, .8)), (s*.6, 0, .8))
        tour('Epauliere', [(7.4, -2.4), (7.8, .4), (6, 4.4), (0, 6.4)], F, CU if s < 0 else VE, 16); tour('Rebord_ep', [(7.3, -3.0), (8.4, -2.4), (8.4, -1.2), (7.6, -.8)], F, LM if s < 0 else TR, 16)
        rivets([F@V3((8.4*math.cos(a), 8.4*math.sin(a), -1.8)) for a in np.arange(9)*.7], [F.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in np.arange(9)*.7], .5, AC)
def manche(p, q, piv, r_, mat, plis=True):
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length
    prof = [(r_*.8, L*.16)]+[(r_*(1.0+(.12 if i % 2 else -.02))*(1-.012*i), L*(.2+i*.085)) for i in range(7)]+[(r_*.74, L*.78)]
    tour('Manche', prof, repere(p, d), mat, 10, mod=lambda a, k: .35*np.sin(3*a+k*1.7))
for s, S, E, W, ep_, co, pg in ((-1, SD, ED, WD, epD, coD, pgD), (1, SG, EG, WG, epG, coG, pgG)):
    with pris(ep_):
        for o in (-3.6, 3.6): longeron(S, E, UX, 4.4, 3.8, 1.2, o, FO)
        barre('Humerus', S, E, 1.8, FN, .2)
        manche(S, E, ep_, 5.8, TO)
        d = (E-S).normalized()
        for k in (7, 19): anneau(S+d*k, 6.2, .65, BI, d, 12)
        rond('Boucle_m', [(0, -.5), (1.6, -.5), (1.6, .5), (0, .5)], S+d*7+V3((s*6.4, 0, 0)), UX, LA, 8)
    with pris(co):
        tourillon(E, UX, 4.6, 10, BZ)
        rond('Coude_capot', [(0, -.6), (4.4, -.6), (4.8, .4), (3, 2.4), (0, 2.8)], E+V3((s*4.9, 0, 0)), (s, 0, 0), LM, 12)
        d = (W-E).normalized(); lat = UZ.cross(d).normalized()
        for o in (-3.2, 3.2): longeron(E, W, lat, 3.6, 2.6, 1.1, o, LM if s > 0 else LA)
        barre('Radius', E, W, 1.4, AC, .2)
        F = repere(E, d); L = (W-E).length
        tour('Brassard', [(3.8, L*.22), (4.9, L*.26), (4.2, L*.6), (4.5, L*.64), (3.5, L*.66)], F, CU if s < 0 else TO, 12)
        for k in (.27, .58): anneau(E+d*L*k, 4.8 if k < .4 else 4.4, .5, BZ, d, 12)
        tuyau('Cable_doigts', [E+UZ*5, E+d*L*.5+UZ*5.4, W+UZ*2.6], .42, BI, n=4)
        rond('Moteur_doigts', [(0, 0), (1.9, 0), (2.1, .6), (2.1, 4.6), (1.4, 5.2), (0, 5.2)], E+d*L*.68+UZ*4.2, d, CU, 10)
        graisseur(E+d*L*.8+UZ*2.4, UZ, .55)
    verin(S+V3((s*1, -6.5, 2)), E+(W-E)*.34+V3((0, 0, -5.4)), 3.0, 1.35, .4, AC, False, pivots=(ep_, co))
    with pris(ep_): flexible([S+V3((0, 6, -3)), S.lerp(E, .55)+V3((s*2, 8, 0)), E+V3((0, 6, 1))], .75, FN)
    with pris(co): flexible([E+V3((0, 6, 1)), E.lerp(W, .4)+V3((s*4, 3, 3)), W+V3((s*1.5, 2.5, 3))], .6, FN)
    with pris(tr_):
        conduite([S+V3((-s*6, 4, -3)), S+V3((-s*2, 6.6, -4)), S+V3((0, 6, -3))], .75, CU)

# nœud à un tour de trop sur le flexible du coude droit
with pris(coD):
    q = ED.lerp(WD, .4)+V3((-4, 3, 3))
    for k in range(4): anneau(q+V3((0, 0, k*.55-.8)), 1.35, .34, CR, V3((0, .12*k, 1)), 8)
    barre('Bout_noeud', q+V3((0, 0, .8)), q+V3((-1, .5, 4)), .35, CR, 0, n=4)

def main(W, piv, s, av_, nm, prises):
    """paume, trois doigts et un pouce ; prises : liste des (base locale, p1, p2, p3) en (avant, côté, paume)"""
    av_ = V3(av_).normalized(); nm = V3(nm); nm = (nm-av_*nm.dot(av_)).normalized(); lat = av_.cross(nm).normalized()
    P = lambda a, l, n: W+av_*a+lat*l+nm*n
    with pris(piv):
        F = base3(P(5.4, 0, 0), lat, nm)
        boite('Paume', (0, 0, 0), (7.6, 7.0, 3.4), FO, .9, Mx=F); plaque('Dos_main', [rectangle(6.6, 5.6, 1.6)], .7, F@Matrix.Translation((0, 0, -1.9)), LA if s < 0 else LM, .2)
        rivets([F@V3((a, b, -2.3)) for a in (-2.2, 2.2) for b in (-1.6, 1.6)], [F.to_3x3()@V3((0, 0, -1))]*4, .42, AC)
        tourillon(W, lat, 2.4, 6.4, BZ, gr=False); barre('Poignet', W, P(3, 0, 0), 1.9, AC)
        for chaine_ in prises:
            pts = [P(*c) for c in chaine_]
            for k, (a_, b_) in enumerate(zip(pts, pts[1:])):
                barre('Phalange', a_, b_, 1.05-k*.14, (LA if k else FO), .3, n=6); rond('Noeud_d', [(0, -1.2), (1.2-k*.15, -.8), (1.2-k*.15, .8), (0, 1.2)], a_, (b_-a_).cross(nm) if (b_-a_).cross(nm).length > .1 else lat, BZ, 6)
            rond('Bout_doigt', [(.9, -.6), (.95, .4), (0, 1.3)], pts[-1], pts[-1]-pts[-2], AC, 6)
    return P, av_, lat, nm

# ---- main droite : le chalumeau, tenu à pleine poigne
TD = V3((.62, -.78, .12)).normalized()                                       # axe du chalumeau au repos
GD = WD+V3((3.4, -5.4, -.2))                                                 # centre de la poignée
BUSE = GD+TD*17+V3((0, 0, 1.6))
with pris(pgD):
    barre('Poignee_chal', GD-TD*6.5, GD+TD*4.5, 1.85, LM, .3, n=10)
    for k in range(6): anneau(GD-TD*4.6+TD*k*1.35, 1.95, .34, BI, TD, 10)
    rond('Corps_chal', [(0, -2), (2.4, -2), (2.8, -1), (2.8, 1.4), (2.0, 2), (0, 2)], GD+TD*6, TD, LA, 10)
    for o, m_ in ((-1.0, RO), (1.0, LA)):
        lat_ = TD.cross(UZ).normalized()
        barre('Tube_gaz', GD-TD*6.5+lat_*o, GD-TD*9+lat_*o*1.6, .75, CU, .1, n=6)
    for k, m_ in ((0, RO), (1, 'email_bleu')):
        p = GD+TD*(4.6+k*2.8); barre('Tige_robinet', p, p+UZ*4.2, .5, AC, .1, n=6); anneau(p+UZ*4.4, 1.5, .4, m_, UZ, 8, 4); barre('Croix', p+UZ*4.4-TD*1.75, p+UZ*4.4+TD*1.75, .28, m_, 0, n=4)
    tuyau('Lance', [GD+TD*7.5, GD+TD*12, GD+TD*15+UZ*.6, BUSE], 1.0, CU, n=8, rayons=[1.1, .9, .8, .75])
    rond('Buse', [(0, -1.6), (1.15, -1.6), (1.15, .4), (.7, 1.8), (.45, 1.8), (.45, .6), (0, .6)], BUSE, TD+UZ*.3, AC, 8)
    anneau(GD+TD*11, 1.05, .35, BZ, TD, 8)
FD = (TD+UZ*.3).normalized()
flam = pivot('flamme', BUSE+FD*1.4, pgD)
with pris(flam):
    rond('Dard', [(0, -.3), (1.4, .6), (1.8, 3.4), (.9, 7.0), (0, 9.4)], BUSE+FD*1.5, FD, 'arc', 8)
    rond('Halo', [(.7, 5.8), (2.2, 8.4), (1.6, 11.6), (0, 15.0)], BUSE+FD*1.5, FD, 'lueur', 8)
    lampe(BUSE+FD*5, 22., (.55, .7, 1.), 1.6, groupe='atelier')
vapeur(BUSE+FD*7, FD, .4, .03, .7, 'chaleur', 0, parent=pgD)
P_d, av_d, lat_d, nm_d = main(WD, pgD, -1, (GD+V3((0, 0, 2))-WD).normalized()*1+TD*.0, (0, 0, -1), [])
with pris(pgD):
    lat_ = TD.cross(UZ).normalized()
    if lat_.dot(WD-GD) > 0: lat_ = -lat_
    for k in (-1, 0, 1):
        c = GD+TD*k*2.9; pts = [c-lat_*2.6+UZ*1.4, c+UZ*3.0, c+lat_*2.9+UZ*.6, c+lat_*1.4-UZ*2.4]
        for i, (a_, b_) in enumerate(zip(pts, pts[1:])):
            barre('Doigt', a_, b_, .95-i*.08, (LA if i else FO), .25, n=6); anneau(a_, .85, .42, BZ, TD, 6)
    pts = [WD.lerp(GD, .45)-UZ*1, GD-TD*1-lat_*1.2-UZ*3.2, GD+TD*3-UZ*2.2]
    for a_, b_ in zip(pts, pts[1:]): barre('Pouce', a_, b_, 1.15, FO, .3, n=6); anneau(a_, 1.0, .45, BZ, lat_, 6)

# ---- main gauche : le livret de fer-blanc, percé de trous, tenu du bout des doigts
LV = WG+V3((-7.4, -6.6, 4.4))                                               # centre du livret
LN = V3((.08, -.55, .83)).normalized()                                       # normale de la page
LX = V3((.93, .36, 0)); LX = (LX-LN*LX.dot(LN)).normalized(); LY = LN.cross(LX)
FL = Matrix((LX, LY, LN)).transposed().to_4x4(); FL.translation = LV
PL = lambda a, b, c=0.: FL@V3((a, b, c))
with pris(pgG):
    plaque('Couverture', [rectangle(15.4, 19.4, 1.2)], .8, FL@Matrix.Translation((0, 0, -1.2)), RO, .2)
    for k in range(3): plaque('Feuillet', [rectangle(13.2-k*.3, 17.4, .8)], .22, FL@Matrix.Translation((.2*k, 0, -.75+k*.34))@Matrix.Rotation(.018*(k-1), 4, 'Z'), 'peinture_creme', .05)
    for k in range(5): anneau(PL(-7.0, -7+k*3.5, -.3), 1.35, .36, LA, LY, 8)
    z0 = .1
    for a, b in ((-2.6, 1.6), (2.8, -2.2), (-1.8, -5.6)):
        rond('Trou_livret', [(1.35, -.2), (1.35, .1), (0, .12)], PL(a, b, z0), LN, 'trou', 10); anneau(PL(a, b, z0+.15), 1.6, .34, LA, LN, 10)
    rond('Brasure', [(0, -.1), (1.8, -.1), (1.4, .5), (0, .8)], PL(3.0, 2.2, z0), LN, LA, 10)
    for k in range(3): barre('Ligne', PL(-4.6, 4.8-k*1.1, z0-.08), PL(3.6-k*1.4, 4.8-k*1.1, z0-.08), .2, 'encre', 0, n=3)
    texte('IX-1147', FL@Matrix.Translation((.4, 6.8, z0+.06)), 2.2)
    # marque-page : ruban de mailles rouge qui pend
    tuyau('Signet', [PL(2, -8.6, -.6), PL(2.6, -10.6, -1.6), PL(2.8, -11, -5)], .55, RO, n=4)
# doigts gauches : sous la couverture, pouce posé dessus
with pris(pgG):
    F = base3(WG.lerp(PL(5.6, -3, -3.2), .7), LX, LN)
    boite('Paume_g', (0, 0, 0), (7.4, 7.6, 3.2), FO, .9, Mx=F); tourillon(WG, LX, 2.4, 6.4, BZ, gr=False)
    barre('Poignet_g', WG, F.translation, 1.9, AC)
    for k, b in enumerate((-5.6, -2.2, 1.2)):
        pts = [F@V3((-2.6, -2.6+k*2.6, 0)), PL(2.2, b, -3.0), PL(-2.4, b+.4, -2.4), PL(-5.0, b+.6, -1.8)]
        for i, (a_, c_) in enumerate(zip(pts, pts[1:])):
            barre('Doigt_g', a_, c_, .95-i*.1, (LM if i else FO), .25, n=6); anneau(a_, .85, .42, BZ, LY, 6)
    pts = [F@V3((3, 0, 1)), PL(7.2, -5.4, -.6), PL(5.2, -3.6, 1.0), PL(3.2, -3.0, .6)]
    for i, (a_, c_) in enumerate(zip(pts, pts[1:])):
        barre('Pouce_g', a_, c_, 1.15-i*.14, (LM if i else FO), .25, n=6); anneau(a_, 1.0, .45, BZ, LY, 6)

# ---------- balance à ressort sans poinçon, pendue à la ceinture
BAL = V3(manteau(1.9, 103, 4.2)); bal = pivot('balance', BAL, man)
with pris(man):
    q = V3(manteau(1.9, 105, 1.0)); barre('Crochet_b', q, BAL+V3((0, 0, .6)), .7, AC, .1, n=6); anneau(BAL, 1.4, .45, AC, UY, 8)
with pris(bal):
    n_ = V3((1, -.1, 0)).normalized(); c = BAL+V3((1.2, 0, -12))
    barre('Tige_balance', BAL, c+V3((0, 0, 6)), .55, AC, .1, n=6); ressort(BAL+V3((0, 0, -1.6)), c+V3((0, 0, 6.6)), 1.3, .26, 5)
    cadran(repere(c, n_), 5.4, 25, 20, 7, divisions=25, animer=(.08, .8))
    for o in (-3.6, 3.6): barre('Chaine_plateau', c+V3((0, o*.7, -4.4)), c+V3((0, o, -15)), .34, AC, 0, n=4)
    rond('Plateau_bal', [(0, -.5), (5.6, -.3), (6.0, .9), (5.4, .9), (5.0, .1), (0, .1)], c+V3((0, 0, -15.4)), UZ, TR, 14)

# ================= TÊTE ET CAPUCHE =================
with pris(cou):
    for k in range(4): p = V3((0, -4, 138)).lerp(V3((0, -10, 147)), k/3.4); rond('Soufflet_cou', [(3, -1.1), (6.6-k*.3, -.7), (6.6-k*.3, .6), (3, 1.1)], p, (0, -.55, .83), FN if k % 2 else BZ, 14)
    barre('Col_axe', (0, -2, 136), (0, -11, 149), 2.6, FO)
    for s in (-1, 1): flexible([(s*6, 3, 137), (s*8.4, -3, 143), (s*6.6, -9, 149)], .65, FN)
    # guimpe de mailles : rangs d'anneaux sur une collerette
    tour('Guimpe', [(8.6, 0), (11.4, -3.4), (12.6, -5.4)], Matrix.Translation((0, -6.6, 145.4))@Matrix.Rotation(.34, 4, 'X')@Matrix.Diagonal((1, .95, 1, 1)), 'mailles', 18, mod=lambda a, k: .5*np.sin(11*a)*(k > 0))
    Mg = Matrix.Translation((0, -6.6, 145.4))@Matrix.Rotation(.34, 4, 'X')@Matrix.Diagonal((1, .95, 1, 1))
    for r_, z_, nb, o_ in ((12.4, -5.6, 30, 0), (11.2, -3.6, 28, .5), (9.8, -1.6, 24, 0)):
        for i in range(nb):
            a = 2*math.pi*(i+o_)/nb; anneau(Mg@V3((r_*math.cos(a), r_*math.sin(a), z_)), 1.2, .27, 'mailles', Mg.to_3x3()@V3((math.cos(a), math.sin(a), .8+(.6 if i % 2 else -.6))), 6)
with pris(tete):
    tour('Crane', arrondir([(0, -10), (7, -9.6), (10, -5), (10.6, 1), (9, 7), (5, 9.8), (0, 10.6)], 1.2), Matrix.Translation(HC+V3((0, 1, 0))), LM, 24)
    # calotte et couture boulonnée
    tour('Calotte', [(10.4, 3.6), (9.0, 7.8), (5.2, 10.4), (0, 11.3)], Matrix.Translation(HC+V3((0, 1, 0))), CU, 24)
    anneau(HC+V3((0, 1, 3.6)), 10.7, .65, BZ, UZ, 24, 4)
    # masque : plaque faciale facettée, plus étroite au menton
    V = []; rows = [(6.6, 7.4, -9.6), (3.4, 9.0, -11.2), (-1.0, 8.6, -11.6), (-5.0, 6.6, -10.8), (-9.0, 3.8, -9.4)]
    G = [[HC+V3((u*w, y+abs(u)**2*3.6, z)) for u in np.linspace(-1, 1, 9)] for z, w, y in rows]
    grille('Masque', G, CR, 1.2, 35.)
    sourcil = pivot('sourcil', HC+V3((-4.6, -11.6, 6.4)), tete); paupiere = pivot('paupiere', HC+V3((-4.3, -13.6, 5.0)), tete)
    machoire = pivot('machoire', HC+V3((0, -5.0, -4.0)), tete)
    HQ[0] = True
    with pris(paupiere):
        plaque('Paupiere', [[(-3.2, 0), (3.2, 0), (2.6, 1.0), (1.2, 1.7), (-1.2, 1.7), (-2.6, 1.0)]], .5, base3(HC+V3((-4.3, -13.6, 4.0)), UX, -UY), LM, .12)
        barre('Lisse_paupiere', HC+V3((-7.4, -13.8, 4.1)), HC+V3((-1.2, -13.8, 4.1)), .34, LA, 0, n=5)
    barre('Guide_paupiere', HC+V3((-4.3, -11.4, 4.8)), HC+V3((-4.3, -13.6, 4.9)), .5, AC, 0, n=5)
    # oeil droit (découvert) : grosse lentille ambre sous double bague, iris-lampe
    c = HC+V3((-4.3, -11.6, 1.4)); F = repere(c, (-.12, -1, 0)); av_oeil = set(bpy.data.objects)
    tour('Orbite', [(3.8, -1.0), (4.6, .2), (4.5, 1.4), (3.7, 1.8), (3.1, 1.3), (3.0, .2)], F, LA, 20)
    couronne_vis(F, 4.05, 5, .32, 1.6, AC)
    tour('Fond_oeil', [(3.05, -.2), (0, .2)], F, 'trou', 16)
    tour('Lentille', [(3.0, .4), (2.2, 1.25), (1.2, 1.6), (.85, 1.6)], F, 'verre_ambre', 20)
    tour('Iris', [(1.15, .5), (1.0, 1.55), (0, 1.9)], F, 'lampe', 12)
    bpy.context.view_layer.update()
    Se = Matrix.Translation(c)@Matrix.Diagonal((.84, .84, .9, 1))@Matrix.Translation(-c)
    for o_ in set(bpy.data.objects)-av_oeil: o_.matrix_world = Se@o_.matrix_world
    # côté gauche : orbite morte, tôle de cuivre boulonnée et cousue, un fil de lumière
    c2 = HC+V3((4.3, -11.4, 1.2))
    plaque('Tole_oeil', [[(-3.6, -3.2), (2.8, -3.8), (3.8, 2.4), (-.6, 4.2), (-3.8, 2.0)], rectangle(3.4, .55)], .8, base3(c2, (1, .2, 0), (.22, -1, 0)), CU, .2)
    boite('Lueur_fente', c2+V3((0, .5, 0)), (3.6, .3, .9), 'lueur', .05)
    rivets([c2+V3((a, -.45+.2*a, b)) for a, b in ((-2.8, 2.2), (2.4, 1.8), (2.0, -2.8), (-2.6, -2.4))], [V3((.2, -1, 0))]*4, .55, AC)
    HQ[0] = False
    lampe(HC+V3((-4.6, -16, 1.4)), 2.5, (1., .6, .2), .5, groupe='signal')
    # arête du nez : lame de laiton, évents de joue
    tuyau('Nez', [HC+V3((0, -11.6, 5.4)), HC+V3((0, -13.2, 0)), HC+V3((0, -13.0, -2.4)), HC+V3((0, -11.6, -3.2))], .75, BZ, lisse=False, n=6)
    pass
    with pris(sourcil):
        tuyau('Arcade', [HC+V3((-9.0, -8.6, 4.4)), HC+V3((-6.6, -11.8, 7.0)), HC+V3((-2.8, -12.2, 6.2)), HC+V3((-.6, -12.0, 4.6))], 1.35, FN, n=6, rayons=[.8, 1.5, 1.4, .8])
        rivets([HC+V3((-6.6, -13.1, 7.0)), HC+V3((-3.2, -13.5, 6.3))], [-UY]*2, .6, LA)
    for k in range(3): barre('Event', HC+V3((-6.8+k*.3, -9.4+k*.1, -1.6-k*1.6)), HC+V3((-4.4, -10.9+k*.2, -2.1-k*1.6)), .42, FN, 0, n=4)
    # bouche : cadre et fond rougeoyant, les volets de diaphragme la ferment
    boite('Fond_bouche', HC+V3((0, -11.5, -6.6)), (8.0, .5, 4.2), 'trou', .1); boite('Braise_bouche', HC+V3((0, -11.8, -7.8)), (6.2, .4, 1.2), 'braise', .1)
    barre('Levre', HC+V3((-4.6, -12.2, -4.3)), HC+V3((4.6, -12.2, -4.3)), .8, LA, .15, n=6)
    with pris(machoire):
        barre('Levre_b', HC+V3((-4.3, -12.2, -9.0)), HC+V3((4.3, -12.2, -9.0)), .8, LA, .15, n=6)
        plaque('Menton', [[(-4.4, 0), (4.4, 0), (2.2, -2.8), (-2.2, -2.8)]], 1.4, base3(HC+V3((0, -11.3, -9.0)), UX, -UY), CR, .35)
        rivets([HC+V3((x_, -11.95, -11.0)) for x_ in (-1.7, 1.7)], [-UY]*2, .55, AC)
        for s_ in (-1, 1): barre('Bielle_mach', HC+V3((s_*4.3, -12.0, -9.0)), HC+V3((s_*7.0, -5.0, -4.0)), .6, AC, 0, n=5); rond('Axe_mach', [(0, -.8), (1.3, -.8), (1.3, .8), (0, .8)], HC+V3((s_*7.0, -5.0, -4.0)), UX, LA, 8)
    for s in (-1, 1): barre('Joue_b', HC+V3((s*4.6, -12.2, -4.3)), HC+V3((s*4.3, -11.9, -8.4)), .65, LA, .1, n=6); vis(HC+V3((s*5.4, -11.5, -6.2)), -UY, .65, AC)
    # oreille découverte : cornet d'écoute (elle compte les pas)
    rond('Embase_cornet', [(0, -1), (3.4, -1), (3.6, .6), (2, 1.6), (0, 1.8)], HC+V3((-10.2, 1, 0)), (-1, 0, 0), BZ, 14)
    tuyau('Cornet', [HC+V3((-11, 1, 0)), HC+V3((-13.6, 3, 1.4)), HC+V3((-14.4, 4, 5.4)), HC+V3((-15, 1.6, 8.8))], 1.0, LA, n=10, rayons=[1.1, 1.0, 1.2, 2.6])
    rond('Perle_cornet', [(2.0, 0), (1.4, -.6), (0, -.8)], HC+V3((-15, 1.6, 8.6)), (-.1, -.4, 1), 'trou', 10)
volets_b = []
for i, dz in enumerate((-5.5, -6.8, -8.0)):
    pv = pivot(f'volet_bouche_{i}', HC+V3((0, -12.0, dz+.5)), tete); volets_b.append(pv)
    with pris(pv): boite('Volet_bouche', HC+V3((0, -12.25, dz)), (9.0, .45, .8), LM if i % 2 else BZ, .15)
ancre('regard', HC+V3((-4.3, -14, 1.4)), -UY, parent=tete)
# loupe d'horloger sur potence, devant l'oeil découvert
LP = HC+V3((-10.4, -8, 6.4)); loupe = pivot('loupe', LP, tete)
with pris(tete): tourillon(LP, UX, 1.7, 3.6, AC, gr=False)
with pris(loupe):
    c = HC+V3((-9.6, -17.2, 6.2))
    tuyau('Potence_loupe', [LP, LP+V3((-2.4, -5.4, 2.2)), c+V3((-3.2, 0, 0))], .45, LA, lisse=False, n=6)
    F = repere(c, (0, -1, .1)); tour('Bague_loupe', [(2.5, -.8), (3.2, -.5), (3.2, .9), (2.6, 1.1), (2.5, .2)], F, LA, 18); tour('Verre_loupe', [(2.55, .2), (1.6, .6), (0, .75)], F, 'verre', 16)
    anneau(c+V3((0, -1.0, 0)), 2.6, .3, BZ, (0, 1, -.1), 16, 4)

# capuche de toile goudronnée : haute, pointue en arrière, plus profonde à gauche
def capu(a, t):
    """a : angle autour de la tête, 0 = arrière ; t : 0 sommet, 1 bord bas"""
    s, c = math.sin(a), math.cos(a); side = max(0, s); av = max(0, -c)
    r = 14.4+1.0*math.sin(7*a+2*t*5)*.35+1.6*av
    th = t*(math.radians(112)+math.radians(14)*max(0, c))
    pointe = max(0, c)*math.exp(-((t-.22)/.2)**2)*8.5
    x = r*math.sin(th)*s*(1.02); y = (r+pointe)*math.sin(th)*c
    y -= av*4.0*(1-t)*(t > 0)
    z = r*1.04*math.cos(th)+pointe*.75
    if t > .6: k = (t-.6)/.4; x *= 1+.1*k; y *= 1+.14*k*max(0, c)
    return HC+V3((x, y+2.0, z+1.4))
def aouv(t): return float(np.interp(t, [0, .18, .42, .7, 1], [3.14, 2.55, 2.12, 2.02, 2.2]))
with pris(tete):
    G = []
    for t in np.linspace(.001, 1, 11): G.append([capu(a, t) for a in np.linspace(-aouv(t), aouv(t), 29)])
    grille('Capuche', G, BI, .9)
    bord = [capu(-aouv(t), t) for t in np.linspace(1, .001, 14)]+[capu(aouv(t), t) for t in np.linspace(.001, 1, 14)][1:]
    tuyau('Lisere_capuche', bord, 1.15, TO, lisse=False, n=5)
    rivets([p+(p-HC).normalized()*.9 for p in bord[1::2]], [(p-HC).normalized() for p in bord[1::2]], .62, LM)
    # baleine de fer et couture sommitale
    tuyau('Baleine', [capu(0, t)+(capu(0, t)-HC).normalized()*.6 for t in np.linspace(.02, .98, 12)], .55, FN, lisse=False, n=4)
    for s in (1, -1):
        for k in range(8):
            t = .14+k*.1; p = capu(s*1.15, t); n = (p-HC).normalized(); d = (capu(s*1.15, t+.04)-p).normalized(); e = n.cross(d).normalized()
            barre('Point_cap', p+n*.55-e*1.1, p+n*.55+e*1.1, .24, CR, 0, n=3)
    G = [[capu(a, t)+(capu(a, t)-HC).normalized()*.6 for a in np.linspace(-1.25, -.6, 5)] for t in np.linspace(.5, .76, 4)]
    grille('Piece_cap', G, VE, .5); rivets([G[i][j]+(G[i][j]-HC).normalized()*.3 for i in (0, 3) for j in (0, 4)], [(G[i][j]-HC).normalized() for i in (0, 3) for j in (0, 4)], .5, BZ)
# volet de capuche : cache la moitié gauche du visage
VA = HC+V3((13.6, -5.2, 4.0)); volet = pivot('volet_visage', VA, tete, axe=(0, 0, 1))
with pris(tete):
    barre('Charniere', VA+V3((0, 0, -9)), VA+V3((0, 0, 7)), .75, BZ, .2, n=8)
    for z_ in (-8, 0, 6): rond('Noeud_charn', [(0, -1.2), (1.3, -1.2), (1.3, 1.2), (0, 1.2)], VA+V3((0, 0, z_)), UZ, AC, 8)
with pris(volet):
    def vol(u, v):                                                          # u : 0 charnière, 1 arête du nez ; v : menton vers front
        x = 13.6-(13.6-.5)*u; y = -5.2-10.2*math.sin(u*math.pi/2)**.75
        z0 = -1.4-2.6*u**1.6; z1 = 7.0+2.8*math.sin(u*math.pi*.8)
        return HC+V3((x, y-.9*math.sin(v*math.pi), z0+(z1-z0)*v))
    G = [[vol(u, v) for u in np.linspace(0, 1, 8)] for v in np.linspace(0, 1, 8)]
    grille('Volet', G, VE, .8)
    cont = [vol(u, 0) for u in np.linspace(0, 1, 7)]+[vol(1, v) for v in np.linspace(0, 1, 7)][1:]+[vol(u, 1) for u in np.linspace(1, 0, 7)][1:]
    tuyau('Cadre_volet', cont, .65, LA, lisse=False, n=5)
    rivets([p+V3((0, -.6, 0)) for p in cont[::2]], [V3((.2, -1, 0)).normalized()]*len(cont[::2]), .55, LA)
    for v in (.22, .78):
        tuyau('Ferrure_volet', [vol(u, v)+V3((.1, -.62, 0)) for u in np.linspace(0, .7, 6)], .5, FN, lisse=False, n=4)
    # judas à lames : elle regarde à travers
    pj = vol(.62, .62)+V3((.1, -.75, 0))
    for k in (-1, 0, 1): barre('Lame_judas', pj+V3((-2.2, -.2, k*1.1)), pj+V3((2.0, .5, k*1.1)), .42, LA, 0, n=4)
    boite('Fond_judas', pj+V3((0, .45, 0)), (4, .5, 3), 'trou', .05)

# tête grossie autour de la base du crâne (proportions lisibles sous la capuche)
def grossir(racine, C, k):
    bpy.context.view_layer.update(); Sm = Matrix.Translation(C)@Matrix.Diagonal((k, k, k, 1))@Matrix.Translation(-C)
    liste = list(racine.children_recursive); W = {o: o.matrix_world.copy() for o in liste}
    def prof(o): return 0 if o.parent is None else 1+prof(o.parent)
    for o in sorted(liste, key=prof):
        if o.type == 'EMPTY': M2 = W[o].copy(); M2.translation = Sm@W[o].translation
        else: M2 = Sm@W[o]
        o.matrix_world = M2; bpy.context.view_layer.update()
        if 'repos' in o: o['repos'] = [list(x) for x in o.matrix_local]
grossir(tete, HC+V3((0, 2, -9)), 1.34)

# ================= ANCRES =================
ancre('main', BUSE, TD, parent=pgD, cote='droite'); ancre('main', LV, -UY, parent=pgG, cote='gauche')
ancre('prise_vapeur', (7.5, 45, 100), UY, parent=tr_)
ancre('prise_courant', (0, 31.6, 91), UY, parent=tr_)
ancre('interaction', (6, -48, 108), -UY, action='parler')

# ================= CYCLES =================
def doux(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def fen(t, a, b, c, d): return doux((t-a)/(b-a))*(1-doux((t-c)/(d-c)))
AXES_BRAS = dict(D=(SD, ED, WD, epD, coD, pgD), G=(SG, EG, WG, epG, coG, pgG))
def bras(c, W1, direction=None, pli=None):
    """pose le bras c pour que le poignet atteigne W1 (repère monde au repos du tronc), poignet orienté par (direction de repos, direction voulue)"""
    S, E, W, ep_, co, pg = AXES_BRAS[c]; bpy.context.view_layer.update()
    M_ = tr_.matrix_world@_repos_inv
    S1 = M_@S; T1 = M_@V3(W1); E1 = cinematique2(S1, T1, (E-S).length, (W-E).length, M_.to_3x3()@V3(pli or (E-(S+W)/2)))
    W2 = E1+(T1-E1).normalized()*(W-E).length
    orienter(ep_, S, E, S1, E1); orienter(co, E, W, E1, W2)
    d0, d1 = direction if direction else (UX, None)
    d1 = M_.to_3x3()@V3(d1) if d1 is not None else M_.to_3x3()@V3(d0)
    orienter(pg, W, W+V3(d0), W2, W2+d1)
from anim import _repos_monde
_repos_inv = _repos_monde(tr_).inverted()
def mix(a, b, k): return V3(a).lerp(V3(b), k)

def flamme(k): placer(flam, 0, 0, 0); bpy.context.view_layer.update(); W = flam.matrix_world.copy(); flam.matrix_world = Matrix.Translation(-FD*(1-k)*6.0)@W if k < 1 else W
def flamme(k):
    q = flam.parent; d = q.matrix_world.to_3x3().inverted()@(pgD.matrix_world.to_3x3()@FD) if False else None
    rep = Matrix([list(r) for r in flam['repos']]); flam.matrix_local = Matrix.Translation(-FD*(1-k)*11.5)@rep

def visage(paup=0., sour=0., bouche=0.):
    placer(paupiere, 0, 0, -5.0*paup); placer(sourcil, 0, 0, sour, ry=-2.4*sour); tourner(machoire, x=bouche)

def repos(t):
    r = math.sin(2*math.pi*t)
    placer(tr_, 0, 0, .7*math.sin(4*math.pi*t), rx=1.2*r)
    # elle se retourne sur l'épaule gauche, attend, revient
    g = fen(t, .16, .30, .46, .58); h = fen(t, .68, .74, .80, .88)
    tourner(cou, z=16*g-7*h); tourner(tete, z=30*g-12*h, x=-5*g+4*h, y=3*r)
    tourner(volet, z=-7*g); tourner(man, z=1.2*r)
    tourner(mir, z=4*math.sin(2*math.pi*(t+.2))); tourner(mir2, x=3*math.sin(4*math.pi*t)); tourner(mir3, x=-4*math.sin(4*math.pi*t), z=10*h)
    tourner(loupe, x=4*h); tourner(bal, x=5*math.sin(4*math.pi*t), y=3*math.sin(6*math.pi*t))
    flamme(.18); visage(paup=fen(t, .08, .10, .11, .13)+fen(t, .62, .64, .65, .67), sour=2.0*g, bouche=0)
    bras('D', WD+V3((0, 1.5*g, -1.2*math.sin(4*math.pi*t))), (TD, TD))
    bras('G', mix(WG, WG+V3((-3, 5, -2)), g), (-UY, -UY))
cycle('repos', 6.0, repos)

FOULEE = 30.
def marche(t):
    bz = -1.6+1.4*math.cos(4*math.pi*t); bx = 1.6*math.sin(2*math.pi*t)
    placer(bas, bx, 0, bz); tourner(tr_, x=3+1.0*math.sin(4*math.pi*t), y=-2.2*math.sin(2*math.pi*t), z=2.4*math.cos(2*math.pi*t))
    patte(cuD, tiD, piD, HD, KD, AD, t, FOULEE, 8, .62, bassin=(bx, 0, bz))
    patte(cuG, tiG, piG, HG, KG, AG, t+.5, FOULEE, 8, .62, bassin=(bx, 0, bz))
    tourner(man, x=1.6*math.sin(4*math.pi*t-1), y=3.0*math.sin(2*math.pi*t-.9))
    tourner(cou, z=-2.4*math.cos(2*math.pi*t)); tourner(tete, x=-3+1.0*math.sin(4*math.pi*t), z=18*fen(t, .2, .4, .6, .8))
    tourner(mir, y=3*math.sin(4*math.pi*t-1.4)); tourner(mir2, x=4*math.sin(4*math.pi*t-2)); tourner(mir3, x=6*math.sin(4*math.pi*t-2.6))
    tourner(bal, x=14*math.sin(4*math.pi*t-1.8), y=8*math.sin(2*math.pi*t-1.5))
    flamme(.12); visage(paup=.25+.75*fen(t, .46, .49, .50, .53), sour=0)
    bras('D', WD+V3((2, 5+3*math.sin(2*math.pi*t), -3)), (TD, V3((.55, -.75, -.3))))
    bras('G', WG+V3((-4, 6, -1+.8*math.sin(4*math.pi*t))), (-UY, -UY))
cycle('marche', 1.3, marche, avance=FOULEE/.62/100)

# travail : le chalumeau va chercher le trou du livret, la loupe descend, elle brase par petites touches
CIBLE = LV+V3((1.0, 3.5, 2.0))
def travail(t):
    k = fen(t, .08, .24, .76, .92); point = math.sin(2*math.pi*t*11)*fen(t, .26, .34, .70, .76)
    placer(tr_, 0, 0, -.6*k, rx=6*k); tourner(cou, x=7*k, z=-4*k); tourner(tete, x=11*k, z=-8*k, y=-4*k+point*.6)
    tourner(volet, z=-4*k); tourner(loupe, x=30*k+2*point*k); tourner(mir, x=4*k); tourner(mir2, x=6*k, z=-6*k); tourner(mir3, x=16*k, z=8*math.sin(2*math.pi*t)*k)
    tourner(bal, x=3*math.sin(4*math.pi*t)); tourner(man, z=-1.5*k)
    flamme(.15+.85*fen(t, .18, .26, .72, .78)); visage(paup=.6*k, sour=-1.2*k)
    # poignet droit tel que la buse arrive à 6 cm du livret
    liv1 = mix(LV, LV+V3((-2, -1.5, 5)), k)
    d1 = V3((.82, -.45, -.36)).normalized(); d0 = TD
    q = d0.rotation_difference(d1); off = q@(BUSE+FD*7-WD)
    wd = liv1+V3((-.4, 0, .6))-off+V3((point*.9, point*.3, abs(point)*.5))
    bras('D', mix(WD, wd, k), (TD, mix(d0, d1, k)), pli=(-1, .4, -.5))
    bras('G', WG+(liv1-LV)+V3((0, 0, .25*math.sin(2*math.pi*t*3))), (-UY, -UY))
cycle('travail', 4.5, travail)

def parle(t):
    r = math.sin(2*math.pi*t)
    o = max(0, math.sin(2*math.pi*t*6))**.7*fen(t, .02, .1, .44, .5)+max(0, math.sin(2*math.pi*t*7+1))*fen(t, .56, .62, .9, .96)
    for i, pv in enumerate(volets_b): tourner(pv, x=-(28+i*10)*o)
    offre = fen(t, .14, .28, .46, .56); regard = fen(t, .60, .68, .74, .82)
    placer(tr_, 0, -1.5*offre, 0, rx=3*offre-1.5*regard)
    tourner(cou, z=14*regard); tourner(tete, x=4*math.sin(6*math.pi*t)*offre+3*offre, z=28*regard-6*offre, y=5*r)
    tourner(volet, z=-15*offre); tourner(loupe, x=-8*offre); tourner(mir3, x=4*r); tourner(bal, x=4*math.sin(4*math.pi*t))
    flamme(.18); visage(paup=.3*regard, sour=2.6*offre-1.4*regard, bouche=15*o)
    # main gauche : elle montre le livret, puis le reprend contre elle ; main droite : la buse bat la mesure
    bras('G', mix(mix(WG, WG+V3((4, -9, 1)), offre), WG+V3((-7, 7, 2)), regard), (-UY, -UY))
    bras('D', WD+V3((-5*offre, -3*offre, 6*offre+1.6*math.sin(2*math.pi*t*5)*offre)), (TD, mix(TD, V3((.2, -.6, .75)), offre)), pli=(-1, .5, -.2))
cycle('parle', 4.0, parle)

# peur : un pas entendu au boyau. Flamme rentrée, livret sous la pèlerine, volet rabattu, tête tournée, tremblement
def peur(t):
    tr = math.sin(2*math.pi*t*9)*.6; r = math.sin(2*math.pi*t)
    placer(bas, 0, 2, -9)
    for cu_, ti_, pi_, H, K, A in ((cuD, tiD, piD, HD, KD, AD), (cuG, tiG, piG, HG, KG, AG)):
        K1 = cinematique2(H+V3((0, 2, -9)), A, (K-H).length, (A-K).length, (0, -1, 0)); orienter(cu_, H, K, H+V3((0, 2, -9)), K1); orienter(ti_, K, A, K1, A); orienter(pi_, A, A+UX, A, A+UX)
    placer(tr_, 0, 0, -1.5, rx=19+.8*r, ry=tr*.5, rz=-11)
    tourner(cou, x=-6, z=26+6*r); tourner(tete, x=-7+tr*1.4, z=24+9*math.sin(4*math.pi*t), y=-6)
    tourner(volet, z=9+tr); tourner(loupe, x=-34); tourner(man, y=tr*1.2)
    tourner(mir, x=-14, z=-8); tourner(mir2, x=-26); tourner(mir3, x=-30+tr*2)
    tourner(bal, x=4*tr, y=3*r); flamme(0); visage(paup=-.25, sour=4.0, bouche=13+2.5*tr)
    for pv in volets_b: tourner(pv, x=2*tr)
    bras('D', V3((-22, -4+tr*.3, 92)), (TD, V3((.3, .15, -.94))), pli=(-1, .6, 0))
    bras('G', V3((9, -23, 116+tr*.4)), (-UY, V3((-.5, -.75, .4))), pli=(1, .2, -.6))
cycle('peur', 2.4, peur)

exporter(dict(titre='Octavie Brasure', espece='Ouvré souffleuse', metier='rebouche les trous de livret, vend des cuves', resume='Souffleuse clandestine et commerçante prudente, le visage à demi caché sous un volet de capuche.', fiche='docs/societe/factions/souffleurs.md'), tolerer=('Texte', 'Graduation'))
