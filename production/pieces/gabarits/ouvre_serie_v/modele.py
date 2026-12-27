"""Ouvré commun de série V. Silhouette en tonneau : tronc riveté rouge minium, tête rentrée derrière une grille, courtes jambes à genoux inversés.
Bras droit d'origine, gros et court ; bras gauche greffé d'une autre série, long, vert. Trois cheminées dépareillées et l'accumulateur en travers du dos.
Côté droit de la créature = x négatif. Avant = -Y."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
import numpy as np
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('ouvre_serie_v', 'creature', tol=.055)
import base, meca, anim

ROUGE, NOIR, LAI, LAM, CUI, BRO, ACI = 'peinture_rouge', 'fer_noir', 'laiton', 'laiton_mat', 'cuivre', 'bronze', 'acier'
H = (1, -1)
def rad(a): return math.radians(a)

# ------------------------------------------------ mêmes organes que l'atelier, facettes comptées pour la foule
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    V = []; F = []; r = float(r)
    for p, d in zip(P, N):
        Q = repere(p, d); b = len(V); m = 5 if r > .55 else 4; w = 6.2832/m
        if r <= .5: V += [Q@V3((0, 0, r*.75))]+[Q@V3((1.15*r*math.cos(i*1.5708), 1.15*r*math.sin(i*1.5708), -.15*r)) for i in range(4)]; F += [(b, b+1+i, b+1+(i+1) % 4) for i in range(4)]; continue
        V += [Q@V3((k*r*math.cos(i*w), k*r*math.sin(i*w), z*r)) for k, z in ((.7, .55), (1.1, -.2)) for i in range(m)]; F += [tuple(b+i for i in range(m))]+[(b+i, b+m+i, b+m+(i+1) % m, b+(i+1) % m) for i in range(m)]
    return maillage(nom, V, F, mat, lisse=80.) if V else None
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    mat = 'fonte' if mat == 'acier' else mat
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); a = r*1.25; b = r*1.1
    V = [F@V3((x*a, y*a, z)) for z, k in ((-.4*r, 1), (.6*r, .88)) for x, y in ((-k,-k), (k,-k), (k,k), (-k,k))]
    o = maillage('Vis', V, [(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=30.)
    if tete == 'fendue': maillage('Fente', [F@V3((x, y, z)) for x, z in ((-r*1.2,r*.42), (0,r*.68), (r*1.2,r*.42)) for y in (-r*.2, r*.2)], [(0,2,3,1), (2,4,5,3)], 'trou')
    return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.45,-.4), (r*.45,r*.6), (r*.95,r*.8), (r*.95,r*1.5), (r*.6,r*2.4), (0,r*2.6)], repere(p, n), 'laiton', 6)
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0,-h), (r*.78,-h), (r,-h+r*.16), (r,-h*.42), (r*.85,-h*.34), (r*.85,h*.34), (r,h*.42), (r,h-r*.16), (r*.78,h), (0,h)], repere(p, ax), mat, 8)
    for s in (1,-1):
        F = repere(p+ax*s*h, ax*s); tour('Chapeau', [(r*.55,-.1), (r*.52,r*.12), (r*.2,r*.12), (r*.18,r*.28), (0,r*.28)], F, 'acier', 6)
        for i in range(3): vis(F@V3((r*.38*math.cos(i*2.09+.4), r*.38*math.sin(i*2.09+.4), r*.12)), ax*s, r*.085, 'fer_noir')
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.4, r*.11))
def verin(p, q, D=4.4, tige=1.8, sortie=.45, mat='fer_noir', prises=True, pivots=None):
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.8; b1 = b0+(L-b0-r)*(1-sortie); F = repere(p, d); ax = d.orthogonal().normalized(); av = set(bpy.data.objects)
    tour('Fut', [(0,b0-r*.2), (r*.9,b0-r*.2), (r*1.18,b0+r*.1), (r,b0+r*.6), (r,b1-r*.75), (r*1.2,b1-r*.65), (r*1.2,b1-r*.05), (r*.75,b1), (0,b1)], F, mat, 9)
    tour('Presse_etoupe', [(r*.8,b1-.1), (r*.8,b1+r*.35), (tige*.6,b1+r*.5), (tige*.4,b1+r*.5)], F, 'laiton', 6)
    ch = lambda c: tour('Chape', [(0,-r*.6), (r*.75,-r*.6), (r*.75,r*.6), (0,r*.6)], repere(c, ax), 'acier', 7); ch(p)
    s = (-UY-d*(-UY).dot(d)).normalized()
    for t in (b0+r*.3, b1-r*.35): tour('Raccord', [(.5,-.2), (.75,.4), (.75,1.1), (0,1.2)], repere(p+d*t+s*r, s), 'laiton', 5)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); tour('Tige', [(0,0), (tige/2,0), (tige/2,L-(b0+(b1-b0)*.4)-r*.3), (0,L-(b0+(b1-b0)*.4)-r*.3)], repere(p+d*(b0+(b1-b0)*.4), d), 'acier_poli', 7); ch(q); tg = set(bpy.data.objects)-av
    if pivots: anim.viser(corps, pivots[0], p, pivots[1], q); anim.viser(tg, pivots[1], q, pivots[0], p)
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=2):
    p, q = V3(p), V3(q); L = (q-p).length; th = np.linspace(-np.pi/2, np.pi/2, 6)
    C = [(L+r1*math.cos(a), r1*math.sin(a)) for a in th]+[(-r0*math.cos(a), -r0*math.sin(a)) for a in th]; Hs = [C]; a, b = r0*1.25, L-r1*1.25; s = (b-a)/max(trous, 1)
    for i in range(trous): x0 = a+s*(i+.12); x1 = a+s*(i+.88); w = lambda x: (r0+(r1-r0)*x/L)*.5; Hs.append([(x0,-w(x0)), (x1,-w(x1)*.4), (x1,w(x1)), (x0,w(x0)*.4)])
    return plaque('Longeron', Hs, ep, base3(p+V3(axe).normalized()*dec, q-p, axe), mat, .15)
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    tuyau('Flexible', pts, r, mat, n=5)
    for a_, b_ in ((pts[0], pts[1]), (pts[-1], pts[-2])): tour('Raccord', [(r*1.45,0), (r*1.45,r*1.8), (r*1.1,r*2.2), (0,r*2.2)], repere(a_, V3(b_)-V3(a_)), 'laiton', 6)
def cheminee(p, h, r, mat='tole', brides=3, pavillon=True):
    F = repere(p, UZ); tour('Cheminee', [(r,0), (r,h*.86), (r*1.35,h), (r*1.05,h), (r*.8,h*.9)], F, mat, 11); tour('Conduit', [(0,h*.9), (r*.86,h*.9)], F, 'trou', 9)
    for z in (h*.2, h*.62): tour('Bride_ch', [(r*1.35,z-1), (r*1.35,z+1), (r,z+1.4)], F, 'fonte', 11)
base.rivets = rivets; meca.vis = vis; meca.graisseur = graisseur

# ------------------------------------------------ galbe du tonneau
Z_T = [66, 70, 80, 96, 110, 122, 130, 135]
R_T = [27, 31, 38.5, 41.5, 40, 36, 31.5, 28]
EY = .85; CY = 1.5
def ray(z): return float(np.interp(z, Z_T, R_T))
def pt(a, z, d=0.):
    r = ray(z)+d; return V3((r*math.sin(a), CY-(r*EY if d == 0 else (ray(z)*EY+d))*math.cos(a), z))
def nor(a, z):
    dr = (ray(z+1)-ray(z-1))/2; return V3((math.sin(a)*EY, -math.cos(a), -dr*EY)).normalized()
def coque(z0, z1, d, nu=190, nv=62):
    def fn(u, v):
        a = 2*np.pi*u; z = z0+(z1-z0)*v; r = np.interp(z, Z_T, R_T)+d; bombe = 1+.008*np.cos(a*14)**8
        return np.stack([r*bombe*np.sin(a), CY-(np.interp(z, Z_T, R_T)*EY+d)*bombe*np.cos(a), z], 1)
    return surface(fn, nu, nv)
def sdf(P, a0, z0, hw, hh, rc=4.):
    """distance signée (cm) à une fenêtre arrondie centrée à l'angle a0, cote z0 : négative dedans"""
    a = np.arctan2(P[:,0], -(P[:,1]-CY)/EY); da = (a-a0+np.pi) % (2*np.pi)-np.pi; s = da*np.interp(P[:,2], Z_T, R_T)*.93
    qx = np.abs(s)-(hw-rc); qz = np.abs(P[:,2]-z0)-(hh-rc)
    return np.hypot(np.maximum(qx, 0), np.maximum(qz, 0))+np.minimum(np.maximum(qx, qz), 0)-rc

