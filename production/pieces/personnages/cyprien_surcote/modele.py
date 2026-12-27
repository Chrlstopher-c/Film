"""Cyprien Surcote, gardien de la Plaque sans visage. Ancien modeleur de série IV, 1,79 m, 152 kg. Cotes en cm, avant vers -Y, sa droite = x négatif.
Forme : silhouette d'équerre. Tronc plat et haut comme une planche à tracer en tôle crème, col à deux rotules plié en avant, longs avant-bras parallèles.
Masses : la planche, la petite tête à trois lentilles sur coulisse, les deux règles des avant-bras, des jambes en lames, de larges semelles.
Asymétrie : épaulière droite de laiton frotté à trois creux ; capot droit sur le compas de 420 et la règle ; poche de tôle à la hanche droite ; tibia gauche greffé.
Énergie : foyer et chaudière au dos, cylindre et volant, pompe à huile entraînée par le train visible en façade, huile aux quatre membres, fumée par la buse gauche.
Geste : il penche, pose deux pointes, ne bouge plus pendant deux secondes, lit."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca, anim
demarrer('cyprien_surcote', 'creature', tol=.22)
rad = math.radians
LAI, LAM, CUI, BZ, FN, FO, AC, AP, CR, TO, RO, ZN = 'laiton', 'laiton_mat', 'cuivre', 'bronze', 'fer_noir', 'fonte', 'acier', 'acier_poli', 'peinture_creme', 'tole', 'tole_rouillee', 'zinc'
SABLE = 'cendre'

# ================ visserie legere (budget)
_tour = base.tour
def tour(nom, profil, Mx, mat, n=None, mod=None):
    """tours à facettes comptées : le budget va aux roues et aux gardes"""
    if n and n > 10: n = max(10, int(n*.7))
    return _tour(nom, profil, Mx, mat, n, mod)
base.tour = tour; meca.tour = tour
_arrondir = base.arrondir
def arrondir(pts, b=.05, s=None, ferme=False): return _arrondir(pts, b, 1, ferme)
base.arrondir = arrondir; meca.arrondir = arrondir
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    a = np.linspace(0, 2*np.pi, 6, endpoint=False); B = np.array([[0, 0, r*h*1.15]]+[[r*math.cos(x), r*math.sin(x), -r*.15] for x in a]); F = [(0, 1+j, 1+(j+1) % 6) for j in range(6)]; VV, FF = [], []
    for i, (p, d) in enumerate(zip(P, N)): VV.append(B@np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()).T+np.array(p)); FF += [tuple(k+i*7 for k in f) for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if rondelle and r >= .65: tour('Rondelle', [(r*1.55, -r*.12), (r*1.45, r*.28), (0, r*.3)], F, FN, 6)
    a, h = r*1.15, r*1.1; V = [(a, 0, -r*.2), (0, a, -r*.2), (-a, 0, -r*.2), (0, -a, -r*.2), (a*.9, 0, h), (0, a*.9, h), (-a*.9, 0, h), (0, -a*.9, h)]
    maillage('Vis', V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], mat, lisse=30.).matrix_world = F
_barre = base.barre
def barre(nom, a, b, r, mat, bv=.04, n=None):
    return _barre(nom, a, b, r, mat, 0 if r < 1.3 else bv, n or (6 if r < .7 else 8 if r < 1.8 else 12))
base.barre = barre; meca.barre = barre
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.2-r*.3), (r*.5, r*.6), (r, r*.7), (r*.65, r*1.4), (r*.95, r*1.7), (0, r*2.8)], repere(p, n), LAI, 8)
_texte = base.texte
def texte(*a, **k):
    o = _texte(*a, **k); o.data.resolution_u = 1; return o
base.texte = texte; meca.texte = texte
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.7, -h), (r*.98, -h*.72), (r*.98, h*.72), (r*.7, h), (0, h)], repere(p, ax), mat, 12)
    for s in (1, -1):
        F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.36, -.1), (r*.3, r*.14), (0, r*.15)], F, 'acier', 10); couronne_vis(F, r*.52, 3, max(.4, r*.11), -.02)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.3, r*.12))
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    P = lissage(pts, 8); Q = []
    for a, b in zip(P, P[1:]): Q += [a, a.lerp(b, .5)]
    Q.append(P[-1]); tuyau('Flexible', Q, r, mat, lisse=False, rayons=[1. if i % 2 else 1.28 for i in range(len(Q))], n=6)
    for a, b in ((P[0], P[1]), (P[-1], P[-2])): tour('Raccord', [(r*1.5, 0), (r*1.55, r*1.8), (r*.9, r*2.1)], repere(a, b-a), 'laiton', 6)

def grad(c, u, v, n):
    c, u, v = V3(c), V3(u)/2, V3(v)/2; P = [c-u-v, c+u-v, c+u+v, c-u+v]
    if (P[1]-P[0]).cross(P[3]-P[0]).dot(V3(n)) < 0: P = P[::-1]
    return maillage('Graduation', [tuple(p) for p in P], [(0, 1, 2, 3)], 'encre')
def PF(y): return base3((0, y, 0), UX, -UY)           # plaque de face : contour (x, z)
def PS(x, s=1): return base3((x, 0, 0), UY*s, UX*s)   # plaque de flanc : contour (s*y, z)
def PH(z): return Matrix.Translation((0, 0, z))        # plaque horizontale : contour (x, y)
def joint(pts, r=.8, ferme=True):
    """bourrelet de sable gris au bord d'une tôle"""
    P = [V3(p) for p in pts]; Q = []
    for i in range(len(P) if ferme else len(P)-1):
        a, b = P[i], P[(i+1) % len(P)]; k = max(1, int((b-a).length/11))
        Q += [a.lerp(b, j/k) for j in range(k)]
    Q.append(P[0] if ferme else P[-1])
    Q = [q+V3((math.sin(i*2.7)*.12, math.cos(i*1.9)*.12, math.sin(i*4.1)*.12)) for i, q in enumerate(Q)]
    return tuyau('Joint_sable', Q, r, SABLE, lisse=False, n=4)
def trait(a, b, ep=.18, mat='encre'):
    a, b = V3(a), V3(b); return tuyau('Trace', [a, b], ep/2, mat, lisse=False, n=4, bouts=False)
def bielle(p, q, axe, r0, r1, ep, mat='acier', pivots=None):
    p, q = V3(p), V3(q); w = min(r0, r1)*.5
    plaque('Bielle', [capsule((q-p).length, w, w*.85)], ep*.6, base3(p, q-p, axe), mat, ep*.12)
    for c, r in ((p, r0), (q, r1)):
        tour('Tete_bielle', [(0, -ep/2), (r, -ep/2), (r*1.06, 0), (r, ep/2), (0, ep/2)], repere(c, axe), mat, 10); tour('Bague', [(r*.62, -ep*.56), (r*.62, ep*.56), (r*.42, ep*.7), (0, ep*.7)], repere(c, axe), 'bronze', 8)
def anneau(nom, R0, R1, h, Mx, mat, n=24):
    P = [(R0, -h/2), (R1, -h/2), (R1, h/2), (R0, h/2), (R0, -h/2)]
    if R1 < 4: return tour(nom, P, Mx, mat, min(n, 10 if R1 < 2.6 else 14))
    return tour(nom, arrondir(P, min((R1-R0)*.3, h*.3), 1), Mx, mat, min(n, 22))
_longeron = longeron
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=3):
    """joue à deux lumières oblongues, bords parallèles : plus de dents de scie dans les jambes"""
    p, q = V3(p), V3(q); L = (q-p).length; Mx = base3(p+V3(axe).normalized()*dec, q-p, axe)
    lp = [capsule(L, r0, r1), cercle(0, 0, r0*.42), cercle(L, 0, r1*.42)]; rr = min(r0, r1)*.36
    for a, b in ((r0*1.6, L*.5-1.6), (L*.5+1.6, L-r1*1.6)):
        lp.append([(a+x, y) for x, y in capsule(max(b-a, 1.), rr, rr)])
    return plaque('Longeron', lp, ep, Mx, mat, 0)
def coquille(nom, A, B, profil, th, mat, ep=.6, avant=(0, -1, 0), n=7):
    """garde galbée autour d'un membre A-B ; profil : [(t, rayon, demi-angle)]"""
    A, B = V3(A), V3(B); ax = (B-A).normalized(); f = V3(avant); f = (f-ax*f.dot(ax)).normalized(); g = ax.cross(f)
    def pt(t, r, a): return A.lerp(B, t)+f*(math.cos(a)*r)+g*(math.sin(a)*r)
    V = []; m = len(profil)
    for e in (0., -ep):
        for t, r, w in profil:
            for a in np.linspace(-w, w, n): V.append(tuple(pt(t, r+e, rad(a))))
    F = []; O = n*m
    for i in range(m-1):
        for j in range(n-1): k = i*n+j; F.append((k, k+1, k+n+1, k+n)); F.append((O+k, O+k+n, O+k+n+1, O+k+1))
        F.append((i*n, i*n+n, O+i*n+n, O+i*n)); F.append((i*n+n-1, O+i*n+n-1, O+i*n+2*n-1, i*n+2*n-1))
    for j in range(n-1):
        F.append((j, O+j, O+j+1, j+1)); k = (m-1)*n+j; F.append((k, k+1, O+k+1, O+k))
    maillage(nom, V, F, mat, lisse=40.)
    bord = [pt(t, r, rad(w)) for t, r, w in profil]+[pt(profil[-1][0], profil[-1][1], rad(a)) for a in np.linspace(profil[-1][2], -profil[-1][2], n)[1:]]+[pt(t, r, rad(-w)) for t, r, w in profil[::-1][1:]]+[pt(profil[0][0], profil[0][1], rad(a)) for a in np.linspace(-profil[0][2], profil[0][2], n)[1:]]
    tuyau('Jonc_garde', bord, .38, BZ, lisse=False, n=4)
    return pt

