"""Eulalie, tenancière d'Aux Sept Cheminées (VIL-INT-TAV). Gabarit à trois bras : deux au comptoir, le troisième sur rail d'épaule.
Parti de forme : cloche large (tablier de laiton évasé), ventre-cuve à hublot où le retour de vapeur tient les burettes tièdes, petite tête
à filtre d'étain, rail en fer à cheval en couronne derrière la tête d'où pend le troisième bras (burette levée). Cheminée unique à droite.
Droite (x < 0) : burette verseuse. Gauche (x > 0) : chiffon de mailles. Cotes en cm, avant vers -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim, base, meca
demarrer('eulalie', 'creature', tol=.13)

# visserie allégée pour tenir le budget
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    a = np.linspace(0, 2*np.pi, 5, endpoint=False); B = np.array([[0, 0, r*h]]+[[r*math.cos(x), r*math.sin(x), -r*.25] for x in a]); F = [(0, 1+j, 1+(j+1) % 5) for j in range(5)]; VV, FF = [], []
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [tuple(k+i*len(B) for k in f) for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); s = r*1.0; maillage('Vis', [F@V3((a, b, -r*.2)) for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))]+[F@V3((a*.8, b*.8, r*.9)) for a, b in ((-s, -s), (s, -s), (s, s), (-s, s))], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=20.)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.25), (r, r*.9), (0, r*2.6)], repere(p, n), 'laiton', 6)
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur
# budget d'un gabarit ordinaire (62 000) : peu de côtés, congés d'un seul pan, anneaux et flexibles légers
HQ = [False]
def _seg(r, n=None):
    if HQ[0]: k = int(min(max(r*5, 8), 18)); return min(k, n) if n else k
    k = int(min(max(4+r*.75, 4 if r < .7 else 5 if r < 1.6 else 6), 14)); return max(3, min(k, n) if n else k)
base.seg = _seg; meca.seg = _seg
_arr = base.arrondir
def arrondir(pts, b=.05, s=None, ferme=False): return _arr(pts, b, s or 1, ferme)
base.arrondir = arrondir; meca.arrondir = arrondir
_txt = base.texte
def texte(txt, Mx, h, mat='encre', ep=.02): o = _txt(txt, Mx, h, mat, .03); o.data.resolution_u = 1; return o
base.texte = texte; meca.texte = texte
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); k = max(8, int(min(L/(r*2.4), 26)))|1
    P = lissage(pts, k); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.22 if i % 2 else .9 for i in range(len(P))], n=4)
    if colliers:
        for a, b in ((P[0], P[2]), (P[-1], P[-3])): tour('Collier', [(r*1.5, 0), (r*1.5, r*1.8), (r*.9, r*2.0)], repere(a, b-a), 'laiton', 6)
meca.flexible = flexible
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.7, -h), (r*.98, -h+r*.2), (r*.98, h-r*.2), (r*.7, h), (0, h)], repere(p, ax), mat)
    for s_ in (1, -1):
        F = repere(p+ax*s_*h, ax*s_); tour('Axe', [(r*.34, -.1), (r*.3, r*.16), (0, r*.16)], F, 'acier', 8)
        couronne_vis(F, r*.52, 3, max(.3, r*.085), -.02)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.3, r*.11))
meca.tourillon = tourillon
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=1):
    p, q = V3(p), V3(q); L = (q-p).length; a, b = r0*1.3, L-r1*1.3
    return plaque('Longeron', [capsule(L, r0, r1), [(a, -r0*.4), (b, -r1*.4), (b, r1*.4), (a, r0*.4)]], ep, base3(p+V3(axe).normalized()*dec, q-p, axe), mat, 0.)
meca.longeron = longeron
_dev = meca._developpante
meca._developpante = lambda m, z, **k: _dev(m, z, k=2, **k)
rg = np.random.default_rng(7431)
FN, FO, L_, LM, BZ, AC, AP, CU, RG, ZN = 'fer_noir', 'fonte', 'laiton', 'laiton_mat', 'bronze', 'acier', 'acier_poli', 'cuivre', 'peinture_rouge', 'zinc'
mn = lambda *a: np.minimum.reduce(np.broadcast_arrays(*a)); ip = np.interp
def anneau(c, r, rt, mat, n=(1, 0, 0), k=6, m=3):
    k = min(k, 10 if r > 5 else 5); m = 3
    F = repere(c, n); tuyau('Anneau', [F@V3((r*math.cos(a), r*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, k+1)], rt, mat, lisse=False, n=m, bouts=False)
def rond(nom, profil, p, n, mat, k=24): return tour(nom, arrondir(profil, .2), repere(p, n), mat, k)

# ================= AXES =================
bas = pivot('bassin', (0, 1, 72)); tr_ = pivot('tronc', (0, 2, 94), bas)
cou = pivot('cou', (0, -2, 158), tr_); tete = pivot('tete', (0, -5, 165), cou)
HD, KD, AD = V3((-17, 2, 68)), V3((-19, -5, 38)), V3((-19, 2, 12))
HG, KG, AG = V3((17, 2, 68)), V3((19, -5, 38)), V3((19, 2, 12))
SD, ED, WD = V3((-39, 2, 142)), V3((-52, 6, 111)), V3((-41, -30, 109))
SG, EG, WG = V3((39, 2, 142)), V3((52, 6, 111)), V3((37, -33, 108))
C3 = V3((0, 4, 196)); R3 = 41.0; TH0 = math.radians(4)
P0 = C3+V3((math.cos(TH0), math.sin(TH0), 0))*R3
S3, E3, W3 = P0+V3((3, 0, -11)), V3((64, -5, 196)), V3((50, -33, 211))
epD, epG = pivot('epaule_D', SD, tr_), pivot('epaule_G', SG, tr_)
coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG)
pgD, pgG = pivot('poignet_D', WD, coD), pivot('poignet_G', WG, coG)
chr_ = pivot('chariot', C3, tr_); ep3 = pivot('epaule_3', S3, chr_); co3 = pivot('coude_3', E3, ep3); pg3 = pivot('poignet_3', W3, co3)
cuD, cuG = pivot('cuisse_D', HD, bas), pivot('cuisse_G', HG, bas); tiD, tiG = pivot('tibia_D', KD, cuD), pivot('tibia_G', KG, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)
taD, taG = pivot('tablier_D', (-13, -28, 101), bas), pivot('tablier_G', (13, -28, 101), bas)

# ================= BASSIN, JAMBES =================
with pris(bas):
    tour('Culotte', arrondir([(0, 60), (14, 60), (23, 66), (26, 76), (23, 88), (16, 94), (0, 94)], 3), Matrix.Translation((0, 2, 0))@Matrix.Diagonal((1, .82, 1, 1)), FN, 28)
    for s, H in ((-1, HD), (1, HG)):
        tourillon(H, UX, 7.6, 13, FO, n=6)
        rond('Flasque_hanche', [(0, -.6), (7.8, -.6), (7.8, .6), (4, 1.6), (0, 1.8)], H+UX*s*6.8, UX*s, BZ)
    barre('Colonne', (0, 3, 74), (0, 3.5, 100), 5, FO)
    for k in range(2): rond('Vertebre', [(0, -1.3), (7, -1.3), (8.4, 0), (7, 1.3), (0, 1.3)], (0, 3, 90+k*3.4), UZ, AC if k % 2 else FO, 22)

def jambe(s, H, K, A, cu, ti, pi_):
    with pris(cu):
        for o in (-5.2, 5.2): longeron(H, K, UX, 6.4, 5.4, 1.6, o, FO, 1)
        barre('Femur', H, K, 3.4, FN, .3)
        tourillon(K, UX, 5.8, 13.5, BZ if s > 0 else FO, n=6)
        F = base3((H+K)*.5+V3((0, -5.6, 0)), UX, V3((0, -1, -.2))); plaque('Cuissard', [rectangle(12.5, 18, 4)], 1.1, F, FN, .3)
        for dy in (-6, 6): vis(F@V3((4.2, dy, .6)), F.to_3x3()@UZ, .5, BZ); vis(F@V3((-4.2, dy, .6)), F.to_3x3()@UZ, .5, BZ)
    verin(H+V3((0, 7.6, -1)), K+V3((0, 6.4, -6)), 4.4, 2.0, .4, FN, False, pivots=(cu, ti))
    with pris(ti):
        for o in (-4.8, 4.8): longeron(K, A, UX, 5.6, 4.6, 1.5, o, FO, 1)
        barre('Tibia', K, A, 3.0, FN, .2); tourillon(A, UX, 4.8, 12, FO, n=5)
        tour('Jambiere', arrondir([(8.6, 14), (9.4, 16), (8.2, 24), (8.8, 30), (7.8, 33), (7.0, 32.5)], .8), Matrix.Translation((A.x, A.y-1.6, 0))@Matrix.Diagonal((1, 1.05, 1, 1)), L_ if s > 0 else LM, 26)
        for z_ in (17, 29.5): anneau((A.x, A.y-1.6, z_), 9.0, .55, BZ, UZ, 22, 4)
        rond('Genouillere', [(0, -1), (5.6, -1), (6.2, .4), (4, 2.6), (0, 3.0)], K+V3((0, -7.2, 0)), -UY, BZ if s < 0 else AC, 22); couronne_vis(repere(K+V3((0, -9.35, 0)), -UY), 3.4, 6, .45, .6, AC)
        barre('Axe_genou', K, K+V3((0, -7.6, 0)), 1.6, AC)
    with pris(pi_):
        x0 = A.x
        sole = [(-10.5, -16), (-8, -20.5), (8, -20.5), (10.5, -16), (10.5, 9), (8, 13), (-8, 13), (-10.5, 9)]
        plaque('Semelle', [sole], 3.2, Matrix.Translation((x0, 0, 1.6)), FN, .5)
        plaque('Semelle_bord', [[(a*1.05, b*1.02) for a, b in sole], [(a*.84, b*.86-.6) for a, b in sole]], 1.0, Matrix.Translation((x0, 0, 3.4)), BZ, .25)
        rivets([V3((x0+a*.93, b*.93, 3.9)) for a, b in sole], [UZ]*8, .7, AC)
        tour('Bout', arrondir([(0, 0), (8.6, 0), (8.4, 2.6), (6, 5.4), (0, 6.6)], .8), base3((x0, -9.5, 3.2), UX, UZ)@Matrix.Diagonal((1., 1.12, 1., 1.)), L_ if s > 0 else LM, 24)
        boite('Cou_pied', (x0, 1, 7), (14, 14, 7), FO, 2.2)
        for o in (-6.6, 6.6): plaque('Chape_pied', [[(-6, 0), (6, 0), (3.2, 10.5), (-3.2, 10.5)], cercle(0, 8, 1.1)], 1.4, base3((x0+o, 2, 3.6), UY, UX), FN, .3)
        barre('Axe_orteil', (x0-7, -7.5, 6.5), (x0+7, -7.5, 6.5), .9, AC)
jambe(-1, HD, KD, AD, cuD, tiD, piD); jambe(1, HG, KG, AG, cuG, tiG, piG)

# ================= VENTRE ET POITRINE =================
PZ = 124.0                                                                   # centre du hublot
def torse(u, v):
    a = 2*np.pi*u; z = 90+v*68; f = lambda *k: ip(v, [0, .12, .3, .48, .62, .76, .88, 1.], k); c, s = np.cos(a), np.sin(a); e = 2/2.6
    rx = f(22, 29, 34, 33.5, 31, 32, 26, 12); ry = f(19, 25.5, 30, 28, 24, 24, 19, 10)
    X = rx*np.sign(c)*np.abs(c)**e; Y = ry*np.sign(s)*np.abs(s)**e+ip(v, [0, .3, .6, 1], [-1, -3, 0, -2])
    return np.stack([X, Y, z], 1)
P, N, T = surface(torse, 40, 22, 2); x, y, z = P.T
av = y < 0
hub = np.where(av, 15.5-np.hypot(x, (z-PZ)*1.05), -9)                        # >0 dans le hublot
def fy(xx, zz):
    q = P[(np.abs(x-xx) < 3) & (np.abs(z-zz) < 3) & (y < 0)]; return float(q[:, 1].min()) if len(q) else -20.
with pris(tr_):
    def tl(nom, f, mat, **k):
        d = dict(ep=.55, r=.3, bosse=.18, rmat=BZ, riv=(.9, 7.5, .6)); d.update(k); return tole(nom, P, N, T, f, mat, **d)
    tl('Ventre_droit', mn(-x-.5, z-98, 137-z, -hub-1.0, 22-y), LM, base=.3, graine=3)
    tl('Ventre_gauche', mn(x-.5, z-98, 138.5-z, -hub-1.0, 22-y), L_, base=.55, graine=11)
    tl('Plastron_D', mn(-x-2.5, z-139, 157-z, 30+x, 20-y), RG, base=.4, graine=5, riv=(1., 4.2, .5))
    tl('Plastron_G', mn(x-2.5, z-140, 157-z, 30-x, 20-y), RG, base=.65, graine=12, riv=(1., 4.6, .5))
    tl('Plastron_milieu', mn(3-np.abs(x), z-136, 157-z, -y), BZ, base=.9, riv=(.7, 2.8, .36), rmat=AC)
    tl('Dos', mn(y-19, z-96, 154-z), FN, base=.1, graine=9, riv=(1.1, 6.5, .45))
    tour('Col_tronc', [(14, 154), (12.5, 158), (10, 159), (0, 159)], Matrix.Translation((0, 2, 0)), FO, 18)
    barre('Colonne_t', (0, 5, 94), (0, 4, 156), 4.2, FO)
    # cadre du hublot : bague de bronze boulonnée et fourreau de fonte jusqu'à la niche
    HF = repere((0, -30.2, PZ), -UY)@Matrix.Diagonal((1, .96, 1, 1))
    tour('Bague_hublot', [(13.6, -.6), (14.4, 1.6), (17.6, 1.7), (18.4, -.2), (17.6, -1.8), (13.8, -1.6)], HF, BZ, 32)
    tour('Fourreau_hublot', [(14.6, -13.2), (14.6, -.4)], HF, FO, 28)
    couronne_vis(HF, 16.1, 10, .85, 1.75, AC)
    for a_ in (.6, 2.55, 3.75, 5.7): boite('Patte_bague', HF@V3((17.6*math.cos(a_), 17.6*math.sin(a_), -1.4)), (3.2, 4, 3.2), BZ, .6)
    barre('Traverse_niche', (0, -5.3, 124), (0, 4, 124), 2.0, FO)
    # ceinture de bronze entre ventre et plastron
    tuyau('Jonc', [V3((32.2*math.sin(a)*abs(math.sin(a))**-.23 if abs(math.sin(a)) > 1e-6 else 0, -26.2*math.cos(a)*abs(math.cos(a))**-.23 if abs(math.cos(a)) > 1e-6 else 0, 138.6)) for a in np.linspace(0, 2*math.pi, 48)], 1.5, BZ, lisse=False, n=5, bouts=False)
    # rapiéçage sur le ventre et plaques
    Mx = base3((21, -26.4, 109), (1, .55, .05), (.55, -1, -.06)); plaque('Rapiecage', [rectangle(11, 9, 1.4)], .7, Mx, 'tole_rouillee', .2); rivets([Mx@V3((a, b, .4)) for a in (-4.2, 0, 4.2) for b in (-3.2, 3.2)], [Mx.to_3x3()@UZ]*6, .5, AC)
    plaque_id((-10, fy(-10, 146)-1.05, 146), (0, -1, .15), [('E 7431', 2.2)], 11, 4.2, L_)
    plaque_id((11, fy(11, 145.4)-1.05, 145.4), (.1, -1, .15), [('PROPRIETE DE LA FONDERIE', .8), ('SERIE V', 1.2)], 17, 4.4, LM)
    # manomètre de cuve au plastron gauche, piquage sur la conduite
    gp_ = V3((21.5, fy(21.5, 150)-2.8, 150)); g = repere(gp_, (.45, -1, .2)); cadran(g, 4.6, 16, 12, 7.5, divisions=20, animer=(.04, 1.4)); rond('Emb_mano', [(0, -7), (3.6, -7), (3.6, .2), (0, .2)], gp_, (.45, -1, .2), L_, 16)
    i_ = int(np.argmin(np.linalg.norm(P-np.array((-20, -18, 150.)), axis=1))); graisseur(V3(P[i_])+V3(N[i_])*.7, V3(N[i_]), .8)
    # ---------- la niche derrière le hublot : serpentin de retour et burettes tièdes, train et pompe
    V = [V3((a, -17.5, b)) for a, b in ((-15, 109), (15, 109), (15, 140), (-15, 140))]+[V3((a, -5.0, b)) for a, b in ((-15, 109), (15, 109), (15, 140), (-15, 140))]
    maillage('Niche', V, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], FO, lisse=20.)
    boite('Braise_fond', (0, -5.1, 118), (27, .6, 6), 'braise', .1)
    lampe((0, -22, 122), 26., (1., .55, .2), 2.4, groupe='atelier')
    boite('Tablette', (0, -22.4, 128.2), (24, 10, 1.1), BZ, .3); boite('Tablette_appui', (0, -17, 127.2), (26, 2.4, 2), FO, .3)
    for i, (bx, h, m) in enumerate(((-8, 7.6, 'verre_ambre'), (0, 8.6, 'fer_blanc'), (8, 7.0, CU))):
        rond('Burette_tiede', [(0, 0), (2.9, 0), (3.2, .7), (3.2, h*.7), (1.2, h), (1.1, h+1.6), (0, h+1.7)], (bx, -22.6, 128.7), UZ, m, 14)
    pts = [V3((-13+26*t, -23.4+1.6*math.sin(t*2*math.pi*6), 126.2+1.6*math.cos(t*2*math.pi*6))) for t in np.linspace(0, 1, 50)]
    tuyau('Serpentin', pts, .7, CU, lisse=False, n=5)
    for s in (-1, 1): conduite([(s*13, -23.4, 126.2+1.6), (s*16, -20, 130), (s*17, -10, 137), (s*14, 4, 143)], .8, CU)
    W0 = repere((-8.0, -19.5, 117.0), -UY); axes, w_ = train('Mult', W0, [(.8, 12, 24, math.radians(4))], .5, mats=('laiton', 'laiton', 'cuivre'), ep=1.6, pas_z=1.4)
    for a in axes:
        q = a.translation; barre('Palier', (q.x, -19, q.z), (q.x, -4.8, q.z), 1.2, BZ); rond('Chapeau_axe', [(0, 0), (2.0, 0), (1.6, 1.2), (0, 1.5)], (q.x, -22.3, q.z), -UY, AC, 10); barre('Arbre_av', (q.x, -18, q.z), (q.x, -22.6, q.z), .8, AP)
    for i, px_ in enumerate((10.8,)):
        rond('Cylindre_pompe', [(0, 0), (2.6, 0), (2.6, 1), (2.2, 1.4), (2.2, 6.2), (2.6, 6.6), (0, 7)], (px_, -12, 110.5), UZ, CU, 14)
        t = barre('Tige_pompe', (px_, -12, 116.8), (px_, -12, 122), .8, AP); piston(t, 2.2, 1.4)
        conduite([(px_, -12, 111), (13.5, -10, 109.6), (15, -8, 108)], .7, CU)
    for xx in (-10, 10):
        L = 15.5*math.sqrt(max(0, 1-(xx/15.5)**2))/1.05
        tuyau('Barreau', [V3((xx, -30.4+ (xx/15)**2*3, PZ+k*L)) for k in (-1.02, -.5, 0, .5, 1.02)], .42, FN, n=5)

# ================= DOS : accumulateur, cheminée, batterie, barillet =================
with pris(tr_):
    A = V3((-21, 34, 133))
    tour('Accumulateur', arrondir([(0, -.8), (6, -.4), (10, 2), (10, 38), (6, 42.4), (0, 43)], 1), repere(A, UX), 'tole', 26)
    for h in (5, 15, 28, 37): anneau(A+UX*h, 10.1, .7, BZ if h % 2 else L_, UX, 26, 4)
    for h in (8, 32): rivets([A+UX*h+V3((0, 10.3*math.cos(a), 10.3*math.sin(a))) for a in np.arange(8)*math.pi/4], [V3((0, math.cos(a), math.sin(a))) for a in np.arange(8)*math.pi/4], .55, AC)
    for x_ in (-12, 12): boite('Berceau', (x_, 26, 127), (4, 16, 8), FO, .8)
    plaque_id((2, 44.2, 133), UY, [('16 BAR', 1.6), ('7431', 1.3)], 11, 5)
    cadran(repere((21.2, 34, 133), UX), 4.4, 16, 12, 9, divisions=20, animer=(.04, 1.8))
    robinet((-7, 34, 144), UX, UZ, 1.2); conduite([(-16, 34, 140), (-13, 34, 144), (-2, 34, 144), (8, 34, 141)], 1.2, CU)
    # soupape à levier
    rond('Soupape', [(0, -1), (2.2, -1), (2.2, 3), (1.4, 3.5), (1.4, 7), (0, 7.4)], (13, 34, 141), UZ, L_, 14); ressort((13, 34, 148), (13, 34, 154), 1.3, .24, 4); barre('Levier_soupape', (9, 34, 154), (19, 34, 154), .4, AC); rond('Contrepoids', [(0, -1.4), (1.6, -1.4), (1.6, 1.4), (0, 1.4)], (19, 34, 154), UX, BZ, 12); barre('Bras_soupape', (9, 34, 154), (11.5, 34, 141), .35, AC)
    vapeur((13, 34, 157), (0, .3, 1), .4, .06, .8, 'vapeur', .35)
    # prise d'injection, trappe à granulés et clé de barillet
    rond('Prise_vapeur', [(0, -1), (3.6, -1), (3.6, 2.6), (2.6, 3), (2.6, 5.2), (1.4, 5.6), (0, 5.6)], (-12, 43, 128), (0, 1, .1), L_, 18); couronne_vis(repere((-12, 43, 128), (0, 1, .1)), 3, 6, .38, 2.8)
    rond('Puits_cle', [(0, 0), (4, 0), (4.4, 1), (4.4, 2.4), (0, 3)], (0, 27, 108), UY, FN, 18); barre('Arbre_barillet', (0, 22, 108), (0, 33, 108), 1.3, FO); boite('Carre_9', (0, 33.6, 108), (.9, 1.8, .9), AP, .1)
    boite('Cle', (0, 34.6, 108), (9, 1.2, 1.2), L_, .4)
    for s in (-1, 1): anneau((s*5.4, 34.6, 108), 1.8, .55, L_, UY, 12, 4)
    boite('Batterie', (13, 30, 108), (16, 10, 10), FN, .8)
    for i in range(3): rond('Borne', [(0, 0), (1.2, 0), (1.2, .8), (.6, 1.8), (0, 2)], (8+i*5, 32, 113), UZ, 'porcelaine' if i % 2 else CU, 8)
    barre('Sangle_batterie', (13, 22, 108), (13, 27, 108), 2.4, FO)
    flexible([(8, 33, 114), (2, 37, 120), (-2, 33, 125)], 1.0, FN)
    flexible([(21, 31, 112), (28, 22, 122), (32, 8, 136), (36, 2, 142)], 1.3, FN)
    conduite([(-18, 34, 134), (-30, 26, 138), (-33, 14, 142), (-36, 2, 142)], 1.7, CU)
    # cheminée unique, côté droit, sur sa platine boulonnée
    boite('Platine_cheminee', (-20, 27, 143), (13, 11, 2), AC, .5); barre('Equerre_ch', (-20, 27, 142), (-17, 16, 128), 1.6, FO); barre('Equerre_ch2', (-20, 27, 142), (-18, 27, 140), 2.2, FO)
    cheminee((-20, 29, 143), 58, 4.6, 'tole', 3); anneau((-20, 29, 189), 5.3, .9, 'tole_rouillee', UZ, 20, 4)
    rond('Chapeau', [(0, 0), (8, -.8), (8.2, .4), (2, 4.4), (0, 4.6)], (-20, 29, 203), UZ, CU, 18)
    for a in range(3): a_ = a*2*math.pi/3+.6; barre('Tige_chapeau', (-20+4.2*math.cos(a_), 29+4.2*math.sin(a_), 200.4), (-20+5*math.cos(a_), 29+5*math.sin(a_), 204), .4, FN)
    vapeur((-20, 29, 208), (0, 0, 1), .7, .1, .6, 'fumee', .8)

# ================= ÉPAULES ET RAIL DU TROISIÈME BRAS =================
def calotte(c, r, s, mat, mat2, piv):
    """épaulière en coupole, deux lames superposées"""
    with pris(piv):
        F = repere(c, (s*.55, 0, .84))
        tour('Epauliere', arrondir([(r*1.0, -r*.15), (r*1.04, r*.12), (r*.9, r*.55), (r*.55, r*.88), (0, r*.98)], .8), F, mat, 30)
        tour('Rebord_ep', [(r*.98, -r*.28), (r*1.1, -r*.2), (r*1.1, r*.02), (r*1.0, r*.04)], F, mat2, 30)
        rivets([F@V3((r*1.11*math.cos(a), r*1.11*math.sin(a), -r*.09)) for a in np.arange(14)*math.pi/7], [F.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in np.arange(14)*math.pi/7], .6, AC)
        rond('Chapeau_ep', [(0, 0), (4, 0), (3.6, 1.4), (1.4, 2.2), (0, 2.4)], F@V3((0, 0, r*.95)), F.to_3x3()@UZ, mat2, 16); graisseur(F@V3((0, 0, r*.95+2.4)), F.to_3x3()@UZ, .9)
for s, S, ep_ in ((-1, SD, epD), (1, SG, epG)):
    calotte(S+V3((s*1, 0, 2)), 12.8 if s < 0 else 12.2, s, RG if s < 0 else ZN, BZ if s < 0 else L_, ep_)
    with pris(ep_): tourillon(S, UX, 7, 14, FO, n=6)
    with pris(tr_):
        rond('Platine_ep', [(0, -2), (9, -2), (10, -1), (10, .6), (0, 1.4)], S-UX*s*9, UX*s, FO, 26); barre('Arbre_ep', S, S-UX*s*14, 3.6, AC)

with pris(tr_):
    def pr(a, r=R3, z=C3.z): return V3((C3.x+r*math.cos(a), C3.y+r*math.sin(a), z))
    a0, a1 = math.radians(-48), math.radians(228); arc = [pr(a) for a in np.linspace(a0, a1, 46)]
    balayage('Rail', arc[::2]+[arc[-1]], [(-2.6, -2.2), (2.6, -2.2), (2.6, -1), (.9, -.8), (.9, .8), (2.6, 1), (2.6, 2.2), (-2.6, 2.2), (-2.6, 1), (-.9, .8), (-.9, -.8), (-2.6, -1)], FN)
    tuyau('Lisse_cuivre', [pr(a, R3-3.6, C3.z+1.6) for a in np.linspace(a0, a1, 40)], .65, CU, lisse=False, n=5)
    for a in (a0, a1): p = pr(a); rond('Butee', [(0, -2.4), (3.2, -2.4), (3.2, 2.4), (0, 2.4)], p, V3((-math.sin(a), math.cos(a), 0)), BZ, 12)
    for a in np.linspace(a0, a1, 24)[1:-1]: rivets([pr(a, R3, C3.z+2.3)], [UZ], .7, BZ)
    for a, q, r_ in ((math.radians(18), (31, 8, 152), 2.6), (math.radians(162), (-31, 8, 152), 2.6), (math.radians(90), (0, 26, 146), 3.2)):
        p = pr(a, R3, C3.z-2.0); mid = V3(q).lerp(p, .62)+V3((math.cos(a)*5, math.sin(a)*4, 0))
        tuyau('Potence', [V3(q), mid, pr(a, R3, C3.z-6), p+V3((0, 0, .4))], r_*.75, FO, n=8)
        rond('Sabot_potence', [(0, -1), (4.4, -1), (4.4, .8), (0, 1.4)], q, (p-V3(q)), BZ, 14); rond('Etrier', [(0, -2.6), (3.4, -2.6), (3.4, .6), (0, .8)], p, UZ, BZ, 12)
    for s, (x_, y_) in enumerate(((31, 8), (-31, 8))): barre('Appui_potence', (x_, y_, 152), (x_*.82, y_*.4, 148), 2.6, FO)
    balayage('Aile_rail', [pr(a, 45.8, C3.z-1.6) for a in np.linspace(a0, a1, 34)], [(-2.9, -.7), (2.9, -.7), (2.9, .7), (-2.9, .7)], FN)
    # couronne dentée : dents au pas de la roue du chariot (module 0,8)
    nd = int((a1-a0)*47.8/(math.pi*.8))
    for i in range(nd):
        a = a0+(i+.5)*(a1-a0)/nd; Md = base3(pr(a, 47.8, C3.z-3.1), V3((math.cos(a), math.sin(a), 0)), UZ)
        maillage('Dent_couronne', [Md@V3((x, y, z)) for z, w in ((-.9, .42), (.9, .85)) for x, y in ((-1.1, -w), (1.1, -w), (1.1, w), (-1.1, w))], [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], L_, lisse=20.)
# ----- le chariot : deux galets sur l'âme du rail ; le moteur entraîne un pignon, le pignon la roue, la roue roule sous la couronne
ang = TH0; rad = V3((math.cos(ang), math.sin(ang), 0)); tg = V3((-math.sin(ang), math.cos(ang), 0))
GAL = []; MW = .8; RA = P0+rad*7.2+tg*9+UZ*(-3.9-MW*8)
for o in (-6, 6):
    q = P0+tg*o+UZ*4.0; pv = pivot(f'galet_{o}', q, chr_, rad); GAL.append(pv)
    with pris(pv):
        rond('Galet', [(0, -1.6), (2.6, -1.6), (2.6, -.6), (2.0, 0), (2.6, .6), (2.6, 1.6), (0, 1.6)], q, rad, AC, 14); boite('Repere_galet', q+rad*1.7, (.6, 3.6, .8), L_, .1)
a2 = math.radians(-20); RB = RA+(tg*math.cos(a2)+UZ*math.sin(a2))*(MW*14)
roueA, roueB = pivot('roue_chariot', RA, chr_, rad), pivot('pignon_chariot', RB, chr_, rad)
with pris(chr_):
    for o in (-6, 6): q = P0+tg*o+UZ*4.0; barre('Axe_galet', q-rad*3.6, q+rad*1.8, .7, AP)
    plaque('Flasque_chariot', [[(-9.5, -8), (9.5, -8), (9.5, 6.6), (-9.5, 6.6)], cercle(-6, 4, .9), cercle(6, 4, .9), cercle(0, -3, 2.4)], 1.1, base3(P0-rad*3.6, tg, rad), BZ, .3)
    plaque('Platine_roue', [[(-9, -16), (17, -18), (24, -15), (22, -8), (9, -5.4), (-9, -5.4)], cercle(9, -11.1, 1.6)], 1.2, base3(P0+rad*4.6, tg, rad), BZ, .3)
    boite('Semelle_chariot', (P0.x, P0.y, C3.z-7.4), (10, 17, 2.4), FO, .7)
    for q in (RA, RB): barre('Axe_roue', q-rad*4.6, q+rad*1.6, 1.0, AP)
    rond('Moteur_chariot', [(0, 0), (2.6, 0), (3.0, 1), (3.0, 5.4), (2, 6), (0, 6.2)], RB-rad*2.6, -rad, CU, 12)
    barre('Col_chariot', P0+V3((0, 0, -8)), S3+V3((0, 0, 1)), 2.6, FO)
    for o in (-4, 4): rivets([P0-rad*4.2+tg*o+UZ*2.5, P0-rad*4.2+tg*o+UZ*(-6)], [-rad, -rad], .65, AC)
with pris(roueA):
    roue('Chariot_roue_16', MW, 16, 1.4, repere(RA, rad), 'laiton', trou=1.4, bras=5); rond('Moyeu_roue', [(0, 0), (2.4, 0), (1.8, 1.2), (0, 1.4)], RA+rad*.7, rad, AC, 10)
with pris(roueB):
    FA = repere(RA, rad); v_ = FA.to_3x3().inverted()@(RB-RA); Bm, ph_ = engrener(FA, MW, 16, 12, math.atan2(v_.y, v_.x))
    roue('Chariot_pignon_12', MW, 12, 1.4, Bm@Matrix.Rotation(ph_, 4, 'Z'), 'cuivre', trou=1.0); rond('Moyeu_pignon', [(0, 0), (1.7, 0), (1.2, 1.0), (0, 1.2)], RB+rad*.7, rad, AC, 10)
def roulis(th):
    s_ = math.radians(th)
    for pv in GAL: tourner(pv, z=-math.degrees(s_*41/2.6))
    tourner(roueA, z=math.degrees(s_*47.8/(MW*8))); tourner(roueB, z=-math.degrees(s_*47.8/(MW*8))*16/12)

# ================= BRAS =================
def segment(p, q, piv, r0, r1, mat_c, mat_j, long_ep=1.4, coque=None, cerc=(.22, .8), dec=None, ax=UX):
    with pris(piv):
        d = (V3(q)-V3(p)).normalized(); ax = (V3(ax)-d*V3(ax).dot(d)).normalized(); dec = dec or r0*.82
        for o in (-dec, dec): longeron(p, q, ax, r0, r1, long_ep, o, mat_j, 1)
        barre('Ame', p, q, 1.9, FN, .2)
        if coque:
            L = (V3(q)-V3(p)).length; F = base3(p, ax, d)
            tour('Manchon', arrondir([(coque*.9, L*.24), (coque*1.02, L*.28), (coque*.95, L*.55), (coque*.82, L*.76), (coque*.74, L*.78)], .6), F, mat_c, 22)
            for k in cerc: anneau(V3(p)+d*L*(k+.06), coque*(1.02 if k < .5 else .86), .6, BZ, d, 20, 4)
def main(W, piv, s, mat, pose):
    """paume, trois doigts et un pouce à deux phalanges. pose : (avant, normale de paume)"""
    av_, nm = (V3(v).normalized() for v in pose); lat = av_.cross(nm).normalized()
    with pris(piv):
        F = base3(W+av_*6, lat, nm)
        boite('Paume', (0, 0, 0), (10.5, 9, 4.6), mat, 1.2, Mx=F); rivets([F@V3((a, -1.4, -2.3 )) for a in (-3, 0, 3)], [F.to_3x3()@V3((0, 0, -1))]*3, .55, AC)
        barre('Poignet_tige', W, W+av_*3, 2.6, AC)
        tourillon(W, lat, 3.4, 8.6, BZ, n=4, gr=False)
        for k in (-1, 0, 1):
            b = W+av_*10.2+lat*k*3.4+nm*.6; p1 = b+av_*4.6+nm*.8; p2 = p1+av_*2.2+nm*3.6; p3 = p2-av_*1.4+nm*3.0
            for a_, b_, r_ in ((b, p1, 1.45), (p1, p2, 1.25), (p2, p3, 1.05)):
                barre('Phalange', a_, b_, r_, mat if r_ > 1.1 else L_, .5, n=6); anneau(a_, r_*.95, .55, BZ, lat, 8, 4)
        b = W+av_*4+lat*(-s)*5.4; p1 = b+av_*3.6+nm*2.6-lat*s*.4; p2 = p1+av_*1.0+nm*3.8+lat*s*1.4
        barre('Pouce', b, p1, 1.6, mat, .5, n=8); barre('Pouce_bout', p1, p2, 1.3, L_, .5, n=8); anneau(p1, 1.4, .6, BZ, lat, 8, 4)
for s, S, E, W, ep_, co, pg in ((-1, SD, ED, WD, epD, coD, pgD), (1, SG, EG, WG, epG, coG, pgG)):
    segment(S, E, ep_, 5.6, 5.0, RG if s < 0 else LM, FO, 1.5, coque=7.2, cerc=(.22, .68))
    with pris(co):
        tourillon(E, UX, 6.6, 14, BZ, n=6)
        rond('Coude_poli', [(0, -.6), (6.4, -.6), (6.8, .6), (4, 3.2), (0, 3.8)], E+V3((s*6.8, 1.2, -1)), (s, .2, -.15), L_, 24); couronne_vis(repere(E+V3((s*9.3, 1.7, -1.2)), (s, .2, -.15)), 4.4, 6, .5, .3, AC)
    segment(E, W, co, 5.0, 3.6, L_ if s > 0 else LM, AC if s < 0 else FO, 1.4, coque=7.4, cerc=(.2, .66), dec=4.4)
    verin(S+V3((s*-1, -7, 4)), E+(W-E)*.3+V3((0, -1, 8)), 3.8, 1.7, .4, AC, False, pivots=(ep_, co))
    flexible_pts = [S+V3((0, 9, -4)), E+V3((s*-1, 11, 4)), E+(W-E)*.3+V3((0, 6, 5))]
    with pris(co): flexible([E+V3((0, 8, 1)), E+(W-E)*.4+V3((s*-3, 6, 5)), W+(E-W)*.12+V3((0, 3, 4))], .9, FN)
    with pris(ep_): flexible([S+V3((0, 7, -2)), S.lerp(E, .55)+V3((0, 11, 1)), E+V3((0, 8, 1))], 1.0, FN)
main(WD, pgD, -1, FO, ((.55, -.82, -.05), (.82, .55, .05)))
main(WG, pgG, 1, FO, ((-.45, -.89, -.08), (0, -.08, -1)))
# troisième bras : greffe d'un autre bâti, joues d'acier, manchons de cuivre
segment(S3, E3, ep3, 4.4, 3.8, CU, AC, 1.2, coque=4.6, cerc=(.3,), ax=UY)
with pris(ep3): tourillon(S3, UY, 4.4, 9.5, AC, n=5); tourillon(E3, UZ, 4.6, 9.5, BZ, n=5)
segment(E3, W3, co3, 3.8, 2.8, CU, AC, 1.2, coque=3.9, cerc=(.3, .7), ax=UZ)
with pris(co3): flexible([E3+V3((2, 4, 4)), E3.lerp(W3, .5)+V3((3, 3, 5)), W3+V3((2, 6, 2))], .7, FN)
with pris(ep3): flexible([S3+V3((0, 4, 3)), S3.lerp(E3, .5)+V3((0, 6, 6)), E3+V3((2, 4, 4))], .7, FN)
verin(S3+V3((0, -3, -4)), E3.lerp(W3, .28)+V3((-1, 2, -4)), 2.8, 1.2, .45, FN, False, pivots=(ep3, co3))
def burette(nom, p, mat, h=15., r=4.6, bec=(1, 0, 0), long_bec=9.):
    """burette : p au fond ; corps, col, anse et bec coudé"""
    p = V3(p); b = V3(bec).normalized()
    rond(nom, [(0, 0), (r*.9, 0), (r, r*.2), (r, h*.6), (r*.38, h*.86), (r*.34, h), (r*.46, h+.6), (0, h+.9)], p, UZ, mat, 18)
    for z_ in (h*.14, h*.54): anneau(p+UZ*z_, r*1.0, .45, BZ if mat != L_ else CU, UZ, 16, 4)
    tuyau(nom+'_bec', [p+UZ*h*.3+b*r*.8, p+UZ*h*.62+b*(r+long_bec*.55), p+UZ*(h*.9)+b*(r+long_bec)], .9, mat, n=6, rayons=[1.3, .9, .6])
    tuyau(nom+'_anse', [p+UZ*h*.72-b*r*.7, p+UZ*h*.66-b*(r+3.4), p+UZ*h*.32-b*(r+3.2), p+UZ*h*.18-b*r*.9], .6, mat, n=4)
# main droite : burette verseuse tenue par le corps
pD = WD+V3((.55, -.82, 0))*13+V3((2.4, 1.4, -8))
with pris(pgD): burette('Burette_main', pD, CU, 16, 5.0, (.9, -.4, 0), 11)
vapeur(pD+V3((0, 0, 14.4))+V3((.9, -.4, 0)).normalized()*16, (.3, -.1, -1), .5, .02, .6, 'goutte', 1.4, parent=pgD)
# main gauche : grand chiffon de toile écrue, plié sur la paume, deux pans à plis et liseré rouge
with pris(pgG):
    av_ = V3((-.45, -.89, 0)).normalized(); lat = V3((.89, -.45, 0)).normalized(); c = WG+av_*11.5+V3((0, 0, -3.2))
    def pan_(nom, dy, L, larg, ph):
        nu, nv = 9, 7
        G_ = [[c+lat*(u*(larg+2.0*v))+av_*(dy*min(1, v*3)+2.0*math.sin(u*3.2*math.pi+ph)*min(1, v*1.6))+V3((0, 0, -L*v**1.15-1.6*u*u-1.2*v*math.sin(u*2.3+ph))) for u in np.linspace(-1, 1, nu)] for v in np.linspace(0, 1, nv)]
        V_ = [p for r_ in G_ for p in r_]; m_ = len(V_); V_ += [p+av_*.6 for p in V_]; F_ = []
        for j in range(nv-1):
            for i in range(nu-1):
                q_ = (j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i); F_ += [q_, tuple(k+m_ for k in q_[::-1])]
        B_ = list(range(nu))+[j*nu+nu-1 for j in range(1, nv)]+[(nv-1)*nu+i for i in range(nu-2, -1, -1)]+[j*nu for j in range(nv-2, 0, -1)]
        F_ += [(a_, a_+m_, b_+m_, b_) for a_, b_ in zip(B_, B_[1:]+B_[:1])]; maillage(nom, V_, F_, 'peinture_creme', lisse=60.)
        for j, r_ in ((nv-2, .65), (nv-1, .5)): tuyau(nom+'_lisere', [p+av_*(.8 if dy > 0 else -.2) for p in G_[j]], r_, 'peinture_rouge', lisse=False, n=3)
    pan_('Pan_chiffon', 3.6, 27, 7.6, .4); pan_('Pan_chiffon2', -2.6, 15, 6.6, 2.2)
    barre('Pli_chiffon', c-lat*8+V3((0, 0, -1.4)), c+lat*8+V3((0, 0, -1.4)), 2.0, 'peinture_creme', .6, n=8)
# troisième main : pince à burettes hautes, col saisi
with pris(pg3):
    d = V3((-.28, -.93, -.22)).normalized(); tourillon(W3, UX, 3.2, 8, BZ, n=4, gr=False)
    q = W3+d*9; barre('Pince_tige', W3, q, 1.6, AC); rond('Molette_pince', [(0, -1.2), (2.4, -1.2), (2.6, 0), (2.4, 1.2), (0, 1.2)], W3+d*4, d, L_, 14)
    for s in (-1, 1):
        lat = d.cross(UZ).normalized()*s
        tuyau('Machoire', [q, q+d*3.5+lat*3.6, q+d*8+lat*2.6, q+d*9.5+lat*.9], 1.1, AC, n=6, lisse=False)
        rond('Mors', [(0, -1.4), (1.5, -1.4), (1.5, 1.4), (0, 1.4)], q+d*9.5+lat*1.4, d, L_, 10)
    pb = q+d*9.5+V3((0, 0, -17.2))
    burette('Burette_haute', pb, 'fer_blanc', 15, 4.4, (-1, -.4, 0), 8)
    rond('Ruban_marque', [(1.3, -.7), (2.4, -.5), (2.4, .5), (1.3, .7)], pb+UZ*14.2, UZ, CU, 12)
with pris(ep3): plaque_id(S3.lerp(E3, .5)+V3((0, -5.2, 0)), -UY, [('G 0212', 1.2)], 8, 2.6, LM)

# ================= TÊTE =================
with pris(cou):
    for k in range(4): rond('Soufflet_cou', [(4, -1.1), (8.6-k*.4, -.8), (8.6-k*.4, .6), (4, 1.1)], (0, -2-k*.6, 158+k*2.4), UZ, FN if k % 2 else BZ, 24)
    barre('Col_axe', (0, -1, 154), (0, -5, 168), 3.6, FO)
    for s in (-1, 1): flexible([(s*8, 4, 156), (s*11, -1, 164), (s*9.5, -7, 170)], .8, FN)
with pris(tete):
    HC = V3((0, -6, 176))
    tour('Crane', arrondir([(0, -11), (10, -11), (13.5, -7), (14.5, -1), (13.6, 5), (10.6, 9.6), (5.6, 12.2), (0, 13)], 1.6), Matrix.Translation(HC)@Matrix.Diagonal((1, .98, 1, 1)), LM, 34)
    # coiffe de cuivre à lames, comme un fichu : calotte rivetée et trois lames de nuque
    tour('Coiffe', arrondir([(14.9, 2.6), (14.0, 6.4), (10.9, 11), (6, 13.6), (0, 14.4)], 1.2), Matrix.Translation(HC), CU, 34)
    anneau(HC+UZ*2.8, 15.1, .9, BZ, UZ, 36, 4)
    rivets([HC+V3((15.6*math.cos(a), 15.6*math.sin(a), 2.8)) for a in np.arange(18)*math.pi/9], [V3((math.cos(a), math.sin(a), 0)) for a in np.arange(18)*math.pi/9], .55, L_)
    for k, (z0, r_) in enumerate(((-2.0, 16.2), (-6.0, 15.6), (-8.6, 13.0))):
        V = []; F = []; n = 14
        for i in range(n+1):
            a = math.radians(5+170*i/n); c, s = math.cos(a), math.sin(a)
            V += [HC+V3((c*r_, s*r_*.98, z0+4.4)), HC+V3((c*(r_+1.6), s*(r_+1.6)*.98, z0-.6+(.7 if i % 2 else 0)))]
        for i in range(n): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
        maillage('Lame_nuque', V, F, CU if k != 1 else 'tole_rouillee', lisse=20.)
        rivets([V[2*i]+V3((0, .1, 0)) for i in range(0, n+1, 2)], [(V[2*i]-HC).normalized() for i in range(0, n+1, 2)], .45, BZ)
    # petit bec de bouilloire et sifflet sur le sommet
    rond('Col_sifflet', [(0, 0), (2.6, 0), (2.2, 2), (1.6, 3), (2.6, 3.4), (2.4, 5), (0, 5.6)], HC+V3((4, 1, 12.4)), (.25, .05, 1), L_, 14)
    anneau(HC+V3((4.6, 1.1, 17.6)), 1.4, .4, L_, (0, 1, 0), 10, 4)
    vapeur(HC+V3((5.4, 1.2, 19)), (.2, 0, 1), .25, .03, .5, 'vapeur', .25)
    # face : masque bombé, deux yeux, sourcils-volets, joues à évents
    boite('Masque', (0, -18.4, 176.2), (20, 4.6, 14), FO, 2.4)
    for s in (-1, 1): tuyau('Sourcil', [V3((s*1.3, -22.0, 183.2)), V3((s*3.4, -23.0, 185.2)), V3((s*6.4, -22.8, 185.8)), V3((s*9.4, -21.4, 184.2)), V3((s*10.8, -20.0, 181.6))], 1.15, BZ, n=5, rayons=[.9, 1.15, 1.2, 1.0, .7])
    boite('Front', (0, -19.4, 182.8), (17, 3.4, 3.4), BZ, 1.0)
    HQ[0] = True
    for s in (-1, 1):
        c = V3((s*5.3, -20.8, 177.6)); F = repere(c, -UY); r = 3.7 if s < 0 else 3.3
        tour('Orbite', arrondir([(r*1.45, -.6), (r*1.55, 1.0), (r*1.2, 1.7), (r*1.0, 1.5), (r*.98, .3)], .15), F, L_, 22)
        couronne_vis(F, r*1.3, 5, .3, 1.5)
        tour('Fond_oeil', [(r, -.3), (r*.95, .12), (0, .15)], F, 'trou', 16)
        tour('Lentille', [(r*1.0, .5), (r*.78, 1.2), (r*.4, 1.6), (0, 1.75)], F, 'verre_ambre', 20)
        tour('Iris', [(r*.34, -.1), (r*.32, .55), (0, .7)], F, 'lampe', 14)
    for s in (-1, 1):
        r = 3.7 if s < 0 else 3.3
        plaque('Paupiere_basse', [[(a*r/3.7, b*r/3.7) for a, b in ((-5.3, -1.9), (-2.8, -2.0), (0, -1.6), (2.8, -2.0), (5.3, -1.9), (4.0, -4.2), (0, -5.6), (-4.0, -4.2))]], .7, base3((s*5.3, -23.0, 177.6), UX, -UY), L_, .2)
        barre('Attache_paupiere_basse', (s*5.3, -23.0, 173.4), (s*5.3, -19.6, 173.4), .6, BZ, .001, n=5)
    HQ[0] = False
    ancre('regard', (0, -23, 177.4), -UY)
    # pommettes rondes : bouillottes de cuivre polies (elles rougissent de vapeur)
    for s in (-1, 1):
        rond('Pommette', [(0, -1), (3.4, -1), (3.7, .2), (2.8, 2.0), (0, 2.6)], (s*10.0, -19.2, 171.4), (s*.35, -1, -.05), CU, 18)
        anneau((s*10.2, -20.0, 171.4), 3.5, .45, BZ, (s*.35, -1, -.05), 18, 4)
        rond('Oreille', [(0, -1), (3.4, -1), (3.6, 1), (2.6, 2.4), (0, 2.6)], (s*14.4, -5, 176), (s, 0, .05), 'porcelaine', 16); anneau((s*16.4, -5, 176), 2.2, .5, L_, (1, 0, 0), 14, 4)
        barre('Antenne_oreille', (s*15, -5, 178), (s*17.6, -4, 185 if s < 0 else 182), .5, AC); rond('Perle', [(0, -1), (1, 0), (0, 1)], (s*17.6, -4, 185.5 if s < 0 else 182.5), UZ, L_, 10)
    # menton et fond de bouche : la braise du réchauffeur se voit quand elle parle
    boite('Menton', (0, -17.2, 166.8), (15, 4.8, 8.4), FO, 2.0)
    boite('Fond_bouche', (0, -19.6, 167.4), (10, .6, 3.6), 'trou', .1); boite('Braise_bouche', (0, -19.9, 167.0), (8, .4, 1.4), 'braise', .1)
# filtre d'étain : passoire en croissant, un sourire ; elle pend à deux charnières et s'ouvre pour parler
mach = pivot('machoire', (0, -13, 172), tete)
with pris(mach):
    xs = np.linspace(-9.6, 9.6, 13); haut_ = lambda x: -.4+.050*x*x; bas_ = lambda x: -7.4+.108*x*x
    Fm = base3((0, -21.8, 168.4), UX, -UY)
    plaque('Passoire', [[(x, bas_(x)) for x in xs]+[(x, haut_(x)) for x in xs[::-1]]], 2.6, Fm, 'fer_blanc', .7)
    for nom_, f_, r_, m_ in (('Levre', haut_, .85, L_), ('Levre_basse', bas_, .65, BZ)): tuyau(nom_, [Fm@V3((x, f_(x), 1.1)) for x in xs], r_, m_, lisse=False, n=6)
    for k_, fr in enumerate((.34, .68)):
        for x in np.linspace(-6.6+k_*1.0, 6.6-k_*1.0, 8-k_):
            y_ = bas_(x)+(haut_(x)-bas_(x))*fr; maillage('Trou_passoire', [Fm@V3((x+r_*math.cos(k*math.pi/3), y_+r_*math.sin(k*math.pi/3), z_)) for z_, r_ in ((.9, .6), (1.42, .52)) for k in range(6)], [(6, 7, 8, 9, 10, 11)]+[(k, (k+1) % 6, (k+1) % 6+6, k+6) for k in range(6)], 'trou', lisse=20.)
    for s in (-1, 1):
        q = Fm@V3((s*9.6, haut_(9.6)-.6, 0)); barre('Charniere_bouche', q, V3((s*12.6, -13, 172)), .6, FN, n=6); rond('Axe_bouche', [(0, -.8), (1.5, -.8), (1.5, .8), (0, 1.0)], (s*12.6, -13, 172), (s, 0, 0), L_, 10)
# volets-paupières, mi-clos : le regard chaleureux
pauD, pauG = pivot('paupiere_D', (-5.1, -23.3, 182), tete), pivot('paupiere_G', (5.1, -23.3, 182), tete)
for s, pv in ((-1, pauD), (1, pauG)):
    with pris(pv):
        c = V3((s*5.3, -23.6, 181.9)); plaque('Paupiere', [[(-5.4, 0), (5.4, 0), (5.1, -1.6), (3, -2.7), (0, -3.0), (-3, -2.7), (-5.1, -1.6)]], .8, base3(c, UX, -UY), L_, .25)
        barre('Axe_paupiere', c+V3((-4.8, .4, .2)), c+V3((4.8, .4, .2)), .6, AP, n=8)
with pris(tete):
    for s in (-1, 1): boite('Palier_paupiere', (s*10, -22.6, 182), (1.6, 3, 2), BZ, .4)
    lampe((0, -27, 177), 8., (1., .6, .2), 1.3, groupe='atelier')

# ================= TABLIER, CEINTURE, BURETTES =================
def tab_r(z): return ip(z, [28, 45, 62, 84, 96, 106], [41, 39, 37, 35.5, 37, 37]), ip(z, [28, 45, 62, 84, 96, 106], [33, 31.5, 30.5, 30.5, 31.5, 29])
def tp(phi, z, d=0.):
    rx, ry = tab_r(z); return V3(((rx+d)*math.sin(phi), -(ry+d)*math.cos(phi)-2.0, z))
def haut_t(phi):                                                              # le tablier monte sous les coudes
    a = abs(math.degrees(phi)); return ip(a, [0, 30, 55, 80, 100], [101, 103, 108, 109, 103])
def bas_t(phi):
    a = abs(math.degrees(phi)); return ip(a, [0, 25, 55, 80, 104], [37, 38, 41, 44, 49])
def lame(nom, p0, p1, mat, d=0., ep=.7, nx=7, nz=9, zb=None, zh=None, rivs=True, ourl=True):
    V = []
    for j in range(nz+1):
        for i in range(nx+1):
            ph = math.radians(p0+(p1-p0)*i/nx); a = zb(ph) if zb else bas_t(ph); b = zh(ph) if zh else haut_t(ph); z = a+(b-a)*j/nz
            V.append(tp(ph, z, d+.6*math.sin(math.pi*i/nx)))
    n = len(V); V += [v+V3((-v.x, -v.y, 0)).normalized()*ep for v in V]; F = []; w = nx+1
    for j in range(nz):
        for i in range(nx):
            q = (j*w+i, j*w+i+1, (j+1)*w+i+1, (j+1)*w+i); F.append(q); F.append(tuple(k+n for k in q[::-1]))
    B_ = list(range(w))+[j*w+nx for j in range(1, nz+1)]+[nz*w+i for i in range(nx-1, -1, -1)]+[j*w for j in range(nz-1, 0, -1)]
    for a, b in zip(B_, B_[1:]+B_[:1]): F.append((a, a+n, b+n, b))
    o = maillage(nom, V, F, mat, lisse=40.)
    if ourl: tuyau('Ourlet', [V[k]+V3((V[k].x, V[k].y, 0)).normalized()*.1 for k in B_+[B_[0]]], .65, BZ, lisse=False, n=3)
    if rivs:
        P_ = []; 
        for i in (0, nx):
            for j in range(0, nz+1, 2): q = V[j*w+i]; q2 = V[j*w+i+(1 if i == 0 else -1)]; P_.append(q.lerp(q2, .25))
        for i in range(1, nx, 2):
            P_ += [V[w+i], V[(nz-1)*w+i]]
        rivets([p+V3((p.x, p.y+2, 0)).normalized()*.2 for p in P_], [V3((p.x, p.y+2, 0)).normalized() for p in P_], .6, BZ if mat != BZ else AC)
    return V
for s, pv in ((-1, taD), (1, taG)):
    with pris(pv):
        lame('Tablier_c', 1.0*s, 31*s, LM, d=.3, nx=7, nz=12)
        lame('Tablier_f', 33*s, 62*s, LM if s < 0 else L_, d=0., nx=6, nz=11)
        lame('Tablier_l', 64*s, 92*s, LM if s < 0 else 'tole', d=-.5, nx=5, nz=9, ourl=False)
        # bandes de renfort au bas et au-dessus des mailles
        lame('Bande_bas', 2*s, 90*s, BZ, d=1.0, ep=.5, nx=18, nz=1, zb=lambda p: bas_t(p)+2.4, zh=lambda p: bas_t(p)+6.4, rivs=False, ourl=False)
        rivets([tp(math.radians(s*a), bas_t(math.radians(a))+4.4, 1.3) for a in range(5, 90, 7)], [tp(math.radians(s*a), 50, 0).normalized() for a in range(5, 90, 7)], .65, AC)
        q = tp(math.radians(s*27), 76, 2.0); qn = V3((q.x, q.y+2, 0)).normalized()
        if s < 0: burette('Burette_poche', q+V3((0, -.4, -3)), CU, 12, 2.8, (-1, -.5, 0), 3.5)
        else:
            for k_, dx_ in enumerate((-2.2, -.4, 1.4)): barre('Outil_poche', q+V3((dx_, .9, 0)), q+V3((dx_*1.2, .5, 12-k_*2)), .55, AC if k_ else L_, n=6); anneau(q+V3((dx_*1.2, .5, 12.6-k_*2)), 1.0, .35, L_, (0, -1, 0))
        # crochets au bord haut
        for a in (14, 46): p = tp(math.radians(s*a), haut_t(math.radians(a))-1, .8); barre('Crochet_tab', p, p+V3((0, 4, 4.5)), .8, AC)
# les deux plages de laiton polies par les coudes, et un rapiéçage riveté
for s, pv in ((-1, taD), (1, taG)):
    with pris(pv):
        ov = lambda p, sg: 97+sg*(10.5*math.sqrt(max(0, 1-((math.degrees(abs(p))-48)/17)**2))+.4)+1.2*math.sin(p*11)*sg
        lame('Plage_coude', 31*s, 65*s, L_, d=1.6, ep=.5, nx=9, nz=3, zb=lambda p: ov(p, -1), zh=lambda p: ov(p, 1), rivs=False, ourl=False)
        # poche : burette de rechange et chiffon plié
        lame('Poche', 16*s, 40*s, BZ, d=.9, ep=.8, nx=5, nz=3, zb=lambda p: 66+2.5*((math.degrees(abs(p))-28)/12)**2, zh=lambda p: 82, rivs=False)
with pris(taG):
    lame('Piece_cousue', 7, 24, 'tole_rouillee', d=.95, ep=.4, nx=4, nz=3, zb=lambda p: 52, zh=lambda p: 66, ourl=False)
    plaque_id(tp(math.radians(15), 82, 1.6), tp(math.radians(15), 82).normalized(), [('AUX SEPT CHEMINEES', 1.1), ('N 7', 1.3)], 15, 5, LM)
# dos : deux pans de tôle noire, plus courts, et lames de hanche
with pris(bas):
    for s in (-1, 1):
        lame('Pan_dos', 108*s, 150*s, FN, d=-2.0, nx=5, nz=6, zb=lambda p: 52, zh=lambda p: 100)
        lame('Pan_dos2', 153*s, 179*s, 'tole', d=-3.5, nx=4, nz=5, zb=lambda p: 62 if s > 0 else 56, zh=lambda p: 100)
# accoudoirs de hanche : les coudes s'y posent entre deux services, le laiton y est poli à blanc
with pris(tr_):
    for s in (-1, 1):
        cont = [(30, -5), (44, -9), (55, -8), (60, -2), (60, 9), (55, 14), (44, 15), (30, 11)]
        P_ = [(s*a, b) for a, b in cont][::s]
        plaque('Accoudoir', [P_], 2.6, Matrix.Translation((0, 0, 101.2)), FO, .6)
        plaque('Dessus_poli', [[(s*(45+(a-45)*.82), 3+(b-3)*.8) for a, b in cont[1:-1]][::s]], 1.1, Matrix.Translation((0, 0, 102.9)), L_, .4)
        tuyau('Jonc_accoudoir', [V3((s*a, b, 101.4)) for a, b in cont], 1.1, BZ, lisse=False, n=5)
        barre('Jambe_de_force', (s*52, 3, 100.5), (s*32, 3, 89), 1.7, FO, n=8)
        rivets([V3((s*a, b, 103.4)) for a, b in ((43, -5), (55, -5), (55, 11), (43, 11))], [UZ]*4, .8, BZ)
# ceinture et ses charges
with pris(tr_):
    belt = [V3((34.8*math.sin(a), -30.6*math.cos(a)-1.6, 104.5-1.5*math.cos(a)**2)) for a in np.linspace(0, 2*math.pi, 56)]
    tuyau('Ceinture', belt, 2.2, FN, lisse=False, n=8, bouts=False)
    for dz in (-2.3, 2.3): tuyau('Lisere', [p+V3((p.x, p.y, 0)).normalized()*1.1+UZ*dz for p in belt[::2]+[belt[-1]]], .6, L_, lisse=False, n=3, bouts=False)
    rivets([p+V3((p.x, p.y, 0)).normalized()*2.3 for p in belt[::3]], [V3((p.x, p.y, 0)).normalized() for p in belt[::3]], .8, BZ)
    rond('Boucle', [(0, -1), (6.4, -1), (6.8, .6), (4.6, 2), (0, 2.6)], (0, -34.6, 103), -UY, L_, 26); couronne_vis(repere((0, -36.4, 103), -UY), 3.6, 6, .55, .4, AC)
    txt = repere((0, -37.05, 103), -UY); texte('VII', txt, 3.2)
def pendue(ang, h, mat, bec, z=101, r=4.4, nom='Burette_ceinture'):
    a = math.radians(ang); p = V3((38.8*math.sin(a), -34.4*math.cos(a)-2.0, z))
    tuyau('Lien', [V3((35.6*math.sin(a), -31.4*math.cos(a)-2.0, 104.5)), p+V3((0, 0, 1.5)), p+V3((0, 0, -.6))], .55, AC, lisse=False, n=4)
    anneau(p+UZ*(-1.2), 1.4, .42, L_, (math.cos(a), math.sin(a), 0), 10, 4)
    burette(nom, p+UZ*(-1.9-h), mat, h, r, bec, 5.5)
with pris(tr_):
    pendue(-58, 13, 'fer_blanc', (-1, -.3, 0)); pendue(-78, 16, 'verre_ambre', (-.3, -1, 0), 101, 4.0); pendue(-103, 11, CU, (-.2, 1, 0), 101, 4.8)
    pendue(62, 10, L_, (1, -.2, 0), 101, 3.8); 
    # trousseau : clé carrée de 9 et pince à becs
    a = math.radians(-128); p = V3((36*math.sin(a), -32*math.cos(a)-2, 102))
    anneau(p+UZ*(-2), 2.6, .5, BZ, (math.sin(a), -math.cos(a), 0), 14, 4)
    for k, (dx_, l) in enumerate(((-1.6, 13), (.2, 17), (2, 11))):
        q = p+V3((math.cos(a)*dx_, math.sin(a)*dx_, -2-math.sqrt(2.6**2-dx_**2)+.3))
        barre('Cle', q, q+UZ*(-l), .6, L_ if k else AC, n=8); boite('Panneton', q+UZ*(-l), (1.6, 1.6, 2.2), L_ if k else AC, .3)
# ardoise à dix clous (et le onzième scié) à la hanche gauche
with pris(tr_):
    a = math.radians(84); n_ = V3((math.sin(a), -math.cos(a), 0)); c = V3((37.6*math.sin(a), -33*math.cos(a)-2, 90)); tg_ = V3((math.cos(a), math.sin(a), 0))
    Mx = base3(c, tg_, n_); plaque('Ardoise', [rectangle(19, 13, 1.2)], .9, Mx, FN, .25)
    plaque('Cadre_ardoise', [rectangle(21, 15, 1.6), rectangle(18, 12, .8)], 1.4, Mx, LM, .3)
    for i in range(10):
        q = Mx@V3((-7+3.5*(i % 5), 2.2 if i < 5 else -2.6, .25)); barre('Clou', q, q+n_*2.3, .45, AP, .001, n=4)
        if i % 3 != 1: boite('Plaquette', (0, 0, 0), (2.2, 2.8, .25), 'laiton_mat' if i % 2 else CU, .1, Mx=Mx@Matrix.Translation((-7+3.5*(i % 5), (2.2 if i < 5 else -2.6)-1.6, 1.3)))
    q = Mx@V3((9.0, -4.6, .6)); barre('Clou_scie', q, q+n_*.5, .6, AC, n=6)
    for s in (-1, 1): tuyau('Cordon_ardoise', [Mx@V3((s*8, 7.4, 0)), V3((35.6*math.sin(a+s*.18), -31.6*math.cos(a+s*.18)-2, 104))], .4, AC, lisse=False, n=4)

ancre('main', WD+V3((.55, -.82, 0))*14, (.55, -.82, 0), parent=pgD, cote='droite')
ancre('main', WG+V3((-.45, -.89, -.1))*14, (-.45, -.89, 0), parent=pgG, cote='gauche')
ancre('prise_vapeur', (-12, 49, 128), (0, 1, 0), parent=tr_)
ancre('prise_courant', (8, 36, 112), (0, 1, 0), parent=tr_)
ancre('interaction', (0, -44, 112), (0, -1, 0), parent=tr_, action='parler')
ancre('interaction', (0, 36, 108), (0, 1, 0), parent=tr_, action='remonter')
ancre('poste', (0, 0, 0), (0, -1, 0), metier='tenanciere')

# ================= CYCLES =================
rep = anim._repos_monde
def mw(pv, p): bpy.context.view_layer.update(); return pv.matrix_world@rep(pv).inverted()@V3(p)
def maj(): bpy.context.view_layer.update()
def jambes(dz=0., dy=0., dx=0.):
    placer(bas, dx=dx, dy=dy, dz=dz); maj()
    for H, K, A, cu, ti, pi_ in ((HD, KD, AD, cuD, tiD, piD), (HG, KG, AG, cuG, tiG, piG)):
        H1 = H+V3((dx, dy, dz)); K1 = cinematique2(H1, A, (K-H).length, (A-K).length, (0, -1, 0)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A); pi_.matrix_world = rep(pi_); maj()
def bras(S0, E0, W0, ep_, co, pg, parent, W1, pli, roll=None, rax=UX):
    """poignet en W1 (cote de repos du corps, suivi par le tronc) ; la main garde son attitude, tournée de roll degrés autour de rax"""
    maj(); S1 = mw(parent, S0); W1 = mw(tr_, W1); E1 = cinematique2(S1, W1, (E0-S0).length, (W0-E0).length, pli); d = (W1-E1).normalized(); W2 = E1+d*(W0-E0).length
    orienter(ep_, S0, E0, S1, E1); orienter(co, E0, W0, E1, W2); maj()
    Qt = (tr_.matrix_world@rep(tr_).inverted()).to_quaternion()
    R = (Qt.to_matrix()@Matrix.Rotation(math.radians(roll or 0), 3, V3(rax).normalized())).to_4x4()
    pg.matrix_world = Matrix.Translation(W2)@R@Matrix.Translation(-W0)@rep(pg); maj()
def bD(W1, roll=0, rax=(.4, -.9, 0)): bras(SD, ED, WD, epD, coD, pgD, tr_, V3(W1), (-.8, .6, -.1), roll, rax)
def bG(W1, roll=0, rax=(0, 0, 1)): bras(SG, EG, WG, epG, coG, pgG, tr_, V3(W1), (.8, .6, -.1), roll, rax)
def b3(theta, W1, roll=0):
    """troisième bras : chariot à theta degrés du repos sur le rail, puis poignet en W1"""
    tourner(chr_, z=theta); roulis(theta); maj(); bras(S3, E3, W3, ep3, co3, pg3, chr_, V3(W1), (1., .1, .1) if theta > -40 else (1., -.4, 0), roll, (1, 0, 0))
def volets(a): tourner(pauD, x=a); tourner(pauG, x=a)
def bouche(a): tourner(mach, x=a)
def cles(C, t):
    i = 0
    while i < len(C)-2 and t >= C[i+1][0]: i += 1
    a, b = C[i], C[i+1]; u = min(1, max(0, (t-a[0])/(b[0]-a[0]))); u = u*u*(3-2*u)
    return [np.array(x, float)+(np.array(y, float)-np.array(x, float))*u for x, y in zip(a[1:], b[1:])]
def clig(t, *ts): return 34 if any(abs(t-x) < .016 for x in ts) else 0
def tab_bouge(a): tourner(taD, x=a); tourner(taG, x=a)
def repos(t):
    br = onde(t); jambes(-.8*(.5-.5*math.cos(2*math.pi*t)), 0, 1.6*onde(t, 1, .0))
    tourner(tr_, x=2+1.0*br, y=1.2*onde(t, 1, .1), z=3*onde(t, 1, .2)); maj()
    tourner(cou, z=5*onde(t, 1, .55)); tourner(tete, x=3+2*onde(t, 2, .1), y=6*onde(t, 1, .3), z=8*onde(t, 1, .55)); volets(clig(t, .34, .79)); bouche(1.5*br)
    # essuie : la paume tourne à plat sur le comptoir, le corps pèse un peu dessus
    a = 2*math.pi*3*t; bG(WG+V3((-6+8*math.cos(a), -8+6*math.sin(a), -5+.6*math.sin(2*a))), 6*math.sin(a))
    bD(WD+V3((1.5*onde(t, 1), -1, .8*br)), 2*onde(t, 1, .2))
    b3(7*onde(t, 1, .15), W3+V3((2*onde(t, 1), 2*onde(t, 1, .25), 1.5*onde(t, 2))), 3*onde(t, 1, .4))
    tab_bouge(-.4*br)
# travail : trois clients à la fois. Droite verse, gauche essuie puis marque, le bras haut décroche une burette derrière et la pose
CL = [(0, (-3, 0, 0, 6), (-40, -26, 108), 0, (38, -26, 101), 0, 0, (50, -33, 211), 0),
      (.14, (6, 0, -7, 8), (-30, -42, 118), 0, (26, -38, 99), -12, 55, (36, 30, 224), -20),
      (.28, (8, -2, -12, 14), (-26, -46, 118), 52, (34, -46, 99), 14, 70, (26, 36, 228), -30),
      (.42, (7, -1, -8, 10), (-26, -46, 119), 62, (22, -44, 99), -10, 70, (26, 36, 226), -10),
      (.56, (4, 0, 6, 0), (-36, -34, 112), 5, (34, -38, 99), 10, 20, (60, -30, 190), 0),
      (.70, (9, 0, 17, 8), (-40, -26, 108), 0, (46, -40, 99), -16, -22, (44, -54, 134), 8),
      (.82, (8, 0, 12, 6), (-42, -28, 109), 0, (30, -46, 99), 12, -22, (42, -56, 132), 6),
      (1.0, (-3, 0, 0, 6), (-40, -26, 108), 0, (38, -26, 101), 0, 0, (50, -33, 211), 0)]
def travail(t):
    v = cles(CL, t); (lean, sway, tw, hd), wd, rd, wg, rg_, th, w3, r3 = v
    jambes(-1.0*abs(math.sin(math.pi*t*2)), -.5, float(sway)-1.5*math.sin(2*math.pi*t))
    tourner(tr_, x=float(lean)*.9, z=float(tw)*.6); maj()
    tourner(cou, z=float(tw)*.4); tourner(tete, x=float(hd), z=float(tw)*.9, y=5*onde(t, 2)); volets(clig(t, .5, .9)); bouche(7*max(0, math.sin(6*math.pi*t))**2)
    bD(wd, float(rd)); bG(wg, float(rg_)); b3(float(th), w3, float(r3)); tab_bouge(-.8*float(lean)*.3)
def parle(t):
    k = max(0, math.sin(math.pi*min(1, t/.92)))
    jambes(-.6*k, 0, 2*k)
    tourner(tr_, x=1+1.6*onde(t, 2)*k, z=-5*k); maj()
    tourner(cou, x=-3*k, z=-4*k); tourner(tete, x=-4*k+7*onde(t, 3)*k, z=-10*k*onde(t, 1, .1), y=8*k); volets(-10*k+22*abs(math.sin(7*math.pi*t))*k); bouche(17*k*abs(math.sin(5*math.pi*t)))
    bG(WG+V3((6*k, -10*k+3*onde(t, 3)*k, 18*k)), -25*k+10*onde(t, 3)*k, (0, -1, 0))
    bD(WD+V3((0, -2*k, 1.5*onde(t, 2)*k)))
    b3(-10*k, W3+V3((-2*k, 4*k, 6*k*onde(t, 3))), 5*k*onde(t, 2))
    tab_bouge(-.6*k)
def marche(t):
    b = (2.6*math.sin(2*math.pi*(t+.06)), 0, -3.4+2.0*abs(math.cos(2*math.pi*t+.6)))
    placer(bas, dx=b[0], dz=b[2]); maj()
    for H, K, A, cu, ti, pi_, ph in ((HD, KD, AD, cuD, tiD, piD, 0.), (HG, KG, AG, cuG, tiG, piG, .5)):
        patte(cu, ti, pi_, H, K, A, t+ph, 36, 9, .62, (0, -1, 0), bassin=b)
        T_ = pi_.matrix_world@rep(pi_).inverted(); bas_ = min((T_@V3((A.x+dx_, y_, 0))).z for dx_ in (-10.5, 10.5) for y_ in (-20.5, 13))
        if bas_ < 0: pi_.matrix_world = Matrix.Translation((0, 0, -bas_))@pi_.matrix_world; maj()
    tourner(tr_, x=4+1.2*math.cos(4*math.pi*t), y=-3.0*math.sin(2*math.pi*t), z=4*math.sin(2*math.pi*t)); maj()
    tourner(tete, x=-3+1.4*math.cos(4*math.pi*t-.7), z=-3*math.sin(2*math.pi*t), y=2.4*math.sin(2*math.pi*t)); volets(0); bouche(0)
    s = math.sin(2*math.pi*t)
    bD(WD+V3((-6, 10+5*s, 4)), -2*s); bG(WG+V3((8, 10-5*s, 4)), 3*s)
    b3(0, W3+V3((-2, 4+2*s, -12+3*abs(s))), 4*s)
    for pv, ph in ((taD, 0.), (taG, .5)): tourner(pv, x=-4-8*max(0, math.sin(2*math.pi*(t+ph+.17))))
def froid(t):
    br = onde(t); sh = onde(t, 11)*.35
    jambes(-5+.4*br, 2, sh)
    tourner(tr_, x=12+1.0*br, z=sh); maj()
    tourner(cou, x=8); tourner(tete, x=13+2*onde(t, 1, .2), y=4*onde(t, 1, .5)); volets(30+4*br); bouche(3*abs(onde(t, 9)))
    # les bras serrent le ventre chaud ; le bras haut se replie contre la cheminée
    bD(V3((-9, -41, 118+.5*br+sh)), 16); bG(V3((9, -43, 108+.5*br-sh)), -12)
    b3(24, V3((30, 30, 170+.5*br)), -55)
    tab_bouge(-1)
for o_ in [o for o in bpy.context.scene.objects if o.name.split('.')[0] == 'Verre']: bpy.data.objects.remove(o_)   # verre des cadrans : illisible à la lumière du jeu
cycle('repos', 6.0, repos)
cycle('travail', 6.0, travail)
cycle('parle', 3.4, parle)
cycle('marche', 1.3, marche, avance=.58)
cycle('froid', 6.0, froid)
exporter(dict(titre='Eulalie', espece='Ouvre a trois bras', metier='tenanciere d Aux Sept Cheminees', resume='Trois bras pour trois clients : celui du haut decroche les burettes tiedes.', fiche='docs/ville/interieurs/taverne-a-huile.md'), taille=(0, 0, 0))