# ------------------------------------------------ pivots
BAS = pivot('bassin', (0, 4, 62))
TRONC = pivot('tronc', (0, 3, 68), BAS)
TETE = pivot('tete', (0, -12, 111), TRONC)

# ------------------------------------------------ bassin : berceau de fer, couronne et hanches
with pris(BAS):
    boite('Berceau', (0, 5, 62), (30, 24, 9), NOIR, 1.5)
    tour('Couronne', [(0,0), (20,0), (21,1), (21,3.4), (19.5,4.2), (0,4.2)], repere((0,CY,64), UZ), BRO)
    couronne_vis(repere((0,CY,64), UZ), 20.2, 14, .7, 3.4, ACI)
    boite('Traverse', (0, 5, 62), (48, 9, 7), NOIR, 1.2)
    for s in H:
        tourillon((s*21, 4, 62), UX, 7, 9, LAM)
        boite('Joue', (s*17, 6, 61), (3, 18, 13), NOIR, .6)
        for dy in (-5, 5): vis((s*18.6, 6+dy, 58), (s,0,0), .8)
    cheville = [(-9, -6.8, 60), (9, -6.8, 60)]
    for p in cheville: graisseur(p, -UY, .7)
    # collecteur d'huile sous le bassin
    barre('Collecteur', (-11, 16, 57), (11, 16, 57), 3.2, LAI, .4)
    for s in H: tour('Bouchon', [(3.6,0), (3.6,2), (2,2.4), (0,2.4)], repere((s*11,16,57), (s,0,0)), BRO, 8)

# ------------------------------------------------ tronc-tonneau
FEN = dict(tete=(0., 112., 19.5, 13.5), ventre=(rad(33), 85., 11., 11.), dos=(rad(196), 118., 9., 8.))
with pris(TRONC):
    P, N, T = coque(68, 134, 0., 112, 38)
    f = np.full(len(P), 1e3)
    for (a0, z0, hw, hh) in FEN.values(): f = np.minimum(f, sdf(P, a0, z0, hw, hh))
    tole('Tonneau', P, N, T, f, ROUGE, base=.1, ep=.7, r=.7, riv=(2.2, 7.0, .66), graine=5, bosse=.35, rmat=BRO)
    # fond et dessus
    def ell(nom, z, r, mat, ep=1.6, d=0.):
        plaque(nom, [[(r*math.cos(t), r*EY*math.sin(t)) for t in np.linspace(0, 2*np.pi, 40, endpoint=False)]], ep, Matrix.Translation((0, CY, z)), mat, .3)
    ell('Fond', 68.4, 29.5, NOIR, 2.4); ell('Dessus', 134.2, 28.6, NOIR, 1.8)
    def dome(u, v):
        a = 2*np.pi*u; r = 27*np.cos(v*1.42); z = 134.6+10.5*np.sin(v*1.42)
        return np.stack([r*np.sin(a), CY-r*EY*np.cos(a), z], 1)
    Pd, Nd, Td = surface(dome, 60, 16)
    tole('Calotte', Pd, Nd, Td, Pd[:,2]-134.0, ROUGE, ep=.5, r=.6, riv=(1.8, 6.4, .58), graine=11, bosse=.2)
    tour('Bouchon_dome', [(5.4,-1), (5.4,1.2), (3.6,2.2), (1.4,2.4), (1.4,3.8), (0,4)], repere((0,CY,144.6), UZ), BRO, 10)
    # trois cercles de fer, rivetés
    for z, h, m in ((73.5, 4.6, NOIR), (99, 3.6, NOIR), (128.5, 4.2, NOIR)):
        angs = np.linspace(-np.pi, np.pi, 34, endpoint=False)
        pts = [pt(a, z, 1.5) for a in angs]
        if z == 99: pts = [p for p, a in zip(pts, angs) if abs(a) > rad(3)]   # le cercle passe sous la tête
        balayage('Cercle', pts, [(-.7,-h/2), (.8,-h/2), (1.15,0), (.8,h/2), (-.7,h/2)], m, ferme=True)
        for k in range(18):
            a = -np.pi+(k+.5)*2*np.pi/18; p = pt(a, z, 2.55); rivets([p], [nor(a, z)], .85, BRO if k % 7 else ACI)
    # couvre-joints verticaux
    for a in (rad(-52), rad(-112), rad(72), rad(128), rad(180)):
        zs = np.linspace(70, 132, 16)
        if abs(a-rad(180)) < .1: zs = np.linspace(70, 108, 10)
        balayage('Couvre_joint', [pt(a, z, .8) for z in zs], [(-1.7,-.5), (1.7,-.5), (1.5,.45), (-1.5,.45)], ROUGE if a != rad(72) else 'tole', haut=nor(a, 100))
        for z in zs[1:-1:3]:
            for da in (-.028, .028): rivets([pt(a+da, z, 1.05)], [nor(a, z)], .46, BRO)
    # pièce rapportée de tôle rouillée, mal découpée, et ses vis
    Pp, Np_, Tp = coque(75, 98, 1.0, 120, 36)
    fp = -sdf(Pp, rad(-84), 86.5, 11.5, 8.5, 3.)
    tole('Rustine', Pp, Np_, Tp, fp, 'tole_rouillee', ep=.45, r=.5, riv=None, graine=8, bosse=.3)
    for da, dz in ((-.23,-6.2), (-.23,6.2), (.23,-6.2), (.23,6.2), (0,6.4), (0,-6.4)):
        a = rad(-84)+da; vis(pt(a, 86.5+dz, 1.6), nor(a, 86.5+dz), .75, ACI, 'fendue' if dz > 0 else 'carree')
    # bande de travée repeinte et matricule
    def gravure(txt, a, z, h, mat='encre', d=1.0):
        n = nor(a, z); F = base3(pt(a, z, d), UZ.cross(n), n); texte(txt, F, h, mat)
    def plaq(a, z, w, h, lignes, mat=LAM, d=1.2):
        n = nor(a, z); p = pt(a, z, d); plaque_id(p, n, lignes, w, h, mat)
    plaq(rad(-27), 91.5, 23, 10.4, [('V-0911', 3.8), ('PROPRIÉTÉ', 2.0), ('DE LA FONDERIE', 1.7)])
    # plastron de service ivoire à point de braise, pendu de travers
    n = nor(rad(-46), 112); F = base3(pt(rad(-47), 114, 1.15), UZ.cross(n)+UZ*.1, n)
    plaque('Plastron', [rectangle(8, 5, .8)], .5, F, 'email_blanc', .1); texte('3', F@Matrix.Translation((-1.1,0,.34)), 3.2)
    tour('Point_braise', [(1,0), (.8,.3), (0,.45)], F@Matrix.Translation((2.3,0,.2)), 'encre_rouge', 10)
    for x in (-3.3, 3.3): vis(F@V3((x, 1.7, .2)), n, .45, ACI)