# ================ AXES ================
bas = pivot('bassin', (0, 2, 90)); tr_ = pivot('tronc', (0, 1, 98), bas)
C1, C2, CT = V3((0, -1.5, 157.5)), V3((0, -10, 165.5)), V3((0, -13.5, 167.5))
cou1 = pivot('cou_bas', C1, tr_); cou2 = pivot('cou_haut', C2, cou1); tete = pivot('tete', CT, cou2)
KT, OT = 1.16, V3((0, -16, 165))
def GT(p): return OT+(V3(p)-OT)*KT
coul = pivot('coulisse', GT((-1.5, -26, 171)), tete)
volet = pivot('volet', GT((-1.5, -24.6, 175.2)), tete)
machoire = pivot('diaphragme', GT((0, -23.3, 163.8)), tete)
HD, KD, AD = V3((-12, 2, 89)), V3((-13, -6, 50)), V3((-13.5, 3, 12))
HG, KG, AG = V3((12, 2, 89)), V3((13, -6, 50)), V3((13.5, 3, 12))
cuD, cuG = pivot('cuisse_D', HD, bas), pivot('cuisse_G', HG, bas); tiD, tiG = pivot('tibia_D', KD, cuD), pivot('tibia_G', KG, cuG); piD, piG = pivot('pied_D', AD, tiD), pivot('pied_G', AG, tiG)
SH = {-1: V3((-27.5, 1, 146)), 1: V3((27.5, 1, 146))}; EL = {-1: V3((-28.5, 4, 113)), 1: V3((28.5, 4, 113))}; WR = {-1: V3((-27, -29, 103)), 1: V3((28, -21, 92))}
epa = {s: pivot('epaule_%d' % (s+1), SH[s], tr_) for s in (-1, 1)}
cou_ = {s: pivot('coude_%d' % (s+1), EL[s], epa[s]) for s in (-1, 1)}
poi = {s: pivot('poignet_%d' % (s+1), WR[s], cou_[s]) for s in (-1, 1)}

# ================ JAMBES : deux lames ajourées par segment, vérin derrière, tôle devant ================
def jambe(s, H, K, A, cu, ti, pi_, greffe):
    with pris(cu):
        tourillon(H, UX, 6.4, 11, FO, n=8)
        for d in (-3.6, 3.6): longeron(H, K, UX, 5.2, 4.4, 1.2, d, AC if d*s > 0 else FN, 2)
        for t in (.5,): barre('Entretoise', H.lerp(K, t)+V3((-4.2, 0, 0)), H.lerp(K, t)+V3((4.2, 0, 0)), 1.1, BZ)
        # garde de cuisse : coquille crème galbée, deux sangles de bronze
        pt = coquille('Garde_cuisse', H, K, [(.17, 6.6, 46), (.27, 7.8, 66), (.52, 7.4, 62), (.72, 6.2, 50), (.8, 5.6, 30)], 0, CR)
        for t, r, w in ((.27, 7.8, 66), (.72, 6.2, 50)):
            for a in (-w*.75, 0, w*.75): vis(pt(t, r, rad(a)), pt(t, r, rad(a))-H.lerp(K, t), .5, BZ)
        for t, r in ((.3, 7.5), (.66, 6.6)):
            q = H.lerp(K, t); barre('Patte', q+V3((0, -r, 0)), q, 1.0, FN); barre('Entretoise', q+V3((-4.2, 0, 0)), q+V3((4.2, 0, 0)), .8, BZ)
    with pris(ti):
        tourillon(K, UX, 5.4, 11.5, BZ, n=8)
        m1 = FO if greffe else AC
        if greffe:
            # tibia greffé : tube de fonte d'une autre série, cerclé, boulonné de travers
            d = A-K; F = repere(K, d); L = d.length
            tour('Tibia_greffe', arrondir([(0, 4), (3.6, 4), (4.3, 6), (3.3, 14), (3.0, L-8), (3.9, L-5), (3.9, L-3.4), (0, L-3.4)], .5), F, FO, 16)
            for z in (9, 17, 29): anneau('Frette', 3.0, 4.7-(z > 10)*.5, 1.5, F@Matrix.Translation((0, 0, z)), RO if z == 17 else AC, 16); vis(F@V3((0, -(3.85 if z > 10 else 4.3), z)), F.to_3x3()@V3((0, -1, 0)), .55, LAI)
        else:
            for d in (-3.2, 3.2): longeron(K, A, UX, 4.6, 3.6, 1.1, d, AC, 2)
            for t in (.5,): barre('Entretoise', K.lerp(A, t)+V3((-3.8, 0, 0)), K.lerp(A, t)+V3((3.8, 0, 0)), 1., BZ)
        pt = coquille('Greve', K, A, [(.2, 4.4, 40), (.3, 6.6, 70), (.46, 6.2, 64), (.68, 4.8, 46), (.8, 4.2, 30)] if not greffe else [(.24, 6.0, 34), (.34, 6.4, 52), (.56, 6.0, 48), (.66, 5.4, 30)], 0, RO if greffe else CR)
        for t, r in (((.3, 6.6), (.68, 4.8)) if not greffe else ((.34, 6.4), (.56, 6.0))):
            for a in ((-46.67, 46.67) if t == .3 else (-30.67, 30.67) if t == .68 else (-34.67, 34.67) if t == .34 else (-32, 32)): vis(pt(t, r, rad(a)), pt(t, r, rad(a))-K.lerp(A, t), .55, AC if greffe else LAI)
        for t, r in (((.3, 6.4), (.68, 4.6)) if not greffe else ((.34, 6.2), (.56, 5.8))):
            q = K.lerp(A, t); barre('Patte', q+V3((0, -r, 0)), q, 1.0, FN); barre('Entretoise', q+V3((-3.8, 0, 0)), q+V3((3.8, 0, 0)), .8, BZ)
    verin(H+V3((0, 7.5, -7)), K+V3((0, 6.4, 1)), 4.6, 2., .42, FN, pivots=(cu, cu)) if False else None
    with pris(cu):
        barre('Oreille', H+V3((0, 0, -6)), H+V3((0, 7, -6)), 1.6, FN); barre('Oreille', K+V3((0, 0, 7)), H.lerp(K, .72)+V3((0, 4.6, 0)), 1.2, FN)
    verin(H+V3((0, 7, -6)), K+V3((0, 6.6, 4)), 4.6, 2., .42, FN, pivots=(cu, ti))
    with pris(ti): barre('Oreille', K+V3((0, 0, 4)), K+V3((0, 6.6, 4)), 1.6, FN)
    with pris(ti): flexible([K+V3((s*4.6, 3, 6)), K+V3((s*6.4, 8.5, -2)), K+V3((s*4.5, 4, -12)), A+V3((s*3, 3, 8))], .6)
    with pris(cu): flexible([H+V3((s*4, 6, -3)), H+V3((s*7, 9, -14)), H+V3((s*5, 8, -27)), K+V3((s*4.6, 3, 6))], .6)
    with pris(pi_):
        tourillon(A, UX, 4., 10, FO, n=6)
        x = A.x
        for o in (-4.4, 4.4): plaque('Chape_pied', [[(-5.5, 0), (7, 0), (2.6, 8.4), (-2.6, 8.4)], cercle(0, 6.6, 1.0)], 1.3, base3((x+o, 3, 4.6), UY, UX), FN, 0)
        # semelle large à bord de bronze : un modeleur ne bascule pas
        forme = [(x-7, -12), (x-4.5, -17), (x+4.5, -17), (x+7, -12), (x+6.4, 9), (x+4, 11.5), (x-4, 11.5), (x-6.4, 9)]
        plaque('Semelle', [forme], 2.2, PH(1.1), FN, .35); plaque('Semelle_haut', [[(x+(a-x)*.9, b*.9) for a, b in forme]], 1.6, PH(3.), RO if greffe else FO, .4)
        balayage('Bord_bronze', [V3((a, b, 1.6)) for a, b in forme], [(-.3, -.8), (.5, -.8), (.5, .6), (-.3, .6)], BZ, ferme=True)
        for a, b in forme: vis(V3((x+(a-x)*.8, b*.8, 3.8)), UZ, .5, AC)
        # coquille de bout
        F = repere((x, -9, 3.6), UZ)
        o = tour('Coquille', arrondir([(5.6, 0), (5.4, 1.8), (4.0, 3.6), (1.8, 4.5), (0, 4.7)], 1.0, 2), F, TO if greffe else LAM, 20); o.scale = (1.0, 1.15, 1.0)
        for k in range(3): boite('Lame_coup', (x, -3.5+k*2.6, 4.6), (9.5-k*.6, 2.2, .8), AC if k != 1 or not greffe else LAM, .2)

jambe(-1, HD, KD, AD, cuD, tiD, piD, False)
jambe(1, HG, KG, AG, cuG, tiG, piG, True)

