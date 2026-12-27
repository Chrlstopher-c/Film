"""Tisonne 1130, premiere chauffeuse de l'equipe 4, serie III, coulee avant le 0417. Large, basse, lourde.
Droite (x < 0) : poignet a retournement et pelle. Gauche (x > 0) : tisonnier couche sur l'avant-bras. Cotes en cm, avant vers -Y."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim, base, meca
demarrer('tisonne', 'creature', tol=.11)
# visserie allegee : des centaines de rivets et de vis a tenir dans le budget
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    a = np.linspace(0, 2*np.pi, 6, endpoint=False); B = np.array([[0, 0, r*h]]+[[q*r*math.cos(x), q*r*math.sin(x), z*r] for q, z in ((.8, h*.62), (1.02, -.4)) for x in a]); F = [(0, 1+j, 1+(j+1) % 6) for j in range(6)]+[(1+j, 7+j, 7+(j+1) % 6, 1+(j+1) % 6) for j in range(6)]; VV, FF = [], []
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [tuple(k+i*len(B) for k in f) for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if rondelle and r >= .5: tour('Rondelle', [(r*1.55, -r*.12), (r*1.45, r*.28), (r*.9, r*.3)], F, 'fer_noir', 6)
    tour('Vis', [(r*1.2, -r*.2), (r*1.15, r*1.15), (0, r*1.25)], F, mat, 4)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.2-r*.3), (r*.5, r*.6), (r, r*.7), (r*.65, r*1.4), (r*.95, r*1.7), (0, r*2.8)], repere(p, n), 'laiton', 6)
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur
rg = np.random.default_rng(1130)
FN, FO, L_, LM, BZ, AC, AP, BL = 'fer_noir', 'fonte', 'laiton', 'laiton_mat', 'bronze', 'acier', 'acier_poli', 'peinture_bleue'
mn = lambda *a: np.minimum.reduce(np.broadcast_arrays(*a)); mx = lambda *a: np.maximum.reduce(np.broadcast_arrays(*a)); ip = np.interp
def rect(a, b, ca, cb, wa, wb, r=1.):
    dx = np.abs(a-ca)-wa+r; dy = np.abs(b-cb)-wb+r; return r-np.hypot(np.maximum(dx, 0), np.maximum(dy, 0))-np.minimum(np.maximum(dx, dy), 0)

# ---------------- coques et toles
class Coque:
    def __init__(c, P, N, T, x, y, z, s): c.P, c.N, c.T, c.x, c.y, c.z, c.s = P, N, T, x, y, z, s; c.b = None
    def tole(c, nom, f, mat, **k):
        d = dict(rmat=FN if mat in (FN, FO, BL) else BZ, ep=.4, r=.22, bosse=.14, riv=(.75, 2.6, .24)); d.update(k); q_ = d.get('riv'); d['riv'] = q_ and (q_[0], q_[1]*1.2, q_[2]); o = tole(nom, c.P, c.N, c.T, f, mat, **d)
        if o is not None and len(o.data.polygons) > 1400: m = o.modifiers.new('Allege', 'DECIMATE'); m.ratio = max(.42, min(1, 1400/len(o.data.polygons)+.25)); m.use_collapse_triangulate = True
        return o
    def sur(c, o, d):
        from mathutils.bvhtree import BVHTree
        c.b = c.b or BVHTree.FromPolygons(c.P.tolist(), c.T.tolist()); h = c.b.ray_cast(V3(o), V3(d).normalized()); return (h[0], h[1]) if h[0] else (None, None)
def gaine(p, q, ax, st, nu=90, nv=48, e=2.3, passes=1):
    """coque autour de l'axe p vers q ; st : [(t, demi-largeur, avant, arriere, decalage avant)] ; ax : X local"""
    p, q = V3(p), V3(q); L = (q-p).length; F = np.array(base3(p, ax, q-p)); A = np.array(st, float)
    def fn(u, v):
        a = 2*np.pi*u; c, s = np.cos(a), np.sin(a); k = 2/e; f = lambda i: ip(v, A[:,0], A[:,i]); Y = np.sign(s)*np.abs(s)**k; Q = np.stack([f(1)*np.sign(c)*np.abs(c)**k, np.where(Y > 0, f(2), f(3))*Y+f(4), v*L], 1); return Q@F[:3,:3].T+F[:3,3]
    P, N, T = surface(fn, nu, nv, passes); l = (P-F[:3,3])@F[:3,:3]; v = l[:,2]/L; cy = l[:,1]-ip(v, A[:,0], A[:,4]); r = (ip(v, A[:,0], A[:,1])+ip(v, A[:,0], A[:,2]))/2
    return Coque(P, N, T, l[:,0], l[:,1], l[:,2], np.arctan2(l[:,0], cy)*r)
def plaque_vis(Mx, w, h, mat, ep=.8, coins=1.2, v=.34, vm=AC):
    o = plaque('Plaque', [rectangle(w, h, coins)], ep, Mx, mat, .15)
    for sx in (-1, 1):
        for sy in (-1, 1): vis(Mx@V3((sx*(w/2-1), sy*(h/2-1), ep/2)), Mx.to_3x3()@UZ, v, vm)
    return o
def goujons(Mx, pts, r=.34, mat=AC):
    for p in pts: vis(Mx@V3((p[0], p[1], p[2])), Mx.to_3x3()@UZ, r, mat)

# ================= AXES =================
bas = pivot('bassin', (0, 0, 84)); tr_ = pivot('tronc', (0, 2, 94), bas)
cou = pivot('cou', (0, -8, 146), tr_); tete = pivot('tete', (0, -10, 150), cou)
mas = pivot('masque', (0, -3, 143), tr_)
HD, KD, AD = V3((-15, 1, 78)), V3((-19, -7, 45)), V3((-20, 3, 13))
HG, KG, AG = V3((15, 1, 78)), V3((19, -7, 45)), V3((20, 3, 13))
SD, ED, WD = V3((-36, 0, 136)), V3((-46, 7, 99)), V3((-49, -13, 69))
SG, EG, WG = V3((36, 0, 136)), V3((45, 6, 101)), V3((47, -13, 74))
epD, epG = pivot('epaule_D', SD, tr_), pivot('epaule_G', SG, tr_)
coD, coG = pivot('coude_D', ED, epD), pivot('coude_G', EG, epG)
pgD = pivot('poignet_D', WD, coD)
pgG = pivot('poignet_G', WG, coG)
cuD, cuG = pivot('cuisse_D', HD, bas), pivot('cuisse_G', HG, bas); tiD, tiG = pivot('tibia_D', KD, cuD), pivot('tibia_G', KG, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)
taD, taG = pivot('tablier_D', (-14, -17, 91), bas), pivot('tablier_G', (14, -17, 91), bas)

# ================= BASSIN =================
with pris(bas):
    B = gaine((0, 1, 96), (0, 1, 70), UX, [(0, 19, 13, 13, 0), (.25, 24, 16, 16, 0), (.55, 23, 15, 15.5, 0), (.8, 16, 12, 13, 0), (1, 10, 9, 10, 0)], 110, 40, 2.8)
    zw = B.P[:, 2]
    B.tole('Culotte', mn(zw-ip(np.abs(B.P[:, 0]), [0, 7, 11, 25], [71, 73, 82, 86]), 92-zw), FN, base=.1, ep=.6, riv=(.9, 3., .34), bosse=.22, graine=4)
    B.tole('Ceinture', mn(zw-90.5, 96-zw), BZ, base=.7, ep=.6, r=.3, riv=(1., 2.5, .3), rmat=AC)
    for s, H in ((-1, HD), (1, HG)):
        tourillon(H, UX, 9.0, 15, FO, n=10)
        boite('Sommier', (H.x*.7, 1, 90), (12, 20, 6), FO, .8)
        plaque_vis(repere(H+UX*s*8.3, UX*s), 9, 9, BZ, .8, 3., .4)
    boite('Selle', (0, 3, 88), (20, 15, 9), FO, 1.5); barre('Colonne', (0, 4, 86), (0, 3.5, 102), 4., FO)
    for k in range(3): tour('Vertebre', arrondir([(0, -1.2), (6, -1.2), (7.5, -.3), (7.5, .4), (6, 1.2), (0, 1.2)], .2), repere((0, 4, 94+k*3), UZ), FO if k % 2 else AC, 28)
    # pot de burette d'huile et cle carree de 9 a la ceinture (entretien)
    for z, x, y in ((84, 27, 0),):
        barre('Crochet', (23, 0, 93), (27, 0, 91), .5, AC)
        barre('Anse_burette', (27, 0, 91), (27, 0, 87.5), .25, AC)
        tour('Burette', arrondir([(0, -7), (3, -7), (3.4, -6.4), (3.4, -1), (2.4, .4), (1, 1.4), (0, 1.4)], .3), Matrix.Translation((27, 0, 86)), 'cuivre', 20)
        conduite([(27, 0, 87), (27, -2.5, 89.5), (27.5, -7, 90.5)], .3, L_)
    barre('Chaine_cle', (-24, -2, 92), (-27.5, -3, 86), .2, AC)
    for k in range(6): tuyau('Maillon', [V3((-24-k*.62, -2-k*.18, 92-k*1.))+V3((math.cos(a)*.7, 0, math.sin(a)*.9)) for a in np.linspace(0, 6.3, 9)], .16, AC, lisse=False, n=4)
    barre('Cle_tige', (-27.8, -3, 86), (-28.2, -3, 77), .5, L_); tour('Cle_anneau', [(1.3, -.4), (2.1, -.4), (2.1, .4), (1.3, .4)], repere((-27.8, -3, 87.4), UY), L_, 14); boite('Cle_carre', (-28.2, -3, 76.2), (1.6, 1.6, 2.4), L_, .2)

# ================= THORAX =================
def torse(u, v):
    a = 2*np.pi*u; z = 98+v*52; f = lambda *k: ip(v, [0, .1, .24, .4, .56, .7, .82, .91, 1.], k); c, s = np.cos(a), np.sin(a); e = 2/2.8
    rx = f(18, 21.5, 25, 28.5, 31.5, 33, 30.5, 24, 15); ry = f(14, 16.5, 19, 20.5, 21.5, 20, 17, 13.5, 9)
    X = rx*np.sign(c)*np.abs(c)**e; Y = ry*np.sign(s)*np.abs(s)**e; yc = ip(v, [0, .5, 1], [2, -1, -5])
    return np.stack([X, Y+yc, z], 1)