# ------------------------------------------------ alcôve de la tête, visière et grille
with pris(TRONC):
    boite('Alcove_fond', (0, -5, 112), (43, 2, 32), NOIR, .3)
    boite('Alcove_sol', (0, -17, 97.6), (38, 25, 2), NOIR, .3); boite('Alcove_ciel', (0, -17, 126.4), (38, 25, 2), NOIR, .3)
    for s in H:
        boite('Alcove_joue', (s*20.5, -15, 112), (2, 21, 30), NOIR, .3)
    # cadre boulonné autour de l'ouverture
    cad = [pt(rad(a), z, 1.4) for a, z in ((-29,99.5), (-15,98.3), (0,98), (15,98.3), (29,99.5), (31.5,105), (31.5,119), (29,124.6), (15,126), (0,126.4), (-15,126), (-29,124.6), (-31.5,119), (-31.5,105))]
    balayage('Cadre_grille', cad, [(-1.6,-1.1), (1.6,-1.1), (1.3,1.1), (-1.3,1.1)], LAI, haut=-UY, ferme=True)
    for k, p in enumerate(cad): vis(p+V3((0,-1.2,0)), -UY, .85, ACI, 'carree' if k % 3 else 'fendue')
    # visière de tôle qui ombre les yeux
    for k, (ae, m) in enumerate(((-30, ROUGE), (-10, ROUGE), (10, 'tole_rouillee'), (30, ROUGE))):
        a0, a1 = rad(ae-10.2), rad(ae+10.2)
        V = []; F_ = []
        for a in np.linspace(a0, a1, 5):
            out = 8.5*math.cos(a*1.6)+1.5
            V += [pt(a, 129.6, .6), pt(a, 125.4, out), pt(a, 123.8, out-.6), pt(a, 127.2, .4)]
        for i in range(4):
            q = i*4
            F_ += [(q,q+4,q+5,q+1), (q+1,q+5,q+6,q+2), (q+2,q+6,q+7,q+3)]
        F_ += [(0,1,2,3), (16,19,18,17)]
        maillage('Visiere', [tuple(v) for v in V], F_, m, lisse=40.)
        rivets([pt(rad(ae), 130, .9)], [nor(rad(ae), 130)], .9, BRO)
    # grille : barreaux de fer inégaux, un tordu, et deux traverses
    for i, ax_ in enumerate((-27, -20.5, 1.2, 23, 28)):
        a = rad(ax_); p0 = pt(a, 98.6, 3.6); p1 = pt(a, 125.6, 3.6); mil = p0.lerp(p1, .5)+V3((0,-1.8,0))
        if i == 2: mil += V3((2.0, -.8, 0))
        if i in (0, 4): mil = p0.lerp(p1, .5)
        tuyau('Barreau', [p0, p0.lerp(mil, .6)+V3((0,-.7,0)), mil, p1.lerp(mil, .6)+V3((0,-.7,0)), p1], .72, NOIR, n=4, lisse=False)
    tuyau('Traverse_grille', [pt(rad(a), 100.6, 4.8) for a in (-31, -20, -8, 4, 16, 26, 31)], .7, NOIR, n=5, lisse=False)
    for a in (-31, 31): tour('Gond', [(1.5,-2.4), (1.5,2.4), (.7,2.8), (0,2.8)], repere(pt(rad(a), 118 if a < 0 else 112, 2.0), UZ), BRO, 8)

# ------------------------------------------------ tête : boisseau de laiton mat, yeux dépareillés, volets
EG = V3((-7.2, -23.2, 113.2)); ED = V3((8.6, -22.4, 115.4))
with pris(TETE):
    barre('Col', (0,-1,108), (0,-14,110), 5, NOIR, .6)
    tour('Boisseau', arrondir([(0,0), (10.5,0), (13.5,3), (14.2,12), (12.6,18), (7,22), (0,23)], 1.2), repere((0,-10,100), UZ), BRO, 14)
    boite('Front', (0, -20.5, 117), (29, 5, 7.5), LAM, 2.2)
    boite('Arete', (0, -23.3, 119.6), (27, 1.6, 2.6), NOIR, .5)
    for x in (-13, -4.5, 3, 13): rivets([(x, -23.05, 115.3)], [-UY], .65, ACI)
    # oeil gauche de l'image : grand diaphragme ambré
    F = repere(EG, -UY)
    tour('Orbite_g', [(7.4,-4), (7.4,.6), (6.8,1.6), (5.6,1.6), (5.2,.4), (0,.4)], F, LAI, 24)
    tour('Lentille_g', [(5.0,0), (4.6,1.0), (3.0,1.9), (0,2.3)], F, 'verre_ambre', 24)
    tour('Iris_g', [(3.3,0), (2.9,.9), (1.6,1.0)], repere(EG+V3((0,-1.5,0)), -UY), NOIR, 16)
    tour('Pupille_g', [(1.7,0), (1.4,1.3), (0,1.7)], repere(EG+V3((0,-1.5,0)), -UY), 'lampe', 12)
    couronne_vis(F, 6.55, 8, .45, 1.55, ACI)
    for k in range(5):                                            # lames du diaphragme
        t = rad(k*72+10); maillage('Lame', [tuple(F@V3((5.2*math.cos(t+d), 5.2*math.sin(t+d), 2.05))) for d in (0, .55)]+[tuple(F@V3((2.6*math.cos(t+1.2), 2.6*math.sin(t+1.2), 2.35)))], [(0,1,2)], NOIR)
    # oeil droit : petit, rond, rouge, sur une plaque rapportée
    boite('Rapport_oeil', (8.8, -21.6, 114.8), (12.4, 1.6, 12), 'tole', .5)
    for dx in (-5, 5):
        for dz in (-4.8, 4.8): vis((8.8+dx, -22.5, 114.8+dz), -UY, .55, ACI)
    F = repere(ED, -UY)
    tour('Orbite_d', [(5.1,-2), (5.1,2.0), (4.2,3.0), (3.7,1.4), (0,1.4)], F, NOIR, 16)
    tour('Lentille_d', [(3.7,1), (3.5,2.5), (2.6,3.6), (1.3,4.2), (0,4.4)], F, 'signal_rouge', 16)
    tour('Pupille_d', [(1.05,3.9), (.8,4.6), (0,4.75)], F, NOIR, 10)
    tour('Cerclage_d', [(4.9,1.9), (4.9,2.9), (4.0,3.3), (3.7,2.5)], F, LAI, 16)
    barre('Cage_oeil', (ED.x-4.4, -27.4, ED.z+2.4), (ED.x+4.4, -27.4, ED.z+2.4), .3, NOIR, .05)
    for dx in (-4.4, 4.4): barre('Cage_patte', (ED.x+dx, -24.6, ED.z+2.4), (ED.x+dx, -27.5, ED.z+2.4), .3, NOIR, .05)
    # mâchoire à anches : la voix
    boite('Caisse_voix', (0, -21.6, 103.4), (19, 4, 6.4), NOIR, 1.2)
    for x in np.arange(-7, 7.1, 2.33): boite('Anche', (float(x), -23.8, 103.4), (1.0, .9, 4.8), LAI, .2)
    for s in H: tourillon((s*13.5, -15, 109), UX, 3.2, 3.6, BRO, gr=False)
    tuyau('Cable_tete', [(-9,-9,101), (-15,-12,101), (-17,-8,105)], .7, NOIR, n=6); tuyau('Cable_tete2', [(10,-9,103), (16,-10,101), (17,-7,106)], .5, CUI, n=6)
VOL_G = pivot('volet_g', (EG.x, -27.8, 122.8), TETE, UX)
VOL_D = pivot('volet_d', (ED.x, -27.8, 122.8), TETE, UX)
for p, x, w, z, o in ((VOL_G, EG.x, 14, 122.8, -1), (VOL_D, ED.x, 11, 122.8, 1)):
    with pris(p):
        barre('Axe_volet', (x-w/2-.6, p.matrix_world.translation.y, z), (x+w/2+.6, p.matrix_world.translation.y, z), .7, ACI, .15)
        y = p.matrix_world.translation.y
        bas = lambda dx: -3.3-1.5*o*dx/(w/2)          # bord bas incliné : un regard las
        maillage('Volet', [(x-w/2, y-.2, z), (x+w/2, y-.2, z), (x+w/2, y-.9, z+bas(w/2)+.8), (x+w/2-2, y-1.1, z+bas(w/2-2)), (x-w/2+2, y-1.1, z+bas(-w/2+2)), (x-w/2, y-.9, z+bas(-w/2)+.8)], [(0,1,2,3,4,5)], NOIR)
        barre('Ourlet_volet', (x-w/2+2, y-1.2, z+bas(-w/2+2)), (x+w/2-2, y-1.2, z+bas(w/2-2)), .42, LAI, .1)