# ================ BASSIN ================
with pris(bas):
    for s in (-1, 1): boite('Sommier', (s*6.4, 2, 92), (6, 12, 8), FO, 1.2)
    boite('Selle', (0, 2, 94.5), (24, 13, 5), FO, 1.4)
    forme = [(-15, 98), (15, 98), (15.6, 91), (6, 87.5), (4, 81), (-4, 81), (-6, 87.5), (-15.6, 91)]
    plaque('Tablier_bassin', [forme], .8, PF(-7.2), TO, .25)
    plaque('Dossier_bassin', [forme], .8, PF(11.2), FN, .25)
    joint([(a, -7.4, b) for a, b in forme], .5)
    for a, b in ((-13, 95.6), (13, 95.6), (-12, 92), (12, 92), (-2.5, 83), (2.5, 83)): vis((a, -7.6, b), -UY, .55, BZ); vis((a, 11.6, b), UY, .55, AC)
    balayage('Ceinture', [V3((-15.6, -7.6, 97.6)), V3((15.6, -7.6, 97.6)), V3((15.6, 11.6, 97.6)), V3((-15.6, 11.6, 97.6))], [(-.5, -1.4), (.7, -1.4), (.9, 1.4), (-.5, 1.4)], BZ, ferme=True)
    for y in (-8.42, 12.42): rivets_ligne((-14, y, 97.6), (14, y, 97.6), (0, 1 if y > 0 else -1, 0), 3.5, .45, AC)
    for s in (-1, 1):
        F = repere((s*17.6, 2, 89), UX*s)
        tour('Flasque_hanche', arrondir([(0, -1.4), (7.6, -1.2), (7.6, .2), (6.2, 1.0), (2.4, 1.6), (0, 1.7)], .3), F, BZ, 18)
        couronne_vis(F, 6.4, 6, .42, .5, AC)
    # réducteur de hanche : trois roues de laiton en façade, même module, sens alternés
    A = base3((-8.0, -9.0, 91.4), UX, -UY); m = .4
    roue('Hanche_28', m, 28, 1.3, A, LAI, .12, trou=1.2)
    B, ph = engrener(A, m, 28, 14, 0, 0); roue('Hanche_14', m, 14, 1.5, B@Matrix.Rotation(ph, 4, 'Z'), AC, -.24, trou=.9)
    C, ph2 = engrener(B, m, 14, 26, 0, ph); roue('Hanche_26', m, 26, 1.3, C@Matrix.Rotation(ph2, 4, 'Z'), LAI, .12*28/26, trou=1.2)
    for Q in (A, C):
        for k in range(5): vis(Q@V3((3.4*math.cos(k*1.2566), 3.4*math.sin(k*1.2566), .66)), -UY, .8, FN, rondelle=False)
    for Q, r in ((A, 2.0), (B, 1.3), (C, 2.0)):
        q = Q.translation; barre('Essieu_hanche', (q.x, -7.2, q.z), (q.x, -10.2, q.z), .95, AP)
        tour('Chapeau_hanche', [(0, 0), (r, 0), (r*.85, .6), (0, .8)], repere((q.x, -9.9, q.z), -UY), BZ, 8); vis((q.x, -10.7, q.z), -UY, .5, FN)
    # colonne de taille et couronne à billes
    barre('Colonne', (0, 3, 94), (0, 2, 104), 4.6, FO)
    for k, (z, r, m) in enumerate(((98.8, 8.6, AC), (100.6, 7.4, FN), (102.2, 8.4, BZ))): anneau('Couronne_taille', 4, r, 1.4, PH(z)@Matrix.Translation((0, 2, 0)), m, 28)
    couronne_vis(PH(102.9)@Matrix.Translation((0, 2, 0)), 6.8, 10, .38, mat=AC)
    # poche de tôle de la carotte : 80 x 60 x 40 mm, deux rivets, pli blanc
    px, py, pz = -20.4, -3.5, 84.5
    barre('Patte_poche', (-14, -5, 92.5), (px+.5, py, pz+2.6), .7, FN)
    boite('Poche', (px, py, pz), (4., 8., 6.), 'fer_blanc', .5)
    boite('Poche_rabat', (px-.4, py, pz+3.1), (4.6, 8.4, .5), 'fer_blanc', .2, sans='')
    boite('Pli_blanc', (px-2.55, py, pz+3.3), (.3, 8.4, .35), 'porcelaine', .08)
    for d in (-2.4, 2.4): rivets([V3((px-2.05, py+d, pz+1.6))], [-UX], .55, AC)
    # fond bosselé et carotte qui dépasse
    tour('Bosse', [(1.8, -.2), (1.3, .4), (0, .5)], repere((px-1.9, py+1, pz-1.4), -UX), 'fer_blanc', 10)
    tour('Carotte', arrondir([(0, 0), (1.5, 0), (1.2, 3.2), (.4, 3.6), (0, 3.6)], .2), repere((px, py+.5, pz+2.4), (-.25, .1, 1)), BZ, 14)

# ================ TRONC : la planche à tracer ================
ZB, ZH = 103.5, 157.
silh = [(-19, ZB), (19, ZB), (22.5, 108), (23, 154), (20, ZH), (-20, ZH), (-23, 154), (-22.5, 108)]
baie = [(0, 105), (18.6, 105), (19.6, 107), (19.6, 117), (18, 119), (1.5, 119), (0, 117.5)]
haut = [(-21.6, 122.2), (21.6, 122.2), (21.9, 153.5), (19.4, 155.8), (-19.4, 155.8), (-21.9, 153.5)]
with pris(tr_):
    # cadre : profilé de fer tout autour, deux faces
    for y in (-8.4, 7.4):
        balayage('Cadre', [V3((a, y, b)) for a, b in silh], [(-1.3, -1.1), (.7, -1.1), (.7, 1.1), (-1.3, 1.1)], FN, haut=UY, ferme=True)
    # joues ajourées
    for s in (-1, 1):
        y0, y1 = sorted((s*-7.8, s*6.8))
        P = [(y0, 105), (y1, 105), (y1, 154), (y0, 154)]
        T = [rectangle(9.4, 9, 2, (y0+y1)/2, z) for z in (112, 126, 140)]
        plaque('Joue', [P]+T, .7, PS(s*21.9, s), TO if s < 0 else CR, .2)
        for z in (105.8, 119, 133, 147, 152.5):
            for y in (-6, 5): vis((s*22.15, y, z), UX*s, .48, AC)
        for z in (112, 126, 140):
            balayage('Cadre_ajour', [V3((s*22.2, -.5+a, z+b)) for a, b in ((-4.7, -4.5), (4.7, -4.5), (4.7, 4.5), (-4.7, 4.5))], [(-.4, -.35), (.5, -.35), (.5, .35), (-.4, .35)], BZ, haut=UX*s, ferme=True)
    boite('Plafond', (0, -.5, 156), (38, 15, 1.4), FN, .5)
    boite('Plancher', (0, -.5, 104.6), (37, 15, 1.4), FO, .5)
    barre('Colonne_dos', (0, 2.8, 102), (0, 2.8, 157), 2.4, FO)
    # ---- façade basse : tôle pleine à droite, baie du train à gauche
    plaque('Planche_bas', [[(-20.8, 104.8), (20.8, 104.8), (21.8, 108), (21.8, 120.4), (-21.8, 120.4), (-21.8, 108)], baie], .7, PF(-8.8), CR, .2)
    joint([(a, -9.1, b) for a, b in ((-21.8, 121.3), (21.8, 121.3))], .8, False)
    balayage('Cadre_baie', [V3((a, -9.3, b)) for a, b in baie], [(-.4, -.6), (1.1, -.6), (1.1, .6), (-.4, .6)], LAI, haut=-UY, ferme=True)
    for a, b in baie: vis((a+(1.3 if a < 9 else -1.3)*0, -9.7, b), -UY, .42, AC)
    # ---- façade haute : la planche, ses traits, sa règle parallèle
    plaque('Planche_haut', [haut], .8, PF(-9.0), CR, .25)
    joint([(a, -9.2, b) for a, b in haut], .75)
    for a, b in haut: vis((a*.92, -9.45, b+(2 if b < 130 else -2)), -UY, .7, LAI)
    rivets_ligne((-16, -9.45, 153.8), (16, -9.45, 153.8), (0, -1, 0), 2.9, .42, AC)
    rivets_ligne((-20, -9.45, 127), (-20, -9.45, 150), (0, -1, 0), 3.4, .42, AC)
    rivets_ligne((20, -9.45, 127), (20, -9.45, 150), (0, -1, 0), 3.4, .42, AC)
    yt = -9.45
    for a, b in (((-16, 127), (15, 127)), ((-13, 125), (-13, 151)), ((-13, 127), (8, 148)), ((-2, 144), (17, 144)), ((-16, 139), (-4, 139))):
        trait((a[0], yt, a[1]), (b[0], yt, b[1]), .2, FN)
    for cx, cz, r, a0, a1 in ((5, 135, 6.5, -20, 250), (5, 135, 2.2, 0, 360), (-13, 127, 9, 0, 70)):
        an = [rad(x) for x in np.linspace(a0, a1, 14)]
        tuyau('Arc_trace', [V3((cx+r*math.cos(x), yt, cz+r*math.sin(x))) for x in an], .11, FN, lisse=False, n=4)
    for p in ((5, 135), (-13, 127), (8, 148)): tour('Point_trace', [(.5, 0), (.3, .25), (0, .3)], repere((p[0], -9.3, p[1]), -UY), LAI, 8)
    # la règle parallèle : lame d'acier, deux cordes, quatre galets
    boite('Regle_parallele', (0, -10.6, 131.2), (43.5, 1.1, 2.6), AP, .3)
    boite('Regle_chant', (0, -11.25, 130.3), (43.5, .35, .7), LAI, .1)
    for k in range(-20, 21):
        grad((k*1.0, -11.19, 132.0), (.14, 0, 0), (0, 0, 1.1 if k % 5 else 1.9), (0, -1, 0))
    for s in (-1, 1):
        for z in (124.2, 153):
            anneau('Galet', .5, 1.7, 1., repere((s*20.2, -10.2, z), -UY), BZ, 14); barre('Axe_galet', (s*20.2, -8.8, z), (s*20.2, -11, z), .45, AC)
        tuyau('Corde', [V3((s*18.6, -10.2, 124.2)), V3((s*18.6, -10.6, 131)), V3((s*18.6, -10.2, 153))], .22, AC, lisse=False, n=4)
        boite('Serre_corde', (s*18.6, -11.2, 131.2), (1.8, .8, 3.4), LAI, .2)
        for dz in (-1, 1): vis((s*18.6, -11.6, 131.2+dz), -UY, .3, FN)
    boite('Bouton_regle', (-6, -11.8, 131.2), (3.4, 1.4, 1.4), LAI, .5)
    # plaques et la marque qu'il a faite lui-même
    plaque_id((-7, -9.75, 150), -UY, [('SERIE IV', 1.5), ('IV-2063', 1.3)], 12, 4.6, LAM)
    plaque_id((10, -9.75, 151), -UY, [('PROPRIETE DE', .85), ('LA FONDERIE', .85)], 11, 3.6, LAM)
    plaque_id((-11, -9.75, 112), -UY, [('MODELEUR', 1.4)], 11, 3., LAI)
    texte('+2', base3((11.5, -9.5, 139), UX, -UY), 4.2, 'encre')
    for dx in (-.6, .6): trait((14.6+dx, -9.45, 137), (14.6+dx, -9.45, 141), .16)
    # manomètre de chaudière répété devant, à droite, sous la marque
    G = repere((-15.5, -9.0, 116), -UY)
    cadran(G, 3.6, 10, 8, 5.4, animer=(.03, 2.3)); couronne_vis(G, 4.3, 4, .34, .1)
    # pièce de tôle rapportée et rouillée
    Mx = base3((-12.5, -9.3, 107.6), (1, 0, .07), -UY); plaque('Rapiecage', [rectangle(11, 4.6, .6)], .5, Mx, RO, .15)
    for a in (-4.6, 4.6):
        for b in (-1.5, 1.5): vis(Mx@V3((a, b, .25)), -UY, .36, LAI)
    # ---- dans la baie : le train de la pompe à huile
    boite('Fond_baie', (9.8, -1.6, 112), (21, .8, 15), FN, .2)
    boite('Lueur_baie', (9.8, -2.2, 106.2), (15, .4, 1.4), ('lueur'), .1)
    for x, z in ((3, 108), (8.9, 111.4), (14.7, 108.7)):
        barre('Palier_baie', (x, -2, z), (x, -5, z), 1.3, BZ)
        barre('Traverse', (x, -2, z), (x, -2, 105), .9, FO)
    axes = train('Pompe', repere((3, -6.4, 108), -UY), [(.4, 12, 22, rad(30)), (.4, 12, 20, rad(-25))], .9, mats=(LAI, LAM, CUI), ep=1.2, pas_z=-1.7)[0]
    for o in [o for o in bpy.data.objects if o.name == 'Arbre' or o.name.startswith('Arbre.')]: bpy.data.objects.remove(o)
    for A in axes:
        q = A.translation; barre('Essieu', (q.x, -2, q.z), (q.x, -7.4, q.z), 1.5, AP)
    for x in (.9, 18.7): barre('Barreau', (x, -8.4, 105), (x, -8.4, 119), .45, BZ)
    lampe((10, -7, 107), 12, (1., .5, .18), 2.0, groupe='rue')

