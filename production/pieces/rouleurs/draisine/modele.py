"""Draisine d'inspection à balancier (BES-ROUL-DRAI). Cotes en cm, avant vers -Y.
Silhouette : plateau bas à quatre roues, deux troncs sans jambes face à face, une longue barre qui bascule sur un chevalet.
Masses : devant, un tronc de fonte noire, rond et trapu, tête à optique unique ; derrière, un tronc de laiton terni, haut, étroit, à deux petits yeux et une horloge.
Asymétrie : lanterne rouge et troisième poignée à l'arrière, coupon de rail à droite, burettes et cales à gauche, train d'engrenages à droite, frein à gauche.
Énergie : deux accumulateurs dorsaux, pompe à huile au flanc, bras, balancier, bielle, manivelle, roue 60, pignon 20, essieu.
Geste : ils pompent à tour de rôle, têtes tournées dehors ; sous le ventre, le doigt palpeur sonde la fente et le timbre tinte."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('draisine', 'vehicule', tol=.19)
# allègement pour le budget d'un véhicule : sections et arrondis plus courts, gravures et dentures sans chanfrein
import meca, base
_tour, _tuyau, _arr, _texte, _plaque = base.tour, base.tuyau, base.arrondir, base.texte, base.plaque
def _cap(r): return 5 if r < 1.2 else 6 if r < 2.8 else 7 if r < 4.5 else 9 if r < 7 else 12 if r < 12 else 16 if r < 22 else 26
def tour(nom, profil, Mx, mat, n=None, mod=None):
    r = max(q[0] for q in profil); return _tour(nom, profil, Mx, mat, min(n or 99, _cap(r)), mod)
def tuyau(nom, pts, r, mat, lisse=True, rayons=None, n=None, bouts=True):
    if lisse and len(pts) > 2:
        k = max(int(len(pts)*2.), 6) if len(pts) < 14 else len(pts)
        if rayons is not None: rayons = np.interp(np.linspace(0, 1, k), np.linspace(0, 1, len(rayons)), rayons)
        pts = base.lissage(pts, k)
    return _tuyau(nom, pts, r, mat, False, rayons, min(n or 99, 5 if r < .8 else 6 if r < 1.6 else 8), bouts)
def arrondir(pts, b=.05, s=None, ferme=False): return list(pts) if b < .55 else _arr(pts, b, s or 1, ferme)
_boite, _flex = base.boite, meca.flexible
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''): return _boite(nom, centre, dims, mat, 0. if min(dims) < 3.4 or biseau < .35 else biseau, Mx, sans)
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None): return _flex(pts, r, mat, colliers, pas or r*4.6)
base.boite = meca.boite = boite; meca.flexible = flexible
def texte(txt, Mx, h, mat='encre', ep=.02):
    o = _texte(txt, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0.; return o
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    return _plaque(nom, contours, ep, Mx, mat, 0. if nom.startswith(('Roue', 'Pignon', 'Voile', 'Lame_iris', 'Longeron', 'Paume', 'Plaque', 'Rapiece', 'Bras_manivelle', 'Contrepoids', 'Platine')) else biseau)
for _m in (base, meca): _m.tour, _m.tuyau, _m.arrondir, _m.texte, _m.plaque = tour, tuyau, arrondir, texte, plaque
_G = {}
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    rb = r >= .85 and rondelle; c = (tete, rb, mat)
    if c not in _G:
        V = []; F = []; mi = []
        def rev(prof, k, m):
            b = len(V); V.extend((q*math.cos(t), q*math.sin(t), z) for q, z in prof for t in np.arange(k)*2*math.pi/k)
            F.extend([b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+(j+1) % k, b+(i+1)*k+j] for i in range(len(prof)-1) for j in range(k)); mi.extend([m]*(len(prof)-1)*k)
            F.append([b+(len(prof)-1)*k+j for j in range(k)]); mi.append(m)
        if rb and r > 1.3: rev([(1.6,-.3), (1.45,.3)], 6, 0)
        if tete == 'carree': rev([(1.25,-.7), (1.05,1.2)], 4, 1)
        else: rev([(1.15,-.7), (.75,.85)], 4, 1)
        _G[c] = (np.array(V), F, mi)
    V, F, mi = _G[c]; o = maillage('Vis', V*r, F, 'fer_noir', lisse=40.); o.data.materials.append(M[mat]); o.data.polygons.foreach_set('material_index', mi); o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return o
def rivets(P, N, r, mat='bronze', h=.6):
    a = np.arange(4)*math.pi/2; B = np.array([(0,0,r*h)]+[(r*math.cos(t), r*math.sin(t), -r*.15) for t in a]); V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); F += [(i*5, i*5+1+k, i*5+1+(k+1) % 4) for k in range(4)]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=80.) if V else None
def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [V3(n)]*k, r, mat)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ; [vis(Mx@V3((R0*math.cos(a0+i*2*np.pi/n), R0*math.sin(a0+i*2*np.pi/n), z)), nn, r, mat, tete) for i in range(n)]
meca.vis = vis; meca.couronne_vis = couronne_vis
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0,-h), (r*.68,-h), (r,-h+r*.16), (r,h-r*.16), (r*.68,h), (0,h)], repere(p, ax), mat)
    for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.34,-.1), (r*.3,r*.15), (0,r*.16)], F, 'acier', 6); vis(F@V3((0,0,r*.16)), ax*s, max(.4, r*.2), 'acier', 'carree', False)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.45, r*.14))
meca.tourillon = tourillon
_roue = meca.roue
def roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, **k): return _roue(nom, m, z, ep, Mx, mat, tours, parent, k=2, **k)
def graisseur(p, n, r=.45): return tour('Graisseur', [(r,-.3*r), (r,.5*r), (r*.45,.8*r), (r*.45,1.5*r), (r*.7,2.*r), (0,2.5*r)], repere(p, n), 'laiton', 5)
meca.graisseur = graisseur
def upd(): bpy.context.view_layer.update()
def rad(a): return math.radians(a)
def boule(nom, p, r, mat, n=12): return tour(nom, [(0,-r), (r*.5,-r*.87), (r*.87,-r*.5), (r,0), (r*.87,r*.5), (r*.5,r*.87), (0,r)], repere(p, UZ), mat, n)
def anneau(nom, p, d, r, e, mat, n=20, h=None):
    h = h or e; return tour(nom, [(r-e,-h/2), (r,-h/2), (r+e*.15,0), (r,h/2), (r-e,h/2), (r-e,-h/2)], repere(p, d), mat, n)
def rond(nom, profil, p, d, mat, n=20): return _tour(nom, profil, repere(p, d), mat, n)
def jonc(nom, p, d, r, e, mat, n=20, h=None): h = h or e; return rond(nom, [(r-e,-h/2), (r,-h/2), (r,h/2), (r-e,h/2), (r-e,-h/2)], p, d, mat, n)
def rl(a, b, n, pas, r, mat='bronze'): return rivets_ligne(a, b, n, pas, r, mat)

# ================================================================ cinématique (balancier, bielle, manivelle, train 60/20)
ZB = 148.; YP = 40.                                   # axe du balancier, attache de la bielle (400 de l'axe)
CY, CZ, RM = 48., 33., 11.                            # vilebrequin, rayon de manivelle 110 mm
AZ = 26.; AY = CY+math.sqrt(16.**2-(CZ-AZ)**2)        # essieu moteur : entraxe 160 (K-M02)
RR = 25.                                              # roue Ø 500
LB = math.hypot(CY-YP, ZB-CZ)
def manu(phi): return V3((0, CY+RM*math.cos(phi), CZ+RM*math.sin(phi)))
def pin(th): return V3((0, YP*math.cos(th), ZB+YP*math.sin(th)))
def theta(phi):
    C = manu(phi); th = 0.
    for _ in range(12):
        f = (pin(th)-C).length-LB; d = ((pin(th+1e-5)-C).length-LB-f)/1e-5; th -= f/d
    return th
lo, hi = 0., math.pi/2
for _ in range(40):
    m_ = (lo+hi)/2
    if (pin(0)-manu(m_)).length > LB: lo = m_
    else: hi = m_
PHI0 = lo

# ================================================================ CHÂSSIS et ROUES
for x in (-27, 27):
    boite('Longeron_ch', (x, 0, 50.5), (4, 226, 9), 'fer_noir', .4)
    boite('Aile_bas', (x, 0, 45.6), (7, 226, 1.4), 'fer_noir', .2); 
    for s in (-1, 1): rl((x+s*2.05, -108, 52.5), (x+s*2.05, 108, 52.5), (s,0,0), 15, .55, 'bronze')
for y in (-112, -84, -20, 20, 84, 112): boite('Traverse', (0, y, 51), (140, 4.5, 8), 'fer_noir', .4)
# plateau : tôle larmée en trois plaques, percée pour la bielle et la tringle
def fente(x, y, w, h): return [(x-w/2, y-h/2), (x-w/2, y+h/2), (x+w/2, y+h/2), (x+w/2, y-h/2)]
plaque('Plateau_av', [rectangle(146, 82, 5, 0, -77)], 2.2, repere((0,0,56), UZ), 'plaque_sol', .3)
plaque('Plateau_mi', [rectangle(146, 72, .5, 0, 0), fente(-10, -18, 4, 4)], 2.0, repere((0,0,55.9), UZ), 'tole', .25)
plaque('Plateau_ar', [rectangle(146, 82, 5, 0, 77), fente(14, 46, 6, 32)], 2.2, repere((0,0,56), UZ), 'plaque_sol', .3)
for y in (-36, 36):
    boite('Couvre_joint', (0, y, 57.3), (144, 4, .8), 'fer_noir', .15)
    for x in range(-66, 72, 22):
        if not (y > 0 and 9 < x < 19): vis((x, y, 57.7), UZ, .7, 'acier', 'carree', False)
# rive : cornière rivetée et main courante usée
rive = [V3((x, y, 54.6)) for x, y in rectangle(147.5, 237.5, 6)]
tuyau('Rive', rive+[rive[0]], 2.0, 'fer_noir', lisse=False, n=8)
for sx in (-1, 1):
    rl((sx*75.6, -108, 54.8), (sx*75.6, 108, 54.8), (sx,0,0), 12, .7, 'bronze')
    for y in (-60, 0, 60): boite('Marchepied_patte', (sx*71, y, 50), (6, 3, 9), 'fer_noir', .3)
for sy in (-1, 1):
    tuyau('Tampon_barre', coudes([(-52, sy*112, 52), (-52, sy*119.5, 48), (52, sy*119.5, 48), (52, sy*112, 52)], 2.5), 1.6, 'laiton_mat', lisse=False, n=8)
    rl((-64, sy*120.6, 54.8), (64, sy*120.6, 54.8), (0,sy,0), 11, .6, 'bronze')

ESS = []
def roue_voie(x, y, s):
    F = repere((x, y, AZ), (s,0,0))
    tour('Bandage', arrondir([(19.5,-4), (26,-4), (26,-2.6), (25,-2.2), (25,3.6), (24.3,4), (19.5,4), (19.5,-4)], .5), F, 'acier', 22)
    tour('Jante', arrondir([(17.5,-2.4), (19.8,-2.4), (19.8,2.6), (17.5,2.6), (17.5,-2.4)], .3), F, 'fonte', 32)
    br = [cercle(0, 0, 18, 36)]
    for i in range(5):
        a = i*2*math.pi/5; w = 2*math.pi/5
        br.append([(15.8*math.cos(t), 15.8*math.sin(t)) for t in np.linspace(a+.16, a+w-.16, 6)]+[(7*math.cos(t), 7*math.sin(t)) for t in np.linspace(a+w-.36, a+.36, 3)])
    plaque('Voile', br, 2.6, F, 'fonte', .5)
    tour('Moyeu', arrondir([(0,-4.4), (6,-4.4), (6,2.5), (5,3), (5,5), (2.6,5.4), (2.6,7), (0,7.3)], .5), F, 'fonte', 16)
    couronne_vis(F, 3.9, 5, .65, 5.15, 'acier', 'fendue', .3)
    vis(F@V3((0,0,7.3)), (s,0,0), 1.3, 'laiton', 'carree', False)
    a = rad(37*y % 360); vis(F@V3((22*math.cos(a), 22*math.sin(a), 4.1)), (s,0,0), .9, 'bronze', 'fendue')
for k, y in enumerate((-AY, AY)):
    P = pivot(f'essieu_{k}', (0, y, AZ)); ESS.append(P)
    with pris(P):
        barre('Essieu', (-66, y, AZ), (66, y, AZ), 2.6, 'acier_poli', .3, 12)
        for s in (1, -1): roue_voie(s*61, y, s); tour('Collet', arrondir([(2.4,-1.5), (4,-1.5), (4,1.5), (2.4,1.5)], .3), repere((s*52, y, AZ), UX), 'fer_noir', 14)
    # boîtes d'essieu à graisseur, suspendues aux longerons
    for s in (1, -1):
        x = s*27
        boite('Garde', (x, y, 37), (5.2, 11, 18), 'fer_noir', .8)
        tour('Boite_essieu', arrondir([(0,-4), (5.4,-4), (6,-3), (6,3), (5.4,4), (0,4)], .5), repere((x, y, AZ), UX), 'fonte', 16)
        couronne_vis(repere((x+s*4, y, AZ), (s,0,0)), 4., 4, .6, 0., 'acier', 'carree', .785)
        graisseur((x+s*2, y, AZ+5.6), UZ, 1.0)
        for d in (-3.6, 3.6): vis((x+s*2.6, y+d, 43), (s,0,0), .8, 'acier')
for s in (1, -1):
    for y in (-AY, AY):
        for d in (-7.4, 7.4): tuyau('Ressort', [(s*27+1.5*math.cos(a), y+d+1.5*math.sin(a), 31+14.5*a/(8*math.pi)) for a in np.linspace(0, 8*math.pi, 19)], .4, 'acier', lisse=False, n=3); barre('Appui_ressort', (s*27, y+d*.6, 31), (s*27, y+d*1.1, 31), 1.6, 'fer_noir')

# ================================================================ TRAIN : roue 60 sur le vilebrequin, pignon 20 sur l'essieu
XG = 38.
VIL = pivot('vilebrequin', (0, CY, CZ))
A0 = repere((XG, CY, CZ), (1,0,0)); q_ = A0.inverted()@V3((XG, AY, AZ)); ang = math.atan2(q_.y, q_.x)
A1, ph1 = engrener(A0, .4, 60, 20, ang)
with pris(VIL):
    roue('Roue_60', .4, 60, 3.6, A0, 'fonte', trou=2.6, bras=5)
    barre('Arbre_vil', (-24, CY, CZ), (XG+4, CY, CZ), 2.2, 'acier', .3, 12)
    tour('Moyeu_60', arrondir([(2,1.8), (4.4,1.8), (4,3.4), (2,3.4)], .2), A0, 'laiton_mat', 14); couronne_vis(A0, 3.3, 4, .55, 3.4, 'acier', 'carree')
    # bras de manivelle et maneton
    C0 = manu(PHI0)
    for x in (9.6, 18.4): 
        d = (C0-V3((0,CY,CZ))).normalized(); plaque('Bras_manivelle', [capsule(RM, 5.4, 3.6)], 2.2, base3((x, CY, CZ), d, (1,0,0)), 'acier', .5)
        plaque('Contrepoids', [capsule(6, 4.6, 6.4)], 2.0, base3((x, CY, CZ), -d, (1,0,0)), 'fonte', .5)
    barre('Maneton', (8, C0.y, C0.z), (20.5, C0.y, C0.z), 1.9, 'acier_poli', .2, 12)
    for x, s in ((20.5, 1), (8, -1)): vis((x, C0.y, C0.z), (s,0,0), 1.2, 'bronze')
MOT = ESS[1]
with pris(MOT):
    roue('Pignon_20', .4, 20, 4.4, A1@Matrix.Rotation(ph1, 4, 'Z'), 'acier', trou=1.2)
    tour('Frette', arrondir([(2.4,2.2), (3, 2.2), (3,3.6), (2.4,3.6)], .2), A1, 'bronze', 12); vis((XG+3.4, AY, AZ+2.9), UZ, .5)
# paliers du vilebrequin, sous les longerons
for x in (-16, 1.5, 27):
    boite('Palier_corps', (x, CY, 40), (4.6, 9, 13), 'fonte', .8)
    tour('Palier_bague', arrondir([(2.1,-3), (4.6,-3), (5.2,-2), (5.2,2), (4.6,3), (2.1,3)], .4), repere((x, CY, CZ), UX), 'bronze', 16)
    boite('Semelle_palier', (x, CY, 46), (6, 17, 2), 'fer_noir', .3); [vis((x, CY+d, 44.9), (0,0,-1), .7) for d in (-6.5, 6.5)]
    graisseur((x, CY-4.6, CZ+1), (0,-1,0), .9)
boite('Traverse_palier', (0, CY, 48), (66, 8, 3), 'fer_noir', .4)
# garde-graisse en tôle sous la roue dentée, ajouré
pts = [V3((XG, CY+15*math.cos(a), CZ+15*math.sin(a))) for a in np.linspace(rad(150), rad(290), 14)]
tuyau('Garde_dents', pts, .8, 'fer_noir', lisse=False, n=6)
barre('Patte_garde', pts[0], (XG-4, pts[0].y+4, 47), .8, 'fer_noir'); barre('Patte_garde2', pts[-1], (30, pts[-1].y, 45), .8, 'fer_noir')
barre('Patte_garde3', (30, pts[-1].y, 45), (27, pts[-1].y, 47), .8, 'fer_noir')

# ================================================================ CHEVALET et BALANCIER
for s in (1, -1):
    x = s*7.4
    L = [(-19, 57), (19, 57), (7, ZB+2), (5, ZB+7), (-5, ZB+7), (-7, ZB+2)]
    trous = [[(-9, 66), (9, 66), (6.4, 98), (-6.4, 98)], cercle(0, 111, 4.6), [(-3.6, ZB-22), (3.6, ZB-22), (2.8, ZB-10), (-2.8, ZB-10)]]
    plaque('Joue_chevalet', [L]+trous, 2.6, Matrix(((0,0,1,x),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'peinture_verte', .5)
    for z in (62, 104, ZB-28):
        y = 16-(z-57)*.115; 
        for sy in (-1, 1): vis((x+s*1.4, sy*(y-1.4), z), (s,0,0), .8, ('acier','bronze')[int(z) % 2], 'carree')
    boite('Sabot_chevalet', (s*9.5, 0, 58.2), (9, 44, 2.4), 'fer_noir', .4); [vis((s*11.5, y, 59.4), UZ, 1.0, 'acier') for y in (-18, -10, 10, 18)]
    # chapeau de palier
    tour('Chapeau', arrondir([(0,0), (6.4,0), (6.4,2), (4.8,3), (2,3), (2,4), (0,4)], .4), repere((s*8.6, 0, ZB), (s,0,0)), 'bronze', 18); couronne_vis(repere((s*11.6, 0, ZB), (s,0,0)), 4.2, 4, .65, 0., 'acier', 'carree', .785)
    graisseur((s*10, 0, ZB+6), UZ, 1.0)
for z in (102, 142): barre('Entretoise', (-8, 0, z), (8, 0, z), 1.6, 'fer_noir')
# paliers usés : peinture frottée, repeint d'une autre couleur à hauteur des coudes
for s in (1, -1): plaque('Repeint', [rectangle(9, 6, 1.5)], .3, base3((s*8.75, 0, 61.5), (0,1,0), (s,0,0)), 'peinture_creme', .08) if s > 0 else None
mot = lambda t, Mx, h, m='encre': texte(t, Mx, h, m, .06)
plaque_id((-8.76, 0, 62.6), (-1,0,0), [('DRAISINE D-2', 2.0), ('Propriété de la Fonderie', 1.0)], 12, 6)
plaque('Repeint_joue', [rectangle(12, 9, 2)], .3, base3((8.75, 9, 84), (0,1,0), (1,0,0)), 'peinture_creme', .08) if False else None

BAL = pivot('balancier', (0, 0, ZB))
with pris(BAL):
    barre('Axe_balancier', (-12, 0, ZB), (15.6, 0, ZB), 2.0, 'acier_poli', .2, 12)
    barre('Tube', (0, -80, ZB), (0, 80, ZB), 4.0, 'acier', .5, 16)
    tour('Manchon', arrondir([(4,-9), (5.6,-9), (6.4,-6), (6.4,6), (5.6,9), (4,9)], .6), repere((0,0,ZB), UY), 'fonte', 18)
    for y in (-60, 30, 62): tour('Frette', arrondir([(3.9,-1.4), (4.8,-1.4), (4.8,1.4), (3.9,1.4)], .3), repere((0, y, ZB), UY), ('laiton_mat','fer_noir')[abs(y) > 50], 14); vis((0, y, ZB+4.9), UZ, .8, 'acier')
    for s in (-1, 1):
        y = s*76
        tour('Te', arrondir([(0,-6), (5.2,-6), (5.6,-4.5), (5.6,4.5), (5.2,6), (0,6)], .5), repere((0,y,ZB), UY), 'bronze', 16)
        barre('Traverse_poignee', (-31, y, ZB), (31, y, ZB), 2.0, 'acier', .3, 12)
        for sx in (-1, 1):
            barre('Manchon_poli', (sx*17, y, ZB), (sx*30, y, ZB), 2.4, 'acier_poli', .3, 12)
            anneau('Collerette', (sx*16, y, ZB), (1,0,0), 3.8, 1.6, 'bronze', 14, 1.6); boule('Bout', (sx*31.5, y, ZB), 2.9, 'laiton', 12)
        barre('Cale_bout', (0, s*78, ZB), (0, s*84, ZB), 3.2, 'fonte', .8, 12); vis((0, s*84, ZB), (0,s,0), 1.4, 'acier')
        # étrier diagonal soudé
        for sx in (-1, 1): tuyau('Jambe_etrier', [(sx*13, y, ZB), (sx*2.8, y-s*12, ZB)], 1.1, 'fer_noir', lisse=False, n=8)
    # troisième poignée, soudée après coup au bout arrière, de travers
    tuyau('Poignee_3', coudes([(0, 70, ZB+2), (1, 72, ZB+13), (16, 76, ZB+15)], 4), 1.5, 'tole_rouillee', lisse=False, n=8)
    barre('Grip_3', (8, 74.3, ZB+14.2), (18.5, 76.8, ZB+15.3), 2.1, 'acier_poli', .4, 10)
    for d in (-1, 1): boule('Soudure', (d*1.8, 70, ZB+3.6), 1.7, 'tole_rouillee', 8)
    # attache de bielle : axe déporté
    barre('Axe_bielle', (0, YP, ZB), (17.5, YP, ZB), 1.8, 'acier_poli', .2, 12)
    tour('Bossage', arrondir([(3.9,-4), (6,-4), (6,4), (3.9,4)], .5), repere((0, YP, ZB), UY), 'fonte', 16)
    barre('Entretoise_axe', (3, YP, ZB), (11.5, YP, ZB), 3.0, 'fonte', .5, 12)
    vis((17.6, YP, ZB), (1,0,0), 1.4, 'bronze')
BIE = pivot('bielle', pin(0)+V3((14,0,0)))
with pris(BIE):
    a, b = pin(0)+V3((14,0,0)), manu(PHI0)+V3((14,0,0)); d = (b-a)
    Mx = base3(a, d, (1,0,0)); L = d.length
    plaque('Bielle_forgee', [[(0,-3.4), (L*.5,-2.8), (L,-3.8), (L,3.8), (L*.5,2.8), (0,3.4)], [(14,-1.1), (L*.46,-.8), (L*.46,.8), (14,1.1)], [(L*.54,-.8), (L-14,-1.3), (L-14,1.3), (L*.54,.8)]], 2.6, Mx, 'acier', .6)
    for p, r in ((a, 4.2), (b, 4.8)):
        tour('Tete_bielle', arrondir([(2.6,-2), (r,-2), (r+.5,-1), (r+.5,1), (r,2), (2.6,2)], .4), repere(p, UX), 'acier', 18)
        tour('Bague', arrondir([(1.9,-2.3), (2.8,-2.3), (2.8,2.3), (1.9,2.3)], .2), repere(p, UX), 'bronze', 14)
        couronne_vis(repere(p+V3((2.1,0,0)), UX), r*.8, 4, .5, 0., 'fer_noir', 'carree', .785)
    graisseur(a+V3((0,0,4.4)), UZ, .9); graisseur(b+V3((0,-4.9,0)), (0,-1,0), .9)

# ================================================================ PALPEUR, TIMBRE, MARTEAU
YT = -18.
DOIGT = pivot('doigt', (-10, YT, 40))
with pris(DOIGT):
    plaque('Lame', [[(-7,2), (7,2), (4,28), (5,44), (-5,44), (-4,28)]], 1.9, Matrix(((0,0,1,-10),(1,0,0,YT),(0,1,0,0),(0,0,0,1))), 'acier_poli', .5)
    plaque('Sabot', [[(-11,.7), (-6,5), (6,5), (11,.7)]], 2.8, Matrix(((0,0,1,-10),(1,0,0,YT),(0,1,0,0),(0,0,0,1))), 'bronze', .6)
    for dy in (-5, 0, 5): vis((-8.5, YT+dy, 3), (1,0,0), .7, 'acier')
    for dy in (-3.4, 3.4): vis((-11.1, YT+dy, 36), (-1,0,0), .9, 'acier')
    barre('Tringle_doigt', (-10, YT, 44), (-10, YT, 68), 1.3, 'acier', .2, 8)
    tourillon((-10, YT, 68), (1,0,0), 2.2, 4, 'bronze', 5, False)
# coulisse et pivot sous le châssis, tringle de relevage
for dy in (-7.5, 7.5):
    boite('Guide', (-10, YT+dy, 41), (5, 3, 24), 'fonte', .5); [vis((-12.6, YT+dy, z), (-1,0,0), .8) for z in (33, 48)]
for z in (31, 45): boite('Bride_guide', (-12.6, YT, z), (1.2, 17, 3), 'fer_noir', .25)
boite('Support_guide', (-10, YT, 52), (8, 20, 4), 'fer_noir', .4); boite('Traverse_guide', (-9, YT, 50), (40, 5, 3), 'fer_noir', .3)
tuyau('Tringle_relevage', [(-13, YT, 45), (-20, YT+10, 44), (-46, 2, 46), (-71, 4, 46)], .7, 'acier', lisse=False, n=6)
# timbre de bronze sur sa potence, marteau à levier
TX, TY = -25., -20.
barre('Potence_timbre', (TX-9, TY, 57), (TX-9, TY, 92), 1.8, 'fer_noir', .3, 10)
tuyau('Col_timbre', [(TX-9, TY, 91), (TX-8, TY, 97), (TX-3, TY, 99), (TX, TY, 96)], 1.4, 'fer_noir', n=8)
tour('Embase_timbre', arrondir([(0,0), (5,0), (4,3), (2.4,4), (0,4)], .4), repere((TX-9, TY, 56.8), UZ), 'fonte', 14); couronne_vis(repere((TX-9, TY, 58), UZ), 3.8, 3, .6)
tour('Timbre', arrondir([(8,0), (8.2,.8), (7.2,2.6), (6.4,7), (4.6,10), (2,11.4), (0,11.6), (0,10.6), (1.8,10.3), (4,9), (5.6,6.4), (6.3,2.4), (7,.2)], .25), repere((TX, TY, 83), UZ), 'bronze', 28)
boule('Bouton_timbre', (TX, TY, 95.4), 1.5, 'laiton', 10)
MART = pivot('marteau', (-10, YT, 76))
with pris(MART):
    barre('Levier_marteau', (-9.5, YT, 76), (-16.6, YT, 87), .9, 'acier', .2, 8); boule('Masse_marteau', (-17.2, YT, 87.6), 2.3, 'fer_noir', 10)
    barre('Bras_tringle', (-10, YT, 76), (-10, YT, 69), 1.0, 'acier', .2, 8); tourillon((-10, YT, 76), (0,1,0), 2.0, 4.4, 'laiton_mat', 5, False)
for dy in (-3.3, 3.3): boite('Chape_marteau', (-7.6, YT+dy, 66.5), (3, 1.4, 21), 'fer_noir', .3)
boite('Pied_chape', (-7.6, YT, 57), (7, 10, 1.6), 'fer_noir', .3)
plaque_id((TX-9, TY-1.42, 74), (0,-1,0), [('UN COUP', 1.1), ('UN GALET', 1.1)], 9, 5.5)

# ================================================================ FREIN À CRANS (côté gauche)
barre('Axe_frein', (-66, 24, 48), (-76, 24, 48), 1.6, 'acier', .2, 10)
boite('Chape_frein', (-69, 24, 50), (6, 7, 9), 'fer_noir', .6)
barre('Levier_frein', (-74.6, 24, 48), (-74.6, 6, 108), 1.6, 'fer_noir', .4, 10)
barre('Poignee_frein', (-74.6, 6.6, 106), (-74.6, 2.6, 119), 2.4, 'peinture_rouge', .8, 12)
tuyau('Gachette', [(-74.6, 5.8, 108), (-74.6, 0, 116)], .7, 'acier', lisse=False, n=6)
sect = [(24+32*math.sin(rad(a)), 48+32*math.cos(rad(a))) for a in np.linspace(-34, -2, 7)]
plaque('Secteur', [sect+[(24+26*math.sin(rad(a)), 48+26*math.cos(rad(a))) for a in np.linspace(-2, -34, 7)]], 1.2, Matrix(((0,0,1,-72.6),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'laiton_mat', .3)
for a in np.linspace(-31, -5, 5): boite('Cran', (-72.6, 24+32.6*math.sin(rad(a)), 48+32.6*math.cos(rad(a))), (1.6, 2, 2), 'acier', .3)
for a in (-30, -6): barre('Patte_secteur', (-72.6, 24+29*math.sin(rad(a)), 48+29*math.cos(rad(a))), (-72.6, 24+29*math.sin(rad(a))*.6, 55), .9, 'fer_noir')
barre('Tringle_frein', (-74, 24, 44), (-69.5, 38, 40), 1.0, 'acier', .2, 8)
# sabot de fonte en gouttière sur la roue arrière gauche
arc_ = [(26.3, a) for a in np.linspace(rad(118), rad(170), 7)]+[(31, a) for a in np.linspace(rad(170), rad(118), 7)]
plaque('Sabot_frein', [[(AY+r*math.cos(a), AZ+r*math.sin(a)) for r, a in arc_]], 7.4, Matrix(((0,0,1,-61),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'fonte', .8)
barre('Porte_sabot', (-66, AY+31*math.cos(rad(145)), AZ+31*math.sin(rad(145))), (-70, 37.5, 40), 1.2, 'fer_noir')
barre('Pendant_sabot', (-69.5, 38, 40), (-69.5, 36, 52), 1.2, 'fer_noir'); boite('Gousset_sabot', (-69, 36, 52), (4, 5, 3), 'fer_noir', .4)
vis((-64.8, AY+29*math.cos(rad(145)), AZ+29*math.sin(rad(145))), (-1,0,0), 1.0)

# ================================================================ LANTERNE ROUGE (arrière, coin gauche)
LX, LY = -64., 111.
barre('Hampe', (LX, LY, 56), (LX, LY, 128), 1.6, 'fer_noir', .3, 10)
tour('Pied_hampe', arrondir([(0,0), (5,0), (4,3), (2,5), (0,5)], .4), repere((LX, LY, 57), UZ), 'fonte', 12); couronne_vis(repere((LX, LY, 58.4), UZ), 3.8, 4, .55)
barre('Jambe_hampe', (LX+12, LY, 57), (LX, LY, 86), .9, 'fer_noir')
tour('Cuve_huile', arrondir([(0,0), (6,0), (8,2), (8,4.6), (6.5,5.6), (0,5.6)], .4), repere((LX, LY, 126), UZ), 'laiton_mat', 20)
tour('Verre_rouge', [(6.2,0), (7.2,3), (7.2,11), (6.2,14)], repere((LX, LY, 131.4), UZ), 'signal_rouge', 18)
for i in range(4):
    a = rad(45+90*i); p = V3((LX+7.6*math.cos(a), LY+7.6*math.sin(a), 0)); tuyau('Cage', [(p.x, p.y, 130), (p.x*1+0, p.y, 147)], .55, 'fer_noir', lisse=False, n=6)
for z in (131.4, 146): anneau('Cercle_lant', (LX, LY, z), UZ, 8.4, 1.4, 'fer_noir', 20, 1.2)
tour('Chapeau_lant', arrondir([(7.6,0), (8.6,.1), (9,1), (5,4), (3,4.6), (3,6.4), (4.6,7), (0,9)], .3), repere((LX, LY, 145.2), UZ), 'fer_noir', 20)
anneau('Anse', (LX, LY, 157), (0,1,0), 3.2, .8, 'laiton', 14)
lampe((LX, LY+9, 139), puissance=45, couleur=(1.0, .12, .05), portee=7., groupe='rue')
vapeur((LX, LY, 156), (0,0,1), .12, .03, .2, genre='fumee')
# fanal avant sous le nez : éclaire la fente
tour('Fanal', arrondir([(0,0), (4.4,0), (5.6,5), (4.6,5.4), (0,4)], .3), repere((-30, -117, 45.5), (0,-.5,-.8)), 'laiton_mat', 14)
boite('Patte_fanal', (-30, -115.5, 49), (4, 5, 8), 'fer_noir', .4)
tour('Lentille_fanal', [(4.2,0), (2.6,.9), (0,1.2)], repere(V3((-30,-117,45.5))+V3((0,-.5,-.8)).normalized()*4.6, (0,-.5,-.8)), 'lampe', 14)
lampe((-30, -121, 39), puissance=70, d=(0,-.45,-.9), angle=110, portee=6., groupe='rue')

# ================================================================ COFFRE DE VOIE : rail de rechange à droite, burettes et cales à gauche
prof_rail = [(-4.5,0), (4.5,0), (4.5,1.2), (1.2,2.2), (1,6), (3.4,6.8), (3.4,9.4), (.6,9.4), (.4,7.8), (-1,7.8), (-1.2,9.4), (-3,9.4), (-3,6.8), (-1,6), (-1.2,2.2), (-4.5,1.2)]
balayage('Coupon_rail', [(52, -30, 61), (52, 30, 61)], prof_rail, 'tole_rouillee')
for y in (-20, 20):
    boite('Berceau', (52, y, 59), (15, 6, 4.4), 'fonte', .6)
    tuyau('Sangle', coudes([(44, y, 57), (44.5, y, 66), (50, y, 71.6), (55.5, y, 71), (59.5, y, 66), (60, y, 57)], 3), .9, 'mailles', lisse=False, n=6)
    for x in (44, 60): vis((x, y, 58), UZ, 1.0, 'acier'); anneau('Boucle', (x, y, 61), (0,1,0), 2.0, .6, 'laiton', 10)
# coffre ouvert à gauche
for x in (-60, -34): boite('Joue_coffre', (x, 9, 66), (1.4, 44, 18), 'peinture_verte', .4)
for y in (-13, 31): boite('Bout_coffre', (-47, y, 66), (27.4, 1.4, 18), 'peinture_verte', .4); rl((-58, y+(-.66 if y < 0 else .66), 73), (-36, y+(-.66 if y < 0 else .66), 73), (0, -1 if y < 0 else 1, 0), 5, .6)
boite('Fond_coffre', (-47, 9, 58), (26, 44, 1.6), 'tole', .2)
for y in (-4, 22): boite('Cerclage', (-60.8, y, 66), (.8, 3, 18.6), 'fer_noir', .15); [vis((-61.2, y, z), (-1,0,0), .7) for z in (60, 72)]
# couvercle bosselé relevé contre le bord
boite('Couvercle', (-62.5, 9, 81), (1.4, 44, 17), 'tole', .5, None); [tourillon((-61, y, 74.6), (0,1,0), 1.2, 5, 'fer_noir', 4, False) for y in (-5, 23)]
def burette(x, y, h, mat, bec):
    z = 58.6; F = repere((x, y, z), UZ)
    tour('Burette', arrondir([(0,0), (3.4,0), (3.7,1), (3.4,h*.7), (1.4,h), (1.4,h+1.6), (.6,h+2), (0,h+2)], .4), F, mat, 16)
    tuyau('Bec', [(x, y, z+h+1.6), (x+bec*2, y-1, z+h+6), (x+bec*6, y-2.4, z+h+8)], .45, mat, n=6)
    tuyau('Anse_b', [(x, y+2.8, z+h*.75), (x, y+5.4, z+h*.6), (x, y+5, z+3), (x, y+3, z+2)], .42, 'fer_noir', n=6)
    anneau('Jonc', (x, y, z+h*.4), UZ, 3.8, .5, 'laiton', 16, .9)
burette(-52, -5, 15, 'fer_blanc', -1); burette(-41, 1, 12, 'cuivre', 1); burette(-49, 8, 13.5, 'fer_blanc', 1)
for i in range(5): boite('Cale', (-47+(i % 3-1)*.9, 21+(i % 2)*.8, 59.2+i*.95), (20, 8, 1.15), ('acier','fonte','tole_rouillee')[i % 3], .25, None)
boite('Godet_vis', (-40, 14, 61), (8, 7, 4), 'fer_blanc', .4)
for k in range(3): a = k*2.4; barre('Vis_vrac', (-40+2.4*math.cos(a)*((k % 3)/2), 14+2*math.sin(a)*((k % 3)/2), 62.4), (-40+2.8*math.cos(a+1), 14+2.4*math.sin(a+1), 65.4+(k % 3)*.6), .55, ('acier','laiton','bronze')[k % 3], .1, 6)
# clé carrée de remontage pendue au chevalet
barre('Clou_cle', (-8.6, -5, 114), (-12.4, -5, 114), .7, 'fer_noir')
anneau('Cle_anneau', (-12, -5, 111), (1,0,0), 3.0, .9, 'laiton', 16); barre('Cle_tige', (-12, -5, 108.4), (-12, -5, 96), .9, 'acier', .2, 8); boite('Cle_panneton', (-12, -5, 95), (2.4, 2.4, 4), 'acier', .3)
# ================================================================ COMPTE-GALETS : secteur denté de laiton calé sur l'axe du balancier, pignon, roue de report, aiguille
# l'aiguille suit la course du balancier (pas de rochet modélisé : elle ne cumule pas les galets)
XS = 14.; MS = .8
AS = repere((XS, 0, ZB), (1,0,0)); q_ = AS.inverted()@V3((XS, 0, ZB-10)); a0 = math.atan2(q_.y, q_.x)
AP, phP = engrener(AS, MS, 72, 12, a0)
i0 = int(round(a0/(2*math.pi/72)))
_dev = meca._developpante(MS, 72, k=3)[0]; k_ = len(_dev)//72
dents = [_dev[(i % 72)*k_+j] for i in range(i0-6, i0+7) for j in range(k_)]
def arc_s(r, u, v, n): return [(r*math.cos(t), r*math.sin(t)) for t in np.linspace(u, v, n)]
moy = arc_s(5.6, a0+rad(75), a0+rad(285), 10)
contour = dents+[(5.6*math.cos(a0+rad(75)), 5.6*math.sin(a0+rad(75)))]+moy[1:]
fen = [arc_s(25.5, a0+d*rad(3), a0+d*rad(23), 7)+arc_s(10.5, a0+d*rad(19), a0+d*rad(5), 3) for d in (-1, 1)]
with pris(BAL):
    o_ = plaque('Secteur_galets', [contour]+fen+[cercle(17*math.cos(a0), 17*math.sin(a0), 1.3)], 1.6, AS, 'laiton', .06)
    meca.ENGRENAGES.append(dict(o=o_, m=MS, z=72, ep=1.6, tours=0., M=AS.copy()))
    tour('Moyeu_secteur', arrondir([(0,-1.6), (3.8,-1.6), (3.8,1.2), (2.4,1.8), (0,1.8)], .3), repere((XS, 0, ZB), (1,0,0)), 'bronze', 14)
    vis((XS+1.8, 0, ZB), (1,0,0), 1.4, 'acier', 'carree', False)
# platine de laiton terni vissée sur la joue droite
CP = AP.translation; zp = CP.z
boite('Platine_compte', (9.3, -4, zp-1.2), (1.4, 24, 19.4), 'laiton_mat', .5)
for dy in (-14, 6):
    for dz in (-8.6, 6.3): vis((10, dy, zp+dz), (1,0,0), .8, 'acier', 'fendue', False)
P1 = pivot('pignon_galets', (XS, 0, zp), axe=(1,0,0))
with pris(P1):
    roue('Pignon_galets', MS, 12, 2.0, AP@Matrix.Rotation(phP, 4, 'Z'), 'acier', trou=.9)
    A40 = repere((16.2, 0, zp), (1,0,0))
    roue('Roue_report', .4, 30, 1.1, A40, 'laiton', trou=1.0, bras=4)
    barre('Arbre_galets', (9.6, 0, zp), (17.6, 0, zp), 1.0, 'acier_poli', .1, 8); vis((17.6, 0, zp), (1,0,0), .9, 'bronze', 'carree', False)
q_ = A40.inverted()@V3((16.2, -10, zp)); AQ, phQ = engrener(A40, .4, 30, 14, math.atan2(q_.y, q_.x))
CQ = AQ.translation
P2 = pivot('aiguille_galets', CQ, axe=(1,0,0))
barre('Arbre_aiguille', (9.6, CQ.y, CQ.z), (18.2, CQ.y, CQ.z), .7, 'acier_poli', .1, 8)
with pris(P2):
    roue('Pignon_aiguille', .4, 14, 1.3, AQ@Matrix.Rotation(phQ, 4, 'Z'), 'acier', trou=.5)
# cadran d'émail devant le pignon, porté par l'arbre
CD = V3((17.9, CQ.y, CQ.z)); FD = repere(CD, (1,0,0))
rond('Cadran_galets', [(5.6,-.7), (6.2,0), (5.8,.8), (5.2,.5), (0,.5)], CD, (1,0,0), 'laiton', 20)
rond('Email_galets', [(5.1,.55), (0,.62)], CD, (1,0,0), 'email_blanc', 20)
for i in range(6): a = i*math.pi/3; boite('Index_galets', (0,0,0), (.45, 1.3, .2), 'encre', .05, FD@Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,4.1,.64)))
with pris(P2):
    barre('Axe_aig', CD+V3((.2,0,0)), CD+V3((1.2,0,0)), .6, 'acier', .05, 6)
    boite('Aiguille_galets', (0,0,0), (.55, 5.4, .3), 'encre_rouge', .05, FD@Matrix.Translation((0,1.7,1.1))); vis(CD+V3((1.3,0,0)), (1,0,0), .7, 'bronze', 'carree', False)
plaque_id((10.06, 0, zp-8.8), (1,0,0), [('GALETS', 1.5)], 8, 2.6)

# ================================================================ DEMI-CORPS
def loft(nom, rings, mat, lis=50.):
    n = len(rings[0]); V = [p for r in rings for p in r]; F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(rings)-1) for j in range(n)]
    F += [[j for j in range(n)][::-1], [(len(rings)-1)*n+j for j in range(n)]]; return maillage(nom, V, F, mat, lisse=lis)
YC = 99.
class Demi:
    def __init__(s, sg, nom, prof, peau, bande_, accent):
        s.sg, s.nom, s.prof, s.peau, s.bande, s.accent = sg, nom, prof, peau, bande_, accent
    def W(s, u, v, z): return V3((-s.sg*u, s.sg*(YC-v), z))
    def D(s, u, v, z): return V3((-s.sg*u, -s.sg*v, z))
    def dim(s, z): return [float(np.interp(z, [p[0] for p in s.prof], [p[i] for p in s.prof])) for i in (1, 2)]
    def surf(s, a, z, d=0., e=2.5):
        rx, ry = s.dim(z); a = rad(a); g = lambda q: math.copysign(abs(q)**(2/e), q); return s.W((rx+d)*g(math.sin(a)), (ry+d)*g(math.cos(a)), z)
    def norm(s, a, z):
        n = (s.surf(a+1.5, z)-s.surf(a-1.5, z)).cross(s.surf(a, z+.8)-s.surf(a, z-.8)).normalized(); return n if n.dot(s.surf(a, z)-s.W(0,0,z)) > 0 else -n
    def ceinture(s, z, h, mat, riv=15., rm='bronze', d=.25):
        P = [s.surf(a, z, d) for a in np.linspace(0, 360, 19)][:-1]
        balayage('Ceinture', P, [(-.7,-h/2), (.5,-h/2+.4), (.5,h/2-.4), (-.7,h/2)], mat, UZ, True)
        for a in np.arange(4, 360, riv): rivets([s.surf(a, z, d+.45)], [s.norm(a, z)], .75, rm)

def demi_corps(T, sg):
    s = T; W, D = s.W, s.D
    # embase boulonnée : disque Ø 380, huit vis fendues, plaque de reprise
    tour('Embase', arrondir([(0,0), (19,0), (19,1.6), (17.6,3), (15.5,3.4), (15.5,6.4), (13,7.6), (0,7.6)], .5), repere(W(0,0,56.8), UZ), 'fer_blanc', 36)
    couronne_vis(repere(W(0,0,59.6), UZ), 17.2, 8, 1.25, 0., 'acier', 'fendue', rad(22.5))
    Mp = base3(W(0,-15.75,61.4), D(-1,0,0), D(0,-1,0))
    plaque('Plaque_reprise', [rectangle(21, 6, .8)], .6, Mp, 'email_blanc', .15)
    mot('REPRISE DE MATÉRIEL', Mp@Matrix.Translation((0,.9,.36)), 1.7); mot(('2 jambes · 1 120 th' if sg < 0 else '2 jambes · 1 080 th'), Mp@Matrix.Translation((0,-1.6,.36)), 1.4)
    for x in (-9.3, 9.3): vis(Mp@V3((x, -1.8, .3)), D(0,-1,0), .6, 'acier', 'fendue', False)

def cuve(s, plis=18):
    zs = [s.prof[0][0]]+[z for z in np.linspace(s.prof[0][0], s.prof[-1][0], 17)[1:]]
    loft('Cuve_torse', [[s.surf(a, z) for a in np.linspace(0, 360, plis+1)[:-1]] for z in zs], s.peau)

def accumulateur(s, v, z0, z1, mat, u=0.):
    W, D = s.W, s.D; h = z1-z0
    tour('Accu', arrondir([(0,0), (5,0), (8,2.6), (8,h-2.6), (5,h), (0,h)], .7), repere(W(u,v,z0), UZ), mat, 24)
    for z in (z0+5, z0+h*.5, z1-5):
        jonc('Frette_accu', W(u,v,z), UZ, 8.8, 1.0, 'fer_noir', 12, 2.4)
        for a in range(0, 360, 60): rivets([W(u,v,z)+V3((8.75*math.cos(rad(a)), 8.75*math.sin(rad(a)), 0))], [V3((math.cos(rad(a)), math.sin(rad(a)), 0))], .65, 'bronze')
        barre('Patte_accu', W(u, v+6, z), W(u*.6, v+12, z), 1.5, 'fer_noir', .3, 8)
    # soupape, manomètre, robinet de remplissage, purge
    tour('Soupape', arrondir([(0,0), (2.2,0), (2.2,2), (1.2,2.6), (1.2,5), (2,5.6), (2,7), (0,7.6)], .25), repere(W(u,v,z1-.6), UZ), 'laiton', 12)
    vapeur(W(u,v,z1+9), (0,0,1), .3, .08, .9, genre='vapeur', rythme=.25)
    conduite([W(u+4, v, z1-2), W(u+11, v-1, z1+1), W(u+11, v-3, z1-5)], .9, 'cuivre', False)
    cadran(repere(W(u+11, v-4.4, z1-9), D(0,-1,0)), 4.6, 16, 12, 9 if s.sg < 0 else 6, animer=(.02, 2.))
    tour('Dos_cadran', [(0,-.4), (4.9,-.4), (4.9,.3), (0,.3)], repere(W(u+11, v-4.4, z1-9), D(0,-1,0)), 'laiton')
    barre('Axe_cadran', W(u+11, v-4.2, z1-9), W(u+11, v-7.0, z1-9), .8, 'acier', .1, 6)
    barre('Col_cadran', W(u+11, v-3, z1-5), W(u+11, v-5.0, z1-9), 1.1, 'laiton', .2, 8)
    pz = W(u-13, v-1, z0+12)
    barre('Piquage', W(u-6, v-1, z0+12), pz, 2.4, 'bronze', .4, 10); bride(W(u-10, v-1, z0+12), D(1,0,0), 2.4, 'fonte', 4)
    volant(W(u-10, v-7, z0+12), D(0,-1,0), 3.4, 'peinture_rouge', 4, 3)
    barre('Tige_volant', W(u-10, v-1, z0+12), W(u-10, v-7, z0+12), .9, 'acier', .1, 8)
    ancre('prise_vapeur', pz, D(-1,0,0))
    robinet(W(u, v, z0-3), UZ, D(0,-1,0), 1.1); barre('Purge', W(u,v,z0+1), W(u,v,z0-6), 1.1, 'cuivre', .2, 8)
    vapeur(W(u,v,z0-7), (0,0,-1), .2, .02, .3, genre='goutte', rythme=.4)

def pompe_et_epaules(s, rx):
    W, D = s.W, s.D
    for u in (-1, 1):
        # pignon de pompe au flanc droit (vu de dos), huile vers l'épaule
        boite('Collet_ep', W(u*(rx-2), 0, 137), (7, 13, 13), 'fonte', 1.5)
        tourillon(W(u*(rx+3), 0, 137), UX, 6.6, 7, s.accent, 5)
    u = 1 if s.sg < 0 else -1
    boite('Pompe', W(u*19.5, -3, 93), (8, 11, 15), 'fonte', 1.6)
    for dz in (-5, 5):
        for dv in (-4, 4): vis(W(u*23.6, -3+dv, 93+dz), D(u,0,0), .8, 'acier')
    A0 = repere(W(u*24.4, -3, 96), D(u,0,0))
    roue('Roue_pompe', .2, 20, 1.2, A0, 'laiton', trou=.8, bras=4)
    A1, p1 = engrener(A0, .2, 20, 12, rad(-90))
    roue('Pignon_pompe', .2, 12, 1.4, A1@Matrix.Rotation(p1, 4, 'Z'), 'acier', trou=.4)
    for Ax in (A0, A1): barre('Arbre_pompe', Ax@V3((0,0,-2)), Ax@V3((0,0,1.6)), .7, 'acier_poli', .1, 8); vis(Ax@V3((0,0,1.6)), D(u,0,0), .7, 'bronze')
    for u2 in (-1, 1):
        flexible([W(u*20, -3+2*u2*u, 101), W(u2*19, -16, 112+u2*3), W(u2*(rx+2), -8, 128), W(u2*(rx+3), -3, 134)], 1.15, 'fer_noir', True, 5.2)
    conduite([W(u*19, -5, 86), W(u*14, -13, 80), W(u*7, -19, 84), W(u*3, -21, 92)], 1.0, 'cuivre', True)

def barillet(s, z):
    W, D = s.W, s.D; ry = s.dim(z)[1]
    boite('Niche', W(0, ry-1, z), (19, 4, 19), 'trou', .5)
    cad = [W(x, ry+1.4, z+y) for x, y in rectangle(21, 21, 5)]
    balayage('Cadre_niche', cad, [(-1.6,-1), (1.6,-1), (1.2,1.2), (-1.2,1.2)], 'laiton' if s.sg < 0 else 'fer_noir', D(0,1,0), True)
    rivets([p+D(0,1.0,0) for p in cad[::max(1, len(cad)//8)]], [D(0,1,0)]*len(cad[::max(1, len(cad)//8)]), 1.0, 'acier')
    A0 = repere(W(-2.2, ry+1.1, z+1), D(0,1,0))
    tour('Barillet', arrondir([(0,-1.4), (4.8,-1.4), (5.2,-.9), (5.2,-.4), (0,-.4)], .2), A0, 'laiton_mat', 24)
    roue('Roue_bar', .2, 24, .7, A0, 'laiton', trou=.7, bras=4)
    A1, p1 = engrener(A0, .2, 24, 12, rad(-25)); roue('Pignon_bar', .2, 12, .9, A1@Matrix.Rotation(p1, 4, 'Z'), 'acier', trou=.3)
    A1b = A1@Matrix.Translation((0,0,.85)); roue('Roue_2', .2, 24, .5, A1b@Matrix.Rotation(p1, 4, 'Z'), 'bronze', trou=.3, bras=4)
    A2, p2 = engrener(A1b, .2, 24, 12, rad(100), p1); roue('Pignon_3', .2, 12, .7, A2@Matrix.Rotation(p2, 4, 'Z'), 'acier', trou=.2)
    for Ax in (A0, A1, A2): barre('Arbre_bar', Ax@V3((0,0,-3)), Ax@V3((0,0,2)), .5, 'acier_poli', .1, 8); vis(Ax@V3((0,0,2)), D(0,1,0), .38, 'bronze', 'carree')
    boite('Carre_cle', A0@V3((0,0,2.4)), (1.1, 1.1, 1.1), 'acier', .1)
    boite('Platine_bar', W(0, ry-.2, z), (16, 1, 16), 'fer_noir', .2)

# ------------------------------------------------ têtes
def cou(s, z0, z1, r):
    W = s.W
    tour('Col', arrondir([(0,0), (r+4,0), (r+3,2), (r,3), (0,3)], .4), repere(W(0,0,z0), UZ), 'fer_noir', 20)
    couronne_vis(repere(W(0,0,z0+2), UZ), r+2.4, 6, .6, .3, 'acier', 'carree')
    n_ = 4 if z1 < 160 else 7; h_ = (z1+2.5-z0-2)/n_
    prof_ = [(r*1.05, z0+2)]
    for i in range(n_): prof_ += [(r*1.62-i*.25, z0+2+h_*(i+.5)), (r*1.05, z0+2+h_*(i+1))]
    tour('Soufflet_cou', prof_, repere(W(0,0,0), UZ), 'mailles', 14)
    anneau('Collier_cou', W(0,0,z1+1.6), UZ, r*1.7, 1.6, 'laiton', 16, 2.0)
    barre('Pivot_cou', W(0,0,z0+1), W(0,0,z1+2), r*.45, 'acier_poli', .2, 10)

def tete_fonte(s):
    W, D = s.W, s.D; z = 170.; F = D(0,-1,0)                       # la face regarde dehors
    tour('Crane', arrondir([(0,-13), (8,-13), (12.6,-10), (13.4,-3), (13.2,3), (11,9), (6.4,12.6), (0,13.6)], 1.2), repere(W(0,0,z), UZ), 'fonte', 32)
    anneau('Jonc_crane', W(0,0,z-3), UZ, 14, 1.2, 'fer_noir', 32, 2.6)
    for a in range(0, 360, 24): rivets([W(0,0,z-3)+V3((14*math.cos(rad(a)), 14*math.sin(rad(a)), 0))], [V3((math.cos(rad(a)), math.sin(rad(a)), 0))], .7, 'bronze')
    tuyau('Couture_crane', [W(0, -13.4*math.cos(a), z+13.6*math.sin(a)) for a in np.linspace(.1, math.pi-.1, 8)], .7, 'fer_noir', n=6)
    # optique unique, grosse, bagues de laiton et lentille ambre
    C = W(0,-13,z+1.5); R_ = repere(C, F)
    tour('Fut_optique', arrondir([(0,-3), (8.6,-3), (8.6,2), (7.6,3), (7.6,5.4), (6.6,6), (5.4,5.6), (5.2,2.4), (0,2.4)], .5), R_, 'fer_noir', 32)
    jonc('Bague', C+F*3, F, 8.8, 1.7, 'laiton', 20, 1.6); jonc('Bague2', C+F*5.8, F, 6.8, 1.2, 'laiton', 18, 1.0)
    rond('Lentille', [(5.3,0), (3.8,1.4), (2,2.1), (0,2.3)], C+F*3.6, F, 'verre_ambre', 18)
    rond('Iris', [(2.6,0), (1.7,.9), (0,1.3)], C+F*2.4, F, 'lampe', 14)
    for i in range(8):
        a = rad(45*i); plaque('Lame_iris', [[(1.9,-1.5), (5.2,-2.6), (5.2,.4), (2.4,.9)]], .25, repere(C+F*2.7, F)@Matrix.Rotation(a, 4, 'Z'), 'acier', .06)
    couronne_vis(repere(C+F*3.6, F), 8.0, 6, .55, 0., 'acier', 'fendue', .2)
    # paupière de tôle, penchée : « doucement »
    P = [C+F*4+D(8.8*math.sin(a), 0, 8.8*math.cos(a)+(1.2 if a > 0 else 0)) for a in np.linspace(-1.35, 1.35, 12)]
    balayage('Visiere', P, [(-3.6,-.3), (3.2,-.3), (3.2,.9), (-3.6,.9)], 'tole', F)
    for u in (-9.4, 9.4): tourillon(C+D(u*1.05,-1.2,2.4), D(1,0,0), 1.7, 2.6, 'laiton_mat', 4, False)
    # bouche : ouïes à lames
    boite('Fond_ouies', W(0,-12, z-9.4), (11, 2.4, 6), 'trou', .4)
    for i in range(3): boite('Lame_ouie', W(0,-13.4, z-11.4+i*2.1), (11.6, 1.4, .9), 'laiton_mat', .25)
    for u in (-6.4, 6.4): boite('Montant_ouie', W(u,-12.6, z-9.4), (1.6, 2.6, 7.6), 'fer_noir', .4); vis(W(u,-14,z-9.4), F, .6, 'bronze')
    # loupe de voie pendue à un bras, côté droit
    tuyau('Bras_loupe', [W(-12.6,0,z+3), W(-17,-6,z+7), W(-14,-15,z+7)], .8, 'laiton', lisse=False, n=6)
    anneau('Loupe', W(-14,-15.6,z+3.6), F, 3.8, 1.0, 'laiton', 20, 1.2); tour('Verre_loupe', [(2.9,0), (0,.5)], repere(W(-14,-15.6,z+3.6), F), 'verre', 18)
    tourillon(W(-14,0,z+3), D(1,0,0), 2.6, 2.4, 'bronze', 4, False)
    tour('Oreille', arrondir([(0,0), (5,0), (5,1.6), (3.4,2.6), (0,2.6)], .4), repere(W(13,0,z-1), D(1,0,0)), 'fer_noir', 18); couronne_vis(repere(W(15.4,0,z-1), D(1,0,0)), 3.4, 4, .55)
    # couronne fumante sur la nuque (côté balancier)
    barre('Tuyere', W(4,8,z+7), W(5,10,z+19), 2.4, 'fer_noir', .4, 12); anneau('Collet_t', W(5,10,z+19), UZ, 3.4, 1.2, 'laiton_mat', 14, 2)
    for i in range(7): a = rad(51*i); barre('Dent_couronne', W(5,10,z+19)+V3((2.8*math.cos(a), 2.8*math.sin(a), 0)), W(5,10,z+21.6)+V3((3.4*math.cos(a), 3.4*math.sin(a), 0)), .5, 'laiton_mat', .1, 6)
    vapeur(W(5,10,z+22), (0,0,1), .4, .07, .5, genre='fumee', rythme=.8)
    graisseur(W(-6,2,z+12), D(-.3,.1,1), .9)
    ancre('regard', C+F*6, F)

def tete_laiton(s):
    W, D = s.W, s.D; z = 176.; F = D(0,-1,0)
    tour('Tambour_tete', arrondir([(0,-12), (9,-12), (10.4,-10), (10.4,7), (11.4,8), (11.4,10), (8,13), (3,15), (0,15.2)], .9), repere(W(0,0,z), UZ), 'laiton_mat', 28)
    for dz in (-10.6, 8.8): anneau('Jonc_tete', W(0,0,z+dz), UZ, 10.8, 1.1, 'laiton', 28, 1.6)
    for a in range(0, 360, 30): rivets([W(0,0,z-6.6)+V3((10.4*math.cos(rad(a)), 10.4*math.sin(rad(a)), 0))], [V3((math.cos(rad(a)), math.sin(rad(a)), 0))], .65, 'bronze')
    # deux petits yeux inégaux sur tubes
    for u, r, dz, av in ((-4.6, 3.3, 3.8, 5.2), (4.7, 4.3, 2.6, 3.0)):
        C = W(u,-9.6,z+dz)
        tour('Tube_oeil', arrondir([(0,0), (r+.6,0), (r+.6,av*.5), (r,av*.6), (r,av), (r*.7,av), (r*.7,av*.5), (0,av*.5)], .2), repere(C, F), 'laiton', 18)
        rond('Oeil', [(r*.72,0), (r*.45,.6), (0,.85)], C+F*(av*.55), F, 'lampe', 12); jonc('Cerc', C+F*av, F, r+.3, .7, 'fer_noir', 14, .7)
        ancre('regard', C+F*(av+1), F) if u < 0 else None
    C = W(4.7,-9.6,z+2.6)
    tuyau('Sourcil', [C+F*3.4+D(5.2*math.sin(a), 0, 5.2*math.cos(a)) for a in np.linspace(-1.2, 1.3, 7)], .8, 'fer_noir', lisse=False, n=6)
    # pavillon de voix, large
    tour('Pavillon', [(2,0), (2.4,3), (3.6,5), (6,6.6), (6.4,7), (5.4,6.8), (3,5.2), (1.6,3), (0,2)], repere(W(0,-9.6,z-6.4), D(0,-1,-.12)), 'cuivre', 24)
    for i in range(-2, 3): barre('Barreau_voix', W(i*1.7,-15.6,z-10+abs(i)*.6), W(i*1.7,-15.6,z-3-abs(i)*.6), .35, 'fer_noir', .08, 6)
    # sifflet d'un côté, rouleau des heures de l'autre
    tour('Sifflet', arrondir([(0,0), (1.6,0), (1.6,6), (2.4,6.6), (2.4,10), (0,10.6)], .3), repere(W(6,2,z+11), D(.3,.1,1)), 'laiton', 14)
    volant(W(-12.6,0,z+1), D(-1,0,0), 4.2, 'laiton', 5, 3); barre('Axe_o', W(-9.5,0,z+1), W(-12.6,0,z+1), 1.2, 'acier', .2, 8)
    plaque('Plaque_nuque', [rectangle(9, 12, 2)], .7, base3(W(0,10.6,z), D(1,0,0), D(0,1,0)), 'tole_rouillee', .2)
    for u, dz in ((-3.4, -4.4), (3.4, -4.4), (-3.4, 4.4), (3.4, 4.4)): vis(W(u,11,z+dz), D(0,1,0), .7, 'acier', 'fendue')
    barre('Tuyere2', W(-5,6,z+10), W(-6.6,9,z+17), 1.8, 'cuivre', .3, 10); anneau('Collet2', W(-6.6,9,z+17), UZ, 2.6, 1, 'laiton', 12, 1.4)
    vapeur(W(-6.6,9,z+19), (0,0,1), .25, .05, .5, genre='fumee', rythme=.5)
    # givre dans le dos, goutte
    vapeur(W(0,12,z-6), (0,0,-1), .1, .02, .2, genre='goutte', rythme=.2)

# ------------------------------------------------ bras
def bras(s, u, shoulder, elbow, wrist, P_torse, greffe=False):
    S, E, Wp = shoulder, elbow, wrist
    up = pivot(f'bras_{s.nom}_{u}', S, P_torse); av = pivot(f'avant_{s.nom}_{u}', E, up)
    ax = (E-S).cross(Wp-E).normalized()
    m1 = 'fer_noir' if s.sg < 0 else 'laiton'; m2 = 'fonte' if s.sg < 0 else 'laiton_mat'
    if greffe: m1, m2 = 'cuivre', 'tole'
    with pris(up):
        boule('Rotule_ep', S, 5.4, 'acier', 14)
        for d in (-4.0, 4.0): longeron(S, E, ax, 5.4, 4.6, 1.8, d, 'fonte' if s.sg < 0 else 'laiton', 1)
        barre('Ame_bras', S.lerp(E,.12), S.lerp(E,.86), 2.2, m1, .4, 10)
        for t in (.3, .7): tour('Bague_bras', arrondir([(2,-1.4), (3.4,-1.4), (3.4,1.4), (2,1.4)], .3), repere(S.lerp(E,t), E-S), s.accent, 12); barre('Ent', S.lerp(E,t)-ax*4, S.lerp(E,t)+ax*4, 1.0, 'acier', .2, 8)
        tourillon(E, ax, 4.8, 11.4, s.accent, 4, False)
        for d in (-5.6, 5.6): vis(E+ax*d, ax*(1 if d > 0 else -1), 1.3, 'acier', 'fendue')
    with pris(av):
        for d in (-3.0, 3.0): longeron(E, Wp, ax, 4.4, 3.2, 1.6, d, m2, 1)
        tour('Gaine_av', arrondir([(0,0), (2.4,0), (3.6,2), (2.8,(Wp-E).length*.6), (1.8,(Wp-E).length*.72), (0,(Wp-E).length*.72)], .4), repere(E.lerp(Wp,.14), Wp-E), m1, 14)
        anneau('Jonc_av', E.lerp(Wp,.36), Wp-E, 3.9, 1.0, 'laiton' if s.sg < 0 else 'fer_noir', 14, 2)
        tuyau('Cable_av', [E+ax*4.6, E.lerp(Wp,.5)+ax*5.6, Wp+ax*3.6], .55, 'acier', n=6)
        barre('Tige_poignet', E.lerp(Wp,.7), Wp, 1.5, 'acier_poli', .2, 10)
    d1 = (E-S).normalized(); n1 = d1.cross(ax).normalized()
    if n1.z > 0: n1 = -n1
    verin(S+n1*7+d1*2, S.lerp(E,.72)+n1*5.4, 4.0, 1.6, .4, 'laiton_mat' if s.sg > 0 else 'fer_noir', False, (P_torse, up))
    barre('Oreille_ver', S, S+n1*7+d1*2, 1.3, 'fer_noir'); 
    with pris(up): barre('Oreille_ver2', S.lerp(E,.72), S.lerp(E,.72)+n1*5.4, 1.2, 'fer_noir')
    return up, av

def main_(s, u, H, W_):
    # poignet verrouillé à l'étrier : mâchoire, trois doigts, pouce et goupille ; suit le balancier
    D = s.D; m = 'fonte' if s.sg < 0 else 'laiton'
    boule('Poignet', W_, 3.4, 'acier', 14)
    tour('Manchette', arrondir([(0,0), (3.6,0), (4.4,1), (4,3.4), (2.6,4), (0,4)], .4), repere(W_.lerp(H,.1), H-W_), m, 14)
    plaque('Paume', [rectangle(10.4, 7.6, 2.4)], 2.4, base3(W_.lerp(H,.6)+V3((0,0,.6)), (1,0,0), (H-W_)), m, .7)
    for i, dx in enumerate((-3.6, 0, 3.6)):
        P = [H+V3((dx, 0, 0))+D(0, -3.7*math.cos(a), 0)+V3((0, 0, 3.9*math.sin(a))) for a in np.linspace(-.15, 3.9, 4)]
        tuyau('Doigt', P, 1.35, m if i != 1 or s.sg < 0 else 'cuivre', lisse=True, n=6)
        for k in (1,): boule('Phalange', P[k], 1.6, 'acier', 6)
    P = [H+V3((-u*(-s.sg)*4.8, 0, 0))+D(0, -3.6*math.cos(a), 0)+V3((0, 0, -3.6*math.sin(a))) for a in np.linspace(.2, 2.6, 6)]
    tuyau('Pouce', P, 1.45, m, n=8)
    for dx in (-5.6, 5.6): vis(W_.lerp(H,.62)+V3((dx*.55, 0, 2.2)), UZ, .8, 'acier', 'fendue')
    anneau('Verrou', H+V3((6.3*(1 if u > 0 else -1)*-s.sg, 0, 0)), (1,0,0), 4.0, 1.1, 'laiton_mat', 16, 2.2)
    barre('Goupille', H+V3((6.3*(1 if u > 0 else -1)*-s.sg, 0, 3)), H+V3((6.3*(1 if u > 0 else -1)*-s.sg, 0, 7.4)), .6, 'acier', .1, 6)
    anneau('Goupille_an', H+V3((6.3*(1 if u > 0 else -1)*-s.sg, 0, 8.6)), (0,1,0), 1.5, .45, 'acier', 10, .6)

FONTE = Demi(-1, 'fonte', [(64,14.5,11), (70,18.5,13), (80,16.6,11.8), (90,17,12.2), (104,21,14.6), (120,24.8,16.4), (134,23.6,15.4), (142,18.6,12.8), (148,12,10), (151,7,7)], 'fonte', 'fer_noir', 'laiton_mat')
LAIT = Demi(1, 'laiton', [(64,14,10), (70,15,11), (82,12,9.4), (96,13.5,10), (118,16.6,12), (136,18.4,12), (143,15.5,10.5), (149,10,8.5), (152,6,6)], 'laiton_mat', 'laiton', 'laiton')
CORPS = {}
for s in (FONTE, LAIT):
    W, D = s.W, s.D
    demi_corps(s, s.sg)
    T = pivot('torse_'+s.nom, W(0,0,66))
    with pris(T):
        cuve(s)
        tour('Bassin', arrondir([(0,0), (13,0), (15.5,1.5), (15.5,3), (0,3)], .4), repere(W(0,0,63.8), UZ), 'fer_noir', 28)
        s.ceinture(72, 3.4, 'fer_noir', 30, 'bronze'); s.ceinture(143, 2.4, s.accent, 30, 'bronze')
        rx, ry = s.dim(120)
        pompe_et_epaules(s, s.dim(137)[0])
        accumulateur(s, -(s.dim(110)[1]+3.5), 92, 136, 'tole' if s.sg < 0 else 'cuivre', 0.)
        barillet(s, 116 if s.sg < 0 else 118)
        if s.sg < 0:
            s.ceinture(104, 2.6, 'fer_noir', 20); s.ceinture(132, 2.2, 'fer_noir', 20)
            for a in (52, -52, 128, -128):
                P = [s.surf(a, z, .3) for z in np.linspace(72, 141, 6)]; tuyau('Couture_v', P, .9, 'fer_noir', n=6)
                rivets([s.surf(a+5, z, .2) for z in np.linspace(76, 138, 12)], [s.norm(a+5, z) for z in np.linspace(76, 138, 12)], .7, 'bronze')
            rapieces = ((65, 112, 80, 96, 'tole_rouillee'), (-118, -78, 108, 126, 'tole'))
            plaque_id(s.surf(-30, 88, .12), s.norm(-30, 88), [('PROPRIÉTÉ DE LA FONDERIE', .7), ('IV-20871', 1.8)], 12, 5.6)
        else:
            # côtes verticales de chaudronnerie et ceinture d'ajusteur
            for a in range(30, 360, 60):
                if 140 < a < 220: continue
                P = [s.surf(a, z, .2) for z in np.linspace(73, 106, 5)]; tuyau('Nervure', P, 1.1, 'laiton', n=6)
            s.ceinture(108, 2.6, 'laiton', 15); s.ceinture(134, 1.8, 'fer_noir', 20, 'laiton')
            rapieces = ((-100, -62, 112, 130, 'tole'), (58, 96, 74, 92, 'fer_blanc'))
            # horloge d'annonce, douze minutes d'avance
            Ry = s.dim(94)[1]; Fc = repere(W(0, Ry+2.6, 94), D(0,1,0))
            tour('Boite_horloge', arrondir([(0,-4), (8.6,-4), (9.4,-2.6), (9.4,0), (8.6,.8), (0,.8)], .4), Fc, 'laiton', 28)
            tour('Cadran_h', [(7.6,.8), (7.6,1.1), (0,1.1)], Fc, 'email_blanc', 28)
            for i in range(12):
                a = i*math.pi/6; boite('Index', (0,0,0), (.5 if i % 3 else .9, 1.6, .25), 'encre', .05, Fc@Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,6.2,1.15)))
            for a, l, w in ((-rad(106), 4.2, .9), (-rad(72), 6.2, .55)): boite('Aiguille', (0,0,0), (w, l+1.2, .3), 'encre', .05, Fc@Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,l/2-.4,1.3)))
            vis(Fc@V3((0,0,1.4)), D(0,1,0), .7, 'laiton', 'carree', False); anneau('Lunette', Fc@V3((0,0,1.2)), D(0,1,0), 8.6, 1.1, 'laiton', 28, 1.4)
            plaque_id(s.surf(34, 80, .12), s.norm(34, 80), [('PROPRIÉTÉ DE LA FONDERIE', .7), ('VI-04417', 1.8)], 12, 5.6)
        for a0, a1, z0, z1, m in rapieces:
            V = [s.surf(a, z, -.05) for z in np.linspace(z0, z1, 7) for a in np.linspace(a0, a1, 9)]
            maillage('Rapiece', V, [[i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j] for i in range(6) for j in range(8)], m, lisse=50.)
            for a in (a0+3, (a0+a1)/2, a1-3):
                for z in ((z0+z1)/2,): vis(s.surf(a, z, .1), s.norm(a, z), .8, ('acier','laiton','bronze')[int(a+z) % 3], ('carree','fendue')[int(z) % 2])
        cou(s, 149, 157.5 if s.sg < 0 else 163.5, 5.6)
        for a in (150 if s.sg < 0 else -150,): graisseur(s.surf(a, 139, -.35), s.norm(a, 139), 1.0)
    H_ = pivot('tete_'+s.nom, W(0,0,158 if s.sg < 0 else 163), T)
    with pris(H_): (tete_fonte if s.sg < 0 else tete_laiton)(s)
    arms = []
    rx = s.dim(137)[0]
    for u in (-1, 1):
        S = W(u*(rx+8), 0, 137); Hd = V3((-s.sg*u*23.5, s.sg*76, ZB)); Wr = Hd+D(u*1.5, -6.6, .6)
        pli = D(u, -.25, -.55); E = cinematique2(S, Wr, 23., 22., pli)
        up, av = bras(s, u, S, E, Wr, T, greffe=(s.sg > 0 and u < 0))
        with pris(BAL): main_(s, u, Hd, Wr)
        arms.append((up, av, S, E, Wr, pli))
    CORPS[s.sg] = (s, T, H_, arms)

# ancres de jeu
ancre('interaction', (31, 0, 95), (1,0,0), action='pomper')
ancre('main', (-23.5, 76, ZB+1), (0,0,1), parent=BAL, cote='gauche')
ancre('main', (12, 75.5, ZB+16), (0,0,1), parent=BAL, cote='droite')
ancre('poignee', (-74.6, 4.6, 113), (-1,0,0))
ancre('prise_courant', (30, -36, 60), (0,0,1))
boite('Prise', (30, -36, 58.4), (8, 8, 3), 'porcelaine', .8); [vis((30+d, -36, 60), UZ, .9, 'laiton', 'fendue') for d in (-2.2, 2.2)]
flexible([(30, -36, 58), (24, -50, 62), (20, -70, 58.5), (14, -86, 58)], 1.0)
# câble d'ancrage et bidon à l'arrière, ferraille
tour('Bidon', arrondir([(0,0), (8,0), (8.6,1), (8.6,17), (8,18), (3,20), (3,22.5), (0,23)], .5), repere((55, 84, 57), UZ), 'peinture_rouge', 24)
for z in (61, 73): anneau('Cercle_bidon', (55, 84, z), UZ, 9.2, 1.0, 'fer_noir', 24, 1.6)
tuyau('Anse_bidon', [(50, 84, 76), (50, 84, 82), (60, 84, 82), (60, 84, 76)], .8, 'fer_noir', lisse=False, n=6)
for i in range(2):
    tuyau('Cable_love', [(52+(14-i*1.6)*math.cos(a), -80+(14-i*1.6)*math.sin(a)+i*1.1, 58+i*1.5+math.sin(3*a+i)*.5) for a in np.linspace(i*2, i*2+5.9, 14)], .95, 'fer_noir', n=6)
boite('Sangle_cable', (66, -80, 60), (3, 5, 6), 'mailles', .4)

# ================================================================ CYCLES
def pose(phi, t=0., lean=(0, 0), tete=((0, 0), (0, 0)), doigt=0., marteau=0., penche=(0, 0), wheel=None, roulis=0., vrille=(0, 0)):
    th = theta(phi); d = math.degrees(phi-PHI0)
    tourner(BAL, x=math.degrees(th)); tourner(VIL, x=d)
    for e in ESS: tourner(e, x=-3*d if wheel is None else wheel)
    upd(); orienter(BIE, pin(0)+V3((14,0,0)), manu(PHI0)+V3((14,0,0)), pin(th)+V3((14,0,0)), manu(phi)+V3((14,0,0)))
    placer(DOIGT, dz=doigt); tourner(MART, y=marteau)
    # compte-galets : le secteur suit le balancier, le pignon tourne 6 fois plus, l'aiguille 13 fois
    tourner(P1, z=-math.degrees(th)*72/12); tourner(P2, z=math.degrees(th)*72/12*30/14); upd()
    for k, (sg, (s, T, H_, arms)) in enumerate(CORPS.items()):
        zb = sg*76*math.sin(th)                       # course de la poignée de ce côté
        ln = 3+7*max(0., -zb/22.)+lean[k]-2*max(0., zb/22.)
        tourner(T, x=sg*ln, y=penche[k], z=vrille[k]); tourner(H_, x=sg*tete[k][0], z=tete[k][1]); upd()
        for up, av, S, E, Wr, pli in arms:
            S1 = T.matrix_world@(Matrix([list(r) for r in T['repos']]).inverted()@S)
            W1 = V3((Wr.x, Wr.y*math.cos(th)-(Wr.z-ZB)*math.sin(th), ZB+Wr.y*math.sin(th)+(Wr.z-ZB)*math.cos(th)))
            E1 = cinematique2(S1, W1, (E-S).length, (Wr-E).length, pli)
            orienter(up, S, E, S1, E1); orienter(av, E, Wr, E1, W1)
def bosse(t, c, l): x = min(abs(t-c), 1-abs(t-c))/l; return max(0., 1-x*x)
def c_repos(t):
    pose(PHI0+.02*onde(t, 1), lean=(1.2*onde(t), 1.2*onde(t, 1, .5)), tete=((3*onde(t, 1), 16*onde(t, 1, .1)*min(1, 2*abs(onde(t)))), (4*onde(t, 2), -20*bosse(t, .6, .25))), marteau=0.)
def c_marche(t):
    phi = PHI0-2*math.pi*t; 
    pose(phi, lean=(1.5*onde(t, 1, .1), 2.5*onde(t, 1, .4)), tete=((2+3*onde(t, 2), 5*onde(t, 1)), (3*onde(t, 2, .3), -4*onde(t, 1, .2))), doigt=-6+.4*onde(t, 9), marteau=-3*bosse(t, .3, .06), penche=(1.2*onde(t, 1, .25), -1.2*onde(t, 1, .25)))
def c_travail(t):
    # arrêt : le doigt sonde, tombe dans un creux, le timbre sonne ; la fonte se plie vers la fente, le laiton se cambre pour regarder ailleurs
    creux = bosse(t, .42, .09)+bosse(t, .74, .06); b = math.sin(math.pi*min(1, max(0, (t-.08)/.84)))**.8; choc = bosse(t, .46, .07)+bosse(t, .78, .06)
    pose(PHI0+.05*onde(t, 2), lean=(11*b+3*choc, -6*b+4*choc), tete=((24*b+6*choc, -38*b+7*onde(t, 3)*b), (-6*b, 34*bosse(t, .55, .3))), doigt=-5*math.sin(math.pi*t)**.5-5*creux if 0 < t < 1 else 0., marteau=-24*(bosse(t, .46, .05)+bosse(t, .78, .04))+9*bosse(t, .40, .05), penche=(-12*b, 3*b), vrille=(16*b, -7*b))
def c_parle(t):
    # dispute par à-coups : chacun se jette en avant pour parler, l'autre recule ; têtes retournées puis détournées aussitôt, coups de timbre pour couper la parole
    a = bosse(t, .16, .11)+bosse(t, .3, .08); b = bosse(t, .62, .11)+bosse(t, .8, .08)
    tour_ = lambda c, l: 180*lisse_(min(1., bosse(t, c, l)*2.2))
    pose(PHI0+.22*(a-b)+.04*onde(t, 7)*(a+b), lean=(11*a-6*b, 11*b-6*a), tete=((10*a*onde(t, 9)+6*a-8*b, tour_(.22, .2)), (11*b*onde(t, 11)+6*b-8*a, -tour_(.68, .22))), marteau=-24*(bosse(t, .46, .035)+bosse(t, .54, .035)), penche=(6*a*onde(t, 5), 6*b*onde(t, 6)), vrille=(11*a*onde(t, 4), 11*b*onde(t, 4, .5)))
def c_froid(t):
    tr = .4*onde(t, 17)+.3*onde(t, 29, .3)
    pose(PHI0+.45+.004*tr, lean=(9+.4*tr, 11+.4*tr), tete=((20+tr, 12+tr), (22-tr, -8+tr)), penche=(3, -4))
MARCHE = 60/38.
cycle('repos', 5., c_repos); cycle('marche', MARCHE, c_marche, avance=round(3*2*math.pi*RR*.01, 3)); cycle('travail', 4., c_travail); cycle('parle', 3.2, c_parle); cycle('froid', 6., c_froid)
exporter(dict(titre='Draisine', resume="Deux demi-corps boulonnés face à face pompent le même balancier et inspectent la voie du tramway à câble entre 2 h et 4 h.", fiche='docs/bestiaire/rouleurs/draisine.md', metier="inspection de la voie"), taille=(150, 240, 190), tolerer=('Graduation', 'Filament', 'Texte'))