with pris(TETE):
    for x, z, w in ((EG.x, 122.8, 14), (ED.x, 122.8, 11)):
        for s in H: boite('Palier_volet', (x+s*(w/2+.5), -24.8, z), (1.6, 5.4, 1.8), LAM, .25)
    lampe((EG.x, -27, EG.z), 6, (1.0, .55, .15), 1.8, groupe='signal'); lampe((ED.x, -26.5, ED.z), 3, (1.0, .1, .05), 1.0, groupe='signal')
    ancre('regard', (0.5, -26.5, 114), (0,-1,0))

TETE.location.y -= 3.; bpy.context.view_layer.update(); TETE['repos'] = [list(q) for q in TETE.matrix_local]

# ------------------------------------------------ ventre ouvert : train d'engrenages du multiplicateur
with pris(TRONC):
    a = rad(33); n = V3((math.sin(a)*EY, -math.cos(a), 0)).normalized(); c = pt(a, 85, 0.); tx = UZ.cross(n).normalized()
    def R_(x, z, d): return c+tx*x+UZ*z+n*(d+2.6)
    F = base3(R_(0,0,-7.2), tx, n)
    plaque('Platine_ventre', [rectangle(25, 25, 5)], 1.4, F, BRO, .3)
    for s in H:
        for q in H:
            barre('Entretoise', R_(s*10.6, q*10.6, -7), R_(s*10.6, q*10.6, .6), 1.0, BRO, .2); vis(R_(s*10.6, q*10.6, .9), n, .7, ACI)
    A = base3(R_(-3.5, 3.4, -3.4), tx, n)
    axes, w = train('Ventre', A, [(.4,13,32,rad(-46)), (.4,12,20,rad(-158))], .12, (LAM, LAI, CUI), ep=1.3)
    for q, m in zip([e for e in ENGRENAGES if e['o'].name.startswith('Ventre_')], (LAI, LAI, CUI, LAM)): q['o'].data.materials[0] = M[m]   # laiton, pas acier : se lit dans l'ombre
    tour('Veilleuse', [(1.5,0), (1.2,.8), (0,1.1)], base3(R_(5.5, 6, -6.7), tx, n), 'braise', 10)
    anim.lampe(R_(4, 5, -.5), 3.5, (1.0, .55, .2), .7, groupe='signal')
    for q in axes:
        p = q.translation; barre('Axe_ventre', p-n*4, p+n*2.6, .9, ACI, .2); tour('Palier_v', [(2,0), (2,.8), (1.2,1.4), (0,1.4)], repere(p-n*3.9, n), BRO, 10)
    jonc = [R_(x, z, 1.7) for x, z in ((-8,-11.4), (8,-11.4), (11.4,-8), (11.4,8), (8,11.4), (-8,11.4), (-11.4,8), (-11.4,-8))]
    balayage('Lunette_ventre', jonc, [(-1.2,-.9), (1.2,-.9), (.9,.9), (-.9,.9)], LAI, haut=n, ferme=True)
    for p in jonc: vis(p+n*.9, n, .6, ACI)
    # manomètre de poitrine et volet (K-C07)
    a = rad(-34); n2 = nor(a, 80); c2 = pt(a, 80.5, 2.6)
    barre('Pied_mano', c2-n2*3.4, c2, 3.4, BRO, .4); cadran(repere(c2, n2), 7.0, 20, 16, 9.5, animer=(.04, 1.7))
    tuyau('Prise_mano', [pt(a, 73.6, 2.2), c2+V3((0,-.6,-6.4)), c2+V3((0,1,-2))], .8, CUI, n=6)
    # robinet de purge sous le ventre
    barre('Bec_purge', (-9, -23, 71), (-9, -35, 69.5), 1.4, LAI); volant((-9, -33, 73.4), UZ, 3.0, ROUGE, 4)
    barre('Tige_purge', (-9,-33,69.8), (-9,-33,73.4), .7, ACI)
    vapeur((-9, -36, 69), (0,-.6,-1), .25, .05, .5, rythme=.14)
    graisseur(pt(rad(62), 76, .9), nor(rad(62), 76), 1.0); graisseur(pt(rad(-62), 108, .9), nor(rad(-62), 108), .9)