# ---------------- DOS : foyer, chaudière, cylindre et volant
with pris(tr_):
    plaque('Dos_tole', [[(-20.5, 105), (20.5, 105), (22, 109), (22, 154), (19, 156), (-19, 156), (-22, 154), (-22, 109)], rectangle(10, 14, 3, 5, 146)], .8, PF(7.6), TO, .25)
    for z in (106.5, 122, 154.5): rivets_ligne((-19, 8.0, z), (19, 8.0, z), (0, 1, 0), 3.6, .5, AC)
    for x in (-20.3, 20.3): rivets_ligne((x, 8.0, 110), (x, 8.0, 152), (0, 1, 0), 4.2, .5, AC)
    # foyer
    boite('Foyer', (-9, 13.2, 114), (18, 11, 16), FO, 2.)
    boite('Braise', (-9, 18.6, 112.5), (11, .6, 8), 'braise', .2)
    plaque('Porte_foyer', [rectangle(13.6, 11, 1.5, -9, 112.8), rectangle(10.4, 7.6, 1, -9, 112.5)], 1.1, PF(19.2), FN, .25)
    for k in range(5): barre('Barreau_foyer', (-13+k*2, 19.4, 108.6), (-13+k*2, 19.4, 116.4), .42, FN)
    for x in (-15, -3):
        for z in (108.4, 117.2): vis((x, 19.65, z), UY, .5, AC)
    barre('Gond', (-16.4, 19.4, 109), (-16.4, 19.4, 117), .6, AC); barre('Loquet', (-3, 19.9, 113), (-1, 22, 112), .45, LAI)
    boite('Cendrier', (-9, 17.6, 105.6), (14, 4, 2.4), RO, .4)
    lampe((-9, 22, 112), 35, (1., .42, .12), 3.5, d=(0, 1, -.2), angle=150)
    # chaudière verticale
    F = PH(0)@Matrix.Translation((-9, 16, 0))
    tour('Chaudiere', arrondir([(0, 122), (7.4, 122), (8.2, 123.4), (8.2, 146), (7.4, 147.4), (5.6, 149.6), (3, 150.8), (0, 151.2)], .6, 2), F, CUI, 28)
    for z in (125, 135, 144.5):
        anneau('Cerclage', 8.0, 8.75, 1.4, F@Matrix.Translation((0, 0, z)), BZ, 28)
        for a in range(20, 180, 28): rivets([V3((-9+8.62*math.cos(rad(a)), 16+8.62*math.sin(rad(a)), z))], [V3((math.cos(rad(a)), math.sin(rad(a)), 0))], .4, AC)
    for z in (127, 143): barre('Ferrure', (-9, 7.5, z), (-9, 10, z), 2.2, FN)
    G = repere((-10.5, 24.1, 140), (-.15, 1, .1)); cadran(G, 3.4, 12, 9, 6.6, animer=(.04, 3.)); barre('Siphon', (-10.2, 22.6, 140), (-10.5, 24.4, 140), .9, LAI)
    tuyau('Niveau', [V3((-15.6, 21.4, 127)), V3((-15.6, 21.4, 139))], .7, 'verre_ambre', lisse=False, n=8)
    for z in (126.6, 139.4): barre('Robinet_niveau', (-13.6, 20.4, z), (-16.2, 21.6, z), .75, LAI)
    # soupape à levier
    tour('Soupape', arrondir([(0, 0), (2, 0), (2, 1.2), (1.2, 1.6), (1.2, 4), (1.7, 4.4), (1.7, 5.2), (0, 5.4)], .2), repere((-12.5, 16, 148.6), UZ), LAI, 14)
    barre('Levier', (-14.6, 16, 154.4), (-5.5, 16, 155.2), .35, AC); tour('Contrepoids', arrondir([(0, -1.4), (1.4, -1.4), (1.4, 1.4), (0, 1.4)], .5), repere((-6.3, 16, 155.1), UX), FN, 12)
    vapeur((-12.5, 16, 156.5), (-.3, .2, 1), .4, .08, 1., rythme=.22)
    # buse d'échappement : passe par la gauche, sort au-dessus de l'épaule
    conduite([(-7, 17, 150), (-7, 17, 153.5), (6.5, 17, 153.5), (13, 15.5, 158), (13, 15.5, 171)], 2.3, FN, ecrous=False, coude=3.2)
    for z in (160, 166.5): anneau('Bride_buse', 2.2, 3.2, 1.1, PH(z)@Matrix.Translation((13, 15.5, 0)), BZ, 16)
    anneau('Pavillon', 2.3, 3.6, 2.2, PH(172)@Matrix.Translation((13, 15.5, 0)), RO, 16)
    tour('Trou_buse', [(2.3, 0), (0, 0)], PH(172.6)@Matrix.Translation((13, 15.5, 0)), 'trou', 14)
    tour('Chapeau', [(3.9, 0), (2.4, 1.2), (0, 1.9)], PH(174.6)@Matrix.Translation((13, 15.5, 0)), FN, 16)
    for a in (0, 2.1, 4.2): barre('Patte_chapeau', (13+3*math.cos(a), 15.5+3*math.sin(a), 172.6), (13+3*math.cos(a), 15.5+3*math.sin(a), 175.6), .25, FN)
    barre('Hauban_buse', (13, 8, 154), (13, 13.5, 163), .5, AC)
    vapeur((13, 15.5, 173.5), (0, .25, 1), .5, .1, .7, genre='fumee')
    # cylindre, tige, volant et train du dos
    barre('Support_cyl', (11, 7.5, 147), (11, 13, 147), 2.6, FN)
    tour('Cylindre', arrondir([(0, 0), (4, 0), (4, 1.6), (3.2, 2), (3.2, 10), (4, 10.4), (4, 12), (0, 12.4)], .3), repere((11, 13.4, 139), UZ), AC, 20)
    couronne_vis(repere((11, 13.4, 151.05), UZ), 2.6, 6, .34)
    tige = barre('Tige_piston', (11, 13.4, 131), (11, 13.4, 140), .8, AP); piston(barre('Crosse', (11, 13.4, 130), (11, 13.4, 132.6), 1.6, BZ), 3.4, 1.4)
    for x in (8.4, 13.6): barre('Glissiere', (x, 13.4, 126.5), (x, 13.4, 139.5), .45, AC)
    boite('Traverse_gliss', (11, 11, 126.5), (7, 6, 1.4), FN, .4)
    conduite([(-3, 19, 146), (3, 19, 150), (11, 17.5, 149)], 1.0, CUI, coude=2.)
    V = repere((11.5, 17.8, 121.5), UY)
    jante = anneau('Volant_jante', 6.6, 8.2, 2.2, V, FO, 28); piv = rotor(jante, 1.4)
    O = [anneau('Volant_moyeu', .8, 2.2, 3., V, BZ, 12)]+[barre('Volant_bras', V@V3((0, 0, 0)), V@V3((7*math.cos(a), 7*math.sin(a), 0)), .75, FO, 0, 6) for a in np.arange(5)*1.2566]+[tour('Maneton', [(1.1, 0), (1.1, 2.4), (0, 2.6)], V@Matrix.Translation((3.6, 0, .5)), AP, 10)]
    attacher(O, piv)
    bielle((11.5, 20.6, 125), (11, 15.4, 131), UY, 1.6, 1.3, .9, AC)
    barre('Arbre_volant', (11.5, 7.8, 121.5), (11.5, 19.8, 121.5), 1.0, AP)
    q = train('Dos', repere((11.5, 11, 121.5), UY), [(.4, 14, 22, rad(-80))], 1.4, mats=(LAI, LAM), ep=1.3)[0][-1].translation
    barre('Essieu', (q.x, 8, q.z), (q.x, 12.2, q.z), 1.5, AP)
    # pompe et bâche à huile
    boite('Corps_pompe', (12.5, 11, 113), (8, 6, 5.5), BZ, 1.2); couronne_vis(repere((12.5, 13.95, 113), UY), 1.3, 4, .36)
    tour('Bache_huile', arrondir([(0, -7), (3.8, -7), (4.6, -5.8), (4.6, 5.8), (3.8, 7), (0, 7)], .5), repere((8, 12.5, 106.5), UX), TO, 18)
    for x in (3.5, 12.5): anneau('Frette_bache', 4.5, 5.0, 1.2, repere((x, 12.5, 106.5), UX), FN, 18)
    tour('Bouchon', arrondir([(0, 0), (1.6, 0), (1.6, 1.4), (0, 1.8)], .2), repere((6, 12.5, 111), UZ), LAI, 10)
    vapeur((8, 12.5, 101), (0, 0, -1), .25, .03, .4, genre='goutte', rythme=.5)
    # huile vers épaules et hanches, vannes d'isolement
    for s in (-1, 1):
        conduite([(12.5+s*2, 13, 116), (12.5+s*2, 12+s*.8, 130+s*1), (s*19, 10.5, 138), (s*23, 6, 145)], .8, CUI)
        flexible([(s*23, 6, 145), (s*26, 9, 151), (s*30, 8, 143), (s*30, 5, 134)], .75)
        robinet((s*19, 10.5, 138), (s*.6, -.3, .7), UY, .9)
        flexible([(10+s*3, 12, 103), (s*11, 13, 99), (s*14, 9, 92), (s*12.5, 8, 85)], .65)
    # plaque d'entretien et clé de chauffe pendue
    plaque_id((15.5, 8.4, 140), UY, [('PURGE AU', .9), ('REVEIL', 1.)], 10, 3.4, 'email_blanc')
    for y in (142.2,): barre('Clou', (19, 8, y-12), (19, 9.6, y-12), .5, AC)
    barre('Cle_vanne', (19, 9.6, 130), (19, 9.6, 118), .6, LAI); anneau('Oeil_cle', 1.0, 1.9, .7, repere((19, 9.6, 131.4), UY), LAI, 12); boite('Panneton', (20, 9.6, 118.4), (2.4, .7, 1.6), LAI, .2)