P, N, T = surface(torse, 290, 150, 3); x, y, z = P.T; Th = Coque(P, N, T, x, y, z, x); av = y < ip((z-98)/52, [0, .5, 1], [2, -1, -5])
def cote(q): return np.where(av, q, -9)
baie = np.where(av, rect(x, z, -.5, 116.5, 14.5, 12.5, 4.), -9)
xs = np.where(x > 0, x, -x); ep = np.hypot(y+0, z-135); tr_bras = np.where(np.abs(x) > 24, ep-10.5, 9.)
with pris(tr_):
    barre('Colonne', (0, 4, 96), (0, 6, 146), 3.4, FO)
    # plastron de bleu de feu, deux moities depareillees, et la couture du milieu
    Th.tole('Plastron_D', mn(cote(mn(-x-.6, z-124, 144.5-z, 27+x)), tr_bras), BL, base=.35, ep=.5, riv=(1., 2.5, .3), bosse=.2, graine=3, rmat=AC)
    Th.tole('Plastron_G', mn(cote(mn(x-.6, z-122.5, 146-z, 27-x)), tr_bras), BL, base=.55, ep=.5, riv=(1., 3., .34), bosse=.3, graine=11, rmat=FN)
    Th.tole('Flanc_D', mn(-x-13, z-99, 130-z, -baie-.8, 24-y, tr_bras), FN, base=.1, ep=.5, riv=(.8, 2.6, .28), bosse=.2, graine=5)
    Th.tole('Flanc_G', mn(x-13, z-99, 128-z, -baie-.8, 24-y, tr_bras), FN, base=.2, ep=.5, riv=(.8, 2.4, .28), bosse=.26, graine=6)
    Th.tole('Ventre', mn(cote(mn(z-99, 104-z, 15-xs)), -baie-.3), FO, base=.35, ep=.5, riv=(.8, 2.4, .26))
    Th.tole('Poitrine_basse', mn(cote(mn(z-129.4, 124-z+9, 14-xs)), 0*x+9), BZ, base=.85, ep=.45, riv=(.8, 2., .26), rmat=AC)
    Th.tole('Cadre_baie', mn(baie+2.2, .1-baie), BZ, base=.95, ep=.7, r=.3, riv=(1.05, 2.6, .34), rmat=AC)
    Th.tole('Haut_epaules', mn(z-143, 148.5-z, 20-xs, 18-y), FN, base=.2, ep=.5, riv=(.8, 2.6, .26), bosse=.2)
    Th.tole('Dos_tole', mn(y-6, z-97, 146-z, 29-xs, tr_bras), FN, base=.1, ep=.5, riv=(.9, 3.2, .3), bosse=.3, graine=9)
    for s in (-1, 1): Th.tole('Cote_haut', mn(s*x-19, z-129, 147-z, tr_bras, 26-y, y+16), FN, base=.25, ep=.5, riv=(.8, 2.4, .26), bosse=.2, graine=12+s)
    # rapiecages : plaques neuves ou rouillees
    for xx, zz, w, h, m, ang in ((-20, 108, 9, 7, 'tole_rouillee', .1), (22, 116, 7, 11, 'tole', -.14), (-8, 142, 8, 4.5, FO, .05)):
        p, n = Th.sur((xx, -90, zz), UY)
        if p: plaque_vis(base3(p+n*.95, (math.cos(ang), 0, math.sin(ang)), n), w, h, m, .5, 1., .3, AC)
    # plaques : matricule et serie
    for xx, zz, li, w, h, m, o_ in ((-14, 137.5, [('SERIE III', 1.3), ('AN 51', 1.)], 10, 4.6, LM, .8), (11.5, 137.0, [('1130', 2.6)], 9, 4.2, L_, .98), (0, 101.6, [('PROPRIETE DE LA FONDERIE', .9)], 19, 2.3, LM, .8)):
        p, n = Th.sur((xx, -90, zz), UY)
        plaque_id(p+n*o_, n, li, w, h, m)
    # soupape et manometre, au cou
    p, n = Th.sur((22.5, -90, 142.5), UY); GM = repere(p+n*.9, n+V3((0, -.3, .15))); cadran(GM, 4.2, 20, 16, 11.5, animer=(.03, 2.1)); tour('Embase_mano', arrondir([(0, -1.6), (5.4, -1.4), (5.4, .5), (4.6, .7), (0, .7)], .1), GM, L_, 36); couronne_vis(GM, 5.0, 8, .24, .5, 'acier')
    graisseur(Th.sur((-30, -90, 125), UY)[0] or (-30, -10, 125), -UY, .8)
    # ===== baie avant : multiplicateur a deux cylindres, balancier et train =====
    niche_v = [(-16, 103.5), (15, 103.5), (15, 129.5), (-16, 129.5)]
    V = [V3((a, -12.0, b)) for a, b in niche_v]+[V3((a, 0.0, b)) for a, b in niche_v]; maillage('Caisson', V, [(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], FO, lisse=20.)
    for i, dx in enumerate((-9.5, -3.5)):
        c = V3((dx, -13.0, 0)); tour('Cylindre_vapeur', arrondir([(0, 105), (2.7, 105), (2.7, 106), (2.3, 106.3), (2.3, 113), (2.7, 113.3), (2.7, 114.5), (1., 114.7), (1., 115.5), (.6, 115.6)], .12), Matrix.Translation(c), LM if i else 'cuivre', 24)
        for zz in (107.3, 109.8, 112): tour('Cercle', [(2.3, -.2), (2.6, -.14), (2.6, .14), (2.3, .2)], Matrix.Translation(c+UZ*zz), L_, 24)
        t = barre('Tige_piston', c+V3((0, 0, 114.6)), c+V3((0, 0, 119.5)), .68, AP); piston(t, 2.2, 1.6, i*.5)
        conduite([(dx, -10.5, 106.5), (dx-1, -8, 104.5), (-15, -5, 105.5), (-15, 0, 114)], .7, 'cuivre')
    bal = plaque('Balancier', [[(-7, -.6), (-7, .6), (-1.6, 1.6), (1.6, 1.6), (7, .6), (7, -.6), (1.6, -1.6), (-1.6, -1.6)], cercle(0, 0, .7), cercle(-3.4, .1, .4), cercle(3.4, .1, .4)], 1., base3((-6.5, -15.2, 122), UX, -UY), AC, .1); oscillant(bal, .14, 1.6)
    barre('Axe_balancier', (-6.5, -16.3, 122), (-6.5, -9, 122), .8, AP); barre('Bras_palier', (-6.5, -10.2, 122), (-16.2, -6, 122), 1., BZ); tour('Palier', [(1.9, -1), (1.9, 1), (.9, 1.2)], repere((-6.5, -12, 122), UY), BZ, 14)
    W0 = repere((-1.5, -12.4, 126), -UY); axes, w_ = train('Mult', W0, [(.2, 14, 40, math.radians(-12)), (.2, 14, 34, math.radians(-100))], 1.3, ep=.9, pas_z=1.3)
    for a in axes: barre('Bague_axe', a.translation-UY*3.4, a.translation+UY*.4, .7, AP); barre('Palier', a.translation+UY*.2, a.translation+UY*6, 1.3, BZ)
    vol = plaque('Volant_pompe', [cercle(0, 0, 5.4), cercle(0, 0, .8)]+[[(math.cos(a)*r, math.sin(a)*r) for r, a in ((1.8, t-.3), (4.3, t-.24), (4.3, t+.24), (1.8, t+.3))] for t in np.arange(5)*1.2566], 2.0, repere((9, -12.8, 111), -UY), L_, .3); rotor(vol, 1.1)
    barre('Axe_volant', (9, -15, 111), (9, -6, 111), 1.1, AP); tour('Moyeu', arrondir([(0, -1), (1.8, -1), (1.8, 1), (.9, 1.6), (0, 1.6)], .2), repere((9, -14.6, 111), -UY), BZ, 14)
    # pompe a huile 80 bar et ses depart de flexibles
    boite('Pompe', (9, -11, 122.5), (9, 6, 8), FO, 1.); couronne_vis(repere((9, -14, 122.5), -UY), 3.4, 6, .4, 0., AC)
    conduite([(9, -12, 118.4), (9, -13.5, 115)], .9, AC); conduite([(13.5, -12, 125), (15.5, -10, 130), (17, -6, 135)], .9, FN)
    for xx in (-13, -6.5, 1, 7.5, 13):
        q = [Th.sur((xx, -90, zz), UY)[0] for zz in np.linspace(105, 128, 7)]
        if all(q): tuyau('Barreau', [a+V3((0, -.9, 0)) for a in q], .48, FN, n=6)
    lampe((-1, -13, 112), 22., (1., .5, .18), 2.6, groupe='atelier')
    boite('Lueur', (-1, -.2, 108), (20, .8, 7), 'braise', .1)

# ================= DOS : ailettes, accumulateur, batterie, cheminees =================
with pris(tr_):
    for i in range(28):
        xx = -16.2+i*1.2; z0 = 101+1.5*abs(math.sin(i*1.7)); boite('Ailette', (xx, 24.0, (z0+129)/2), (.28, 6.5, 129-z0), 'cuivre', .08)
    for zz in (103, 116, 127): boite('Rail_ailettes', (0, 21, zz), (35, 2.0, 1.6), FN, .25); [vis((s*17.6, 22.2, zz), UY, .4, BZ) for s in (-1, 1)]
    for s in (-1, 1): boite('Joue_ailettes', (s*18, 23, 114), (1.2, 5.5, 30), BZ, .3); [vis((s*18.55, 23, zz), UX*s, .36, AC) for zz in (102, 108, 114, 120, 126)]
    A = V3((-18, 25, 137)); Rz = base3(A, (0, 0, 1), UX)
    tour('Accumulateur', arrondir([(0, -.8), (4.8, -.6), (8, .6), (9.4, 2.), (9.4, 30), (8, 32), (4.8, 33.6), (0, 34)], .6), repere(A, UX), 'tole', 40)
    for h in (4, 12, 24, 29): tour('Cerclage', arrondir([(9.35, -.9), (9.8, -.8), (9.8, .8), (9.35, .9)], .1), repere(A+UX*h, UX), BZ if h % 3 else L_, 40)
    for h in (4, 29):
        for a in np.arange(10)*2*math.pi/10: vis(A+UX*h+V3((0, 9.75*math.cos(a), 9.75*math.sin(a))), V3((0, math.cos(a), math.sin(a))), .34, AC)
    for x_ in (-12, 8): boite('Selle_accu', (x_, 18, 134), (3, 12, 10), FO, .5); barre('Sangle', (x_, 17, 141), (x_, 9, 141), 1., FN)
    plaque_id(A+V3((17, 9.45, 0)), UY, [('16 BAR  8,8 L', .9), ('1130', 1.3)], 10, 4.6)
    cadran(repere(A+V3((34.6, 0, 0)), UX), 4.4, 20, 16, 9.5, animer=(.04, 1.7)); tour('Emb_accu', [(5.6, -1.4), (5.6, .3), (4.4, .5)], repere(A+V3((34.6, 0, 0)), UX), L_, 30)
    robinet((0, 25, 148.5), UX, UZ, 1.3); conduite([(-9, 25, 146.5), (-6, 25, 148.5), (5, 25, 148.5), (9, 25, 146.5)], 1.3, 'cuivre')
    # prise d'injection (bouche) et cle de barillet
    tour('Prise_vapeur', arrondir([(0, -1), (3.4, -1), (3.4, 2.5), (2.6, 3), (2.6, 5), (1.6, 5.4), (0, 5.4)], .2), repere((17, 30.5, 134), (0, 1, .1)), L_, 24); couronne_vis(repere((17, 30.5, 134), (0, 1, .1)), 2.9, 6, .32, 2.8)
    tour('Puits_cle', arrondir([(0, 0), (4, 0), (4.4, .6), (4.4, 2), (3, 2.6), (0, 2.6)], .2), repere((0, 27.6, 113), UY), FN, 26); boite('Carre_9', (0, 31.2, 113), (.9, 2.4, .9), AP, .1); barre('Arbre_barillet', (0, 21, 113), (0, 27.8, 113), 1.6, FO)
    # batterie nickel-fer
    bx = 0; boite('Caisse_batterie', (bx, 22, 92.5), (30, 9, 9), FN, .8)
    for i in range(7): tour('Borne', [(1., 0), (1., .5), (.55, .6), (.55, 1.7), (0, 1.7)], Matrix.Translation((-12+i*4, 22, 97)), 'porcelaine' if i % 2 else 'cuivre', 10)
    for x_ in (-10, 10): boite('Frette', (x_, 22, 92.5), (2, 9.8, 9.8), FO, .3); [vis((x_, 26.85, zz), UY, .45, AC) for zz in (89.5, 95.5)]
    barre('Barrette', (-12, 22, 98.6), (12, 22, 98.6), .35, 'cuivre')
    flexible([(12, 22, 99), (17, 21, 103), (19, 14, 112), (16, 8, 130)], 1., FN)
    flexible([(-12, 22, 99), (-17, 20, 101), (-20, 12, 104), (-19, 4, 112)], .9, BZ)
    # deux cheminees inegales, derriere les epaules, sur une platine
    plaque('Platine_cheminees', [rectangle(22, 12, 2)], 1.4, Matrix.Translation((-23, 17, 147)), AC, .2); goujons(Matrix.Translation((-23, 17, 147)), [(a, b, .65) for a in (-9, 0, 9) for b in (-4.4, 4.4)], .45, FN)
    barre('Equerre', (-23, 17, 146.5), (-17, 12, 136), 1.4, FO); barre('Equerre', (-32, 16, 146.5), (-27, 8, 138), 1.2, FO)
    cheminee((-27, 17, 147), 32, 4.0, 'tole', 4); cheminee((-17.5, 19, 147), 18, 2.6, 'cuivre', 3)
    for h, r_ in ((158, 4.5), (171, 4.5)): tour('Frette_ch', [(r_-.9, -.8), (r_, -.6), (r_, .6), (r_-.9, .8)], Matrix.Translation((-27, 17, h)), L_, 30)
    barre('Hauban', (-27, 17, 171), (-17.5, 19, 160), .3, AC); barre('Hauban2', (-27, 17, 166), (-13, 9, 146), .3, AC)
    cheminee((24, 17, 143), 17, 2.2, 'fonte', 2); barre('Sup_ch3', (24, 17, 143.5), (16, 6, 133), 1.3, FO)
    vapeur((-27, 17, 180.5), (0, 0, 1), .8, .12, .6, 'fumee', .9); vapeur((-17.5, 19, 166.5), (0, 0, 1), .5, .08, .9, 'vapeur', 1.6); vapeur((24, 17, 161.5), genre='vapeur', debit=.3, taille=.06, rythme=.7)
    conduite([(-27, 17, 147), (-27, 22, 140), (-22, 26, 138)], 2.0, 'cuivre'); conduite([(-17.5, 19, 147), (-13, 20, 142), (-10, 20, 137)], 1.4, 'cuivre')
    # soupape a levier sur le col
    tour('Soupape', arrondir([(0, -1), (2.0, -1), (2.0, 1.8), (1.4, 2.), (1.4, 5.4), (.8, 6), (0, 6)], .2), Matrix.Translation((11, 24, 146)), L_, 20); ressort((11, 24, 151.6), (11, 24, 156.7), 1.1, .2, 4); barre('Levier_soupape', (8, 24, 156.6), (16, 24, 156.6), .35, AC); tour('Contrepoids_s', [(0, -1.2), (1.4, -1.2), (1.4, 1.2), (0, 1.2)], repere((16, 24, 156.6), UX), BZ, 12)

# ================= EPAULES =================
def spalliere(s, nom, lames, C, pl=None):
    """lames bombees superposees : epaule lourde"""
    for k, (z0, z1, r, m, base) in enumerate(lames):
        E = gaine((C.x-s*5, C.y, C.z+1.5), (C.x+s*13, C.y, C.z-1.5), (0, 1, 0), [(0, r*.9, r*.95, r*.9, 0), (.3, r, r*1.04, r, 0), (.75, r*.92, r*.95, r*.93, 0), (1, r*.5, r*.55, r*.5, 0)], 70, 36, 2.2, 1)
        up = E.P[:, 2]-C.z
        E.tole(f'{nom}_{k}', mn(up-z0, z1-up, E.z-.5, 17.5-E.z), m, base=base, ep=.55, r=.25, riv=(.9, 2.7, .3), bosse=.22, graine=20+k+s, rmat=AC if m == BL else BZ)
for s, C, ep_, nom in ((-1, SD, epD, 'Spall_D'), (1, SG, epG, 'Spall_G')):
    with pris(ep_):
        r = 14.2 if s < 0 else 12.8
        spalliere(s, nom, [(1.5, 20, r+.6, BL if s < 0 else FN, .55), (-5.5, 3, r+.2, FN, .25), (-12, -4.5, r-.6, FO if s < 0 else 'tole_rouillee', .1)], C)
        tourillon(C, UX, 7.6, 16, FO if s > 0 else LM, n=12)
        F = repere(C+UX*s*14, UX*s); tour('Chapeau_ep', arrondir([(0, -1.6), (4.6, -1.6), (5, -1), (5, .2), (3.6, 1.2), (1.6, 1.8), (0, 2)], .25), F, L_, 32); couronne_vis(F, 4., 8, .4, .6); graisseur(C+UX*s*16.3, UX*s, .75)
        barre('Arbre_ep', C, C+UX*s*14.5, 2.2, AC)
    with pris(tr_):
        tour('Platine_ep', arrondir([(0, -2.4), (10.6, -2.4), (11.6, -1.6), (11.6, .2), (9.6, 1), (0, 1)], .3), repere(C-UX*s*9, UX*s), FO, 36); couronne_vis(repere(C-UX*s*9, UX*s), 10.2, 10, .55, .9, AC)
# ===== charnieres et bras du masque (sur l'epaule) =====
for s in (-1, 1):
    with pris(tr_):
        p = V3((s*22, -3, 143)); boite('Charniere_pied', p+V3((0, 1.5, -3.2)), (6, 7, 6.5), BZ, .8); tour('Charniere_oreilles', arrondir([(0, -3.2), (3.3, -3.2), (3.6, -2.6), (3.6, 2.6), (3.3, 3.2), (0, 3.2)], .2), repere(p, UX), FO, 24)
        for dz in (-.5, -5): vis(p+V3((s*3.1, 2.5, dz)), UX*s, .5, AC)
        graisseur(p+V3((0, 2, 3.4)), UZ, .55)

# roue de laiton de 44 dents sur chaque bras du masque, pignon de 17 pousse par le moteur : c'est elle qui rabat le masque
PIGNONS = []
for s in (-1, 1):
    Ma = repere((s*23.6, -3, 143), UX); dl = Ma.to_3x3().inverted()@V3((0, .6, .8)); ang = math.atan2(dl.y, dl.x)
    Mp, php = engrener(Ma, .4, 44, 17, ang)
    c = Mp.translation.copy(); pv = pivot(f'pignon_masque_{s}', c, tr_, UX); PIGNONS.append(pv)
    with pris(mas):
        roue('Roue_masque', .4, 44, 1.2, Ma, L_, trou=3.4, bras=5)
        couronne_vis(Ma@Matrix.Translation((0, 0, s*.7)), 4.6, 5, .5, 0., AC)
    with pris(pv):
        roue('Pignon_masque', .4, 17, 1.4, Mp@Matrix.Rotation(php, 4, 'Z'), AC, trou=1.)
        barre('Arbre_pignon', c+V3((-1.8*s, 0, 0)), c+V3((1.6*s, 0, 0)), 1.05, AP); vis(c+V3((1.6*s, 0, 0)), UX*s, .7, BZ)
    with pris(tr_):
        tour('Moteur_masque', arrondir([(0, -3), (3, -3), (3.4, -2.4), (3.4, 1.6), (2.4, 2.2), (0, 2.2)], .2), repere(c+V3((-3.6*s, 0, 0)), UX*s), FO, 24)
        barre('Pied_moteur', c+V3((-3.6*s, 0, -1)), (s*20.5, 5, 144), 1.3, FO)
        flexible([c+V3((-5.5*s, 0, 0)), c+V3((-8*s, 4, -2)), (s*14, 16, 146), (s*9, 22, 144)], .55, FN)

# ================= TETE =================
# la tete est batie puis agrandie autour du col : lisible a dix metres
TK, TC = 1.2, V3((0, -10, 143))
def gt(p): return TC+(V3(p)-TC)*TK
HC = V3((0, -12, 153))
with pris(cou):
    for k in range(4): tour('Soufflet_cou', arrondir([(3.6, -1), (7.6, -.6), (7.6, .4), (3.6, 1)], .15), repere((0, -7.5-k*.5, 141+k*2.3), V3((0, -.25, 1))), FN if k % 2 else BZ, 30)
    barre('Col', (0, -6, 139), (0, -10, 151), 4., FO)
    for s in (-1, 1): flexible([(s*7, -2, 141), (s*9, -7, 146), (s*7.5, -12, 147)], .65, FN)
with pris(tete):
    # cuve du regulateur (eau) : dome de fonte, couronne de chaleur
    tour('Crane', arrondir([(0, -8), (8.4, -8), (10.6, -5.5), (11.2, -1), (10.6, 3.5), (8.6, 7), (5, 9), (0, 10)], 1.2), Matrix.Translation(HC), FO, 44)
    tour('Couronne', arrondir([(9.6, -1.4), (11.6, -1.2), (11.8, 0), (11.6, 1.2), (9.6, 1.4)], .2), Matrix.Translation(HC+UZ*4.6), BZ, 44)
    for a in np.arange(14)*2*math.pi/14: p = HC+V3((11.6*math.cos(a), 11.6*math.sin(a), 4.6)); tour('Event_couronne', [(.55, -.2), (.55, 2.1), (.35, 2.4), (.35, 2.4)], repere(p, V3((math.cos(a)*.3, math.sin(a)*.3, 1))), 'cuivre', 8)
    for a in np.radians((-135, -45, 30, 150)): vis(HC+V3((10.6*math.cos(a), 10.6*math.sin(a), -3.5)), V3((math.cos(a), math.sin(a), 0)), .6, AC)
    tour('Bouchon_eau', arrondir([(0, 0), (2.4, 0), (2.6, .5), (2.6, 1.6), (1.6, 2), (0, 2)], .15), Matrix.Translation(HC+UZ*9.4), L_, 18); boite('Ailette_bouchon', HC+UZ*12, (4.2, .9, 1.4), L_, .3)
    vapeur(HC+V3((0, -2, 12)), genre='chaleur', debit=.4, taille=.12)
    # face : bandeau des yeux, lentilles profondes, paupieres, grille a anche
    boite('Face', (0, -21.6, 152), (15.4, 3.4, 11.4), FN, 1.4)
    plaque('Sourcil_fer', [[(-8.4, 0), (8.4, 0), (7.2, 1.9), (-7.4, 2.2)]], 4.4, base3((0, -21.4, 156.4), UX, -UY), BZ, .4)
    for s in (-1, 1):
        c = V3((s*3.7, -23.15, 153.4)); F = repere(c, -UY)
        r = 2.7 if s < 0 else 2.3
        tour('Orbite', arrondir([(r*1.45, -.6), (r*1.55, .8), (r*1.25, 1.5), (r*1.02, 1.4), (r*.98, .4)], .15), F, L_ if s < 0 else LM, 28); couronne_vis(F, r*1.28, 6, .2, 1.35)
        tour('Fond_oeil', [(r, -.3), (r*.95, .12), (0, .15)], F, 'trou', 20)
        tour('Lentille', [(r*1.02, .45), (r*.75, 1.0), (r*.4, 1.3), (0, 1.4)], F, 'verre_ambre', 24)
        tour('Iris', [(r*.5, -.1), (r*.48, .42), (0, .5)], F, 'lampe', 16)
    for i in range(6): barre('Grille_anche', (-4.4+i*1.76, -23.6, 146.9), (-4.4+i*1.76, -23.6, 149.6), .34, AP, .02)
    for zz in (146.8, 149.7): barre('Lisse_anche', (-5.3, -23.5, zz), (5.3, -23.5, zz), .45, L_)
    boite('Fond_anche', (0, -23.3, 148.2), (10.4, .5, 3.4), 'trou', .1)
    # greffes du visage : joue rapportee d'un autre bati, a gauche, et lentille felee reparee au fil, a droite
    plaque_vis(base3((5.6, -23.45, 148.6), (1, 0, .12), -UY), 4.6, 5.6, 'tole_rouillee', .5, 1.2, .25, AC)
    def sur_lentille(x_, z_): rho = math.hypot(x_+3.7, z_-153.4)/2.7; return V3((x_, -23.15-float(ip(rho, [0, .4, .75, 1.02], [1.4, 1.3, 1.0, .45]))-.05, z_))
    for trait in (((-5.6, 155.), (-4.8, 154.3), (-3.9, 153.6), (-3.1, 152.8), (-2.2, 152.0)), ((-3.9, 153.6), (-3.3, 154.1), (-2.6, 154.6))): tuyau('Felure', [sur_lentille(*q_) for q_ in trait], .11, FN, lisse=False, n=4)
    for x_, z_ in ((-4.6, 154.2), (-3.0, 152.8)): tuyau('Agrafe', [sur_lentille(x_-.35, z_-.35), sur_lentille(x_, z_)+V3((0, -.15, 0)), sur_lentille(x_+.35, z_+.35)], .16, L_, lisse=False, n=4)
    ancre('regard', gt((0, -23.8, 153.4)), -UY)
    for s in (-1, 1): tour('Joue_rotule', arrondir([(0, -1), (2.6, -1), (2.9, -.4), (2.9, .8), (1.8, 1.6), (0, 1.8)], .2), repere((s*11.2, -14, 150), (s, -.2, 0)), BZ, 20); vis((s*12.85, -14.35, 150), (s, 0, 0), .5, AC)
    plaque_id((0, -21.4, 143.9), -UY, [('1130', .9)], 5.6, 1.8, LM) if False else None
    lampe(gt((0, -26.5, 153.5)), 9., (1., .6, .2), 1.4, groupe='atelier')
# paupieres (volets)
pauG, pauD = pivot('paupiere_D', gt((-3.7, -23.9, 156.3)), tete), pivot('paupiere_G', gt((3.7, -23.9, 156.3)), tete)
for pv, s in ((pauG, -1), (pauD, 1)):
    with pris(tete):
        for d_ in (-3.6, 3.6): boite('Oreille_volet', (s*3.7+d_, -24.3, 156.5), (.9, 2.8, 1.1), BZ, .2)
    with pris(pv):
        boite('Volet_oeil', (s*3.7, -25.6, 155.4), (6.6 if s < 0 else 5.8, .7, 2.4), FN, .25); barre('Axe_volet', (s*3.7-3.6, -25.3, 156.5), (s*3.7+3.6, -25.3, 156.5), .35, AP)

maj_h = bpy.context.view_layer.update; maj_h()
SH = Matrix.Translation(TC)@Matrix.Diagonal((TK, TK, TK, 1.))@Matrix.Translation(-TC)
for o in [o for o in bpy.context.scene.objects if o.parent in (tete, pauG, pauD) and o.type in ('MESH', 'CURVE', 'FONT')]: W_ = o.matrix_world.copy(); o.matrix_world = SH@W_
maj_h()

# ================= MASQUE DE CHAUFFE =================
def oct_(w, h, c): return [(-w/2+c, -h/2), (w/2-c, -h/2), (w/2, -h/2+c), (w/2, h/2-c), (w/2-c, h/2), (-w/2+c, h/2), (-w/2, h/2-c), (-w/2, -h/2+c)]
MC = V3((0, -36, 156)); M = base3(MC, UX, -UY)       # repere local : x, y = vertical, z = vers l'avant
def fente(yy, w=11.0, h=2.3, dx=0): return [(x+dx, y_+yy) for x, y_ in rectangle(w, h, h*.45)]
with pris(mas):
    for s in (-1, 1):
        # bras de charniere
        p = V3((s*22, -3, 143)); q = V3((s*21.2, -35, 158.5))
        bielle(p, q, UX, 3.2, 2.6, 1.6, AC if s > 0 else BZ)
        boite('Patte_masque', (s*19.6, -35.6, 158), (3.6, 3, 7), BZ, .5); [vis((s*21.4, -35.6, zz), UX*s, .55, AC) for zz in (155.8, 160.4)]
    T_ = plaque('Masque_fond', [oct_(39, 31, 7.), fente(4.2, dx=-7.2), fente(4.2, dx=7.2), fente(-.4, 9, 1.6, -7.6), fente(-.4, 9, 1.6, 7.6)], 1.0, M, LM, .2)
    # couronne noircie, centre poli au chiffon
    plaque('Masque_bord', [oct_(40.6, 32.6, 7.6), oct_(36, 28, 6.)], 1.7, M@Matrix.Translation((0, 0, .1)), FN, .35)
    plaque('Masque_poli', [oct_(27, 19.5, 6.), fente(4.2, dx=-7.2), fente(4.2, dx=7.2), fente(-.4, 9, 1.6, -7.6), fente(-.4, 9, 1.6, 7.6), rectangle(5.5, 1.2, .3, 0, -6.4)], .55, M@Matrix.Translation((0, 0, .7)), L_, .15)
    for dx in (-7.2, 7.2):
        for yy, w, h in ((4.2, 11, 2.3), (-.4, 9, 1.6)):
            ddx = dx if yy > 0 else (-7.6 if dx < 0 else 7.6)
            boite('Mica', M@V3((ddx, yy, -.9)), (w+1.4, .3, h+1.2), 'verre_ambre', .05)
            plaque('Cadre_mica', [rectangle(w+1.5, h+1.4, (h+1.4)*.45), rectangle(w, h, h*.45)], .7, M@Matrix.Translation((ddx, yy, 1.05)), BZ, .2)
            for sx in (-1, 1): vis(M@V3((ddx+sx*(w/2+.35), yy, 1.45)), -UY, .3, FN)
    # nervure centrale, visiere rapportee, grille de souffle
    boite('Nervure', M@V3((0, 6, 1.2)), (2.1, 1.6, 17.5), L_, .5)
    plaque('Visiere', [[(-16, 0), (-13, 3.), (13, 3.2), (16.5, .3)]], 1.5, base3(M@V3((0, 7.4, 2.4)), UX, -UY), BL, .35)
    for x_ in np.linspace(-13, 13, 7): vis(M@V3((x_, 9., 3.12)), -UY, .36, AC)
    for i in range(7):
        xx = -9+i*3; boite('Ouie', M@V3((xx, -10.2, 1.2)), (1.2, .7, 4.6), 'trou', .3)
        boite('Lame_ouie', M@V3((xx+.8, -10.2, 1.6)), (.5, .9, 5.2), BZ, .18)
    for x_, y_ in ((-18.6, 4), (18.6, 4), (-18.6, -5), (18.6, -5), (-13.4, 13.2), (13.4, 13.2), (-13.4, -13.2), (13.4, -13.2), (0, 14.6), (0, -14.6), (-7, 14.6), (7, -14.6)):
        vis(M@V3((x_, y_, .95)), -UY, .66, AC if (x_+y_) % 2 > .5 else BZ)
    plaque_vis(M@Matrix.Translation((13.4, -7.6, .9))@Matrix.Rotation(.2, 4, 'Z'), 6.5, 5., 'tole_rouillee', .5, .8, .28)
    plaque_id(M@V3((0, -13.4, 1.2)), -UY, [('PROPRIETE DE LA FONDERIE', .9)], 22, 2.4, L_)
    # charniere du masque : axe commun, traverse
    barre('Traverse_masque', M@V3((-19.5, 10, -1.6)), M@V3((19.5, 10, -1.6)), 1.0, AC)
    # revers : 41 marques, une par hiver (8 faisceaux de 5 barres et une de plus)
    boite('Revers_crasse', M@V3((0, -1.5, -.62)), (30, .3, 17), FN, .1)
    n = 0
    for g in range(9):
        gx = -10.5+(g % 5)*5.2; gy = 2.2 if g < 5 else -6.4; k = 5 if g < 8 else 1
        for i in range(min(k, 4)):
            boite('Marque', M@V3((gx-1.3+i*.88+rg.uniform(-.1, .1), gy+rg.uniform(-.2, .2), -.9)), (.42, .3, 4.+rg.uniform(-.4, .4)), 'peinture_creme', .05); n += 1
        if k == 5: barre('Marque_barre', M@V3((gx-2., gy-1.6, -1.05)), M@V3((gx+2., gy+1.6, -1.05)), .22, 'peinture_creme', .02); n += 1
    ancre('interaction', M@V3((0, 0, 2.5)), -UY, parent=mas, action='parler')

# ================= BRAS : ossature, verins, gardes =================
def bras(s, ep_, co, S, E, W, mu, gauche):
    uD = (E-S).normalized(); fD = (W-E).normalized(); ax = uD.cross(fD).normalized()
    if ax.x*1 < 0: ax = -ax
    nA = ax.cross(uD).normalized(); nA = nA if nA.y < 0 else -nA; nF = ax.cross(fD).normalized(); nF = nF if nF.z > 0 else -nF
    with pris(ep_):
        for o in (-4.6, 4.6): longeron(S+uD*6, E, ax, 7.6, 7.0, 1.6, o*1.25, mu, 3)
        barre('Humerus', S+uD*2, E, 3.4, FO if gauche else AC, .1)
        tourillon(E, ax, 7.4, 15.5, BZ, n=10)
        HU = gaine(S+uD*9, E-uD*6, UX, [(0, 11, 11.6, 11.6, 0), (.4, 12.2, 12.8, 12.4, 0), (1, 9, 9.6, 9, 0)], 70, 40, 2.4)
        L = ((E-uD*6)-(S+uD*9)).length; h = mn(HU.z-.2, L-.2-HU.z)
        HU.tole('Brassard', mn(h, 17-np.abs(HU.s-(s*14))), FN, base=.1, ep=.55, riv=(.9, 2.6, .34), bosse=.2, graine=31+s)
        for k in (.28, .7):
            p = S+uD*9+uD*(L*k); barre('Entretoise', p, p+V3((s*8.6, 0, 0))*.95, .9, AC)
    att = E+fD*7+nF*5.5
    pp = verin(S+uD*8+nA*8.6, att, 4.6, 2.0, .42, AC, pivots=(ep_, co))
    with pris(ep_):
        flexible([S+V3((s*-2, -9, -4)), S+V3((s*2, -13, -12)), pp[0]+V3((s*1, -2.5, 2.5)), pp[0]], .7, FN)
    with pris(co):
        for o in (-4.4, 4.4): longeron(E, W-fD*3, ax, 6.8, 5.2, 1.5, o*1.15, AC if gauche else FN, 3)
        barre('Cubitus', E+fD*2, W-fD*2, 2.6, AC, .1)
        # garde-chaleur d'avant-bras : demi-coque de fer bleui sur entretoises
        L = (W-E).length
        G = gaine(E+fD*9, W-fD*4, UX, [(0, 10, 11.4, 9.8, 0), (.3, 11.2, 13, 10.6, 0), (1, 7.6, 9.2, 7.6, 0)], 70, 40, 2.3)
        lg = ((W-fD*4)-(E+fD*9)).length; h = mn(G.z-.2, lg-.2-G.z)
        front = G.P[:, 1]-(E[1]+W[1])/2
        G.tole('Garde_bleu', mn(h, -(G.P[:, 1]-(E+fD*(9))[1]-(G.z/lg)*((W-E)[1]))-1.5, 14-np.abs(G.x-s*3)), BL, base=.45, ep=.55, riv=(.9, 2.4, .3), bosse=.24, graine=41+s, rmat=AC)
        G.tole('Garde_ext', mn(h, s*G.x-4.5, 8-np.abs(G.P[:, 1]-(E+fD*9)[1]-(G.z/lg)*((W-E)[1])-3)), FN, base=.2, ep=.5, riv=(.8, 2.6, .28))
        for k in (.3, .75):
            p = E+fD*(9+lg*k); for_ = [p+V3((0, -9.8, 0)), p+V3((s*7.6, 0, 0))]
            for q in for_: barre('Appui_garde', p, q, .85, BZ)
            tour('Collier_bras', [(3.2, -1.1), (3.8, -.9), (3.8, .9), (3.2, 1.1)], repere(p, fD), L_, 20)
        verinpts = None
        tourillon(W, ax, 4.6, 11, FO, n=8)
    pq = verin(E-uD*9+nA*-7.8, E+fD*9-nF*5.5, 3.4, 1.5, .34, LM, pivots=(ep_, co))
    return uD, fD, ax, nA, nF
uDd, fDd, axD, nAd, nFd = bras(-1, epD, coD, SD, ED, WD, LM, False)
uDg, fDg, axG, nAg, nFg = bras(1, epG, coG, SG, EG, WG, FN, True)

# ================= POIGNET A RETOURNEMENT ET PELLE =================
dH = V3((-.03, -.47, -.881)).normalized()           # manche au repos
tip = 77.3
# boite de vitesse : 12/60 module 1 puis 14/56 module 2, sortie coaxiale au manche
GB = base3(WD+dH*5.5, (1, 0, 0), dH)
a1, a2 = math.radians(100), math.radians(160)
u1 = V3((math.cos(a1), math.sin(a1), 0)); u2 = V3((math.cos(a2), math.sin(a2), 0))
A0 = -(u1*3.6+u2*7.0)
m60 = A0+u1*3.6
gm = pivot('gear_12', GB@A0, coD, dH); g2 = pivot('gear_60', GB@(m60+V3((0, 0, .1))), coD, dH); roll = pivot('rouleau_pelle', WD, pgD, dH)
with pris(coD):
    plaque('Flasque_boite', [cercle(0, 0, 9.4), cercle(0, 0, 2.)], 1.0, GB@Matrix.Translation((0, 0, -1.9)), FO, .2)
    for a in np.radians((15, 75, 215, 285, 340)):
        b = V3((8.4*math.cos(a), 8.4*math.sin(a), -1.9)); barre('Entretoise_boite', GB@b, GB@(b+V3((0, 0, 4.9))), .65, AC); vis(GB@(b+V3((0, 0, 5.0))), dH, .45, BZ)
    plaque('Anneau_boite', [cercle(0, 0, 9.4), cercle(0, 0, 7.6)], .7, GB@Matrix.Translation((0, 0, 3.0)), BZ, .2)
    for q in (A0, m60): barre('Palier_boite', GB@(q+V3((0, 0, -2.4))), GB@(q+V3((0, 0, -1.4))), 1.4, BZ)
    tour('Moteur_poignet', arrondir([(0, -8.2), (2.6, -8.2), (3, -7.6), (3, -2.6), (2.2, -2.2), (0, -2.2)], .2), repere(GB@V3((A0.x, A0.y, 0)), dH), FO, 24)
    for k in (-7, -5.5, -4): tour('Ailette_moteur', [(3, -.25), (3.5, -.2), (3.5, .2), (3, .25)], repere(GB@V3((A0.x, A0.y, k)), dH), 'cuivre', 24)
    flexible([GB@V3((A0.x, A0.y, -8.2)), GB@V3((A0.x+1, A0.y+3, -12)), WD-fDd*14+nAd*4, ED+fDd*9+nAd*6], .7, BZ)
    tourillon(WD, V3((1, 0, 0)), 4., 9, AC, n=8)
    boite('Attache_flasque', GB@V3((0, 0, -3.6)), (5.5, 5.5, 3), FO, .6)
    barre('Lien_boite', WD, GB@V3((0, 0, -3.2)), 2.6, AC)
with pris(gm):
    roue('Poignet_12', .1, 12, .8, GB@Matrix.Translation(A0), AC, trou=.2)
    barre('Arbre_12', GB@(A0+V3((0, 0, -2.4))), GB@(A0+V3((0, 0, 1.1))), .35, AP)
    vis(GB@(A0+V3((0, 0, 1.1))), dH, .35, BZ)
B1, ph1 = engrener(GB@Matrix.Translation(A0), .1, 12, 60, a1)
with pris(g2):
    roue('Poignet_60', .1, 60, .8, B1@Matrix.Rotation(ph1, 4, 'Z'), LM, trou=.6, bras=5)
    roue('Poignet_14', .2, 14, 1.0, B1@Matrix.Translation((0, 0, 1.4))@Matrix.Rotation(ph1, 4, 'Z'), AC, trou=.4)
    barre('Arbre_60', B1@V3((0, 0, -1.7)), B1@V3((0, 0, 3.0)), .5, AP); vis(B1@V3((0, 0, 3.0)), dH, .45, AC)
B2, ph2 = engrener(B1@Matrix.Translation((0, 0, 1.4)), .2, 14, 56, a2, ph1)
with pris(roll):
    roue('Poignet_56', .2, 56, 1.0, B2@Matrix.Rotation(ph2, 4, 'Z'), L_, trou=1.6, bras=6)
    tour('Moyeu_sortie', arrondir([(0, -.6), (2.4, -.6), (2.6, .2), (2.6, 1.2), (1.8, 1.4), (1.8, 6), (0, 6)], .2), GB@Matrix.Translation((0, 0, 1.4)), BZ, 24)
    couronne_vis(GB@Matrix.Translation((0, 0, 2.6)), 2., 6, .3, .2, AC)
    # manche de la pelle, broche de verrouillage, virole
    H0 = WD+dH*9; barre('Manche', H0, WD+dH*(tip-31), 1.6, FO, .1)
    tour('Douille_pelle', arrondir([(1.6, -1), (2.7, -.6), (2.7, 4), (2., 5), (1.6, 5)], .2), repere(WD+dH*11, dH), BZ, 20)
    barre('Broche', WD+dH*13.5+V3((-3.6, 0, 0)), WD+dH*13.5+V3((3.6, 0, 0)), .55, AP); tour('Anneau_broche', [(.8, -.3), (1.4, -.3), (1.4, .3), (.8, .3)], repere(WD+dH*13.5+V3((-4.4, 0, 0)), UY), L_, 12)
    for k in (.0, 1.6, 3.2): tour('Poignee_toile', [(1.6, 0), (2.05, .2), (2.05, 1.), (1.6, 1.2)], repere(WD+dH*(24+k), dH), 'toile', 14)
    tour('Col_pelle', arrondir([(1.6, -4), (2.1, -3), (2.8, 1), (1.4, 3)], .2), repere(WD+dH*(tip-31), dH), AC, 18)
    # la pelle : fond bombe, flancs releves, arete polie
    Fp = base3(WD+dH*(tip-30), (1, 0, 0), dH); U_ = Fp.to_3x3()@UX; Vd = dH; Nn = U_.cross(Vd).normalized(); Nn = Nn if Nn.z > 0 else -Nn
    P0 = WD+dH*(tip-30)
    def pel(a, b, h=0.): return P0+Vd*b+U_*a+Nn*h
    nx, ny = 12, 10; V = []; F = []
    for j in range(ny+1):
        b = j/ny*30; w = 9+6.5*min(1, b/16)
        for i in range(nx+1):
            a = (i/nx-.5)*2*w; h = max(0, abs(a)-(w-5.5))*1.15+max(0, 10-b)*.62*max(0, 1-(abs(a)/w)**3)
            V.append(pel(a, b, h*(1 if b < 24 else 1-(b-24)/7)))
    off = len(V); V += [v-Nn*.55 for v in V]
    for j in range(ny):
        for i in range(nx):
            q = [j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i]; F.append(tuple(q)); F.append(tuple(k+off for k in q[::-1]))
    bord = [i for i in range(nx+1)]+[j*(nx+1)+nx for j in range(1, ny+1)]+[ny*(nx+1)+i for i in range(nx-1, -1, -1)]+[j*(nx+1) for j in range(ny-1, 0, -1)]
    for a, b in zip(bord, bord[1:]+bord[:1]): F.append((a, b, b+off, a+off))
    maillage('Pelle', V, F, AC, lisse=40.)
    tuyau('Arete_pelle', [V[ny*(nx+1)+i]-Nn*.2 for i in range(nx+1)], .42, AP, lisse=False, n=6)
    for s_ in (-1, 1): tuyau('Rebord', [V[j*(nx+1)+(0 if s_ < 0 else nx)] for j in range(ny+1)], .5, FN, lisse=False, n=6)
    tuyau('Dossier_pelle', [V[i] for i in range(nx+1)], .6, FN, lisse=False, n=6)
    for a in (-4.5, 0, 4.5): vis(pel(a, 3.4, max(0, abs(a)-6.0)+3.6*.45*max(0, 1-abs(a)/9.9)), Nn, .45, BZ)
    for a in (-6., 6.): tuyau('Nervure_pelle', [pel(a*(1+.25*b/22), b, max(0, abs(a*(1+.25*b/22))-(9+6.5*min(1, b/16)-5.5))*1.15+max(0, 10-b)*.62*max(0, 1-(abs(a)/11)**3)+.1) for b in (5, 9, 13, 18, 23)], .55, FO, n=6)
    rivets([pel(a, 24.5, .05) for a in np.linspace(-11, 11, 8)], [Nn]*8, .6, AC)
    plaque('Levre_pelle', [[(-15.3, -1.6), (15.3, -1.6), (13.5, 1.4), (-13.5, 1.4)]], .8, base3(pel(0, 29, .1), U_, Nn), AP, .2)
    plaque('Couvre_joint', [capsule(12, 1.8, 1.0)], .5, base3(pel(0, -1, 2.3), Vd, Nn), FO, .15)
    ancre('main', WD+dH*24, -UY, parent=roll, cote='droite')

# ================= MAIN GAUCHE : trois doigts et pouce =================
hG = (WG-EG).normalized(); hz = V3((0, -.15, -1)).normalized()
with pris(pgG):
    tourillon(WG, axG, 3.8, 9, BZ, n=6)
    PM = WG+hG*4.5
    boite('Paume', PM, (8.6, 6.5, 8.4), FO, 1.4); boite('Dos_main', PM+V3((3.8, -.4, 0)), (1.6, 7.4, 9.2), LM, .5); [vis(PM+V3((4.55, dy, dz)), UX, .42, AC) for dy in (-2.6, 2.6) for dz in (-3, 3)]
    PF = PM+V3((0, -1., -4.6))
    for i, dx in enumerate((-2.9, 0, 2.9)):
        p0 = PF+V3((dx, -.8, 0)); p1 = p0+V3((0, -2.2, -5.2)); p2 = p1+V3((0, 2.2, -4.4)); p3 = p2+V3((0, 2.6, -1.6))
        for a, b, r in ((p0, p1, 1.45), (p1, p2, 1.25)): barre('Phalange', a, b, r*.8, AC, .15); tourillon(a, UX, r*1.05, 2.4, BZ, n=6, gr=False); barre('Cable_doigt', a+V3((0, -r, 0)), b+V3((0, -r, 0)), .2, FN)
        barre('Bout', p2, p3, 1.0, AP, .2); tourillon(p2, UX, 1.2, 2.2, FN, n=4, gr=False)
    t0 = PM+V3((-4.4, -1.6, -1.2)); t1 = t0+V3((-1.2, -3.4, -3.8)); t2 = t1+V3((.6, -.4, -4)); barre('Pouce', t0, t1, 1.2, AC); barre('Pouce2', t1, t2, 1.0, AP); tourillon(t0, UY, 1.7, 3, BZ, n=6, gr=False); tourillon(t1, UY, 1.35, 2.4, BZ, n=6, gr=False)
    ancre('main', PF+V3((0, 0, -3)), -UY, parent=pgG, cote='gauche')

# ================= TISONNIER D'AVANT-BRAS (gauche) =================
fd = (WG-EG).normalized(); off = V3((8.4, -5.5, 1.5))
with pris(coG):
    T0 = EG-fd*26+off; T1 = WG+fd*19+off
    barre('Tisonnier', T0, T1, 1.0, AC, .05)
    barre('Tisonnier_bleui', WG+fd*2+off, T1, 1.08, BL)
    tour('Pommeau', arrondir([(0, -1.6), (1.8, -1.2), (2.0, 0), (1.3, 1.4), (1.0, 1.8)], .2), repere(T0, fd), L_, 16)
    perp = V3((0, -1, 0)); perp = (perp-fd*perp.dot(fd)).normalized()
    tuyau('Crochet', [T1-fd*1, T1+fd*1.5+perp*2, T1+fd*.8+perp*6, T1-fd*2.2+perp*9], .95, AC, lisse=True, n=8, rayons=[1, 1, .8, .35])
    for t in (13, 33):
        c = EG+fd*t+off; tour('Collier_tison', [(1.05, -1.6), (2.3, -1.3), (2.3, 1.3), (1.05, 1.6)], repere(c, fd), BZ, 18)
        q = c-off*.55; barre('Tenon', c, q, .9, FO); vis(c+V3((2.4, 0, 0)), UX, .46, AC)

# ================= JAMBES =================
def jambe(s, H, K, A, cu, ti, pi_, gauche):
    tu = (K-H).normalized(); su = (A-K).normalized()
    with pris(cu):
        for o in (-6.4, 6.4): longeron(H, K, UX, 8.4, 7.2, 1.7, o, FN if gauche else FO, 3)
        barre('Femur', H, K, 3.4, AC, .2); tourillon(K, UX, 7.4, 16.5, BZ if gauche else LM, n=12)
        C = gaine(H+tu*6, K-tu*4, UX, [(0, 11, 12, 11, 0), (.35, 11.4, 12.4, 11.4, 0), (1, 8.8, 9.8, 9, 0)], 80, 40, 2.5)
        L = ((K-tu*4)-(H+tu*6)).length; h = mn(C.z-.2, L-.2-C.z)
        C.tole('Cuisse_avant', mn(h, 13.5-np.abs(C.s)), FN, base=.3, ep=.55, riv=(1., 2.8, .32), bosse=.22, graine=51+s, rmat=AC if not gauche else BZ)
        C.tole('Cuisse_cote', mn(h-1, 8-np.abs(C.s-s*24)), FN, base=.1, ep=.5, riv=(.8, 2.6, .26))
        C.tole('Cuisse_arriere', mn(h-3, np.abs(C.s)-34), FO, base=.2, ep=.5, riv=(.8, 2.6, .26))
        for k in (.3, .72): p = H+tu*6+tu*(L*k); barre('Entretoise_c', p, p+V3((0, -11.5, 0)), 1., AC); barre('Entretoise_c2', p, p+V3((s*10.5, 0, 0)), 1., AC)
    verin(H+V3((s*.5, 9.6, 2)), K+su*10+V3((0, 8, 0)), 4.4, 2.0, .38, AC, pivots=(cu, ti))
    with pris(ti):
        for o in (-5.6, 5.6): longeron(K, A, UX, 6.6, 5.2, 1.6, o, AC if gauche else FN, 3)
        barre('Tibia', K, A, 3.0, FO, .2); tourillon(A, UX, 5.6, 13.6, FO, n=8)
        S_ = gaine(K+su*6, A-su*4, UX, [(0, 9.6, 11, 9, 0), (.4, 9.2, 11.2, 9, 0), (1, 7.0, 8.4, 7.4, 0)], 80, 40, 2.5)
        L = ((A-su*4)-(K+su*6)).length; h = mn(S_.z-.2, L-.2-S_.z)
        S_.tole('Greve', mn(h, 14-np.abs(S_.s)), FN if gauche else FO, base=.3, ep=.55, riv=(1., 2.6, .3), bosse=.24, graine=61+s, rmat=AC)
        S_.tole('Mollet', mn(h-2, np.abs(S_.s)-27), FN if gauche else 'tole', base=.1, ep=.5, riv=(.8, 2.8, .26))
        for k in (.3, .75): p = K+su*6+su*(L*k); barre('Entretoise_t', p, p+V3((0, -9.6, 0)), 1., AC)
        tour('Genouillere', arrondir([(0, -2.2), (5.4, -2.0), (6.4, -.4), (5.8, 1.4), (3, 2.8), (0, 3.2)], .4), repere(K+V3((0, -9.4, -.4)), -UY), AC if not gauche else BZ, 32); couronne_vis(repere(K+V3((0, -10.2, -.4)), -UY), 4.4, 8, .42, 1.2, AC)
        barre('Bras_genou', K, K+V3((0, -8.4, 0)), 1.5, AC)
    with pris(pi_):
        x0 = A.x
        sole = [(-9.4, -20), (-7, -23.6), (7, -23.6), (9.4, -20), (9.6, 9), (7.4, 12.6), (-7.4, 12.6), (-9.6, 9)]
        plaque('Semelle', [sole], 3.0, Matrix.Translation((x0, 0, 1.5)), FN, .5)
        plaque('Semelle_bord', [[(a*1.03, b*1.01-.1) for a, b in sole], [(a*.82, b*.86-.8) for a, b in sole]], 1.0, Matrix.Translation((x0, 0, 3.2)), BZ, .25)
        for a, b in sole: vis((x0+a*.9, b*.9, 3.8), UZ, .55, AC)
        for b in (-14, -7, 0, 6):
            for a in (-9.6, 9.6): vis((x0+a, b, 1.6), V3((1 if a > 0 else -1, 0, 0)), .42, BZ)
        tour('Coque_bout', arrondir([(0, 0), (8.4, 0), (8.2, 3), (6.4, 5.4), (3.6, 6.6), (0, 7)], .5), base3((x0, -13.6, 3.), UX, UZ)@Matrix.Diagonal((1., 1.14, 1., 1.)), FN if s < 0 else FO, 36)
        boite('Coque_cou_pied', (x0, -3.4, 7.2), (13, 12, 6.4), FN, 2.)
        for o in (-6.2, 6.2): plaque('Chape_pied', [[(-7, 0), (7, 0), (3.6, 13), (-3.6, 13)], cercle(0, 9.4, 1.2)], 1.6, base3((x0+o, 2.6, 3.6), UY, UX), FO, .3)
        boite('Talon', (x0, 8.4, 5.4), (11, 7, 6), FO, 1.2); rivets_ligne((x0-5, 11.9, 5.4), (x0+5, 11.9, 5.4), UY, 2.4, .4, BZ)
        barre('Orteil_axe', (x0-7, -9, 6.4), (x0+7, -9, 6.4), .9, AC)
jambe(-1, HD, KD, AD, cuD, tiD, piD, False); jambe(1, HG, KG, AG, cuG, tiG, piG, True)

# ================= TABLIER ET LAME =================
def tpos(x, z, d=0.):
    """toile courbe devant les cuisses : y en fonction de x et z"""
    y = ip(z, [26, 44, 62, 80, 92], [-23.5, -23, -22, -20.5, -19])+(abs(x)/30)**2*9.5
    y += (math.sin(x*.55+.6)*1.5+math.sin(x*1.21+z*.09)*.55)*min(1, max(0, 92-z)/22)
    return V3((x, y-d, z))
def pan_toile(nom, x0, x1, z0, z1, d=0., ep=.45, mat='bitume', nx=16, nz=18, bord=None, gueule=None):
    V = []
    for j in range(nz+1):
        z = z0+(z1-z0)*j/nz
        for i in range(nx+1):
            xx = x0+(x1-x0)*i/nx; zz = z+(gueule(xx)*(1-j/nz) if gueule else 0); V.append(tpos(xx, zz, d))
    off_ = len(V); V += [v+V3((0, ep, 0)) for v in V]; F = []
    for j in range(nz):
        for i in range(nx):
            q = [j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i]; F.append(tuple(q)); F.append(tuple(k+off_ for k in q[::-1]))
    B_ = [i for i in range(nx+1)]+[j*(nx+1)+nx for j in range(1, nz+1)]+[nz*(nx+1)+i for i in range(nx-1, -1, -1)]+[j*(nx+1) for j in range(nz-1, 0, -1)]
    for a, b in zip(B_, B_[1:]+B_[:1]): F.append((a, a+off_, b+off_, b))
    o = maillage(nom, V, F, mat, lisse=60.)
    if bord: tuyau('Ourlet', [V[k] for k in B_]+[V[B_[0]]], .5, bord, lisse=False, n=5)
    return V
def anneau(c, r, rt, mat, n=(1, 0, 0), k=8, m=4):
    F = repere(c, n); tuyau('Anneau', [F@V3((r*math.cos(a), r*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, k+1)], rt, mat, lisse=False, n=m, bouts=False)
for s, pv, x0, x1, zb in ((-1, taD, -21.5, -.6, 56), (1, taG, .6, 23, 49)):
    with pris(pv):
        gu = (lambda xx: 12*max(0, (-xx-13)/9)**1.3) if s < 0 else (lambda xx: rg.uniform(-.3, .3))
        pan_toile('Tablier', x0, x1, zb, 91, ep=.6, bord=FN, gueule=gu, nx=18, nz=22)
        for zz, m_ in ((zb+3.2, FN), (87.5, BZ)):
            pan_toile('Bande', x0+.2, x1-.2, zz-1.3, zz+1.3, d=.35, ep=.5, mat=m_, nx=14, nz=1, gueule=gu if zz < 70 else None)
        for i in range(int((x1-x0)/3.2)+1): p_ = tpos(x0+.8+i*3.2, 87.5, .4); vis(p_, -UY, .45, BZ)
        # mailles de cotte : rangs d'anneaux alternes sous la toile
        for row in range(9):
            zz = zb-.4-row*1.45
            for i in range(int((x1-x0)/2.0)+1):
                xx = x0+i*2.0+(1.0 if row % 2 else 0)
                if xx > x1-.9: continue
                zz_ = zz+gu(xx) if s < 0 else zz
                p = tpos(xx, zz_, -.05); anneau(p, 1.28, .27, 'mailles', (0, -1, .25 if (row % 2) else -.25), 8, 3)
        for row in range(6):
            zz = zb+1.2+row*1.9
            if s > 0 and row < 3:
                for i in range(5):
                    xx = x0+11+i*2.1+(1 if row % 2 else 0); anneau(tpos(xx, zz, .3), 1.2, .24, 'mailles', (0, -1, .2), 8, 3)
        # crochets et oeillets
        for k in range(3):
            xx = x0+(x1-x0)*(k+.5)/3; p = tpos(xx, 90, .5)
            anneau(p+V3((0, .5, -.4)), 1.3, .35, BZ, (0, -1, 0), 10, 5)
            tuyau('Crochet_tabl', [p+V3((0, -.6, -.2)), p+V3((0, -1.1, 1.8)), p+V3((0, -.3, 3.6)), p+V3((0, 6.4+max(0, abs(xx)-15)*.8, 3.6))], .5, AC, n=6)
        # pieces cousues au fil de fer, brulures rondes
        patches = ([(-13, 74, 9, 9, FN), (-6, 63, 7, 6, 'tole_rouillee'), (-15, 66, 5.5, 8, 'toile')] if s < 0 else [(12, 68, 11, 8, 'tole'), (16, 57, 6, 6, 'toile'), (7, 80, 6, 5, FN)])
        for cx, cz, w, h, m in patches:
            pan_toile('Piece', cx-w/2, cx+w/2, cz-h/2, cz+h/2, d=.2, ep=.35, mat=m, nx=5, nz=5)
            for i in range(int(w/1.8)+1):
                for zz_, dz_ in ((cz-h/2, 1), (cz+h/2, -1)):
                    xx = cx-w/2+i*1.8; a = tpos(xx, zz_-dz_*.9, .12); b = tpos(xx+.7, zz_+dz_*1.1, .28); barre('Fil', a, b, .17, AC, .02)
            for i in range(int(h/1.8)+1):
                for xx_, d_ in ((cx-w/2, 1), (cx+w/2, -1)): barre('Fil', tpos(xx_-d_*.9, cz-h/2+i*1.8, .12), tpos(xx_+d_*1.1, cz-h/2+i*1.8+.6, .28), .17, AC, .02)
        for _ in range(9):
            xx = rg.uniform(x0+3, x1-3); zz = rg.uniform(zb+4, 82); r = rg.uniform(.5, 1.4); n_ = V3((0, -1, 0))
            tour('Brulure', [(r, 0), (r*.5, .15), (0, .15)], repere(tpos(xx, zz, .02), n_), 'trou', 10); anneau(tpos(xx, zz, .1), r*1.05, .2, 'cendre', (0, -1, 0), 10, 3)
# lame de poincon glissee sous le tablier, au flanc droit : fourreau de fer, poignee de bronze poinconnee
with pris(bas):
    q0, q1 = V3((-27.6, -12.5, 66)), V3((-31.6, -13.5, 36)); d_ = (q1-q0).normalized()
    plaque('Fourreau', [[(-2.6, -15.5), (2.6, -15.5), (.8, -20.5), (-.8, -20.5)], ], 1.4, base3(q0-d_*(-15), UX, -UY)@Matrix.Rotation(0, 4, 'Z'), FN, .3) if False else None
    barre('Fourreau', q0, q1, 1.9, FN, .2); tour('Bout_fourreau', arrondir([(1.9, -.4), (2.1, .2), (.3, 2.6), (0, 2.6)], .2), repere(q1, d_), BZ, 12)
    for t in (4, 17): tour('Bague_fourreau', [(1.7, -.6), (2.3, -.4), (2.3, .4), (1.7, .6)], repere(q0+d_*t, d_), BZ, 14)
    barre('Garde', q0-d_*.4+V3((-3.4, 0, -.4)), q0-d_*.4+V3((3.4, 0, .4)), .8, BZ)
    barre('Poignee_lame', q0, q0-d_*10, 1.25, AC, .2)
    for k in range(5): tour('Fil_poignee', [(1.1, -.45), (1.55, -.2), (1.55, .2), (1.1, .45)], repere(q0-d_*(2+k*1.6), d_), 'cuivre', 12)
    tour('Pommeau_poincon', arrondir([(0, -1.2), (1.9, -1), (2.0, .6), (1.4, 1.4), (0, 1.4)], .2), repere(q0-d_*11, -d_), L_, 16)
    barre('Attache_lame', q0+d_*4, V3((-23.4, -3, 86)), .55, FN); anneau((-23.4, -3, 86), 1.3, .35, BZ, (1, 0, 0), 10, 5)

# ================= FLEXIBLES ET CONDUITES PRINCIPALES =================
with pris(tr_):
    conduite([(0, 5, 114), (-15, 1, 114), (-23, 2, 116), (-28, 6, 122), (-22, 14, 128), (-18, 22, 130)], 1.6, 'cuivre')
    conduite([(17, -6, 135), (24, -12, 138), (29, -8, 135), (32, -4, 134)], 1.0, FN)
    flexible([(-16, -13, 100), (-24, -10, 98), (-25, -2, 96), (-22, 4, 92)], 1.0, FN)
    for p in ((-28, 6, 122), (-23, 2, 116)): bride(p, (1, -.5, -.5), 1.55, BZ, 6)
with pris(bas):
    for s in (-1, 1): flexible([(s*9, 14, 90), (s*17, 15, 84), (s*20, 13, 76), (s*19, 10, 68)], .9, FN)
    tour('Purge', arrondir([(0, -2.6), (2.0, -2.4), (2.4, 0), (1.4, 1.4), (0, 1.4)], .2), Matrix.Translation((11, -14.5, 75)), 'cuivre', 16); barre('Bec_purge', (11, -15.5, 74), (11, -18.6, 72), .5, L_); volant((11, -17.4, 76), -UY, 1.6, 'peinture_rouge', 4); barre('Tige_purge', (11, -14.5, 76), (11, -17.4, 76), .35, AP)
    barre('Arrivee_purge', (11, -12, 82), (11, -14.5, 75.4), .7, 'cuivre')
    vapeur((11, -19, 72), (0, -.4, -1), .25, .03, .4, 'goutte', .6)
ancre('prise_vapeur', (17, 36.5, 134.4), (0, 1, 0), parent=tr_)
ancre('prise_courant', (0, 27.4, 92), (0, 1, 0), parent=tr_)
ancre('interaction', (0, 33, 113), (0, 1, 0), parent=tr_, action='remonter')

# ================= FUSION =================
# les petites pieces fixes d'un meme pivot et d'une meme matiere ne font plus qu'un objet : la construction reste dans le temps de l'atelier
def fusion():
    from base import ENGRENAGES as EG_
    garde = {q['o'].name for q in EG_}; maj_ = bpy.context.view_layer.update; maj_(); dg = bpy.context.evaluated_depsgraph_get(); G = {}
    for o in list(bpy.context.scene.objects):
        if o.type not in ('MESH', 'CURVE', 'FONT') or o.name in garde or o.constraints or o.name.startswith('Graduation') or 'col' in o or o.children: continue
        G.setdefault((o.parent.name if o.parent else '', o.get('lisse', 50.)), []).append(o)
    for (par, lis), L in G.items():
        M = {}
        for o in L:
            e = o.evaluated_get(dg); me = e.to_mesh()
            if len(me.polygons):
                mat = me.materials[0] if len(me.materials) else o.data.materials[0]; mat = mat.get('jeu', mat.name)
                v = np.empty(len(me.vertices)*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); W = np.array(o.matrix_world); v = v@W[:3, :3].T+W[:3, 3]
                li = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', li); ns = np.empty(len(me.polygons), 'i4'); me.polygons.foreach_get('loop_total', ns)
                F = np.split(li, np.cumsum(ns)[:-1])
                if np.linalg.det(W[:3, :3]) < 0: F = [f[::-1] for f in F]
                q = M.setdefault(mat, [[], [], 0, o.name.split('.')[0]]); q[0].append(v); q[1] += [(f+q[2]).tolist() for f in F]; q[2] += len(v)
            e.to_mesh_clear()
        pv = bpy.data.objects.get(par) if par else None
        for mat, (V_, F_, n_, nom) in M.items():
            o = maillage('Lot_'+mat, np.concatenate(V_), F_, mat, lisse=lis); maj_(); attacher(o, pv)
        for o in L: bpy.data.objects.remove(o)
fusion()

# ================= CYCLES =================
rep = anim._repos_monde
def mw(pv, p): return pv.matrix_world@rep(pv).inverted()@V3(p)
def maj(): bpy.context.view_layer.update()
def jambes(dz=0., dy=0., dx=0.):
    placer(bas, dx=dx, dy=dy, dz=dz); maj()
    for H, K, A, cu, ti, pi_ in ((HD, KD, AD, cuD, tiD, piD), (HG, KG, AG, cuG, tiG, piG)):
        H1 = H+V3((dx, dy, dz)); K1 = cinematique2(H1, A, (K-H).length, (A-K).length, (0, -1, 0)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A); pi_.matrix_world = rep(pi_); maj()
def bras_vers(S0, E0, W0, ep_, co, W1, pli):
    maj(); S1 = mw(tr_, S0); E1 = cinematique2(S1, W1, (E0-S0).length, (W0-E0).length, pli); d = (V3(W1)-E1).normalized(); W2 = E1+d*(W0-E0).length
    orienter(ep_, S0, E0, S1, E1); orienter(co, E0, W0, E1, W2); return E1, W2
def pelle(W1, d, roulis=0.):
    E1, W2 = bras_vers(SD, ED, WD, epD, coD, W1, (-.6, .9, .1)); maj()
    orienter(pgD, WD, WD+dH, W2, W2+V3(d).normalized()); maj(); tourner(roll, z=roulis); tourner(g2, z=-4*roulis); tourner(gm, z=20*roulis)
    return W2
def gauche(W1, d=None):
    E1, W2 = bras_vers(SG, EG, WG, epG, coG, W1, (.6, .9, -.2)); maj()
    if d is None: pgG.matrix_local = Matrix([list(r) for r in pgG['repos']])
    else: orienter(pgG, WG, WG+hG, W2, W2+V3(d).normalized())
    maj()
PFg = WG+hG*4.5+V3((0, -1., -4.6)); GRIP = PFg+V3((0, -.9, -4.8))
def empoigne(pt, d, u, wg):
    """la main gauche ferme ses doigts autour du manche au point pt, direction d ; u de 0 (bras libre) a 1"""
    if u <= 0: gauche(V3(wg)); return
    h = V3(d).normalized(); h = h if h.x > 0 else -h
    E1, _ = bras_vers(SG, EG, WG, epG, coG, V3(pt), (.6, .9, -.2))
    n = V3(pt)-E1; n = (n-h*n.dot(h)).normalized(); zc = -n; yc = zc.cross(h).normalized()
    R = Matrix(((h.x, yc.x, zc.x), (h.y, yc.y, zc.y), (h.z, yc.z, zc.z))).to_4x4()
    W2 = V3(pt)-R.to_3x3()@(GRIP-WG)
    gauche(V3(wg).lerp(W2, u))
    W3 = mw(coG, WG)
    Ml = pgG.matrix_world.copy(); q = Ml.to_quaternion().slerp((R@rep(pgG)).to_quaternion(), u)
    pgG.matrix_world = Matrix.Translation(W3)@q.to_matrix().to_4x4(); maj()
def lerp_cles(cles, t):
    """cles : [(t, valeur...)] ; interpolation lissee"""
    i = 0
    while i < len(cles)-2 and t >= cles[i+1][0]: i += 1
    a, b = cles[i], cles[i+1]; u = min(1, max(0, (t-a[0])/(b[0]-a[0]))); u = u*u*(3-2*u)
    return [np.array(x, float)+(np.array(y, float)-np.array(x, float))*u for x, y in zip(a[1:], b[1:])]
def volets(a): tourner(pauG, x=-a); tourner(pauD, x=-a*.85)
MREP = -40.          # masque releve au repos, en visiere (angle autour de l'axe d'epaule)
def mq(a):
    tourner(mas, x=a)
    for pv in PIGNONS: tourner(pv, z=-a*44/17)
def repos(t):
    br = onde(t); ec = max(0, math.sin(math.pi*min(1, max(0, (t-.28)/.42))))  # ecoute la grille
    jambes(-.7*(.5-.5*math.cos(2*math.pi*t))-1.4*ec, -1.0*ec, -1.6*ec)
    tourner(tr_, x=1.2*br+6*ec, y=-2.5*ec, z=-3*ec); maj()
    tourner(cou, x=4*ec, z=10*ec); tourner(tete, y=16*ec, x=3*ec, z=onde(t, 1, .25)*3*(1-ec))
    mq(MREP+1.5*onde(t, 2)+(-4*ec)); volets(8+ec*30+(60 if .82 < t < .86 else 0))
    pelle(WD+V3((0, -1*ec, 2.2+.8*br+1.5*ec)), dH+V3((0, 0, 0)), 0)
    gauche(WG+V3((0, -2*ec, 1.0*br)))
def marche(t):
    b = (0, 0, -2.2+1.5*abs(math.cos(2*math.pi*t+.6))); dx = 3.4*math.sin(2*math.pi*(t+.06))
    b = (dx, 0, b[2])
    placer(bas, dx=b[0], dz=b[2]); maj()
    for H, K, A, cu, ti, pi_, ph in ((HD, KD, AD, cuD, tiD, piD, 0.), (HG, KG, AG, cuG, tiG, piG, .5)):
        patte(cu, ti, pi_, H, K, A, t+ph, 40, 8, .62, (0, -1, 0), bassin=b)
        # la semelle est longue : au deroule du pied, on la remonte de ce qui passerait sous le sol
        T_ = pi_.matrix_world@rep(pi_).inverted(); bas_ = min((T_@V3((A.x+dx_, y_, 0))).z for dx_ in (-9.6, 9.6) for y_ in (-23.6, 12.6))
        if bas_ < 0: pi_.matrix_world = Matrix.Translation((0, 0, -bas_))@pi_.matrix_world; maj()
    tourner(tr_, x=5+1.2*math.cos(4*math.pi*t), y=-4.5*math.sin(2*math.pi*t), z=6*math.sin(2*math.pi*t)); maj()
    mq(MREP+3*math.cos(4*math.pi*t-.8)); tourner(tete, x=-3, z=-2*math.sin(2*math.pi*t)); volets(10)
    s = math.sin(2*math.pi*t)
    pelle(WD+V3((-1, 9*s, 10+3.0*abs(s))), dH+V3((-.03, -.08+.08*s, 0)), 0)
    gauche(WG+V3((1, -15*s, 1.5+5*abs(s))))
    # le tablier retarde d'un tiers de pas, et ne traverse pas la jambe avant
    for pv, ph in ((taD, 0.), (taG, .5)): tourner(pv, x=-6-9*max(0, math.sin(2*math.pi*(t+ph-.33+.5)))-2*math.sin(4*math.pi*t))
cles_tr = [(0, (2, 0, 0, 0, 0, 0, MREP, 3, 0, 0, 0)),
           (.12, (10, -6, -5, 0, -2, 0, 6, 8, 0, 14, 0)),
           (.28, (34, -24, -14, 2, -6, -3, 0, 6, 3, 30, 0)),
           (.40, (32, -20, -13, 2, -5, -3, 0, 8, 4, 20, 0)),
           (.54, (6, -34, -4, -6, 3, 1, 0, 6, -10, 8, 0)),
           (.68, (19, 6, -7, 4, -8, -1, 2, 10, 10, 0, 70)),
           (.76, (21, 12, -8, 5, -9, -1, 2, 8, 12, 0, 95)),
           (.90, (7, 4, -3, 1, -3, 0, -20, 4, 2, 0, 20)),
           (1.0, (2, 0, 0, 0, 0, 0, MREP, 3, 0, 0, 0))]
# pelle : position du poignet droit et direction du manche au fil du geste
cles_w = [(0, (-49, -13, 71), tuple(dH), (47, -13, 74)),
          (.12, (-32, -30, 78), (.22, -.66, -.72), (26, -36, 82)),
          (.28, (-12, -38, 62), (.2, -.56, -.8), (8, -44, 70)),
          (.40, (-12, -41, 65), (.22, -.62, -.75), (8, -45, 72)),
          (.54, (-44, -16, 90), (-.12, -.9, -.4), (-6, -38, 90)),
          (.68, (-28, -40, 100), (.34, -.94, .05), (2, -47, 102)),
          (.76, (-25, -44, 104), (.34, -.93, .14), (6, -49, 104)),
          (.90, (-46, -18, 76), (.0, -.6, -.8), (40, -22, 80)),
          (1.0, (-49, -13, 71), tuple(dH), (47, -13, 74))]
def travail(t):
    v = lerp_cles(cles_tr, t)[0]
    lean, twist, dz, dx, dy, tx, ma, hd, htw, eye, roul = v
    jambes(dz, dy, dx)
    tourner(tr_, x=lean, z=twist*.8, y=tx); maj()
    tourner(tete, x=hd, z=-twist*.55+htw*.3); mq(ma); volets(eye)
    wd, d_, wg = lerp_cles(cles_w, t)
    W2 = pelle(wd, d_, roul)
    # la main gauche empoigne le manche quand le geste commence
    d__ = V3(d_).normalized(); u = max(0, min(1, (t-.02)/.18, (.92-t)/.16)); u = u*u*(3-2*u)
    empoigne(W2+d__*15, d__, u, wg)
    if u > .99 and min(abs(t-.28), abs(t-.40), abs(t-.76)) < .006:
        g_ = mw(pgG, GRIP); print('TRAVAIL t=%.2f ecart main %.1f cm, bout de pelle z=%.1f' % (t, (g_-(W2+d__*15)).length, (W2+d__*tip).z))
    for pv in (taD, taG): tourner(pv, x=-max(0, -dz)*1.7-lean*.3)
def parle(t):
    k = max(0, math.sin(math.pi*min(1, t/.9)))
    jambes(-.5*k)
    tourner(tr_, x=1.5*onde(t, 2)*k, z=-4*k); maj()
    tourner(tete, x=-4*k+5*onde(t, 4)*k, z=9*k*onde(t, 1, .1)); tourner(cou, x=-3*k)
    mq(MREP-12*k+2.5*onde(t, 5)*k); volets(6+22*abs(math.sin(9*math.pi*t))*k)
    pelle(WD+V3((0, 0, 2)), dH, 0)
    gauche(WG+V3((-14*k, -20*k, 22*k+3*onde(t, 3)*k)), (hG*(1-k)+V3((-.2, -.9, -.2))*k))
def peur(t):
    a = min(1, t/.14); c = max(0, min(1, (t-.84)/.16)); k = a*a*(3-2*a)*(1-c*c*(3-2*c))
    jambes(-4*k, 3*k)
    tr = onde(t, 14)*.6*k
    tourner(tr_, x=-7*k, z=10*k); maj()
    mcl = MREP+(44+9*math.sin(math.pi*min(1, max(0, (t-.34)/.1))))*k if t > .3 else MREP-4*k
    mq(mcl)
    tourner(tete, x=-6*k+tr, z=-14*k); volets(-8*k+4*k*onde(t, 9))
    # l'epaule droite s'arrete net : la pelle reste a plat devant elle
    u = min(1, t/.1) if t < .84 else 1-c
    W1 = V3(WD)+(V3((-30, -40, 96))-V3(WD))*(u*u*(3-2*u)); d_ = V3(dH)+(V3((.55, -.82, -.12))-V3(dH))*u
    pelle(W1, d_, -6*u)
    gauche(WG+V3((-6*k, -6*k+tr*2, 22*k+tr*3)))
    for pv in (taD, taG): tourner(pv, x=-9*k)
def froid(t):
    br = onde(t)
    jambes(-9+.4*br, 3)
    tourner(tr_, x=18+1.1*br); maj()
    tourner(cou, x=8); tourner(tete, x=14+2*onde(t, 1, .2), z=4*onde(t, 1, .5)); mq(MREP+30+.8*br); volets(52+6*br)
    pelle(V3((-38, -26, 74+.5*br)), (.2, -.62, -.62), 0)
    gauche(V3((32, -28, 76+.5*br)))
    for pv in (taD, taG): tourner(pv, x=-20)
def recharge(t):
    br = onde(t)
    jambes(-3+.5*br, 1)
    tourner(tr_, x=13+1.4*br); maj()
    tourner(tete, x=18+3*br, z=3*onde(t, 1, .3)); mq(MREP-18); volets(48+10*max(0, br))
    pelle(WD+V3((-2, -6, 4)), dH, 0)
    gauche(WG+V3((3, -10, 4)))
    for pv in (taD, taG): tourner(pv, x=-6)
cycle('repos', 5.2, repos)
cycle('marche', 1.15, marche, avance=.645)
cycle('travail', 3.8, travail)
cycle('parle', 3.2, parle)
cycle('peur', 3.0, peur)
cycle('froid', 6.0, froid)
cycle('recharge', 5.0, recharge)

ancre('poste', (0, -60, 0), (0, 1, 0), metier='chauffeur')
exporter(dict(titre='Tisonne 1130', espece='Ouvre serie III', metier='premiere chauffeuse, equipe 4', resume='41 hivers marques au revers de son masque de chauffe', fiche='docs/energie/chaudiere-mere/equipes-de-chauffe.md'), taille=(0, 0, 181), heros=True, tolerer=('Graduation',))