# ------------------------------------------------ dos : accumulateur, batterie, condenseur, cheminées, train mural
with pris(TRONC):
    AZ, AY = 93, 44
    F = repere((-30, AY, AZ), UX)
    tour('Accumulateur', arrondir([(0,0), (5,.4), (9.6,2.6), (11,6), (11,44), (9.6,47.4), (5,49.6), (0,50)], 1.0), F, 'peinture_noire', 16)
    for h, m in ((7, LAI), (19, LAM), (31, LAM), (43, LAI)):
        tour('Frette', [(11.1,h-1.4), (11.9,h-1), (11.9,h+1), (11.1,h+1.4)], F, m, 18)
        rivets([F@V3((11.9*math.cos(t), 11.9*math.sin(t), h)) for t in np.linspace(0, 2*np.pi, 11, endpoint=False)], [F.to_3x3()@V3((math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 2*np.pi, 11, endpoint=False)], .6, BRO)
    for x in (-23, 9):
        boite('Sellette', (x, 37, AZ-11), (5, 16, 5), NOIR, .7); boite('Sangle_haute', (x, 36, AZ+10), (3.4, 13, 3), NOIR, .5)
        for z in (AZ-9, AZ+11): vis((x, 33.4, z+.4), UZ, .7)
    # soupape de sûreté et prise vapeur
    barre('Col_soupape', (-3, AY, AZ+10), (-3, AY, AZ+18), 2.4, LAI, .4)
    tour('Soupape', [(0,0), (3.6,0), (3.6,2.4), (2.2,3.4), (0,3.4)], repere((-3,AY,AZ+17), UZ), BRO, 10)
    barre('Levier_soupape', (-3, AY, AZ+20.6), (7, AY, AZ+20.6), .7, ACI); tour('Poids', [(0,0), (2,0), (2,3.2), (0,3.2)], repere((7,AY,AZ+18), UZ), 'fonte', 10)
    vapeur((-3, AY, AZ+23), (0,.3,1), .4, .07, .7, rythme=.1)
    Fp = repere((-31, AY, AZ), (-1,0,0))
    tour('Bride_injection', [(5,-2), (5,1), (6.4,1.2), (6.4,3), (4,3.2), (3,5.6), (2,5.6), (2,3.5), (0,3.5)], Fp, BRO, 16); couronne_vis(Fp, 5.2, 6, .7, 2.9, ACI)
    tour('Obturateur', [(1.9,3.5), (1.9,4), (0,4.2)], Fp, 'trou', 12)
    ancre('prise_vapeur', (-37, AY, AZ), (-1,0,0))
    cadran(repere((12, AY+12.4, AZ+9), (.2,1,.45)), 4.4, 20, 16, 11, animer=(.03, 2.3))
    barre('Pied_cadran', (10.5, AY+4, AZ+4), (12.4, AY+14.4, AZ+9.9), 1.4, LAI)
    # batterie, sanglée bas sous l'accumulateur, côté gauche
    boite('Batterie', (10, 38, 76), (24, 14, 14), 'peinture_noire', 1.4)
    boite('Couvercle_bat', (10, 38, 83.6), (25.4, 15.4, 2), NOIR, .5)
    for x in (2, 18):
        tour('Borne', [(1.8,0), (1.8,2), (1,2.3), (1,3.6), (0,3.6)], repere((x,40,84.4), UZ), CUI, 8)
        boite('Sangle_bat', (x, 38, 76), (2.6, 15, 15), LAM, .3)
    tuyau('Cable_bat', [(2,40,87), (-4,40,89), (-9,33,86), (-11,27,88)], .8, 'bitume', n=6)
    tuyau('Cable_bat2', [(18,40,87), (24,37,92), (25,30,98), (21,24,101)], .8, 'bitume', n=6)
    for x in (4, 16): boite('Prise_bat', (x, 45.4, 74), (3, 1.6, 5), CUI, .4)
    plaque_id((10, 45.2, 80.5), (0,1,0), [('24 V  N° 6', 1.6)], 12, 2.8)
    ancre('prise_courant', (10, 47, 74), (0,1,0))
    # trois cheminées (K-C06) : fer, cuivre, laiton, inégales
    for x, y, z0, h, r, m, br in ((-17, 24, 128, 54, 4.4, NOIR, 'fonte'), (-6, 29, 128, 40, 3.2, CUI, BRO), (4, 27, 130, 27, 2.6, LAI, ACI)):
        cheminee((x, y, z0), h, r, m, 2)
        tuyau('Coude_chem', [(x*.7, y-9, z0-12), (x, y-2, z0-6), (x, y, z0+2)], r*.9, m, n=8)
        for dz in (8, h-12): tour('Collier_ch', [(r*.95,-.2), (r+1.1,.3), (r+1.1,1.7), (r*.95,2.2)], repere((x, y, z0+dz), UZ), br, 11)
    # chapeau pare-pluie sur trois pattes au-dessus de la cheminée de fer
    tour('Chapeau_chem', [(0,0), (7.6,0), (6.6,1), (0,4)], repere((-17,24,185.4), UZ), 'tole_rouillee', 9)
    for t in (0, 2.1, 4.2): barre('Patte_chap', (-17+5*math.cos(t), 24+5*math.sin(t), 179), (-17+5*math.cos(t), 24+5*math.sin(t), 186), .7, NOIR, .1)
    boite('Entretoise_chem', (-7, 27, 152), (25, 1.4, 1.8), NOIR, .4)
    barre('Hauban', (-19, 24, 160), (-24, 17, 132), .6, ACI, .1)
    vapeur((-17, 24, 186), (0,.1,1), .8, .2, 1.0, 'fumee', .35); vapeur((-6, 29, 170), (0,0,1), .4, .1, 1.2, rythme=.5)
    # regard de chauffe du dos : braise derrière une grille
    a = rad(196); n3 = nor(a, 118); c3 = pt(a, 118, -3.6); tx3 = UZ.cross(n3).normalized()
    plaque('Braise_dos', [rectangle(19, 17, 3)], .6, base3(c3, tx3, n3), 'braise', .1)
    for x in (-6, -2, 2, 6): barre('Barreau_dos', pt(a, 110, .2)+tx3*x, pt(a, 126, .2)+tx3*x, .7, NOIR, .1)
    lampe(pt(a, 118, 3), 14, (1.0, .4, .1), 2.0, groupe='signal')
    # conduite de vapeur vers le multiplicateur, et vanne d'isolement
    conduite([(-27, 40, AZ-8), (-30, 33, 79), (-31, 20, 76), (-27, 11, 72)], 2.0, CUI)
    robinet((-30.4, 27, 77.4), (0,-1,-.2), (-1,0,0), 2.0)
    # pompe multiplicatrice sur le flanc droit, menée par un couple de roues en laiton
    bx = -ray(93)-4.4
    Fg = base3((bx, 11, 93), (0,-1,0), (-1,0,0))
    ax2, w2 = train('Flanc', Fg, [(.8,14,22,150)], .2, (LAI, LAM, CUI), ep=1.8)
    plaque('Platine_flanc', [capsule(17, 6, 9)], 1.4, base3((bx+2.6, 11, 93), ax2[-1].translation-ax2[0].translation, (-1,0,0)), NOIR, .3)
    for q in ax2:
        p = q.translation; barre('Axe_flanc', p+V3((5,0,0)), p+V3((-2,0,0)), 1.4, ACI, .3); tour('Ecrou', [(2.2,0), (2.2,1), (1.2,1.6), (0,1.6)], repere(p+V3((-1.6,0,0)), (-1,0,0)), BRO, 6)
    barre('Corps_pompe', (bx+2.4, 22, 86), (bx+2.4, 22, 106), 3.4, LAI, .6); tour('Chapeau_pompe', [(4,0), (4,2), (2,3), (0,3)], repere((bx+2.4,22,106), UZ), NOIR, 10)
    boite('Patte_pompe', (bx+4.6, 22, 92), (4, 5, 4), NOIR, .5)
    ancre('interaction', (0, 52, 93), (0,1,0), action='recharger')

# ------------------------------------------------ bras
def doigt(base, seg1, seg2, r, mat):
    b = V3(base); m = b+V3(seg1); e = m+V3(seg2)
    barre('Doigt', b, m, r, mat, .3); barre('Doigt_bout', m, e, r*.82, mat, .3)
    tour('Noeud', [(0,-r*1.25), (r*1.2,-r*.6), (r*1.2,r*.6), (0,r*1.25)], repere(m, (0,1,0)), ACI, 8)
    tour('Pulpe', [(r*.7,-r*.5), (r*.9,0), (r*.7,r*.6), (0,r*.8)], repere(e, V3(seg2)), BRO, 8)

BRAS = {}
def bras(s, S, E, W, greffe):
    B = pivot('bras%d' % s, S, TRONC); C = pivot('avbras%d' % s, E, B); M = pivot('main%d' % s, W, C); BRAS[s] = (B, C, M, V3(S), V3(E), V3(W))
    S, E, W = V3(S), V3(E), V3(W); ext = V3((s,0,0)); u = (E-S).normalized(); v = (W-E).normalized()
    with pris(TRONC):
        F = repere((S.x-s*7, S.y, S.z), ext)
        tour('Bossage', [(12,-1), (12,1.6), (9,3), (9,5), (0,5)], F, NOIR if not greffe else 'tole', 18); couronne_vis(F, 10.4, 8 if not greffe else 5, 1.1 if not greffe else 1.35, 1.6, ACI)
        if greffe:
            boite('Adaptateur', (S.x-s*5.4, S.y, S.z), (4, 19, 19), 'fonte', 1.2)
            for dy, dz, m in ((-7,-7,LAI), (7,-7,ACI), (-7,7,BRO), (7,7,NOIR)): vis((S.x-s*3.2, S.y+dy, S.z+dz), ext, 1.5, m, 'fendue' if dy > 0 else 'carree')
    with pris(B):
        tourillon(S, UX, 7.6 if not greffe else 6.4, 8, LAM if not greffe else LAI)
        if not greffe:
            barre('Humerus', S, E, 4.8, NOIR, .8)
            F = repere(S+u*3, u)
            tour('Gaine_bras', [(5,0), (8,1.4), (9,6), (8.2,15), (6,19), (5,19.6)], F, ROUGE, 14)
            for h in (3.4, 16): tour('Bague', [(8.4 if h < 10 else 7.6,h-1), (9.6 if h < 10 else 8.4,h), (8.4 if h < 10 else 7.6,h+1)], F, NOIR, 14)
            rivets([F@V3((9.0*math.cos(t), 9.0*math.sin(t), 8.5)) for t in np.linspace(0, 6.28, 9)], [F.to_3x3()@V3((math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 6.28, 9)], .7, BRO)
        else:
            for dy in (-3.6, 3.6): barre('Tube_bras', S+V3((0,dy,0)), E+V3((0,dy*.55,0)), 2.0, LAI if dy < 0 else ACI, .4)
            F = repere(S+u*5, u)
            tour('Manchon', [(4,0), (7,1), (6.6,9), (4.6,11)], F, 'peinture_verte', 14)
            for h in (0.8, 9.4): tour('Bague_v', [(5.4,h-.8), (7.4,h), (5.4,h+.8)], F, LAI, 14)
            for h in (20, 27): collier(S+u*h, u, 5.0, NOIR)
    with pris(C):
        tourillon(E, UX, 6.0 if not greffe else 4.8, 9.4 if not greffe else 8, BRO if not greffe else LAI)
        if not greffe:
            F = repere(E+v*3, v)
            tour('Avant_bras', arrondir([(0,0), (5.2,0), (8.6,3.4), (10,12), (9.6,19), (7,22), (7,24), (4,24.5), (0,24.5)], .7), F, ROUGE, 16)
            for h in (5, 18.4): tour('Cerce_av', [(9,h-1.2), (10.6,h-.8), (10.6,h+.8), (9,h+1.2)], F, NOIR, 16)
            for t in np.linspace(.3, 6.0, 7): vis(F@V3((10.6*math.cos(t), 10.6*math.sin(t), 18.4)), F.to_3x3()@V3((math.cos(t), math.sin(t), 0)), .75, ACI)
            plaque_id(F@V3((0,-10.0,11)), F.to_3x3()@V3((0,-1,0)), [('TRAVÉE 3', 1.5)], 10, 3.2)
        else:
            barre('Radius', E, W, 2.6, NOIR, .5)
            F = repere(E+v*6, v)
            tour('Capot_av', [(2.8,0), (5.6,2), (6.4,8), (5.8,16), (4.6,22), (3,23)], F, 'peinture_verte', 12, lambda a, k: .25*np.cos(a*6))
            for h, m in ((3, LAI), (13, LAI), (21.4, LAM)): tour('Anneau_av', [(5.0,h-.9), (6.9,h-.6), (6.9,h+.6), (5.0,h+.9)], F, m, 14)
            barre('Tube_av', E+V3((s*5.4,2,-6)), W+V3((s*3.6,1,6)), 1.1, CUI, .2)
            for t in (-5, -27): boite('Patte_tube', tuple(E+v*(-t)+V3((s*3,1.2,0))), (6, 2, 2), ACI, .3)
    with pris(M):
        tourillon(W, UX, 3.6 if not greffe else 3.0, 8 if not greffe else 6.4, LAM, gr=False)
        if not greffe:
            barre('Poignet', W, W+V3((0,0,-5)), 4.6, NOIR, .5)
            boite('Paume', tuple(W+V3((0,0,-8.4))), (9, 13, 8.5), NOIR, 2.0)
            boite('Dos_main', tuple(W+V3((s*4.6,0,-8))), (2, 11, 7), ROUGE, .8)
            for dy in (-3.4, 3.4): vis(W+V3((s*5.7, dy, -8)), ext, .8, ACI)
            for dy in (-3.8, 3.8): doigt(W+V3((0,dy,-11.6)), (-s*1.0, 0, -6.6), (-s*5.0, 0, -3.6), 2.2, LAM)
            doigt(W+V3((-s*3.4, -6, -8)), (-s*2.6, -1.4, -4.6), (-s*.4, 1.0, -5.4), 2.1, BRO)
        else:
            tour('Poignet_g', [(0,0), (3.6,0), (3.6,3), (2,3.6), (0,3.6)], repere(W, (0,0,-1)), LAI, 12)
            boite('Paume_g', tuple(W+V3((0,0,-6.4))), (5, 10.5, 6), LAI, 1.2)
            boite('Dos_g', tuple(W+V3((s*3,0,-6.2))), (1.4, 8, 5), 'peinture_verte', .5)
            for i, dy in enumerate((-4, 0, 4)):
                doigt(W+V3((0,dy,-9)), (-s*.2, dy*.14, -7.2+abs(dy)*.2), (-s*3.6, dy*.06, -4.6), 1.15, ACI)
            doigt(W+V3((-s*2, -5.2, -6)), (-s*2.4, -1.6, -3.4), (-s*1.6, .8, -4.8), 1.2, BRO)
    # vérins : épaule et coude
    with pris(TRONC): boite('Patte_verin', (S.x-s*5, S.y+9, S.z-10), (6, 6, 5), NOIR, .8)
    pa = V3((S.x-s*3.4, S.y+9.4, S.z-10)); pb = S+u*((E-S).length*.62)+V3((0,6.4,0))
    with pris(B): barre('Ergot', pb, pb+V3((0,-4.6,0)), 1.6, ACI)
    verin(pa, pb, 4.6, 2.0, .4, NOIR, pivots=(TRONC, B))
    qa = S+u*((E-S).length*.3)+V3((s*7.6,0,0)); qb = E+v*((W-E).length*.34)+V3((s*(10.8 if not greffe else 8), 0, 0))
    with pris(B): barre('Ergot2', qa-V3((s*6,0,0)), qa, 1.3, ACI)
    with pris(C): barre('Ergot3', qb-V3((s*4,0,0)), qb, 1.3, ACI)
    verin(qa, qb, 3.4, 1.5, .45, LAI if greffe else NOIR, pivots=(B, C))

bras(-1, (-46, 1, 112), (-53, 4, 83), (-54, -7, 55), False)
bras(1, (46, 1, 112), (55, 4, 79), (58, -9, 47), True)
# flexibles d'huile : du tronc aux bras
with pris(TRONC):
    flexible([(-33, 17, 101), (-41, 21, 108), (-47, 13, 112)], 1.3)
    flexible([(32, 18, 98), (42, 22, 106), (48, 12, 114)], 1.1, 'bitume')
for s in H:
    B, C, M, S, E, W = BRAS[s]
    with pris(B): flexible([S+V3((s*2,6,4)), S.lerp(E, .55)+V3((s*5,10,0)), E+V3((0,5.4,1))], 1.0 if s < 0 else .8, 'bitume' if s > 0 else NOIR)
    with pris(C): flexible([E+V3((0,5.4,1)), E.lerp(W, .5)+V3((0,11.5,0)), W+V3((0,3.6,2))], .75, NOIR if s < 0 else 'bitume')
for s in H:
    B, C, M, S, E, W = BRAS[s]; ancre('main', tuple(W+V3((-s*3,0,-13))), (0,-1,0), parent=M, cote='droite' if s < 0 else 'gauche')

# ------------------------------------------------ jambes courtes à genoux inversés
PATTES = {}
def jambe(s):
    Hp = V3((s*25, 4, 62)); K = V3((s*27, 22, 40)); A = V3((s*27.5, -1, 13)); ext = V3((s,0,0))
    C = pivot('cuisse%d' % s, Hp, BAS); Ti = pivot('tibia%d' % s, K, C); Pi = pivot('pied%d' % s, A, Ti); PATTES[s] = (C, Ti, Pi, Hp, K, A)
    u = (K-Hp).normalized(); v = (A-K).normalized()
    with pris(C):
        tourillon(Hp, UX, 8.2, 8.4, LAM)
        longeron(Hp, K, UX, 7.4, 6.4, 1.6, 3.4, NOIR, 1); longeron(Hp, K, UX, 7.4, 6.4, 1.6, -3.4, NOIR, 1)
        F = base3(Hp.lerp(K, .46)+V3((s*5.2,0,0)), u, ext)
        plaque('Cuissot', [[(-9,-6.4), (-6,-8), (7,-7), (10,-4), (10,4), (7,7), (-6,8), (-9,6.4)]], 1.4, F, ROUGE, .4)
        for x, y in ((-7,-5), (-7,5), (7.4,-4.4), (7.4,4.4)): vis(F@V3((x,y,.9)), ext, .85, ACI)
        for t in (.3, .72): barre('Entre_c', Hp.lerp(K, t)-ext*3.6, Hp.lerp(K, t)+ext*3.6, 1.4, BRO, .3)
    with pris(BAS): boite('Patte_vc', (s*24, 16, 66), (5, 8, 5), NOIR, .7)
    vp = V3((s*24, 18.6, 66.4)); vq = Hp.lerp(K, .72)+V3((0,3.4,6.4))
    with pris(C): boite('Ergot_c', tuple(Hp.lerp(K, .72)+V3((0,2,3.6))), (4, 4, 6), NOIR, .7)
    verin(vp, vq, 5, 2.2, .35, NOIR, pivots=(BAS, C))
    with pris(Ti):
        tourillon(K, UX, 7.0, 10.6, BRO)
        barre('Tibia', K, A, 3.4, NOIR, .6)
        longeron(K, A, UX, 5.6, 4.8, 1.4, 3.6, LAM if s < 0 else ACI, 2); longeron(K, A, UX, 5.6, 4.8, 1.4, -3.6, LAM if s < 0 else ACI, 2)
        F = base3(K.lerp(A, .5)+V3((0,-3.6,2.8)), v, V3((0,-.76,.65)))
        plaque('Greve', [[(-12,-4.4), (-8,-6), (8,-4.6), (13,-3.4), (13,3.4), (8,4.6), (-8,6), (-12,4.4)]], 1.2, F, ROUGE if s < 0 else 'tole', .4)
        for x in (-8, 0, 8.4):
            vis(F@V3((x, 0, .8)), F.to_3x3()@UZ, .8, ACI)
        barre('Entre_t', K.lerp(A, .5)+V3((0,-3.8,2.8)), K.lerp(A, .5), 1.6, BRO, .3)
    # couple de roues de genou : le renvoi de la couronne d'articulation
    with pris(C):
        Fa = repere(K+ext*7.0, ext); A_ = engrener(Fa, .4, 20, 12, rad(35))[0]
        roue('Genou_pignon%d' % s, .4, 20, 1.5, Fa, LAI)
        roue('Genou_renvoi%d' % s, .4, 12, 1.5, A_, LAM)
        q = A_.translation; barre('Axe_renvoi', q-ext*4.2, q+ext*1.6, 1.1, ACI, .2); tour('Cache_g', [(0,-.1), (2.4,0), (2.4,.8), (0,1.4)], repere(q+ext*1.2, ext), BRO, 8)
        boite('Bras_renvoi', tuple((q+K)/2-ext*3.2), (1.6, abs(q.y-K.y)+4, abs(q.z-K.z)+3), NOIR, .5)
        tour('Cache_genou', [(3.6,0), (3.6,1.2), (2,2.2), (0,2.2)], repere(K+ext*7.6, ext), LAM, 8)
    a2 = K.lerp(Hp, .55)+V3((0,-9.6,0)); b2 = K.lerp(A, .46)+V3((0,6.4,-4.4))
    with pris(C): boite('Ergot_g', tuple(K.lerp(Hp, .55)+V3((0,-6,-1.4))), (4, 8, 4), NOIR, .7)
    with pris(Ti): boite('Ergot_t', tuple(K.lerp(A, .46)+V3((0,3.2,-2.4))), (3.6, 7, 4), NOIR, .7)
    verin(K.lerp(Hp, .5)+V3((0,-8,-3)), b2, 3.8, 1.7, .4, LAI, pivots=(C, Ti))
    with pris(C): boite('Ergot_g2', tuple(K.lerp(Hp, .5)+V3((0,-4.6,-2))), (4, 8, 4), NOIR, .7)
    with pris(Pi):
        tourillon(A, UX, 5.4, 11, LAM)
        boite('Cheville', (A.x, A.y, 9.4), (8, 9, 9), NOIR, 1.6)
        boite('Semelle', (A.x, A.y-2, 2.6), (17, 17, 5.2), NOIR, 1.8)
        boite('Dessus_semelle', (A.x, A.y-2, 5.8), (14, 14, 2), 'fonte', .8)
        for x, m in ((-5.4, ACI), (5.4, ACI if s < 0 else LAI)):
            F = repere((A.x+x, A.y-10, 3.4), (0,-1,0))
            tour('Orteil', [(0,0), (3.4,0), (3.6,4), (2.8,9), (1.6,11), (0,11.6)], F, m, 10)
            tour('Bague_orteil', [(3.9,1.2), (3.9,3), (3.4,3.4)], F, BRO, 10)
            boite('Ongle', (A.x+x, A.y-19, 1.1), (3.2, 7, 2.2), NOIR, .7)
        boite('Eperon', (A.x, A.y+11, 2.2), (6, 10, 4.4), NOIR, 1.4)
        barre('Biellette', (A.x, A.y+10, 4), (A.x, A.y+3, 12), 1.5, ACI, .3)
        for dx in (-6, 6):
            for dy in (-7, 3): vis((A.x+dx, A.y-2+dy, 6.8), UZ, .9, ACI)
for s in H: jambe(s)

# ------------------------------------------------ chaîne de halage : sortie pour le travail seulement
# Dessinée à sa place de travail, puis rangée par simple rotation et translation dans le vide du tonneau ; le cycle travail la ressort.
PAS = 7.1
P0, P1 = V3((0, -84, 9)), V3((0, -42, 82)); DIRC = (P1-P0).normalized()
def range_(c, axe, c2, axe2):
    """mouvement rigide qui couche un groupe centré en c, d'axe axe, sur c2 et axe2"""
    return Matrix.Translation(V3(c2))@V3(axe).normalized().rotation_difference(V3(axe2).normalized()).to_matrix().to_4x4()@Matrix.Translation(-V3(c))
RANGE = [range_((0,-84,7), UZ, (0,10,80), UZ), range_((0,-42,13), UZ, (0,10,110), UZ),
         range_(P0.lerp(P1, .5), DIRC, (0,7,100), (58,0,56)), range_((0,-42,55), UZ, (0,13,100), (-58,0,56))]
def maillon(c, axe, tourne, L=4.5, W=2.7, r=.95):
    a = V3(axe).normalized(); c = V3(c); b = UX if tourne else a.cross(UX).normalized()
    pts = [c+b*(W*math.cos(t))+a*((L-W)*(1 if math.sin(t) >= 0 else -1)+W*math.sin(t)) for t in (2*math.pi*(k+.5)/7 for k in range(7))]
    tuyau('Maillon', pts+[pts[0]], r, ACI if tourne else NOIR, lisse=False, n=4, bouts=False)
CH = [pivot(n, (0, 8, 98), TRONC) for n in ('gueuse', 'seau', 'chaine', 'brin')]
with pris(CH[0]):
    boite('Gueuse', (0, -84, 5.5), (26, 20, 11), 'fonte', 2.2)
    for x in (-9, 9): boite('Frette_g', (x, -84, 5.7), (3, 21, 11.4), NOIR, .5)
    tour('Ecubier', [(7.5,0), (6.6,3), (5,9), (6,10), (6,11), (3.6,11), (3.4,9)], repere(P0, DIRC), BRO, 12)
with pris(CH[1]):
    tour('Seau', [(0,0), (8,0), (9.6,26), (10.4,27), (9,27), (7.4,2), (0,2)], repere((0,-42,0), UZ), 'tole_rouillee', 12)
    for z in (6, 21): tour('Cercle_seau', [(8.2+z*.06,z-1), (9+z*.06,z), (8.2+z*.06,z+1)], repere((0,-42,0), UZ), NOIR, 12)
with pris(CH[2]):
    for i in range(11): maillon(P0+DIRC*PAS*i, DIRC, i % 2 == 0)
with pris(CH[3]):
    for i in range(10): maillon((0, -42, 89-PAS*i), UZ, i % 2 == 1)
bpy.context.view_layer.update()
for p, m in zip(CH, RANGE):
    for o in list(p.children): o.matrix_world = m@o.matrix_world
bpy.context.view_layer.update()
ancre('interaction', (0, -84, 20), (0,-1,0), action='tirer_chaine')

for q in ENGRENAGES: q['o'].data.bevel_depth = 0; q['o'].data.extrude = q['ep']/2
for o in bpy.context.scene.objects:
    if o.type == 'FONT': o.data.resolution_u = 1
# ------------------------------------------------ cycles
def rep(p): return anim._repos_monde(p)
def ici(p, q):
    bpy.context.view_layer.update(); return p.matrix_world@rep(p).inverted()@V3(q)
import anim
def bras_vers(s, G, f, pli):
    """amène le poing du côté s en G, les doigts dirigés vers f"""
    B, C, M, S, E, W = BRAS[s]; f = V3(f).normalized(); S1 = ici(TRONC, S); W1 = V3(G)-f*9
    E1 = cinematique2(S1, W1, (E-S).length, (W-E).length, pli); W2 = E1+(W1-E1).normalized()*(W-E).length
    orienter(B, S, E, S1, E1); orienter(C, E, W, E1, W2); orienter(M, W, W+V3((0,0,-9)), W2, W2+f*9)
def debout(dz=0., dx=0., dy=0., ecart=0.):
    """les pieds restent au sol pendant que le bassin bouge"""
    for s in H:
        C, Ti, Pi, Hp, K, A = PATTES[s]; bpy.context.view_layer.update()
        H1 = ici(BAS, Hp); A1 = A+V3((s*ecart, 0, 0)); K1 = cinematique2(H1, A1, (K-Hp).length, (A-K).length, (0,1,0))
        orienter(C, Hp, K, H1, K1); orienter(Ti, K, A, K1, A1)
        bpy.context.view_layer.update(); Pi.matrix_world = Matrix.Translation(A1-A)@rep(Pi); bpy.context.view_layer.update()
def bras_libres(s, av=0., ecart=0., coude=0., main=0.):
    B, C, M, *_ = BRAS[s]; tourner(B, x=av, y=-s*ecart); tourner(C, x=coude); tourner(M, x=main)
def volets(g, d): VOL_G.matrix_local = Matrix([list(r) for r in VOL_G['repos']])@Matrix.Rotation(rad(g), 4, 'Z'); VOL_D.matrix_local = Matrix([list(r) for r in VOL_D['repos']])@Matrix.Rotation(rad(d), 4, 'Z')
def cligne(t, c, l=.03): return math.exp(-((t-c)/l)**2)

def repos(t):
    so = onde(t); placer(BAS, dx=.8*onde(t,1,.2), dz=-1.0-.8*so); tourner(TRONC, y=1.6*onde(t,1,.2), x=1.2*onde(t,2,.1))
    tourner(TETE, z=13*math.tanh(2.2*onde(t,1,.05)), x=3*onde(t,2,.3))
    volets(-55*cligne(t,.34,.025)-40*cligne(t,.8,.02), -55*cligne(t,.37,.025))
    for s in H: bras_libres(s, av=3*onde(t,1,.1*s), ecart=1.5*so, coude=-3-3*onde(t,1,.25), main=4*onde(t,2,.1*s))
    debout()
cycle('repos', 5.0, repos)

FOUL, APP = 30., .62
def marche(t):
    """dandinement : le tonneau bascule sur le pied porteur, les bras compensent avec un temps de retard"""
    pds = math.cos(2*math.pi*(t-.31)); bz = -2.6+2.8*abs(math.sin(2*math.pi*(t-.06)))**.8; d = (6.5*pds, 0, bz)
    placer(BAS, dx=d[0], dz=bz, ry=8*pds)
    tourner(TRONC, y=3.5*math.cos(2*math.pi*(t-.4)), x=4+2*onde(t,2,.1), z=4*onde(t,1,.0))
    tourner(TETE, y=-6*pds, x=-3+3*onde(t,2,.3), z=-3*onde(t))
    volets(-12*cligne(t,.55,.03), -12*cligne(t,.55,.03))
    for s in H:
        u = t if s < 0 else t+.5; w = math.cos(2*math.pi*(u-.1))
        bras_libres(s, av=15*w*(1 if s < 0 else 1.15), ecart=6+4*(-s*pds), coude=-8-7*w, main=5*onde(u,1,.2))
    bpy.context.view_layer.update()
    for s in H:
        C, Ti, Pi, Hp, K, A = PATTES[s]
        dv = ici(BAS, Hp)-Hp
        patte(C, Ti, Pi, Hp, K, A, t+(0 if s < 0 else .5), FOUL, 9, APP, (0,1,0), bassin=tuple(dv))
cycle('marche', 1.3, marche, avance=FOUL/APP*.01)

def travail(t):
    """main sur main, il hale sur la gueuse de fonte : deux maillons passent à chaque coup, le brin halé tombe dans le seau"""
    u = (t*2) % 1.; k = int(t*2) % 2
    tir = lisse01(0, .62, u); ef = math.sin(math.pi*min(u/.7, 1.))
    placer(BAS, dz=-7-4*ef, dy=-3+4*tir*(1-lisse01(.7, 1, u))); tourner(TRONC, x=15-7*ef, y=(3 if k else -3)*ef, z=(5 if k else -5)*math.sin(math.pi*u))
    tourner(TETE, x=-15+6*ef, z=0); volets(-8-20*ef, -8-26*ef)
    for p, m, d in zip(CH, RANGE, (V3(), V3(), DIRC*PAS*2*tir, V3((0,0,-PAS*2*tir)))):
        bpy.context.view_layer.update(); p.matrix_world = Matrix.Translation(d)@m.inverted()@anim._repos_monde(p)
    grip = lambda v: P0+DIRC*((P1-P0).length-16+16*v)
    for s in H:
        if (s < 0) == (k == 0): G = grip(tir)+V3((s*1.2, 0, 0))                    # la main qui tient et tire
        else:
            r = lisse01(.05, .8, u); G = grip(1-r)+V3((s*(1.2+8*math.sin(math.pi*r)), 0, 3*math.sin(math.pi*r)))
        bras_vers(s, G, (-s, -.1, -.25), (s, .5, -.8))
    bpy.context.view_layer.update(); debout(ecart=3)
cycle('travail', 3.2, travail)

def parle(t):
    sy = max(0, .6*abs(onde(t,6))+.4*abs(onde(t,9,.13))-.2)*(lisse01(0,.08,t)-lisse01(.88,.97,t))
    ge = lisse01(.08,.22,t)-lisse01(.7,.9,t)
    placer(BAS, dz=-1.2); tourner(TRONC, y=3*ge, x=-2*ge+1.5*sy, z=-5*ge)
    tourner(TETE, x=10*sy-5*ge, y=7*ge*onde(t,1,.1), z=-8*ge)
    volets(-30*sy-8*ge, -30*sy+22*ge)
    B, C, M, *_ = BRAS[-1]; tourner(B, x=-34*ge-4*sy, y=10*ge); tourner(C, x=-62*ge-10*sy, z=0); tourner(M, x=-12*ge+14*onde(t,3)*ge, y=40*ge)
    bras_libres(1, av=4*ge, ecart=3*ge, coude=-6*ge, main=3*sy)
    debout()
cycle('parle', 4.0, parle)

def froid(t):
    tr = .45*onde(t,37)+.35*onde(t,53,.2); so = .5+.5*onde(t)
    placer(BAS, dz=-12-so, dy=3, dx=.3*tr); tourner(TRONC, x=14+2*so+.5*tr, y=.6*tr)
    tourner(TETE, x=14, z=4*onde(t,1,.3)+tr); volets(-62, -55)
    for s in H: bras_vers(s, ici(TRONC, (s*11, -46, 88 if s < 0 else 78))+V3((tr*.5,0,tr*.4)), ici(TRONC, (-1*s*10, -44, 80))-ici(TRONC, (0,-44,80)), (s, .2, -.4))
    debout(ecart=-3)
cycle('froid', 7.0, froid)

def recharge(t):
    """dos au poste : la cuve se remplit, le corps se redresse cran par cran, la soupape claque, il se détend"""
    ch = lisse01(.1,.2,t)*.35+lisse01(.34,.44,t)*.35+lisse01(.58,.68,t)*.3; fin = lisse01(.86,1,t); ch *= 1-fin
    tr = onde(t,45)*(.6*cligne(t,.15,.05)+.5*cligne(t,.39,.05)+.4*cligne(t,.63,.05))
    placer(BAS, dz=-7+6*ch+tr*.3); tourner(TRONC, x=9-13*ch+tr, y=tr*.5)
    tourner(TETE, x=10-20*ch, z=12*cligne(t,.78,.06)); volets(-48+48*ch-30*cligne(t,.74,.02), -48+48*ch-30*cligne(t,.74,.02))
    for s in H: bras_libres(s, av=6-6*ch, ecart=8*ch+tr, coude=-22+16*ch, main=8*ch)
    debout(ecart=3)
cycle('recharge', 6.0, recharge)

exporter(dict(titre='Ouvré de série V', espece='Gabarit commun', metier='Haleur de chaîne, district 3', matricule='V-0911', resume="Le vieil ouvrier en tonneau : tête rentrée derrière sa grille, deux yeux qui ne sont pas de la même fournée et un bras gauche racheté à la refonte d'une autre série.", fiche='docs/bestiaire/gabarits/README.md', masse_kg=190, voix='grave, neuf anches', gestes=dict(travail='hale une chaîne main sur main, ancre interaction tirer_chaine')), tolerer=('Texte', 'Lame', 'Graduation', 'Chiffre', 'Maillon', 'Gueuse', 'Frette_g', 'Ecubier', 'Seau', 'Cercle_seau'))   # gueuse, seau et chaîne : accessoire du cycle travail, rangé dans le tonneau hors de ce cycle