# ================ ÉPAULES ================
with pris(tr_):
    # droite : épaulière de laiton frotté, coquille cintrée, trois creux où les fidèles frappent le salut
    CE, RE = V3((-24.5, 0, 142.5)), 16.8
    def sur(th, y, e=0.): return CE+V3((-math.sin(rad(th))*(RE+e), y, math.cos(rad(th))*(RE+e)))
    ths = np.linspace(-17, 76, 11); ys = [-11.5, -9.5, 9.5, 11.5]; V = []
    for e in (0., -1.1):
        for th in ths:
            for y in ys: V.append(tuple(sur(th, y, e-(.6 if abs(y) > 10 else 0))))
    F = []; n = len(ys); m = len(ths); O = n*m
    for i in range(m-1):
        for j in range(n-1): a_ = i*n+j; F.append((a_, a_+1, a_+n+1, a_+n)); F.append((O+a_, O+a_+n, O+a_+n+1, O+a_+1))
    for i in range(m-1):
        F.append((i*n, i*n+n, O+i*n+n, O+i*n)); F.append((i*n+n-1, O+i*n+n-1, O+i*n+2*n-1, i*n+2*n-1))
    for j in range(n-1):
        F.append((j, O+j, O+j+1, j+1)); k = (m-1)*n+j; F.append((k, k+1, O+k+1, O+k))
    maillage('Epauliere', V, F, LAI, lisse=45.)
    for y in (-11.3, 11.3):
        tuyau('Jonc_epaule', [sur(th, y, -.4) for th in ths], .75, BZ, lisse=False, n=5)
    tuyau('Jonc_epaule', [sur(76, -11.3, -.4), sur(76, 11.3, -.4)], .85, BZ, lisse=False, n=6)
    # joue avant et arrière, festonnées
    for y in (-10.4, 10.4):
        plaque('Joue_epaule', [[(sur(th, 0, -.8).x, sur(th, 0, -.8).z) for th in np.linspace(-17, 76, 9)]+[(-38.5, 141.5), (-34, 146.5), (-29, 147), (-25, 150.5), (-21, 152)]], .7, PF(y), LAI, .25)
        for th in (-6, 30, 62): q = sur(th, 0, -3.2); vis((q.x, y+(-.45 if y < 0 else .45), q.z), (0, -1 if y < 0 else 1, 0), .6, BZ)
    for th, y in ((36, -5.6), (38, 4.6), (64, -.4)):
        q = sur(th, y); nq = V3((-math.sin(rad(th)), 0, math.cos(rad(th)))); M_ = repere(q, nq)
        tour('Levre_creux', [(3.5, -.3), (3.2, .75), (2.55, .9), (2.3, .5)], M_, LAI, 16)
        tour('Creux', [(2.45, .55), (1.6, .05), (0, -.15)], M_, 'bronze', 16)
        tour('Coup', [(.6, -.25), (.35, .12), (0, .14)], M_, 'trou', 8)
    for th in (-10, 12, 72):
        for y in (-8.6, 8.6): q = sur(th, y); vis(q, (-math.sin(rad(th)), 0, math.cos(rad(th))), .55, BZ)
    for s in (-1, 1): barre('Porte_epaule', (s*22, 1, 150), (s*25, 1, 147), 2.8, FO)
    barre('Attache_epauliere', (-22, .5, 154), (-25, .5, 158.6), 1.8, FN)
    # gauche : capote crème ordinaire, bord de sable
    F = Matrix.Translation((27.5, 1, 148))@Matrix.Rotation(rad(14), 4, 'Y')
    o = tour('Capote_G', [(8.6, -1), (8.2, 2.4), (6.4, 5.2), (3.4, 6.8), (0, 7.2)], F, CR, 22)
    joint([F@V3((8.7*math.cos(a), 8.7*math.sin(a), -.8)) for a in np.linspace(0, 2*np.pi, 20, endpoint=False)], .55)
    for a in range(0, 360, 45): rivets([F@V3((8.25*math.cos(rad(a)), 8.25*math.sin(rad(a)), 1.))], [F.to_3x3()@V3((math.cos(rad(a)), math.sin(rad(a)), .3))], .5, AC)
    tour('Bouton_capote', arrondir([(0, 0), (1.5, 0), (1.5, 1.2), (0, 1.6)], .3), F@Matrix.Translation((0, 0, 6.8)), BZ, 10)
    barre('Attache_capote', (23, 1, 150), (28, 1, 153.5), 1.6, FN)

# ================ CAPOT DROIT : sous lui pendent le compas et la règle ================
CP = V3((-31.6, -6.5, 103.2))
with pris(tr_):
    prof = [(-21.6, 108), (-26.5, 110.6), (-32.6, 109.6), (-36, 105.6), (-36.6, 102.6), (-35.6, 102.6), (-35, 105.2), (-32.2, 108.6), (-26.7, 109.6), (-22, 107)]
    plaque('Capot_droit', [prof], 19, PF(-.5), CR, .35)
    for y in (-10.2, 9.2): joint([(a, y, b) for a, b in prof[:5]], .5, False)
    for y in (-8, -3, 2, 7):
        vis((-29.6, y, 110.0), (-.22, 0, 1), .5, BZ); vis((-36.1, y, 104.6), -UX, .42, AC)
    boite('Lame_capot', (-29.5, -.5, 110.4), (4.6, 17, .5), RO, .15, Mx=None)
    barre('Tringle', (-22, -6.5, 106), (-31.6, -6.5, 107.4), .8, FN); barre('Tringle', (-22, 5., 106), (-35.2, 5., 108.), .8, FN)
    anneau('Crochet_compas', .9, 1.5, .6, repere((CP.x, CP.y, 105.8), UY), AC, 10)
    anneau('Crochet_regle', .9, 1.5, .6, repere((-36.0, 5., 105.8), UY), AC, 10)
    # règle de modeleur : laiton, graduations au retrait, talon d'acier
    rx, ry = -36.0, 5.
    anneau('Oeil_regle', .55, 1.2, .5, repere((rx, ry, 104.), UY), LAI, 10)
    boite('Regle_modeleur', (rx, ry, 86.), (3.8, .7, 34.4), LAI, .15)
    boite('Talon_regle', (rx, ry, 67.8), (4.4, 1.3, 2.4), AC, .3)
    for k in range(32):
        L = 2.2 if k % 5 == 0 else 1.2
        grad((rx-1.9+L*.5, ry-.37, 70.4+k*.98), (L, 0, 0), (0, 0, .22), (0, -1, 0))
    texte('1,5', base3((rx+.5, ry-.38, 97), UX, -UY), 1.5, 'encre')

# ---------------- le compas de retrait, 420 mm
compas = pivot('compas', CP, tr_)
jA = pivot('branche_a', CP, compas, x=UY, axe=UX) if False else pivot('branche_a', CP, compas)
jB = pivot('branche_b', CP, compas)
with pris(compas):
    anneau('Oeil_compas', .6, 1.4, .7, repere(CP+V3((0, 0, 1.8)), UX), BZ, 12)
    tour('Tete_compas', arrondir([(0, -1.5), (2.4, -1.5), (2.6, -1), (2.6, 1), (2.4, 1.5), (0, 1.5)], .25), repere(CP+V3((0, 0, -1.4)), UX), BZ, 18)
    for s in (-1, 1): vis(CP+V3((s*1.55, 0, -1.4)), UX*s, .7, LAI, 'carree')
H0 = CP+V3((0, 0, -1.4)); OUV = 13.
def branche(p, s, dx):
    with pris(p):
        d = V3((0, s*math.sin(rad(OUV)), -math.cos(rad(OUV))))
        a, b, c = H0, H0+d*27, H0+d*37
        F = base3(a+V3((dx, 0, 0)), d, UX)
        plaque('Branche', [capsule(30, 2.3, 1.3)], 1.2, F, AP, .3)
        tour('Virole', arrondir([(0, 0), (1.05, 0), (1.05, 2.4), (.7, 2.8), (0, 2.8)], .2), repere(a+d*29+V3((dx, 0, 0)), d), LAI, 10)
        tour('Pointe', [(.85, 0), (.65, 5), (0, 9.6 if s > 0 else 8.6)], repere(a+d*31+V3((dx, 0, 0)), d), AP, 8)
        if s < 0: tour('Biais', [(.4, 0), (0, 3.6)], repere(a+d*37+V3((dx, 0, 0)), d+V3((0, .12, 0))), AP, 6)   # pointe affûtée de biais
        for t in (8, 16): vis(a+d*t+V3((dx-.38, 0, 0)), -UX, .32, FN)
        return d
dA = branche(jA, -1, -.6); dB = branche(jB, 1, .6)
with pris(jA):
    R0 = 17.
    arc = [V3((CP.x-1.3, H0.y+R0*math.sin(rad(a)), H0.z-R0*math.cos(rad(a)))) for a in np.linspace(-17, 19, 14)]
    balayage('Secteur', arc, [(-1.3, -.3), (1.3, -.3), (1.3, .3), (-1.3, .3)], LAI, haut=UX)
    for k, a in enumerate(range(-15, 18, 3)):
        p = V3((CP.x-1.55, H0.y+(R0)*math.sin(rad(a)), H0.z-R0*math.cos(rad(a)))); r_ = (p-V3((p.x, H0.y, H0.z))).normalized()
        trait(p-r_*(.8 if k % 3 else 1.1), p+r_*.1, .16)
with pris(jB):
    boite('Curseur', (CP.x-1.3, H0.y+R0*math.sin(rad(OUV)), H0.z-R0*math.cos(rad(OUV))), (1.1, 2.2, 2.6), BZ, .3)
    vis((CP.x-1.9, H0.y+R0*math.sin(rad(OUV)), H0.z-R0*math.cos(rad(OUV))), -UX, .5, FN)

M_ = compas.matrix_local@Matrix.Rotation(rad(98), 4, 'Z'); compas.matrix_local = M_; compas['repos'] = [list(r) for r in M_]; bpy.context.view_layer.update()

# ================ BRAS : lames, vérins, deux règles parallèles à l'avant-bras ================
DOIGTS = {}
for s in (-1, 1):
    S_, E_, W_ = SH[s], EL[s], WR[s]
    with pris(epa[s]):
        tourillon(S_, UX, 6.0, 10, FO, n=8)
        for d in (-3., 3.): longeron(S_, E_, UX, 4.6, 3.8, 1.0, d, AC, 2)
        for t in (.5,): barre('Entretoise', S_.lerp(E_, t)+V3((-3.4, 0, 0)), S_.lerp(E_, t)+V3((3.4, 0, 0)), 1.0, BZ)
        d = E_-S_; Mx = base3(S_+d*.56+V3((s*4.1, 0, 0)), V3((0, 1, 0))*s, V3((s, 0, 0)))
        f = [(-4.6, -10), (4.6, -10), (5.4, 7), (3, 10.5), (-3, 10.5), (-5.4, 7)]
        if (Mx.to_3x3()@UY).z < 0: f = [(a, -b) for a, b in f][::-1]
        plaque('Brassard', [f], .7, Mx, CR if s < 0 else TO, .2)
        joint([Mx@V3((a, b, 0)) for a, b in f], .42)
        for a, b in f: vis(Mx@V3((a*.72, b*.82, .35)), Mx.to_3x3()@UZ, .42, BZ)
        barre('Oreille', S_.lerp(E_, .2), S_.lerp(E_, .2)+V3((0, -5.4, 0)), 1.3, FN)
    with pris(cou_[s]):
        tourillon(E_, UX, 4.8, 10.5, BZ, n=8)
        d = W_-E_; L = d.length; dn = d.normalized(); up = dn.cross(UX).normalized()
        if up.z < 0: up = -up
        # les deux règles de l'avant-bras : parallèles, graduées
        for k, h in ((1, 3.3), (-1, -3.3)):
            F = base3(E_+up*h+dn*L*.5+V3((s*.6, 0, 0)), dn, UX*s)
            boite('Regle_bras', (0, 0, 0), (L-3, 2.1, 1.5), AP if k > 0 else LAM, .35, Mx=F)
            if k > 0:
                for i in range(19):
                    p = E_+up*(h+.2)+dn*(7+i*1.35)+V3((s*1.42, 0, 0))
                    trait(p+up*.95, p-up*(.5 if i % 5 else 1.0), .14)
        for t in (.02, .97):
            p = E_+d*t; F = base3(p+V3((s*.6, 0, 0)), dn, UX*s)
            boite('Joue_bras', (0, 0, 0), (3.2, 8.6, 1.8), FN, .5, Mx=F)
            for h in (-3.3, 3.3): vis(p+up*h+V3((s*1.42, 0, 0)), UX*s, .5, BZ)
        # manchette crème au coude, ajourée, et le moteur de poignet
        p = E_+d*.27
        for sx in (-1, 1):
            F = base3(p+V3((s*.6+sx*2.9, 0, 0)), dn*sx, UX*sx)
            plaque('Manchette', [rectangle(14, 8.6, 2.2), cercle(-3, 0, 1.6, 12), cercle(2.6, 0, 2.4, 14)], .6, F, CR, 0)
            for a in (-5.4, 5.4):
                for b in (-3, 3): vis(F@V3((a, b, .3)), UX*sx, .36, AC)
        for h in (-4.5, 4.5):
            F = base3(p+up*h+V3((s*.6, 0, 0)), dn, up*(1 if h > 0 else -1)); boite('Dessus_manchette', (0, 0, 0), (14, 6, .6), CR, .2, Mx=F)
            joint([F@V3((a, b, .1)) for a, b in ((-7, -3), (7, -3), (7, 3), (-7, 3))], .32)
        barre('Moteur_poignet', E_+d*.5, E_+d*.66, 1.9, CUI); barre('Flasque', E_+d*.49, E_+d*.52, 2.2, BZ); barre('Flasque', E_+d*.64, E_+d*.67, 2.2, BZ)
        barre('Arbre_poignet', E_+d*.66, E_+d*.94, .5, AC)
        for h in (-1.6, 1.6): tuyau('Cable', [E_+d*.66+up*h*.6, E_+d*.82+up*h, W_+up*h*.7], .22, FN, lisse=False, n=5)
        barre('Oreille', E_+d*.14+up*(-3.3), E_+d*.14+up*(-6), 1.1, FN)
    verin(S_.lerp(E_, .2)+V3((0, -5.4, 0)), E_+(W_-E_)*.14+V3((0, 0, -0))+((W_-E_).normalized().cross(UX).normalized()*(1))*6.0*(1 if ((W_-E_).cross(UX)).z > 0 else -1), 4., 1.7, .38, FN, pivots=(epa[s], cou_[s]))
    with pris(epa[s]): flexible([S_+V3((s*3, 4, -10)), S_+V3((s*5.6, 6.5, -20)), E_+V3((s*5, 5, 5)), E_+V3((s*3, 2, -3))], .6)
    # ---- la main : paume étroite, trois doigts calibrés 2, 5, 10 mm et un pouce
    with pris(poi[s]):
        d = WR[s]-EL[s]; dn = d.normalized()
        tourillon(W_, UX, 2.9, 9.6, BZ, n=5, gr=False)
        boite('Paume', (W_.x, W_.y-4.6, W_.z-.8), (8.6, 6, 3.4), LAI, 1.0)
        boite('Dos_main', (W_.x, W_.y-4.4, W_.z+1.2), (7.4, 5, .8), LAM, .3)
        for dx in (-2.8, 2.8): vis((W_.x+dx, W_.y-4.4, W_.z+1.58), UZ, .42, AC)
        for k in range(3): barre('Moteur_doigt', (W_.x-2.7+k*2.7, W_.y-7.4, W_.z-.6), (W_.x-2.7+k*2.7, W_.y-9, W_.z-.7), .85, CUI, .1, 8)
    doigts = []
    # du pouce (côté intérieur) vers l'extérieur : doigts de 2, 5 puis 10 mm
    for k, (diam, lab) in enumerate(((.2, '2'), (.5, '5'), (1.0, '10'))):
        x = W_.x+s*(-2.9+k*2.9)
        P0 = V3((x, W_.y-9, W_.z-.7)); P1 = P0+V3((s*(k-1)*.35, -7.2, -.6)); P2 = P1+V3((s*(k-1)*.2, -6.4, -2.2))
        d1 = pivot('doigt%d_%d' % (k, s+1), P0, poi[s]); d2 = pivot('bout%d_%d' % (k, s+1), P1, d1)
        with pris(d1):
            barre('Axe_doigt', P0+V3((-1.15, 0, 0)), P0+V3((1.15, 0, 0)), .65, AC, .1, 8)
            barre('Phalange', P0, P1, .82, LAI, .15, 10); anneau('Bague', .7, 1.05, .7, repere(P0.lerp(P1, .55), P1-P0), BZ, 10)
        with pris(d2):
            barre('Axe_doigt', P1+V3((-1.1, 0, 0)), P1+V3((1.1, 0, 0)), .55, AC, .1, 8)
            barre('Phalange', P1, P2, .68, LAI, .12, 10); u = (P2-P1).normalized()
            anneau('Embase_bout', .08, .85, .7, repere(P2, u), AC, 10)
            tour('Bout_calibre', [(diam/2+.06, 0), (diam/2, 1.6), (diam/2, 1.7), (0, 1.72)], repere(P2+u*.2, u), AP, 10)
            p = P1.lerp(P2, .42)+V3((0, 0, .72)); texte(lab, base3(p, -UY*1, UZ) if False else base3(p, UX, UZ), 1.2 if diam < 1 else 1.0, 'encre')
        doigts.append((d1, d2))
    P0 = V3((W_.x-s*4.2, W_.y-4, W_.z-1.8)); P1 = P0+V3((-s*1.2, -5.4, -2)); P2 = P1+V3((s*1.4, -4.6, -.8))
    d1 = pivot('pouce_%d' % (s+1), P0, poi[s])
    with pris(d1):
        barre('Axe_doigt', P0+V3((0, 0, -1.2)), P0+V3((0, 0, 1.2)), .75, AC, .1, 8); barre('Pouce', P0, P1, .9, LAI, .15, 10); barre('Pouce_bout', P1, P2, .72, LAI, .15, 10); tour('Bout_plat', [(.72, 0), (.55, 1.2), (0, 1.25)], repere(P2.lerp(P1, .08), P2-P1), BZ, 10)
        anneau('Bague', .7, 1.1, .7, repere(P1, P2-P0), BZ, 10)
    DOIGTS[s] = (doigts, d1)

# ================ COL à deux rotules ================
def rotule(p, r):
    tour('Rotule', [(0, -r), (r*.5, -r*.87), (r*.87, -r*.5), (r, 0), (r*.87, r*.5), (r*.5, r*.87), (0, r)], Matrix.Translation(p), BZ, 18)
    for s in (-1, 1):
        barre('Axe_rotule', p+V3((s*r*.8, 0, 0)), p+V3((s*r*1.3, 0, 0)), r*.42, AC); vis(p+V3((s*r*1.3, 0, 0)), UX*s, .55, LAI)
with pris(tr_):
    tour('Embase_col', arrondir([(0, 0), (8, 0), (8, 1.4), (5.4, 2), (3.6, 3.2), (0, 3.2)], .4), Matrix.Translation((0, -1.5, 156.4)), FN, 24)
    couronne_vis(Matrix.Translation((0, -1.5, 157.8)), 6.6, 8, .45, mat=BZ)
    rotule(C1, 3.4)
with pris(cou1):
    for x in (-3.6, 3.6): bielle(C1+V3((x, 0, 0)), C2+V3((x, 0, 0)), UX, 1.8, 1.6, 1.1, AC)
    d = C2-C1; barre('Ame_col', C1+d*.2, C1+d*.8, 1.7, FO)
    for k in range(5): anneau('Gaine_col', 1.6, 2.7, .9, repere(C1+d*(.26+k*.12), d), 'mailles', 14)
    rotule(C2, 2.9)
    tuyau('Cable_col', [C1+V3((2.4, 3, -1)), C1+d*.5+V3((2.6, 3.8, 1.5)), C2+V3((2.4, 2.6, 2))], .4, FN)
with pris(tr_): tuyau('Cable_col', [V3((6, 6, 157)), V3((5, 4, 161)), C1+V3((2.4, 3, -1))], .4, FN)
with pris(cou2):
    for x in (-3.0, 3.0): bielle(C2+V3((x, 0, 0)), CT+V3((x, 0, 0)), UX, 1.6, 1.5, 1., AC)

# ================ TÊTE ================
with pris(tete):
    boite('Ame_tete', (0, -16, 169.8), (12.6, 11, 11.4), FN, 2.2)
    barre('Axe_tete', CT+V3((-6.4, 0, 0)), CT+V3((6.4, 0, 0)), 1.5, AC)
    # face : tôle crème plate, percée de l'oeil et de la bouche
    face = [(-7.6, 162.6), (-4.6, 161.2), (4.6, 161.2), (7.6, 162.6), (8, 175), (5.6, 177), (-5.6, 177), (-8, 175)]
    plaque('Face', [face, cercle(-1.5, 171, 4.4, 24), rectangle(8.4, 3.8, .8, 0, 164.4), cercle(5.3, 172.6, 1.3, 12)], .9, PF(-22.4), CR, .25)
    joint([(a, -22.5, b) for a, b in face], .55)
    for a, b in ((-6.6, 163.6), (6.6, 163.6), (-6.8, 175), (6.6, 168.4), (-6.8, 167)): vis((a, -22.9, b), -UY, .42, BZ)
    # joues
    for s in (-1, 1):
        plaque('Joue_tete', [[(-9.4*1, 163), (6, 163), (6, 174), (2, 176.6), (-9.4, 175)], cercle(-2, 169, 2.6, 14)], .7, PS(s*7.4, 1) if False else base3((s*7.4, -13, 0), UY, UX*s) if s > 0 else base3((s*7.4, -13, 0), -UY, UX*s) , TO if s < 0 else CR, .2) if False else None
        F = base3((s*7.5, -15.8, 169), UY*s, UX*s)
        plaque('Joue_tete', [rectangle(12, 12.4, 3), cercle(0, 0, 2.7, 16)], .7, F, TO if s < 0 else CR, .2)
        anneau('Pivot_joue', 1.3, 3.0, .8, F@Matrix.Translation((0, 0, .4)), BZ, 16)
        tour('Moyeu_joue', arrondir([(0, 0), (1.4, 0), (1.4, 1.2), (0, 1.5)], .3), F, LAI, 10)
        for a in (-4.4, 4.4):
            for b in (-4.6, 4.6): vis(F@V3((a, b, .35)), UX*s, .36, AC)
    # crâne : dos de tôle et contrepoids d'optique
    tour('Contrepoids', arrondir([(0, 0), (4.6, 0), (5, 1), (5, 3.4), (3.8, 4.4), (0, 4.8)], .5), repere((0, -10.6, 170), UY), FO, 20)
    couronne_vis(repere((0, -6.1, 170), UY), 3.0, 5, .4, -.2)
    boite('Calotte', (0, -15.5, 176.3), (13.6, 12, 1.6), TO, .6)
    # visière de modeleur : lame de fer-blanc qui fait ombre sur l'optique
    Mx = base3((-.5, -24.6, 177.2), UX, V3((0, -.2, 1)))
    plaque('Visiere', [[(-8.4, -4), (-5, -6), (5, -6), (9, -3), (8.4, 3.4), (-8.4, 3.4)]], .6, Mx, 'fer_blanc', .2)
    rivets_ligne(Mx@V3((-6.5, 2, .35)), Mx@V3((6.5, 2, .35)), Mx.to_3x3()@UZ, 2.6, .4, BZ)
    tour('Godet_huile', arrondir([(0, 0), (1.1, 0), (1.6, .8), (1.6, 2), (.9, 2.4), (0, 2.7)], .2), repere((3.4, -13, 176.8), UZ), LAI, 12)
    # oeil : douille profonde, lueur, iris à lamelles
    anneau('Douille', 3.8, 5.0, 3.0, repere((-1.5, -23.6, 171), -UY), LAI, 28)
    couronne_vis(repere((-1.5, -25.1, 171), -UY), 4.4, 6, .28, mat=FN)
    tour('Fond_oeil', [(3.9, 0), (0, 0)], repere((-1.5, -22.3, 171), -UY), FN, 20)
    tour('Iris', [(1.55, 0), (1.3, .5), (0, .7)], repere((-1.5, -22.2, 171), -UY), 'lampe', 14)
    anneau('Diaphragme_iris', 1.6, 2.6, .5, repere((-1.5, -22.45, 171), -UY), AC, 8)
    # second oeil, aveugle, bouché d'un tampon de bronze
    tour('Tampon', arrondir([(0, 0), (1.9, 0), (1.9, .6), (1.3, 1.0), (0, 1.1)], .2), repere((5.3, -22.7, 172.6), -UY), BZ, 14)
    trait((4.4, -24, 172.6), (6.2, -24, 172.6), .3, FN)
    # fourreaux de la coulisse
    for x in (-7.0, 4.0):
        barre('Fourreau', (x, -18.5, 167.4), (x, -25.5, 167.4), 1.05, BZ); anneau('Levre', .6, 1.35, .8, repere((x, -25.4, 167.4), -UY), LAI, 10)
    barre('Traverse', (-7, -20, 167.4), (4, -20, 167.4), .7, FN)
    # bouche : cadre de laiton, pavillon sombre derrière les lames
    plaque('Cadre_bouche', [rectangle(10, 5.2, 1, 0, 164.4), rectangle(8, 3.4, .6, 0, 164.4)], .6, PF(-23.1), LAI, .2)
    boite('Fond_bouche', (0, -21.8, 164.4), (8.6, .4, 4), 'trou', .1)
    barre('Manette', (7.7, -14, 164.5), (9.6, -17, 163), .45, LAI)
with pris(machoire):
    for k in range(5): boite('Lame_diaphragme', (-3+k*1.5, -23.35, 164.2), (.8, .6, 3.3), BZ, .2)
    boite('Barrette', (0, -23.8, 162.8), (8, .5, .7), AC, .15)
with pris(volet):
    an = [rad(a) for a in np.linspace(0, 180, 12)]
    plaque('Volet', [[(-1.5+4.7*math.cos(a), 175.0-.2+1.0*math.sin(a)*1.6) for a in an]+[(-1.5-4.7, 174.2), (-1.5-3.6, 173.0), (-1.5+3.6, 173.0), (-1.5+4.7, 174.2)]], .45, PF(-25.6), FN, .12)
    barre('Axe_volet', (-6.6, -25.3, 175.4), (3.6, -25.3, 175.4), .4, AC)
# trois lentilles empilées, sur deux tiges qui glissent dans les fourreaux
with pris(coul):
    for x in (-7.0, 4.0): barre('Tige_coulisse', (x, -20.5, 167.4), (x, -37.4, 167.4), .55, AP); tour('Butee', arrondir([(0, 0), (1, 0), (1, .9), (0, 1.1)], .2), repere((x, -37.2, 167.4), -UY), LAI, 10)
    for k, (y, r, m) in enumerate(((-28.4, 4.4, BZ), (-32.2, 3.8, LAM), (-36, 3.2, LAI))):
        c = V3((-1.5, y, 171)); anneau('Monture', r*.78, r, 1.3, repere(c, -UY), m, 28)
        tour('Lentille', [(r*.8, -.05), (r*.5, .35), (0, .5)], repere(c, -UY), 'verre', 18)
        tour('Lentille_dos', [(r*.8, .05), (r*.5, -.35), (0, -.5)], repere(c, UY*-1), 'verre', 18) if False else None
        for x in (-7.0, 4.0):
            dx = x-c.x; u = V3((dx, 0, -3.6)).normalized()
            barre('Bras_lentille', c+u*(r*.9), V3((x, y, 167.4)), .42, m); anneau('Collet', .5, .95, 1.2, repere((x, y, 167.4), -UY), m, 10)
        vis(c+V3((0, -.3, r*.9)), (0, -.3, 1), .35, FN)
    for k in range(6): boite('Cran_coulisse', (4.0, -27-k*1.1, 168.05), (.6, .25, .35), 'encre', 0)

# agrandissement de la tête et de tout ce qu'elle porte
bpy.context.view_layer.update()
S = Matrix.Translation(OT)@Matrix.Scale(KT, 4)@Matrix.Translation(-OT)
for o in list(tete.children_recursive):
    if o.type != 'EMPTY': o.matrix_world = S@o.matrix_world
# mise au point : la coulisse porte une crémaillère qui entraîne le pignon de tempe et sa roue de réglage
TM = .4; A = base3((11.2, GT((0, -19.5, 0)).y, GT((0, 0, 168.6)).z), UY, UX); qa = A.translation
B, ph = engrener(A, TM, 14, 22, math.atan2(-1.6, 6.9), 0); qb = B.translation
with pris(tete):
    for q in (qa, qb): barre('Essieu_tempe', (8.2, q.y, q.z), (11.9, q.y, q.z), .7, AP); vis((11.9, q.y, q.z), UX, .55, FN)
pgn = pivot('pignon_tempe', qa, tete, axe=UX); rtp = pivot('roue_tempe', qb, tete, axe=UX)
with pris(pgn): roue('Tempe_14', TM, 14, 1.2, A, LAI, 0, trou=.6)
with pris(rtp): roue('Tempe_22', TM, 22, 1.1, B@Matrix.Rotation(ph, 4, 'Z'), LAI, 0, trou=.6, bras=4)
with pris(coul):
    zc = qa.z+TM*7; e = GT((4.0, -28.4, 167.4))
    cremaillere('Cremaillere', TM, 12, 1.1, 1.0, base3((11.2, qa.y-1.5, zc), UY, -UX), AC)
    barre('Bras_cremaillere', (11.2, qa.y-8.6, zc+.7), e, .55, BZ)

# ================ ANCRES ================
ancre('regard', GT((-1.5, -37, 171)), -UY, parent=coul)
ancre('main', WR[-1]+V3((0, -11, -2)), -UY, parent=poi[-1], cote='droite')
ancre('interaction', (-9, -53, 100), (0, -1, 0), action='mesurer')
ancre('poste', (0, -75, 0), (0, 1, 0), metier='gardien de la plaque')
ancre('prise_vapeur', (-9, 25.5, 130), (0, 1, 0), parent=tr_)
ancre('prise_courant', (0, 12, 93), (0, 1, 0), parent=bas)

# ================ MOUVEMENT ================
def maj(): bpy.context.view_layer.update()
def doux(a, b, t): x = min(1, max(0, (t-a)/(b-a))); return x*x*(3-2*x)
def phase(t, a, b, c, d): return doux(a, b, t)*(1-doux(c, d, t))
def bras(s, W1, pli=(0, 1, -.3)):
    """pose le bras s pour que le poignet atteigne W1 (monde)"""
    maj(); S0, E0, W0 = SH[s], EL[s], WR[s]; S1 = epa[s].matrix_world.translation.copy()
    E1 = cinematique2(S1, W1, (E0-S0).length, (W0-E0).length, V3((s*.35, 0, 0))+V3(pli))
    orienter(epa[s], S0, E0, S1, E1); d = V3(W1)-E1; d.normalize(); orienter(cou_[s], E0, W0, E1, E1+d*(W0-E0).length); maj()
def main_dir(s, vers, k=1.):
    """oriente la main : les doigts visent 'vers' (monde), dosé par k"""
    maj(); P = poi[s].matrix_world.translation.copy(); Wm = poi[s].matrix_world.to_3x3(); W0 = anim._repos_monde(poi[s]).to_3x3(); cur = (Wm@W0.inverted())@V3((0, -1, 0))
    q = cur.rotation_difference(cur.slerp(V3(vers).normalized(), k) if k < 1 else V3(vers).normalized())
    poi[s].matrix_world = Matrix.Translation(P)@q.to_matrix().to_4x4()@Matrix.Translation(-P)@poi[s].matrix_world; maj()
def doigts(s, plie=0., ecart=0., seul=None):
    ds, pc = DOIGTS[s]
    for k, (a, b) in enumerate(ds):
        v = plie if seul is None or k == seul else plie+45
        tourner(a, x=v, z=ecart*(k-1)*s); tourner(b, x=v*1.2)
    tourner(pc, x=plie*.3, z=-s*plie*.5)
def poser_compas(P1, R_, k):
    """compas : de son crochet (k=0) à la position P1, orientation R_ (k=1)"""
    maj(); W0 = compas.matrix_world.copy(); h = W0.translation.copy(); Q = W0.to_quaternion(); q1 = R_.to_quaternion()@Q
    p = h.lerp(V3(P1), k); compas.matrix_world = Matrix.Translation(p)@Q.slerp(q1, k).to_matrix().to_4x4(); maj()
def ouvrir(a):
    """ouverture des branches, en degrés de demi-angle (repos 9)"""
    tourner(jA, x=OUV-a); tourner(jB, x=a-OUV)
def col(b=0., h=0., t=(0, 0, 0)): tourner(cou1, x=b); tourner(cou2, x=h); tourner(tete, x=t[0], y=t[1], z=t[2])
def lent(a):
    placer(coul, dy=a); g = math.degrees(-a/(TM*7)); tourner(pgn, z=g); tourner(rtp, z=-g*14/22)

def repos(t):
    w = onde(t); tourner(tr_, x=.8*onde(t, 2), z=1.2*w)
    k = phase(t, .08, .24, .78, .93)                    # la main droite va au compas
    col(3*k+1.2*onde(t, 2), 6*k, (4*k, 0, 14*k+5*onde(t)*(1-k)))
    cible = WR[-1].lerp(V3((-42, -17, 97)), k)
    bras(-1, cible, (0, 1, .1)); main_dir(-1, (.62, .65, -.45), k)
    bras(1, WR[1]+V3((0, 1.2*onde(t, 2, .2), 1.4*onde(t, 2))))
    # fermeture cran par cran : cinq claquements
    n = sum(doux(.28+i*.085, .28+i*.085+.022, t) for i in range(5))
    ouvrir(OUV-n*1.4+5*1.4*doux(.8, .9, t))
    doigts(-1, 10+22*k+sum(8*phase(t, .26+i*.085, .28+i*.085, .29+i*.085, .32+i*.085) for i in range(5)))
    doigts(1, 9+5*onde(t, 3))
    lent(-1.5*k); tourner(volet, x=-55*phase(t, .9, .92, .93, .96))
    placer(compas, ry=1.2*onde(t, 3)*(1-k))

def marche(t):
    b = (0, 1.0*onde(t, 1, .25), -5.2+1.6*abs(onde(t, 1, .0)))
    placer(bas, *b); maj()
    tourner(tr_, x=9+1.4*onde(t, 2, .1), z=3.0*onde(t), y=1.6*onde(t, 1, .25)); tourner(bas, z=0) if False else None
    for cu, ti, pi_, H, K, A, ph in ((cuD, tiD, piD, HD, KD, AD, 0.), (cuG, tiG, piG, HG, KG, AG, .5)):
        patte(cu, ti, pi_, H, K, A, t+ph, 55, 9, .5, (0, -1, 0), bassin=b)
    col(3+1.5*onde(t, 2, .3), -6, (-4, 0, -3*onde(t)))
    for s in (-1, 1):
        bras(s, WR[s]+(V3((-2, -4-7*onde(t), 1+2*abs(onde(t)))) if s < 0 else V3((3, 4+17*onde(t), -6+7*onde(t)*onde(t)+4*max(0, -onde(t)))))); doigts(s, 14+8*s*onde(t))
    lent(.6*onde(t, 2)); placer(compas, rx=10*onde(t, 2, .15), ry=3*onde(t, 1))

PM = V3((-9, -53, 140))
def travail(t):
    k = phase(t, .04, .22, .83, .98)                     # du crochet à la pièce et retour
    pose = doux(.22, .30, t)*(1-doux(.80, .85, t))       # les pointes se posent
    tourner(tr_, x=7*k); col(12*k, 10*k, (6*k+2*phase(t, .70, .73, .76, .79), 0, 6*k))
    lire = phase(t, .28, .36, .80, .85)
    lent(-4.5*lire); tourner(volet, x=-60*phase(t, .73, .75, .765, .79))
    P1 = PM+V3((0, 0, -4*pose))
    # main droite : d'abord au crochet, puis elle porte la tête du compas
    g = phase(t, .0, .09, .88, .99)
    maj(); h0 = compas.matrix_world.translation.copy(); h = h0.lerp(P1, k)
    bras(-1, WR[-1].lerp(h+V3((-2.5, 10.5, 6.5)), g), (0, .9, -.2)); main_dir(-1, (.18, -.86, -.48), g)
    doigts(-1, 8+30*g, -3*g)
    poser_compas(P1, Matrix.Rotation(rad(-8), 3, 'Z'), k)
    ouvrir(OUV+5*doux(.14, .27, t)*(1-doux(.8, .9, t)))
    bras(1, WR[1].lerp(V3((11, -36, 108)), k)); main_dir(1, (-.45, -.85, -.2), k); doigts(1, 9+14*k)

def salut(t):
    k = phase(t, .02, .28, .76, .98)
    # trois coups en triangle, comme sur une épaule
    T = [V3((-24, -54, 147)), V3((-14, -54, 147)), V3((-19, -54, 138.5))]
    centres = [.36, .52, .68]
    i = 0 if t < .44 else (1 if t < .60 else 2)
    cible = T[0]
    for j in range(1, 3): cible = cible.lerp(T[j], doux(centres[j]-.12, centres[j]-.05, t))
    coup = sum(phase(t, c-.045, c, c+.005, c+.055) for c in centres)
    tourner(tr_, x=3*k, z=-5*k); col(2*k, 3*k+4*coup, (3*coup, 0, -6*k))
    bras(-1, WR[-1].lerp(cible+V3((0, -6.5*coup, 0))+V3((0, 6, 0)), k), (0, .5, -.8)); main_dir(-1, (.08, -1, -.02), k)
    doigts(-1, 6+4*coup, 0, seul=1 if k > .5 else None) if k > .5 else doigts(-1, 8+30*k)
    bras(1, WR[1]+V3((-2*k, 8*k, -6*k))); doigts(1, 9+10*k); lent(2.*k)

def parle(t):
    o = max(0, onde(t, 5))*.9+max(0, onde(t, 8, .2))*.5
    placer(machoire, dz=-1.3*o)
    tourner(tr_, x=1.5*onde(t, 1), z=2*onde(t, 1, .2)); col(3*onde(t, 2), 4*onde(t, 3, .1), (3*onde(t, 2, .3), 4*onde(t), 8*onde(t, 1)))
    lent(-1.2+1.2*onde(t, 2)); tourner(volet, x=-55*phase(t, .55, .57, .58, .62))
    g = phase(t, .08, .3, .7, .92)
    bras(1, WR[1].lerp(V3((24, -34, 122)), g)+V3((0, 0, 2.5*g*onde(t, 4)))); main_dir(1, (.1, -.8, .55), g); doigts(1, 9-4*g+6*g*onde(t, 4), 5*g)
    bras(-1, WR[-1]+V3((0, 0, 1.2*onde(t, 2)))); doigts(-1, 10+4*onde(t, 3))

def froid(t):
    f = onde(t, 14)*.35; lent_ = onde(t)
    b = (0, 2, -7+.5*lent_); placer(bas, *b); maj()
    for cu, ti, pi_, H, K, A in ((cuD, tiD, piD, HD, KD, AD), (cuG, tiG, piG, HG, KG, AG)):
        H1 = H+V3(b); K1 = cinematique2(H1, A, (K-H).length, (A-K).length, (0, -1, 0)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A); maj()
        W = anim._repos_monde(pi_); pi_.matrix_world = W; maj()
    tourner(tr_, x=10+1.2*lent_+f*.4); col(9, 9+f, (9+2*lent_, 0, f*3))
    for s in (-1, 1):
        bras(s, V3((s*13, -25+f, 116+lent_)), (s*.6, .7, -.4)); main_dir(s, (-s*.8, -.55, -.1)); doigts(s, 38+f*6)
    lent(5.5); tourner(volet, x=-34-4*lent_)

cycle('repos', 6.0, repos)
cycle('marche', 1.3, marche, avance=1.1)
cycle('travail', 6.0, travail)
cycle('salut', 2.8, salut, boucle=False)
cycle('parle', 3.2, parle)
cycle('froid', 5.0, froid)

exporter(dict(titre='Cyprien Surcote', espece='Ouvré gabarit série IV', metier='gardien de la Plaque sans visage, ancien modeleur', resume='Il mesure avant de dire bonjour et s\'est trouvé 2 mm de trop.', fiche='docs/societe/factions/culte-du-premier-moule.md'), taille=(0, 0, 179), tolerer=('Graduation', 'Trace', 'Texte'))
