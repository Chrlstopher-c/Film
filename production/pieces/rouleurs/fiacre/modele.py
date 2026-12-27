"""Fiacre à ressort (BES-ROUL-FIAC). Trois roues, guérite haute, capote en accordéon.
Énergie : bonbonne de croupe 16 bar -> deux petits pistons -> chaîne -> essieu arrière -> trois roues en ligne z 30 module 8 (flanc gauche, sous vitre)
-> arbre traversant -> griffes -> barillet (flanc droit). Le ressort avale les freinages et les rend au démarrage.
Roues, train de traction et régulateur ne tournent que dans la marche (immobiles à l'arrêt) ; moteur, horloge et balancier restent perpétuels.
Chaleur perdue : crosse d'échappement, soupape. Entretien : graisseurs, burette en croupe, prise de vapeur à bouchon rouge."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
demarrer('fiacre', 'vehicule', tol=.17)

# ---------------- version allégée des organes communs : à l'échelle d'une rue, un chanfrein sur deux ne se voit pas
import base, meca
_arr, _plq, _bte, _txt = base.arrondir, base.plaque, base.boite, base.texte
def arrondir(pts, b=.05, s=None, ferme=False): return _arr(pts, b, 1, ferme)
def barre(nom, a, b, r, mat, bv=.04, n=None): a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n or (8 if r < 2 else 12))
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    o = _plq(nom, contours, ep, Mx, mat, biseau)
    if nom not in ('Flanc_bas', 'Croupe', 'Joue_haute', 'Montant_palier', 'Cadre_vitrine'): o.data.bevel_depth = 0; o.data.extrude = ep/2
    return o
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0; return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (r,r*2.3), (0,r*2.8)], repere(p, n), 'laiton', 6)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.5], np.c_[.62*r*np.cos(a), .62*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
for m_ in (meca, base): m_.arrondir, m_.barre, m_.plaque, m_.boite, m_.texte = arrondir, barre, plaque, _bte, texte
meca.arrondir = lambda pts, *a, **k: pts
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets

V = V3
Rr = 30.25; W = 3.0/(2*math.pi*Rr*.01)        # 3 m/s ; un tour de roue = 1,9 m
YA, ZA = 56., Rr                              # essieu arrière
ZB = ZA+48.                                   # arbre du barillet : deux entraxes de 24
FX = V((0, -100, ZA))                         # roue directrice

def note(objs_avant, **k):
    for o in set(bpy.data.objects)-objs_avant:
        if o.type != 'EMPTY':
            for c, v in k.items(): o[c] = v
def marque(): return set(bpy.data.objects)
def tetes(pts, n, r=.55, mat='laiton_mat'): return rivets(pts, [V(n)]*len(pts), r, mat)
def ligne(a, b, k): a, b = V(a), V(b); return [a.lerp(b, (i+.5)/k) for i in range(k)]
def disque(nom, c, axe, r, ep, mat, bv=.3, n=None):
    return tour(nom, arrondir([(0,-ep/2), (r,-ep/2), (r,ep/2), (0,ep/2)], bv), repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, bv=.25, n=None):
    return tour(nom, arrondir([(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2)], bv, ferme=True)+[(r0,-ep/2+bv)], repere(V(c), axe), mat, n)
def tube(pts, r, mat='fer_noir', nom='Tube', n=6, k=None):
    P = [V(p) for p in pts]
    if len(P) < 9: P = lissage(P, k or (len(P)-1)*4+1) if len(P) > 2 else P
    return tuyau(nom, P, r, mat, lisse=False, n=n)

# ================= pivots
CAISSE = pivot('caisse', (0, 10, 56))
FOURCHE = pivot('fourche', (0, -100, 76))
TETE = pivot('tete', (0, -103, 112), FOURCHE)
TAMBOUR = pivot('tambour', (-46, YA, ZB))
ARBRE = pivot('arbre_barillet', (0, YA, ZB))
SPIRE = pivot('spire_interne', (-46, YA, ZB), ARBRE)
CLIQUET = pivot('cliquet', (-58, YA-13, ZB+17))
GRIFFE_F = pivot('griffe_frein', (41, YA, ZB))
GRIFFE_D = pivot('griffe_depart', (-36, YA, ZB))
MARCHE = pivot('marchepied', (38, -34, 24))

# ================= roues
TOURS = 4                                     # tours de roue par cycle de marche
ROULE = []                                    # (pivot, rapport) : tout ce qui ne tourne que si le fiacre roule
def mobile(nom, c, rapport, parent=None):
    p = pivot(nom, V(c), parent, UX); ROULE.append((p, rapport)); return p
def roue_route(c, parent=None, gauche=1):
    c = V(c); F = repere(c, UX)
    r = mobile(f'roue_{len(ROULE)}', c, 1, parent)
    with pris(r):
        tour('Moyeu_roue', arrondir([(0,-4.6), (3.8,-4.6), (4.4,-3.8), (6.4,-3.4), (6.4,3.4), (4.4,3.8), (3.8,4.6), (0,4.6)], .4), F, 'laiton')
        tour('Bandage', arrondir([(27.6,-3.2), (29.2,-3.4), (Rr,-2.4), (Rr,2.4), (29.2,3.4), (27.6,3.2), (27.6,-3.2)], .2), F, 'acier', 40)
        tour('Jante', arrondir([(24.6,-2.2), (27.8,-2.6), (27.8,2.6), (24.6,2.2), (24,0), (24.6,-2.2)], .3), F, 'peinture_noire', 40)
        tour('Filet_jante', [(25.6,2.25), (26.4,2.75), (26.4,2.2)], F, 'laiton', 40); tour('Filet_jante_i', [(26.4,-2.2), (26.4,-2.75), (25.6,-2.25)], F, 'laiton', 40)
        for i in range(10):
            a = 2*math.pi*i/10; d = V((0, math.cos(a), math.sin(a))); e = V((0, math.cos(a+.18), math.sin(a+.18)))
            tube([c+d*5.6, c+d*14+(e-d)*9, c+e*24.6], 1.15, 'laiton_mat' if (parent and i == 3) else 'peinture_rouge', 'Rai', 6)
        tetes([F@V((28.0*math.cos(a), 28.0*math.sin(a), s*3.25)) for a in np.arange(12)*.5236+.2 for s in (1,)], UX, .5, 'fer_noir')
        tetes([F@V((28.0*math.cos(a), 28.0*math.sin(a), -3.25)) for a in np.arange(12)*.5236], -UX, .5, 'fer_noir')
        for s in (1, -1):
            couronne_vis(repere(c+UX*s*3.6, UX*s), 5.3, 6, .42, 0., 'acier'); tour('Chapeau_moyeu', arrondir([(2.6,0), (2.6,1.4), (1.4,2.2), (0,2.4)], .3), repere(c+UX*s*4.5, UX*s), 'bronze', 10)
    return r

mk = marque()
roue_route((58.6, YA, ZA)); roue_route((-58.6, YA, ZA), gauche=-1); roue_route(FX, parent=FOURCHE)
note(mk, suie=.55, huile=.1)

# ================= châssis : longerons, traverses, essieu, col de cygne
mk = marque()
for s in (1, -1):
    pts = [(s*30, 112, 42), (s*30, 80, 40), (s*30, 56, 40), (s*30, 20, 34), (s*27, -36, 34), (s*20, -58, 40)]
    balayage('Longeron', lissage([V(p) for p in pts], 26), [(-2,-3.4), (2,-3.4), (2,3.4), (-2,3.4)], 'fer_noir')
    tetes([V((s*32.1, y, z)) for y, z in ((104,42), (92,41), (68,40), (44,38), (20,34), (0,34), (-20,34), (-36,34))], UX*s, .9)
    tube([(s*20, -58, 40), (s*17, -72, 56), (s*10, -86, 78), (s*4.5, -100, 82)], 2.8, 'fer_noir', 'Col_de_cygne', 10)
    tube([(s*24, -44, 34), (s*15, -68, 40), (s*9, -84, 66), (s*4.5, -99, 68)], 1.5, 'fer_noir', 'Contrefiche', 8)
for y in (100, 22, -20, -54): barre('Traverse', (-31, y, 38 if y > 50 else 34), (31, y, 38 if y > 50 else 34), 2.4, 'fer_noir', n=8)
barre('Essieu', (-66, YA, ZA), (66, YA, ZA), 2.6, 'acier_poli', n=12)
for s in (1, -1):
    boite('Palier_essieu', (s*30, YA, ZA+3), (7, 11, 13), 'bronze', 1.4); graisseur((s*30, YA-4, ZA+9.5), UZ, 1.1); couronne_vis(repere((s*33.5, YA, ZA+2), UX*s), 4.2, 4, .6, 0., 'acier', a0=.78)
    # paliers hauts de l'arbre du barillet : deux flèches de fonte depuis les longerons
    X = s*38.5 if s > 0 else -38.5
    plaque('Montant_palier', [[(YA-17, 40), (YA+17, 40), (YA+7, ZB+2), (YA-7, ZB+2)], [(YA-11, 45), (YA+11, 45), (YA+4.5, ZB-11), (YA-4.5, ZB-11)]], 3.2, base3((s*34.5,0,0), UY, UX), 'fonte', .5)
    disque('Palier_barillet', (s*35, YA, ZB), UX, 7.4, 5.4, 'bronze', .8); couronne_vis(repere((s*37.7, YA, ZB), UX*s), 5.4, 6, .55, 0., 'acier'); graisseur((s*35, YA, ZB+7), UZ, 1.2)
    boite('Bride_montant', (s*32.5, YA, 41), (5, 38, 3), 'fonte', .5); tetes([V((s*32.5, YA+d, 42.5)) for d in (-15,-6,6,15)], UZ, 1.0, 'acier')
# pivot à billes de proue
tour('Douille', arrondir([(0,66), (6.4,66), (7,68), (7,82), (6,84.5), (0,84.5)], .5), Matrix.Translation((0,-100,0)), 'fonte', 20)
for z in (67.5, 82.5): anneau('Cuvette_billes', (0,-100,z), UZ, 3, 7.6, 1.8, 'laiton', .4, 20)
graisseur((0, -93, 75), UY, 1.2); couronne_vis(repere((0,-100,83.5), UZ), 5, 6, .5)
note(mk, suie=.7, huile=.35)

# ================= train traction : trois roues z 30 module 8, flanc gauche, sous vitre
XT = 47.
mk = marque()
F0 = base3((XT, YA, ZA), UY, UX); m = .8
def roue_t(nom, M, ph, mat, w, z=30, mm=m, ep=4.2, **k):
    return roue(nom, mm, z, ep, M@Matrix.Rotation(ph, 4, 'Z'), mat, w, **k)
ESS = mobile('train_essieu', F0.translation, 1)
with pris(ESS): roue_t('Roue_essieu_30', F0, 0., 'laiton', 0, trou=2.7, bras=5, moyeu=4.6)
F1, p1 = engrener(F0, m, 30, 30, math.pi/2, 0.)
with pris(mobile('train_relais', F1.translation, -1)): roue_t('Roue_relais_30', F1, p1, 'laiton_mat', 0, trou=1.6, bras=6, moyeu=3.6)
F2, p2 = engrener(F1, m, 30, 30, math.pi/2, p1); BAR30 = mobile('train_barillet', F2.translation, 1)
with pris(BAR30): roue_t('Roue_barillet_30', F2, p2, 'laiton', 0, trou=4.4, bras=5, moyeu=6)
for p, r in ((F1.translation, 3.4),):
    barre('Axe_relais', p-UX*14, p+UX*4, 1.5, 'acier_poli', n=10); tour('Chapeau_relais', arrondir([(1.4,2), (r,2.2), (r,3.6), (r*.6,4.6), (0,4.8)], .3), repere(p, UX), 'bronze', 12)
    boite('Support_relais', (39, YA, ZA+24), (10, 5, 4), 'fonte', .8)
with pris(ESS): disque('Ecrou_essieu', (XT+3.4, YA, ZA), UX, 3.4, 2.6, 'acier', .5, 6)
note(mk, huile=.6, suie=.2)
# petit train de régulation : z 36 de l'arbre -> z 18, ailettes de frein d'air
mk = marque()
G0 = base3((XT-5.2, YA, ZB), UY, UX); mm = .4
with pris(BAR30): roue('Roue_regul_36', mm, 36, 1.8, G0, 'cuivre', 0, trou=4.4, bras=6, moyeu=5.6)
G1, q1 = engrener(G0, mm, 36, 18, math.radians(52), 0.)
REG = mobile('regulateur', G1.translation, -2)
with pris(REG): roue('Pignon_regul_18', mm, 18, 2.2, G1@Matrix.Rotation(q1, 4, 'Z'), 'acier', 0, trou=.8)
c = G1.translation; barre('Axe_regul', c-UX*9, c+UX*9, .75, 'acier_poli', n=8)
av = tour('Noix_ailettes', arrondir([(0,-1.6), (1.6,-1.6), (1.6,1.6), (0,1.6)], .25), repere(c+UX*7.6, UX), 'laiton', 10); attacher({av}, REG)
with pris(REG):
    for i in range(4):
        a = i*math.pi/2; d = V((0, math.cos(a), math.sin(a))); boite('Ailette', (0,0,0), (.4, 4.6, 5.4), 'laiton', .12, Matrix.Translation(c+UX*7.6+d*4.4)@Matrix.Rotation(a, 4, 'X')); barre('Tige_ailette', c+UX*7.6, c+UX*7.6+d*3.4, .35, 'acier', n=6)
boite('Console_regul', (39.5, c.y, c.z), (6, 4, 4), 'fonte', .8)
# roue d'échappement et balancier à spiral : l'horloge qui compte la tension du ressort
ce = V((XT, YA-24, ZB+3)); pts = []
for i in range(20):
    a = 2*math.pi*i/20; pts += [(6.4*math.cos(a), 6.4*math.sin(a)), (4.6*math.cos(a+.06), 4.6*math.sin(a+.06)), (4.4*math.cos(a+.24), 4.4*math.sin(a+.24))]
re = plaque('Roue_echappement', [pts]+[cercle(2.4*math.cos(j*1.2566), 2.4*math.sin(j*1.2566), 1.0, 8) for j in range(5)], .9, base3(ce, UY, UX), 'laiton', .08); rr = rotor(re, -.5)
with pris(rr): disque('Moyeu_echap', ce+UX*.6, UX, 1.2, 1.6, 'acier', .2, 10)
barre('Axe_echap', ce-UX*9, ce+UX*2.4, .6, 'acier_poli', n=8); boite('Console_echap', (38.5, ce.y, ce.z), (4, 3, 3), 'fonte', .5)
boite('Bras_echap', (39, ce.y+6.5, ce.z), (2, 15, 2.6), 'fonte', .4)
cb = V((XT+1, YA-22.5, ZB+17))
bal = anneau('Balancier', cb, UX, 5.8, 7.0, 1.1, 'laiton', .2, 28); ob = oscillant(bal, 1.6, 2.0)
with pris(ob):
    for a in (0., math.pi/2): barre('Bras_balancier', cb-V((0, math.cos(a), math.sin(a)))*6.2, cb+V((0, math.cos(a), math.sin(a)))*6.2, .45, 'laiton', n=6)
    tetes([cb+V((.6, 6.4*math.cos(a), 6.4*math.sin(a))) for a in np.arange(8)*.7854], UX, .45, 'acier')
sp = [cb+V((.9, (.5+t*.21)*math.cos(t), (.5+t*.21)*math.sin(t))) for t in np.linspace(0, 7*math.pi, 100)]; tuyau('Spiral', sp, .16, 'acier_poli', lisse=False, n=4)
barre('Axe_balancier', cb-UX*10, cb+UX*2, .55, 'acier_poli', n=8); boite('Console_balancier', (37.5, cb.y, cb.z), (2.4, 4, 4), 'fonte', .5); boite('Montant_balancier', (36.2, cb.y+3.5, ZB+8), (2.4, 4, 22), 'fonte', .5)
disque('Pont_balancier', cb+UX*2.2, UX, 1.6, 1.2, 'bronze', .2, 10); barre('Pont', cb+UX*2.2, cb+UX*2.2+V((0, 7.5, 4)), .7, 'bronze', n=6); barre('Pied_pont', cb+V((2.2, 7.5, 4)), cb+V((-10, 7.5, 4)), .6, 'bronze', n=6)
note(mk, huile=.3, suie=.15)
# vitrine : cadre de laiton vissé, verre, deux attaches à la caisse du châssis
mk = marque()
def contour_vitrine(e=0.):
    pts = []
    for cy, cz, r, a0, a1 in ((YA, ZA, 15+e, -180, 0), (YA+3, ZB, 16+e, 0, 72), (YA-22, ZB+17, 10.5+e, 72, 180), (YA-23, ZB, 10.5+e, 180, 225)):
        pts += [(cy+r*math.cos(math.radians(a)), cz+r*math.sin(math.radians(a))) for a in np.linspace(a0, a1, 9)]
    return pts
XV = 54.
plaque('Platine_train', [contour_vitrine(.6), cercle(YA, ZB, 6.5, 16), cercle(YA, ZA, 5, 14), cercle(YA-11, ZA+2, 2.4, 8), cercle(YA+10, ZA+26, 2.4, 8), cercle(YA-19, ZB-6, 4, 10)], 2.0, base3((36.4,0,0), UY, UX), 'fer_noir', .3)
tetes([V((37.6, y, z)) for y, z in contour_vitrine(-1.2)[::2]], UX, .6, 'bronze')
plaque('Cadre_vitrine', [contour_vitrine(1.8), contour_vitrine(-.6)], 1.4, base3((XV,0,0), UY, UX), 'laiton', .3)
P_ = contour_vitrine(-.4); ptsv = [V((XV-.2, y, z)) for y, z in P_]; maillage('Vitre_train', ptsv, [list(range(len(ptsv)))], 'verre')
C_ = contour_vitrine(.7); tetes([V((XV+.8, y, z)) for y, z in C_[::3]], UX, .7, 'laiton_mat')
for y, z in ((YA-13, ZA+4), (YA+14, ZB+4), (YA-30, ZB+22), (YA+12, ZA-2)):
    barre('Entretoise_vitrine', (XV-.4, y, z), (36, y, z), .8, 'laiton_mat', n=6)
plaque_id((XV+.75, YA, ZA-12.2), UX, [('K-M02  z30  m8', 1.3)], 15, 2.6)
note(mk, suie=.15)

# ================= barillet : flanc droit
XB = -46.
mk = marque()
with pris(TAMBOUR):
    # deux joues ajourées, cage à barreaux, bord poli
    for x, mat in ((XB-8, 'laiton'), (XB+8, 'laiton_mat')):
        L = [cercle(0, 0, 24, 48), cercle(0, 0, 5.6, 16)]
        for i in range(6):
            a0 = i*math.pi/3+.11; a1 = (i+1)*math.pi/3-.11
            if x < XB: a0, a1 = a0-.06, a1+.06   # joue extérieure presque toute en jour : la spirale se voit
            L.append([(21.6*math.cos(a), 21.6*math.sin(a)) for a in np.linspace(a0, a1, 8)]+[(8.4*math.cos(a), 8.4*math.sin(a)) for a in np.linspace(a1-.1, a0+.1, 4)])
        plaque('Joue_tambour', L, 1.6, base3((x, YA, ZB), UY, UX), mat, .35)
        anneau('Levre_tambour', (x, YA, ZB), UX, 22.4, 24.6, 2.6, 'acier_poli' if x < XB else 'laiton', .5, 48)
    for i in range(12):
        a = 2*math.pi*i/12+.26; d = V((0, math.cos(a), math.sin(a))); barre('Barreau_tambour', V((XB-8, YA, ZB))+d*23, V((XB+8, YA, ZB))+d*23, .9, 'laiton', n=8)
    for x, s in ((XB-9, -1), (XB+9, 1)):
        couronne_vis(repere((x-s*.2, YA, ZB), UX*s), 22.9, 12, .6, 0., 'acier', a0=.0); couronne_vis(repere((x-s*.2, YA, ZB), UX*s), 7.0, 6, .5, 0., 'acier', a0=.4)
    # couronne du tambour : moletage
    for i in range(36):
        a = 2*math.pi*i/36; boite('Cran_bord', (0,0,0), (3.2, 1.4, 2.0), 'laiton_mat', .25, Matrix.Translation((XB+2, YA, ZB))@Matrix.Rotation(a, 4, 'X')@Matrix.Translation((0, 0, 24.2)))
    anneau('Cerclage', (XB+2, YA, ZB), UX, 23, 24.2, 4.2, 'laiton', .3, 48)
    barre('Crochet_lame', (XB-8, YA+19.6, ZB), (XB+8, YA+19.6, ZB), 1.2, 'acier', n=8)
note(mk, huile=.45, suie=.2)
mk = marque()
def spirale(r0, r1, tours_, a0, n, nom):   # lame polie, spires écartées : lisible à dix pas
    pts = []
    for i in range(n):
        t = i/(n-1); r = r0+(r1-r0)*t; a = a0+2*math.pi*tours_*t; pts.append(V((XB, YA+r*math.cos(a), ZB+r*math.sin(a))))
    balayage(nom, pts, [(-.5,-6.2), (.5,-6.2), (.5,6.2), (-.5,6.2)], 'acier_poli', haut=UX)
with pris(SPIRE): spirale(6.2, 12.4, 2.25, 0., 90, 'Lame_interne')
with pris(TAMBOUR): spirale(12.4, 20.6, 2.25, math.pi/2, 110, 'Lame_externe')
note(mk, huile=.8, suie=.1)
mk = marque()
with pris(ARBRE):
    barre('Arbre_barillet', (-60, YA, ZB), (52, YA, ZB), 3.0, 'acier_poli', n=12)
    disque('Noyau', (XB, YA, ZB), UX, 6.1, 14, 'fer_noir', .8, 16); barre('Ergot_lame', (XB-6, YA+6, ZB), (XB+6, YA+6, ZB), 1.0, 'acier', n=8)
    # rochet de remontage à vingt-quatre crans
    pts = []
    for i in range(24):
        a = 2*math.pi*i/24; pts += [(13.6*math.cos(a), 13.6*math.sin(a)), (11.2*math.cos(a+.015), 11.2*math.sin(a+.015))]
    L = [pts, cercle(0, 0, 3.1, 14)]   # couronne évidée sur quatre rais fins : la lame se voit derrière le rochet
    for j in range(4):
        a0, a1 = j*math.pi/2+.14, (j+1)*math.pi/2-.14; L.append([(10.0*math.cos(a), 10.0*math.sin(a)) for a in np.linspace(a0, a1, 8)]+[(4.6*math.cos(a), 4.6*math.sin(a)) for a in np.linspace(a1-.2, a0+.2, 4)])
    plaque('Rochet', L, 1.6, base3((XB-11.6, YA, ZB), UY, UX), 'acier', .2)
    disque('Ecrou_arbre', (XB-14.2, YA, ZB), UX, 4.2, 3.6, 'laiton', .7, 6); disque('Goupille', (XB-16.6, YA, ZB), UX, 1.6, 1.6, 'acier_poli', .3, 10)
    disque('Ecrou_train', (XT+4, YA, ZB), UX, 4.0, 3, 'acier', .6, 6)
    # griffes : couronnes d'acier à six dents sur l'arbre
    for x, s in ((43.4, -1), (-38.6, 1)):
        disque('Manchon_fixe', (x, YA, ZB), UX, 4.5, 2.4, 'acier', .3, 16)
        for i in range(6): a = i*math.pi/3; boite('Griffe_fixe', (0,0,0), (1.6, 2, 2.2), 'acier', .2, Matrix.Translation((x+s*1.8, YA, ZB))@Matrix.Rotation(a, 4, 'X')@Matrix.Translation((0, 0, 3.4)))
for G, x, s in ((GRIFFE_F, 41, 1), (GRIFFE_D, -36, -1)):
    with pris(G):
        anneau('Manchon_crabot', (x-s*2.4, YA, ZB), UX, 3.1, 4.5, 3, 'acier', .4, 16); anneau('Gorge', (x-s*4.6, YA, ZB), UX, 3.1, 3.7, 1.6, 'acier_poli', .2, 16)
        for i in range(6): a = i*math.pi/3+.52; boite('Griffe_mobile', (0,0,0), (1.6, 2, 2.2), 'acier', .2, Matrix.Translation((x-s*.4, YA, ZB))@Matrix.Rotation(a, 4, 'X')@Matrix.Translation((0, 0, 3.4)))
        tube([(x-s*4.6, YA-4.4, ZB+1), (x-s*4.6, YA, ZB+5.4), (x-s*4.6, YA+4.4, ZB+1)], .9, 'bronze', 'Fourchette', 6)
        barre('Levier_fourche', (x-s*4.6, YA, ZB+5), (x-s*4.6, YA+9, ZB+17), .9, 'bronze', n=6)
# cliquet du rochet : bec d'acier, ressort, potence sur le montant
with pris(CLIQUET):
    c = V((-58, YA-13, ZB+17)); d = V((0, 6.6, -6.2))
    plaque('Cliquet', [capsule(d.length, 2.8, 1.0), cercle(0, 0, 1.1, 10)], 1.6, base3(c, d, UX), 'acier_poli', .3)
    disque('Vis_cliquet', c-UX*1.4, UX, 1.6, 1.4, 'laiton', .3, 8)
barre('Axe_cliquet', (-59.6, YA-13, ZB+17), (-36, YA-13, ZB+17), 1.0, 'acier_poli', n=8)
boite('Potence_cliquet', (-36.2, YA-9, ZB+10), (2.6, 9, 18), 'fonte', .6)
ressort((-58, YA-22, ZB+9), (-58, YA-9, ZB+13), 1.3, .3, 6)
tube([(-35.8, YA-13, ZB+17), (-37, YA-22, ZB+13), (-58, YA-22, ZB+9)], .5, 'fer_noir', 'Ancrage_ressort', 6)
# fanon de garde et goutte d'huile
note(mk, huile=.55, suie=.2)
vapeur((XB-2, YA, ZB-24.5), (0,0,-1), debit=.08, taille=.02, vitesse=.2, genre='goutte', rythme=.3)

# ================= bonbonne de croupe, moteur, échappement
mk = marque()
YBB, ZBB = 103., 66.
prof = [(0,-31), (8,-30.4), (13,-28), (15,-25), (15,25), (13,28), (8,30.4), (0,31)]
tour('Bonbonne', arrondir(prof, .6), repere((0,YBB,ZBB), UX), 'tole', 30)
for x in (-24, -8.5, 8.5, 24):
    anneau('Virole', (x, YBB, ZBB), UX, 14.6, 15.6, 2.2, 'fer_noir', .25, 30)
    rivets([V((x+1.7*(1 if x < 0 else -1), YBB+15*math.cos(a), ZBB+15*math.sin(a))) for a in np.arange(18)*.349], [V((0, math.cos(a), math.sin(a))) for a in np.arange(18)*.349], .6, 'bronze')
anneau('Calorifuge', (0, YBB, ZBB), UX, 14.8, 16.2, 14.4, 'laine_laitier', .5, 30)
for x in (-5, 5): anneau('Sangle', (x, YBB, ZBB), UX, 15.8, 16.7, 1.6, 'laiton_mat', .2, 30)
for s in (1,-1):
    for i in range(4): balayage('Lame_berceau', [V((s*20, YBB+t*(19-i*3.2), 46.6-i*1.1+3.4*(t*(19-i*3.2)/19)**2)) for t in (-1,-.5,0,.5,1)], [(-2.6,-.65), (2.6,-.65), (2.6,.65), (-2.6,.65)], 'acier')
    boite('Selle', (s*20, YBB, 50), (7, 16, 4), 'fonte', .8)
    for y in (-18.5, 18.5): barre('Jumelle', (s*20, YBB+y, 49.6), (s*30, YBB+y*.6, 41), 1.0, 'fer_noir', n=6)
# soupape, manomètre, purge, prise
tour('Embase_soupape', arrondir([(0,0), (4,0), (4,2), (2.2,2.6), (2.2,7), (3,7.4), (3,9), (1.2,10), (0,10)], .25), Matrix.Translation((-12,YBB,ZBB+14.4)), 'laiton', 14)
barre('Levier_soupape', (-13.6, YBB, ZBB+25.4), (6, YBB, ZBB+25.4), .7, 'acier', n=6); disque('Poids_soupape', (4.5, YBB, ZBB+23), UZ, 2.4, 3.6, 'fonte', .6, 12); barre('Tige_soupape', (-12, YBB, ZBB+24), (-12, YBB, ZBB+25.6), .9, 'acier_poli', n=8); barre('Suspente_poids', (4.5, YBB, ZBB+24.6), (4.5, YBB, ZBB+25.4), .5, 'acier', n=6)
vapeur((-12, YBB+2, ZBB+27), (0,.3,1), debit=.25, taille=.06, vitesse=1.2, rythme=.5)
tube([(16, YBB, ZBB+14), (16, YBB+1, ZBB+20), (16, YBB+5, ZBB+23)], .9, 'cuivre', 'Col_manometre')
disque('Dos_manometre', (16, YBB+4.6, ZBB+23), (0,1,.15), 5.4, 1.4, 'laiton_mat', .3, 16)
cadran(repere((16, YBB+4.6, ZBB+23), (0, 1, .15)), 5.2, 25, 18, 14, divisions=25, animer=(.06, 3.))
robinet((31.4, YBB, ZBB-6), UX, UY, 1.3); barre('Piquage_purge', (26, YBB, ZBB-6), (35, YBB, ZBB-6), 1.3, 'cuivre', n=8)
conduite([(35, YBB, ZBB-6), (37, YBB, ZBB-8), (37, YBB, ZBB-30)], 1.0, 'cuivre', coude=3); vapeur((37, YBB, ZBB-31), (0,0,-1), debit=.1, taille=.02, vitesse=.3, genre='goutte', rythme=.7)
# prise de vapeur à bouchon rouge sur la virole droite
barre('Bec_prise', (-29, YBB+2, ZBB+4), (-37, YBB+4, ZBB+4), 2.2, 'laiton', n=12); bride((-33, YBB+3, ZBB+4), (-8,2,0), 2.2, 'fonte', 6); disque('Bouchon_prise', (-37.8, YBB+4.2, ZBB+4), (-8,2,0), 3.0, 2.2, 'peinture_rouge', .5, 8)
ancre('prise_vapeur', (-39.2, YBB+4.4, ZBB+4), (-1,.25,0))
# deux pistons horizontaux, vilebrequin, chaîne vers l'essieu
YV, ZV = 88., 38.; WM = W*23/12
boite('Bati_moteur', (0, YV+9, ZV-7), (40, 30, 3), 'fonte', .6)
for x in (-13, 13): boite('Palier_vil', (x, YV, ZV-3), (4, 7, 9), 'bronze', .8); graisseur((x, YV-2, ZV+1.6), UZ, .9)
arb = barre('Vilebrequin', (-20, YV, ZV), (23, YV, ZV), 1.5, 'acier_poli', n=10)
for x, ph in ((-7, 0.), (7, .5)):
    F = repere((x, YV+24, ZV), -UY); tour('Cylindre_moteur', arrondir([(0,-2), (4,-2), (4,-.6), (4.6,0), (4.6,1.4), (3.8,2), (3.8,11), (4.6,11.4), (4.6,13), (1.6,13.6), (0,13.6)], .3), F, 'fonte', 16); couronne_vis(repere((x, YV+24.2+1.8, ZV), UY), 3, 4, .45)
    tour('Chemise', [(4.0,4), (4.0,9)], F, 'laiton', 16)
    t = barre('Tige_piston', (x, YV+16, ZV), (x, YV+1, ZV), .8, 'acier_poli', n=8); pp = piston(t, 5, WM, ph)
    with pris(pp): disque('Crosse', (x, YV+2, ZV), UX, 1.7, 3.2, 'acier', .3, 10)
    conduite([(x, YV+19, ZV+4), (x, YV+19, ZV+10), (x*.6, YV+19, ZBB-13)], 1.0, 'cuivre', coude=3)
vil = rotor(disque('Volant_moteur', (-17, YV, ZV), UX, 3.4, 2.2, 'acier', .5, 16), WM)
with pris(vil):
    anneau('Jante_volant', (-17, YV, ZV), UX, 8.2, 10.4, 2.6, 'fonte', .5, 30)
    for i in range(5): a = i*1.2566; barre('Rai_volant', V((-17, YV, ZV))+V((0, math.cos(a), math.sin(a)))*3, V((-17, YV, ZV))+V((0, math.cos(a), math.sin(a)))*8.6, .9, 'fonte', n=6)
    tetes([V((-18.4, YV+9.3*math.cos(a), ZV+9.3*math.sin(a))) for a in np.arange(5)*1.2566+.6], -UX, .7, 'acier')
pg, r1 = pignon_chaine((21, YV, ZV), UX, 12, pas=2.54, ep=1.2, mat='acier', tours=WM)
with pris(ESS): pa, r2 = pignon_chaine((21, YA, ZA), UX, 23, pas=2.54, ep=1.2, mat='acier', tours=0)
def brin():
    pts = []; a = V((0, YV, ZV)); b = V((0, YA, ZA)); d = b-a; th = math.atan2(d.z, d.y)
    for t in np.linspace(th+math.pi/2, th+1.5*math.pi, 8): pts.append(V((21, YV+r1*math.cos(t), ZV+r1*math.sin(t))))
    for t in np.linspace(th-math.pi/2, th+math.pi/2, 12): pts.append(V((21, YA+r2*math.cos(t), ZA+r2*math.sin(t))))
    return pts
chaine(brin(), pas=2.54, w=1.5, mat='fer_noir')
# tuyau d'échappement en crosse
ech = [(9, YV+27, ZV+4), (18, YV+31, ZV+12), (23, 121, 70), (23, 122, 122), (23, 120, 140), (23, 126, 150), (23, 129, 140)]
tube(ech, 3.0, 'fer_noir', 'Crosse', 12); tour('Pavillon_crosse', arrondir([(3.0,0), (4.4,3), (4.4,4), (3.6,4), (2.6,1)], .2), repere((23,129,140), (0,.35,-1)), 'laiton', 14); disque('Trou_crosse', (23,129.4,138.9), (0,.35,-1), 2.8, .3, 'trou', .05, 12)
for z in (80, 112): anneau('Collier_crosse', (23, 121.4, z), UZ, 2.8, 3.9, 2.4, 'laiton_mat', .3, 14); barre('Patte_crosse', (23, 119, z), (14, 110 if z < 100 else 70, z), .8, 'fer_noir', n=6)
conduite([(9, YV+22, ZV+4), (9, YV+27, ZV+4)], 1.6, 'cuivre')
vapeur((23, 131, 136), (0,.5,-1), debit=.5, taille=.1, vitesse=.9, rythme=3.)
# porte-burette
boite('Panier_burette', (-20, 122, 52), (10, 9, 2), 'fer_noir', .3); barre('Attache_panier', (-20, 118, 52), (-28, 108, 42), 1.0, 'fer_noir', n=6)
tour('Burette', arrondir([(0,0), (3.6,0), (3.8,7), (1.6,10), (1,11.6), (1.5,12), (1.5,13), (0,13.4)], .3), Matrix.Translation((-20,122,53)), 'cuivre', 14); tube([(-20,122,65), (-20,125,68), (-20,128,67.5)], .45, 'laiton', 'Bec_burette', 6)
note(mk, suie=.55, huile=.35)

# ================= fourche et tête compte-rues
mk = marque()
with pris(FOURCHE):
    barre('Colonne', (0,-100,58), (0,-100,100), 2.8, 'acier_poli', n=12)
    for s in (1,-1):
        tube([(s*3, -100, 63), (s*6.6, -100, 56), (s*6.6, -100, ZA)], 2.0, 'fer_noir', 'Fourreau', 10)
        disque('Chape_roue', (s*7, -100, ZA), UX, 3.8, 3, 'fonte', .6, 14); disque('Ecrou_roue', (s*9, -100, ZA), UX, 2.0, 1.8, 'laiton', .3, 6)
        ressort((s*6.6, -100, 36), (s*6.6, -100, 54), 2.6, .5, 6)
    barre('Axe_avant', (-9,-100,ZA), (9,-100,ZA), 1.5, 'acier_poli', n=10)
    boite('Te_fourche', (0,-100,62), (17, 6, 4.4), 'fer_noir', 1.0); tetes([V((x,-103.1,62)) for x in (-6,6)], -UY, 1.0, 'acier')
    # garde-crotte de proue
    for s in (1,-1): balayage('Aile_avant', [V((s*4.6, -100+32.6*math.cos(a), ZA+32.6*math.sin(a))) for a in np.linspace(math.radians(48), math.radians(150), 14)], [(-.4,-1.5), (.4,-1.5), (.4,1.5), (-.4,1.5)], 'laiton_mat', haut=UX)
    for a in (70, 130): barre('Patte_aile', (0,-100+32.6*math.cos(math.radians(a)), ZA+32.6*math.sin(math.radians(a))), (0,-100,58), .7, 'fer_noir', n=6); barre('Pont_aile', (-6,-100+32.6*math.cos(math.radians(a)), ZA+32.6*math.sin(math.radians(a))), (6,-100+32.6*math.cos(math.radians(a)), ZA+32.6*math.sin(math.radians(a))), .7, 'fer_noir', n=6)
    # pignon de braquage z 14 module 4, en tête de douille
    plaque('Pignon_braquage', _developpante(.4, 14, trou=2.2), 2.4, Matrix.Translation((0,-100,86.4)), 'acier', .08)
    disque('Ecrou_colonne', (0,-100,88.6), UZ, 3.4, 2.2, 'laiton', .4, 6)
    # cou en col de cygne
    tube([(0,-100,98), (0,-99,108), (0,-103,116), (0,-107,122)], 3.2, 'laiton_mat', 'Cou', 12)
    for z, y in ((100,-99.8), (105,-99.2), (110,-99.8)): anneau('Bague_cou', (0,y,z), UZ, 3, 4.4, 1.4, 'laiton', .3, 14)
    flexible([(2.5,-99,66), (13,-92,80), (10,-94,104), (7,-103,119)], .9, 'fer_noir')
# crémaillère et vérin d'huile (sur le châssis)
cremaillere('Cremaillere', .4, 14, 2.6, 2.2, base3((0, -97.2+0.0-5.7, 86.4), UX, UZ), 'acier')
barre('Guide_cremaillere', (-13, -105, 83.6), (13, -105, 83.6), .8, 'acier_poli', n=8)
for x in (-12, 12): boite('Guide', (x, -104, 85), (3, 5, 6), 'bronze', .5); barre('Bras_guide', (x, -103, 83), (x*.4, -100, 82), 1.0, 'fonte', n=6)
verin((-24, -103, 86.4), (-12, -103.6, 86.4), 3.6, 1.4, .4, prises=True)
tube([(-24,-103,86.4), (-19,-96,84), (-6,-96,80)], 1.0, 'fonte', 'Berceau_verin', 6)
flexible([(-20,-105,86.4), (-24,-96,70), (-22,-70,44), (-24,-56,40)], .8)
flexible([(-15.4,-105,86.4), (-13,-92,68), (-18,-70,46), (-20,-52,38)], .8)
# tête : tambour compteur, cadran, deux yeux-lanternes, diaphragme, disques d'itinéraire
with pris(TETE):
    HC = V((0,-111,130))
    tour('Crane', arrondir([(0,-10), (8,-10), (12.6,-8.6), (13.4,-5), (13.4,6), (14.6,6.6), (14.6,9.4), (13.2,10), (12.4,9)], .5), repere(HC, -UY), 'laiton', 32)
    tour('Calotte_arriere', arrondir([(12.6,-8.6), (9,-11.4), (4,-12.6), (0,-12.8)], .5), repere(HC, -UY), 'laiton_mat', 32)
    barre('Socle_cadran', HC+V((0,10.5,0)), HC+V((0,-6.6,0)), 4.0, 'laiton_mat', n=12)
    for a in (90, 210, 330): d_ = V((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); barre('Tenon_cadran', HC+V((0,-9.6,0))+d_*11.6, HC+V((0,-9.6,0))+d_*13.2, .9, 'acier', n=6)
    cadran(repere(HC+V((0,-6.0,0)), -UY), 11.6, 60, 48, 22, divisions=60, animer=(.12, .5))
    couronne_vis(repere(HC+V((0,-9.6,0)), -UY), 14.0, 10, .55, 0., 'acier', a0=.3)
    barre('Socle_crane', (0,-107,120), (0,-109,126), 3.8, 'laiton_mat', n=12)
    # visière : auvent de tôle au-dessus du cadran, dépareillé
    VV = []; FF = []
    for j, (y, rr_) in enumerate(((-114.5, 15.4), (-119, 16.6), (-123, 16.2))):
        for a in np.linspace(math.radians(32), math.radians(148), 14): VV.append((rr_*math.cos(a), y, 130+rr_*math.sin(a)))
    for j in range(2):
        for i in range(13): k = j*14+i; FF.append((k, k+1, k+15, k+14))
    maillage('Visiere', VV+[(x, y, z+.7) for x, y, z in VV], FF+[tuple(len(VV)+v for v in f[::-1]) for f in FF], 'peinture_verte')
    tube([(16.2*math.cos(a), -123, 130+16.2*math.sin(a)) for a in np.linspace(math.radians(32), math.radians(148), 14)], .8, 'laiton', 'Jonc_visiere', 6)
    for a in (40, 90, 140): barre('Attache_visiere', (13.6*math.cos(math.radians(a)), -116, 130+13.6*math.sin(math.radians(a))), (15.8*math.cos(math.radians(a)), -117, 130+15.8*math.sin(math.radians(a))), .7, 'laiton', n=6)
    # disques d'itinéraire (réserve de soixante) sur la tempe droite, axe traversant
    for i, (dx, r_) in enumerate(((13.8, 5.5), (15.2, 5.5), (16.6, 5.2), (18.0, 5.5), (19.4, 4.6))):
        anneau('Disque_route', (-dx, -108.5, 127), UX, .7, r_, .9, 'laiton' if i % 2 == 0 else 'cuivre', .2, 24)
        a = i*1.9; disque('Poincon', (-dx-.45, -108.5+3*math.cos(a), 127+3*math.sin(a)), UX, .8, .3, 'encre', .05, 8)
    barre('Broche_disques', (-12, -108.5, 127), (-21.6, -108.5, 127), .8, 'acier_poli', n=8); disque('Ecrou_broche', (-21.4, -108.5, 127), UX, 1.5, 1.4, 'acier', .3, 6)
    # cornet à l'autre tempe : un pavillon d'écoute
    tube([(13, -108, 128), (19, -106, 132), (20, -108, 140)], 1.3, 'cuivre', 'Coude_cornet', 8)
    tour('Cornet', arrondir([(1.3,0), (2,4), (4.8,9), (5.6,10), (4.8,10.2), (1.4,4)], .2), repere((20,-108,140), (.15,-1,.45)), 'cuivre', 18)
# diaphragme (bouche) sous le cadran : pavillon large, lèvre de laiton, grille en dents
ZBc = 106.5
BOUCHE = pivot('diaphragme', (0,-119,ZBc), TETE)
with pris(TETE):
    tour('Cadre_bouche', arrondir([(7,0), (9.4,0), (9.8,3.4), (8.4,5), (7,3.6)], .5), repere((0,-115,ZBc), -UY), 'laiton', 26); disque('Fond_bouche', (0,-115.4,ZBc), UY, 7.6, .8, 'trou', .1, 22)
    couronne_vis(repere((0,-119.4,ZBc), -UY), 8.5, 6, .5, 0., 'acier', a0=.52)
    barre('Col_bouche', (0,-103,112), (0,-115,ZBc), 3.0, 'laiton_mat', n=10)
with pris(BOUCHE):
    disque('Membrane', (0,-117.6,ZBc), UY, 6.2, .8, 'cuivre', .25, 24); disque('Teton', (0,-118.4,ZBc), UY, 1.6, 1.4, 'acier', .3, 10); barre('Tige_membrane', (0,-115.4,ZBc), (0,-117.6,ZBc), 1.0, 'acier', n=6)
with pris(TETE):
    for dx in (-4.4, -1.5, 1.5, 4.4): h_ = 7.8 if abs(dx) < 2 else 6.6; barre('Barreau_bouche', (dx,-119.8,ZBc-h_), (dx,-119.8,ZBc+h_), .6, 'fer_noir', n=6)
YEUX = []
def oeil(c, r, s):
    c = V(c)
    with pris(TETE):
        tour('Lanterne_oeil', arrondir([(0,-r*1.35), (r*.55,-r*1.2), (r*.92,-r*.7), (r,0), (r,r*.25), (r*1.14,r*.3), (r*1.14,r*.55), (r*.9,r*.62), (r*.9,r*.3)], r*.05), repere(c, -UY), 'laiton_mat' if s > 0 else 'laiton', 24)
        tour('Lentille', [(r*.9,r*.45), (r*.72,r*.72), (r*.4,r*.9), (0,r*.96)], repere(c, -UY), 'verre_ambre', 24)
        disque('Meche', c+V((0,-r*.3,0)), UY, r*.38, r*.2, 'lampe', .05, 10)
        couronne_vis(repere(c+V((0,-r*.55,0)), -UY), r*1.04, 6, r*.07)
        barre('Tige_meche', c+V((0,r*1.42,0)), c+V((0,-r*.3,0)), r*.12, 'laiton', n=6)
        barre('Potence_oeil', (s*11, -108, 134), c+V((-s*r*.5, 2, 0)), 1.1, 'laiton', n=8)
        for sx in (1,-1): disque('Axe_volet', c+V((sx*r*1.1,0,0)), UX, r*.2, r*.2, 'acier', .1, 8)
        lampe(c+V((0,-r*1.3,0)), 40, (1.,.66,.3), 6, d=(0,-1,-.15), angle=110, parent=TETE)
    lids = []
    for sens, nom in ((1, 'volet_haut'), (-1, 'volet_bas')):
        p = pivot(f'{nom}_{"g" if s > 0 else "d"}', c, TETE); lids.append(p)
        with pris(p):
            R_ = r*1.13; VV = []; na, ne = 11, 6; els = np.linspace(math.radians(44), math.radians(118), ne)
            for e in els:
                for a in np.linspace(-1.5, 1.5, na): VV.append(c+V((R_*math.sin(a), -R_*math.cos(a)*math.cos(e), sens*R_*math.cos(a)*math.sin(e))))
            FF = []
            for j in range(ne-1):
                for i in range(na-1): k = j*na+i; f = (k, k+1, k+na+1, k+na); FF.append(f if sens > 0 else f[::-1])
            VV2 = [c+(v-c)*1.07 for v in VV]
            maillage('Volet', VV2+VV, FF+[tuple(len(VV)+x for x in f[::-1]) for f in FF], 'peinture_verte')
            tube([VV2[i] for i in range(na)], r*.09, 'laiton', 'Jonc_volet', 6)
            for sx in (1,-1): barre('Tourillon_volet', c+V((sx*r*.98,0,0)), c+V((sx*r*1.22,0,0)), r*.14, 'laiton', n=6)
    YEUX.append(lids)
oeil((21.5, -117, 140), 7.6, 1); oeil((-18.5, -117, 143), 5.6, -1)
ancre('regard', (0,-124,135), (0,-1,0), parent=TETE)
note(mk, suie=.35, huile=.15)

# ================= marchepied sur fléau
mk = marque()
with pris(MARCHE):
    boite('Marche', (50, -34, 21.6), (25, 50, 2), 'plaque_sol', .5); boite('Nez_marche', (63, -34, 21.4), (2, 50, 3), 'laiton', .5)
    for y in (-50, -18): tube([(38,y,24), (46,y,21)], 1.3, 'fer_noir', 'Fleau', 8); disque('Oeil_fleau', (38,y,24), UY, 2.2, 3, 'bronze', .4, 12)
    tetes([V((x, y, 22.7)) for x in (41, 58) for y in (-56, -34, -12)], UZ, .9, 'acier')
    for y in (-42, -34, -26): boite('Creux_marche', (50, y, 22.7), (12, 2.6, .6), 'acier_poli', .2)
for y in (-50, -18): barre('Axe_fleau', (38,y-4,24), (38,y+4,24), 1.1, 'acier_poli', n=8); barre('Support_fleau', (38,y,24), (27,y,34), 1.6, 'fer_noir', n=8)
tube([(44,-18,22), (40,6,26), (41,30,44), (41,52,ZB-12)], .5, 'acier', 'Tringle_peson', 6)
ancre('interaction', (66, -34, 24), (1,0,0), action='monter')
note(mk, suie=.6, huile=.1)

# ================= caisse (sur ressorts) : guérite, banquette, lanternes
G_, LT = 'peinture_verte', 'laiton'
mk = marque()
with pris(CAISSE):
    boite('Plancher', (0, 9, 47), (70, 116, 3), 'plaque_sol', .6)
    for i in range(5):
        for s in (1,-1): boite('Latte_plancher', (s*14, -40+i*11.5, 48.7), (24, 4, .8), 'laiton_mat', .25)
    for s in (1,-1):
        X = s*33.2
        # flanc bas : contour chantourné, évidé devant pour monter
        prof_ = [(-48, 46), (67, 46), (67, 106), (36, 106), (20, 100), (2, 80), (-14, 72), (-34, 76), (-48, 90)]
        plaque('Flanc_bas', [prof_], 2.4, base3((X,0,0), UY, UX), G_, .5)
        balayage('Jonc_flanc', [V((X+s*1.4, y, z)) for y, z in prof_[2:]], [(-1.2,-1.2), (1.2,-1.2), (1.2,1.2), (-1.2,1.2)], LT, haut=UX)
        plaque('Panneau_flanc', [[(10,52), (26,52), (26,62), (20,70), (10,62)], [(11.4,53.4), (24.6,53.4), (24.6,61.4), (19.6,68), (11.4,61.4)]], .8, base3((X+s*1.4,0,0), UY, UX), LT, .2)
        tetes([V((X+s*1.3, y, 49)) for y in range(-44, 66, 8)], UX*s, .9)
        tetes([V((X+s*1.3, 64.5, z)) for z in range(56, 104, 8)], UX*s, .9)
    # tablier avant : tôle galbée, main courante
    VV = []; FF = []; nz, nx = 8, 13
    for dy in (0., 1.8):
        for j in range(nz):
            z = 46+44*j/(nz-1)
            for i in range(nx): x = -33.2+66.4*i/(nx-1); VV.append((x, -47-7*(1-(x/33.2)**2)-5*(j/(nz-1))**3+dy, z))
    n_ = nz*nx
    for j in range(nz-1):
        for i in range(nx-1): k = j*nx+i; FF.append((k, k+1, k+nx+1, k+nx)); FF.append((n_+k+nx, n_+k+nx+1, n_+k+1, n_+k))
    for i in range(nx-1): FF.append((i+1, i, n_+i, n_+i+1)); k = (nz-1)*nx+i; FF.append((k, k+1, n_+k+1, n_+k))
    for j in range(nz-1): k = j*nx; FF.append((k, k+nx, n_+k+nx, n_+k)); k += nx-1; FF.append((k+nx, k, n_+k, n_+k+nx))
    maillage('Tablier', VV, FF, G_)
    fy = lambda x, j: -47-7*(1-(x/33.2)**2)-5*j**3
    for j, r_ in ((1., 1.6), (0., 1.2), (.62, .7)):
        tube([(x, fy(x, j)-.6, 46+44*j) for x in np.linspace(-33.6, 33.6, 13)], r_, LT, 'Jonc_tablier', 8)
    for x in (-22, 22): tetes([V((x, fy(x, j)-.6, 46+44*j)) for j in np.linspace(.08, .9, 8)], -UY, .8)
    tube([(-33,-52,90), (-30,-58,100), (0,-66,101), (30,-58,100), (33,-52,90)], 1.4, LT, 'Main_courante', 8)
    # dossier haut et croupe, lunette ovale
    plaque('Croupe', [[(-34,46), (34,46), (34,106), (44,112), (42,146), (28,158), (-28,158), (-42,146), (-44,112), (-34,106)], [(15*math.cos(a), 136+9*math.sin(a)) for a in np.linspace(0, 2*math.pi, 24, endpoint=False)]], 2.6, base3((0,66,0), UX, -UY), G_, .6)
    anneau_l = tube([(15*math.cos(a), 67.8, 136+9*math.sin(a)) for a in np.linspace(0, 2*math.pi, 25)], 1.4, LT, 'Cadre_lunette', 8); maillage('Vitre_lunette', [(15*math.cos(a), 66.4, 136+9*math.sin(a)) for a in np.linspace(0, 2*math.pi, 16, endpoint=False)], [list(range(16))], 'vitre_sale')
    for x in (-7, 0, 7): barre('Barreau_lunette', (x,67.6,128), (x,67.6,144), .5, 'fer_noir', n=6)
    for z, w_ in ((52,32), (104,32), (112,42), (150,35)): balayage('Bandeau_croupe', [V((-w_,67.8,z)), V((w_,67.8,z))], [(-1,-1.3), (1,-1.3), (1,1.3), (-1,1.3)], LT)
    tetes([V((x, 67.5, z)) for x in range(-27, 30, 9) for z in (56, 100, 116)], UY, .8)
    plaque_id((0, 67.4, 90), UY, [('FIACRE  N° 2 714', 2.8), ('PROPRIÉTÉ DE LA FONDERIE', 1.6)], 34, 9)
    plaque_id((-15, 67.4, 72), UY, [('LA COURSE  0,6 TH', 2.4), ('POINÇON EXIGÉ', 1.7)], 30, 9, 'fer_blanc')
    boite('Plaque_rapportee', (17, 67.6, 72), (22, 1, 20), 'tole_rouillee', .3); tetes([V((17+a*9, 68.2, 72+b*8)) for a in (-1,0,1) for b in (-1,1)], UY, .8, 'fer_noir')
    # banquette : deux creux, coussins de laine de laitier sous toile
    boite('Caisson', (0, 46, 68), (64, 38, 40), 'fonte', 1.0)
    for x in (-16, 16):
        boite('Coussin', (x, 43, 91), (31, 38, 7), 'toile', 3.0); boite('Dossier_coussin', (x, 62, 118), (30, 7, 38), 'toile', 3.0)
        tetes([V((x+a*7, 58.3, z)) for a in (-1,1) for z in (108, 128)], -UY, 1.4)
        tetes([V((x+a*12, 24.2, 91)) for a in (-1,0,1)], -UY, 1.0)
        ancre('assise', (x, 42, 94.5), (0,-1,0))
        # capitonnage : bourrelets de rive, piqûres en losanges et boutons au croisement
        tube([(x-14.6, 24.6, 92.4), (x-10, 23.6, 93.4), (x+10, 23.6, 93.4), (x+14.6, 24.6, 92.4)], 2.6, 'toile', 'Bourrelet_assise', 8, k=7)
        tube([(x-14.4, 58.6, 135), (x-10, 57.8, 137), (x+10, 57.8, 137), (x+14.4, 58.6, 135)], 2.8, 'toile', 'Bourrelet_dossier', 8, k=7)
        tube([(x-14.6, 23.4, 90), (x+14.6, 23.4, 90)], .8, 'laiton_mat', 'Passepoil', 6)
        for d_ in (-12, 0, 12):
            for sg in (1, -1):
                tube([(x+max(-14, min(14, d_-sg*14)), 58.3, 100+(max(-14, min(14, d_-sg*14))-(d_-sg*14))*sg*1.), (x+max(-14, min(14, d_+sg*14)), 58.3, 100+(max(-14, min(14, d_+sg*14))-(d_-sg*14))*sg*1.)], .45, 'fer_noir', 'Piqure', 4)
        tetes([V((x+a, 58.2, z)) for z, A_ in ((106, (-6, 6)), (112, (-12, 0, 12)), (118, (-6, 6)), (124, (-12, 0, 12)), (130, (-6, 6))) for a in A_], -UY, 1.2)
    barre('Jonc_banquette', (-33, 26, 88), (33, 26, 88), 1.5, LT, n=8)
    # joues hautes : guérite, petite fenêtre latérale
    for s in (1,-1):
        X = s*43.6
        plaque('Joue_haute', [[(14,110), (66,110), (66,156), (52,162), (32,152), (16,128)], [(36,120), (58,120), (58,142), (50,148), (36,138)]], 1.8, base3((X,0,0), UY, UX), G_, .4)
        balayage('Cadre_fenetre', [V((X+s*.9, y, z)) for y, z in ((36,120), (58,120), (58,142), (50,148), (36,138), (36,120))], [(-.9,-.9), (.9,-.9), (.9,.9), (-.9,.9)], LT, haut=UX)
        maillage('Vitre_joue', [(X, y, z) for y, z in ((36,120), (58,120), (58,142), (50,148), (36,138))], [[0,1,2,3,4]], 'verre')
        balayage('Jonc_joue', [V((X+s*1, y, z)) for y, z in ((66,156), (52,162), (32,152), (16,128), (14,110), (66,110))], [(-1.1,-1.1), (1.1,-1.1), (1.1,1.1), (-1.1,1.1)], LT, haut=UX)
        barre('Entretoise_joue', (s*33, 30, 104), (X, 30, 113), 1.3, 'fer_noir', n=8); barre('Entretoise_joue', (s*33, 62, 104), (X, 62, 113), 1.3, 'fer_noir', n=8)
        tube([(s*34, 36, 104), (s*40, 28, 106), (s*43, 14, 111), (s*40, -4, 108), (s*34, -12, 75)], 1.3, LT, 'Accoudoir', 8)
        # pivot de capote
        disque('Platine_capote', (s*45.2, 40, 132), UX, 5.6, 2.4, 'laiton_mat', .5, 18); couronne_vis(repere((s*46.6, 40, 132), UX*s), 4, 5, .55)
        disque('Axe_capote', (s*48.6, 40, 132), UX, 1.8, 5, 'acier', .4, 10); graisseur((s*46, 40, 137.4), UZ, .9)
        # ressorts à lames entre châssis et caisse
    boite_col((0, 9, 70), (68, 116, 50))
# lanternes de flanc à deux volets
LANT = []
def lanterne_f(s, z, k):
    x = s*48.
    with pris(CAISSE):
        tube([(s*33, -40, 80), (s*42, -48, 100), (s*46, -50, z+19), (x, -50, z+15)], 1.2, 'fer_noir', 'Bras_lanterne', 8)
    p = pivot(f'lanterne_{"g" if s > 0 else "d"}', (x, -50, z+15), CAISSE)
    with pris(p):
        c = V((x, -50, z))
        tour('Toit_lanterne', arrondir([(9*k,8), (9.6*k,9), (5,13), (2,13.6), (1.4,15.6), (0,16)], .3), Matrix.Translation(c), LT, 6)
        tour('Cul_lanterne', arrondir([(0,-13), (2,-12.6), (3,-10.6), (7*k,-8.6), (8.4*k,-8), (8.4*k,-7)], .3), Matrix.Translation(c), LT, 6)
        for i in range(6): a = i*1.0472; barre('Montant_lanterne', c+V((7.8*k*math.cos(a), 7.8*k*math.sin(a), -8)), c+V((7.8*k*math.cos(a), 7.8*k*math.sin(a), 8.4)), .7, LT, n=6)
        tour('Verre_lanterne', [(7.3*k,-7.6), (7.3*k,8)], Matrix.Translation(c), 'verre', 6)
        disque('Flamme', c+V((0,0,-1)), UZ, 1.8, 6, 'lampe', .8, 10); barre('Porte_meche', c-UZ*13.3, c-UZ*3.6, .9, 'laiton_mat', n=8)
        lampe(c, 55, (1.,.64,.28), 7, parent=p)
    for t, sens in ((1, 1), (-1, -1)):
        v = pivot(f'volet_lanterne_{"g" if s > 0 else "d"}{"a" if t > 0 else "b"}', (x+t*7.6*k, -54.6, z), p); LANT.append((v, t))
        with pris(v):
            plaque('Volet_lanterne', [rectangle(6.6*k, 15, 1.2, -t*3.3*k, 0), rectangle(3*k, 8, .8, -t*3.3*k, 0)], .6, base3((x+t*7.6*k, -57.4, z), UX, -UY), 'fer_noir', .15)
            barre('Gond_volet', (x+t*7.6*k, -57.4, z-7.5), (x+t*7.6*k, -57.4, z+7.5), .6, LT, n=6)
        with pris(p):
            for dz in (-6.5, 6.5): barre('Patte_gond', (x+t*7.6*k, -57.4, z+dz), (x+t*4*k, -54, z+dz), .5, LT, n=6)
lanterne_f(1, 118, 1.0); lanterne_f(-1, 112, .86)
note(mk, suie=.35, huile=.1)
# ailes et ressorts de caisse (châssis)
mk = marque()
for s, a0, a1 in ((1, 22, 168), (-1, 30, 158)):
    x = s*59.0
    pts = [V((x, YA+34.5*math.cos(math.radians(a)), ZA+34.5*math.sin(math.radians(a)))) for a in np.linspace(a0, a1, 20)]
    balayage('Aile', pts, [(-.6,-4.6), (.6,-4.6), (.6,4.6), (-.6,4.6)], G_ if s > 0 else 'tole', haut=UX)
    for d in (-4.6, 4.6): tube([p+V((d,0,0)) for p in pts], .7, LT if s > 0 else 'fer_noir', 'Jonc_aile', 6)
    for a in (a0+8, a1-8):
        q = V((x, YA+34*math.cos(math.radians(a)), ZA+34*math.sin(math.radians(a))))
        tube([q, V((s*52, q.y*.9+YA*.1, 44 if a > 90 else 46)), V((s*31, YA+(30 if a < 90 else -30), 40 if a < 90 else 36))], 1.1, 'fer_noir', 'Jambe_aile', 8); tetes([q+UZ*1.2], UZ, 1.1, 'acier')
tetes([V((-59+d, YA+35.1*math.cos(math.radians(a)), ZA+35.1*math.sin(math.radians(a)))) for a in (70,92) for d in (-3,3)], (0,0,1), .8, 'bronze')
for s in (1,-1):
    for y0 in (-30, 30):
        for i in range(4):
            l = 20-i*3.4; balayage('Lame_caisse', [V((s*27, y0+t*l, 45-i*1.3-2.8*(t*l/20)**2)) for t in (-1,-.5,0,.5,1)], [(-2.6,-.72), (2.6,-.72), (2.6,.72), (-2.6,.72)], 'acier')
        boite('Bride_lame', (s*27, y0, 40), (6.6, 4.4, 9), 'fer_noir', .5)
note(mk, suie=.6, huile=.2)

# ================= capote en accordéon : cinq arceaux
PY, PZ, R_C = 40., 132., 114.
PHIS = [-24, -9, 7, 24, 43]        # haute : dos presque droit, une guérite et non un éventail
PLI = -44                          # rabattue : couchée vers l'arrière
ARC = []
def profil_u(x_, R_, n=8):
    pts = [(-x_, 30.), (-x_, R_*.55), (-x_, R_-24)]
    for a in np.linspace(180, 90, n)[1:-1]: pts.append((-x_+22+22*math.cos(math.radians(a)), R_-24+22*math.sin(math.radians(a))))
    pts += [(-x_+22, R_-2), (-10, R_+1), (10, R_+1), (x_-22, R_-2)]
    for a in np.linspace(90, 0, n)[1:-1]: pts.append((x_-22+22*math.cos(math.radians(a)), R_-24+22*math.sin(math.radians(a))))
    pts += [(x_, R_-24), (x_, R_*.55), (x_, 30.)]; return pts
def P3(x, rho, phi): a = math.radians(phi); return V((x, PY-rho*math.sin(a), PZ+rho*math.cos(a)))
def bas(rho, phi):
    """la toile des flancs descend bas à l'arrière et se relève vers l'avant : les arceaux restent nus sous la rive"""
    r0 = max((float(np.interp(phi, PHIS, [156., 160., 174., 193., 206.]))-PZ)/math.cos(math.radians(phi)), 30.)
    return r0+(rho-30.)*(R_C-r0)/(R_C-30.) if rho >= 30. else rho
mk = marque()
for i, ph in enumerate(PHIS):
    p = pivot(f'arceau_{i}', (0, PY, PZ), CAISSE); ARC.append(p)
    with pris(p):
        xa = 48.4+(i % 2)*.0; tube([P3(x, r, ph) for x, r in [(-46.6, 0.)]+profil_u(46.6, R_C+1.0)+[(46.6, 0.)]], 1.15, 'fer_noir', 'Arceau', 8)
        for s in (1,-1): disque('Oeil_arceau', (s*47.6, PY, PZ), UX, 3.4-i*.2, 1.0, 'laiton' , .25, 14)
        tetes([P3(x, R_C+2.3, ph) for x in (-30, -12, 8, 28)], (0, -math.sin(math.radians(ph)), math.cos(math.radians(ph))), .8, 'laiton')
for i in range(4):
    p = ARC[i+1]; a0, a1 = PHIS[i], PHIS[i+1]
    with pris(p):
        VV = []; prof_ = profil_u(46.0, R_C, 9); nv = 7; nu = len(prof_)
        for ep in (0., -.9):
            for j in range(nv):
                v = j/(nv-1); ph = a0+(a1-a0)*v; sag = 3.4*math.sin(math.pi*v)**.7+.6*math.sin(3*math.pi*v)
                for k, (x, rho) in enumerate(prof_):
                    f = min(rho/(R_C*.55), 1.); VV.append(P3(x*(1-.035*sag/3.4*f), bas(rho, ph)-(sag-ep)*f, ph))
        FF = []; n_ = nv*nu
        for j in range(nv-1):
            for k in range(nu-1):
                q = j*nu+k; f = (q, q+nu, q+nu+1, q+1); FF.append(f); FF.append(tuple(n_+x for x in f[::-1]))
        maillage('Toile_capote', VV, FF, 'toile', lisse=65.)
        rive = [(x, rho) for x, rho in profil_u(46.4, R_C, 9)]
        for k0, k1 in ((0, 1), (len(rive)-1, len(rive)-2)):   # galon cousu au bas de chaque flanc
            tube([P3(rive[k0][0], bas(30., a0+(a1-a0)*v), a0+(a1-a0)*v) for v in (0, .25, .5, .75, 1.)], .7, 'laiton_mat', 'Galon_flanc', 6, k=9)
# visière de rive sur l'arceau de tête et rapiéçage
with pris(ARC[4]):
    VV = []
    for j, (dr, dph) in enumerate(((0.4, 0), (-1.0, 5.0), (-6.0, 7.0))):
        for x, rho in profil_u(47.0, R_C): VV.append(P3(x, bas(rho, PHIS[4])+dr*min(rho/60, 1), PHIS[4]+dph*min(rho/60, 1)))
    nu = len(profil_u(47.0, R_C)); FF = []
    for j in range(2):
        for k in range(nu-1): q = j*nu+k; FF.append((q, q+nu, q+nu+1, q+1))
    maillage('Lambrequin', VV+[v+V((0,0,-.5)) for v in VV], FF+[tuple(len(VV)+x for x in f[::-1]) for f in FF], 'toile')
    tube([VV[2*nu+k] for k in range(nu)], .6, 'laiton_mat', 'Galon', 6)
# rideau de croupe : toile tendue de l'arceau arrière (fixe) à la caisse, lucarne ovale et deux sangles bouclées
with pris(ARC[0]):
    haut = [P3(x, bas(rho, PHIS[0]), PHIS[0]) for x, rho in profil_u(46.0, R_C, 9)]
    def rid(k, v, e=0.):
        T = haut[k]; B = V((T.x*.93, 68.8, 152.)); q = T.lerp(B, v)
        return q+V((0, math.sin(math.pi*v)*(3.5+1.3*math.cos(T.x*.21))+e, 0))
    nv, nu = 7, len(haut); VV = [rid(k, j/(nv-1), e) for e in (0., -.9) for j in range(nv) for k in range(nu)]; FF = []; n_ = nv*nu
    for j in range(nv-1):
        for k in range(nu-1): q = j*nu+k; f = (q, q+1, q+nu+1, q+nu); FF.append(f); FF.append(tuple(n_+x for x in f[::-1]))
    maillage('Rideau_capote', VV, FF, 'toile', lisse=65.)
    boite('Tringle_rideau', (0, 68.2, 152), (87, 3.6, 2.4), 'fer_noir', .5); tetes([V((x, 70.1, 152)) for x in (-36, -18, 0, 18, 36)], UY, .9)
    xs = [p.x for p in haut[3:-3]]
    def surr(x, v, e):
        T = V((x, float(np.interp(x, xs, [p.y for p in haut[3:-3]])), float(np.interp(x, xs, [p.z for p in haut[3:-3]])))); B = V((x*.93, 68.8, 152.))
        q = T.lerp(B, v); return V((x*(1-.07*v), q.y+math.sin(math.pi*v)*(3.5+1.3*math.cos(x*.21))+e, q.z))
    ov = [surr(13*math.cos(a), .45+.14*math.sin(a), 1.0) for a in np.linspace(0, 2*math.pi, 21)]
    tube(ov, 1.2, 'laiton', 'Lucarne', 6, k=21); maillage('Verre_lucarne', ov[:-1], [list(range(20))], 'vitre_sale')
    for x in (-27, 27):
        tube([surr(x, v, .7) for v in (0., .25, .5, .75, 1.)], 1.1, 'fer_noir', 'Sangle_rideau', 6, k=9)
        for v in (.72, .97): boite('Boucle_sangle', surr(x, v, 1.6), (5, 2, 4), 'laiton', .5)
with pris(ARC[2]):
    def surt(x, ph, e): v = (ph-PHIS[2-1])/(PHIS[2]-PHIS[1]); sag = 3.4*math.sin(math.pi*v)**.7+.6*math.sin(3*math.pi*v); return P3(x*(1-.035*sag/3.4), R_C-sag+e, ph)
    VV = [surt(x, ph, .25) for ph in (-4, 3) for x in (-22, -8, 6)]
    maillage('Rapiece_toile', VV, [(0,1,4,3), (1,2,5,4), (3,4,1,0), (4,5,2,1)], 'laine_laitier')
    tetes([surt(x, ph, .5) for x in (-21, -14.5, -8, -1, 5) for ph in (-3.4, 2.4)], UZ, .55, 'fer_blanc')
note(mk, suie=.55)
# compas latéraux à genouillère : tendus capote haute, ils cassent vers l'avant quand elle se rabat
COMPAS = []
def B_compas(a): return P3(0, 70, PHIS[4]+a)
for s in (1,-1):
    A = V((s*50.6, 58, 112)); B = B_compas(0)+V((s*50.6,0,0)); l = (B-A).length/2+.02
    K = cinematique2(A, B, l, l, (0,-1,0))
    p1 = pivot(f'compas_bas_{s}', A, CAISSE); p2 = pivot(f'compas_haut_{s}', K, p1)
    for p_, u, v in ((p1, A, K), (p2, K, B)):
        with pris(p_):
            plaque('Compas', [capsule((v-u).length, 2.4, 2.4), cercle(0, 0, .9, 8), cercle((v-u).length, 0, .9, 8)], 1.3, base3(u, v-u, UX), 'fer_noir', .25)
            disque('Rivet_compas', u, UX, 1.5, 2.2, 'laiton', .3, 10)
    with pris(CAISSE): barre('Ergot_compas', (s*43, 58, 112), (s*51.6, 58, 112), 1.0, 'laiton', n=8)
    with pris(ARC[4]): barre('Ergot_compas', (s*46.6, B.y, B.z), (s*51.6, B.y, B.z), .9, 'laiton', n=8)
    COMPAS.append((p1, p2, A, K, B, l))
def compas():
    bpy.context.view_layer.update(); M = ARC[4].matrix_local; a = math.degrees(math.atan2(M[2][1], M[1][1]))
    ang = lambda v: math.degrees(math.atan2(v.z, v.y))
    for p1, p2, A, K, B, l in COMPAS:
        Bn = B_compas(a)+V((A.x,0,0)); Kn = cinematique2(A, Bn, l, l, (0,-1,0))
        d1 = ang(Kn-A)-ang(K-A); d2 = ang(Bn-Kn)-ang(B-K); tourner(p1, x=d1); tourner(p2, x=d2-d1)

# ================= chaufferette et détails de vie
lampe((0, 14, 226), 14, (1.,.62,.3), 3, parent=ARC[2], groupe='logis')
with pris(ARC[2]):
    barre('Fil_plafonnier', P3(0, R_C+1, -4), (0, 46.0-32, 232), .4, 'fer_noir', n=6); disque('Plafonnier', (0, 14, 230.4), UZ, 3.6, 3, 'laiton', .8, 12); disque('Globe_plafonnier', (0, 14, 227.6), UZ, 2.4, 2.8, 'verre_ambre', .8, 12)

# ================= cycles
def lis(t, a, b): return lisse01(a, b, t)
def crans(t, a, b, n, tour_=360.):
    """rotation par à-coups : n crans entre a et b"""
    if t <= a: return 0.
    if t >= b: return tour_
    u = (t-a)/(b-a)*n; k = math.floor(u); f = min((u-k)/.45, 1.); f = f*f*(3-2*f)
    return tour_*(k+f)/n
def volets(h_g, h_d=None, lant=0.):
    for (haut, bas), a in zip(YEUX, (h_g, h_g if h_d is None else h_d)):
        tourner(haut, x=a); tourner(bas, x=-a*.7)
    for v, t in LANT: tourner(v, z=-t*lant)
def capote(f):
    """f = 0 : haute ; 1 : rabattue en accordéon"""
    for i, p in enumerate(ARC): tourner(p, x=f*((PLI+4.*i)-PHIS[i]))
def cligne(t, c, w=.025): return math.exp(-((((t-c+.5) % 1.)-.5)/w)**2)
def repos(t):
    r = onde(t); placer(CAISSE, dz=.35*onde(t,6), rx=.25*onde(t,1,.1)+.08*onde(t,7), ry=.3*onde(t,1,.35))
    look = 14*math.sin(2*math.pi*t)**3; tourner(FOURCHE, z=look*.75); tourner(TETE, x=3*onde(t,2,.1), z=look*.5, y=4*onde(t,1,.62))
    c = cligne(t,.31)+cligne(t,.35)+cligne(t,.77); volets(8+4*onde(t,2)+52*min(c,1), 2+4*onde(t,2,.2)+52*min(c,1), 6+4*onde(t,3))
    k = crans(t, .55, .8, 6, 15.); r_ = k if t < .9 else 15*(1-lis(t,.9,.96))
    tourner(ARBRE, x=r_); tourner(TAMBOUR, x=0); tourner(SPIRE, x=r_*.6)
    tourner(CLIQUET, x=4*abs(math.sin(math.pi*min(max((t-.55)/.25,0),1)*6)))
    tourner(BOUCHE); placer(BOUCHE, dy=-.3*max(0,onde(t,3)))
    for i, p in enumerate(ARC): tourner(p, x=(.6*onde(t,2,.1*i))*(i/4))
    placer(MARCHE, ry=.8*onde(t,1,.5))
def marche(t):
    # départ : le tambour se vide (0 à .45), la caisse se cabre ; freinage : l'arbre remonte le ressort (.55 à .92), la caisse pique
    dep = cligne(t,.14,.11); fr = cligne(t,.70,.11)
    placer(CAISSE, dz=.8*onde(t,2)+.35*onde(t,5,.2), rx=-2.4*dep+2.0*fr+.3*onde(t,3), ry=.7*onde(t,1,.15))
    tourner(TAMBOUR, x=crans(t, .03, .45, 7)); tourner(SPIRE, x=crans(t,.03,.45,7,35.)*(1-lis(t,.55,.92))); tourner(ARBRE, x=crans(t, .55, .92, 8))
    tourner(CLIQUET, x=5*abs(math.sin(math.pi*min(max((t-.55)/.37,0),1)*8)))
    gd = lis(t,0,.03)*(1-lis(t,.45,.5)); gf = lis(t,.5,.55)*(1-lis(t,.93,.98))
    placer(GRIFFE_D, dx=-1.4*(1-gd)+0*gd); placer(GRIFFE_F, dx=1.4*(1-gf))
    tourner(FOURCHE, z=2.4*onde(t,1,.2)); tourner(TETE, x=3*onde(t,2,.3)+4*dep-3*fr, z=2*onde(t,1,.4))
    volets(6+22*dep, 4+22*dep, 3*onde(t,4))
    for i, p in enumerate(ARC): tourner(p, x=(1.6*onde(t,3,.12*i)+1.8*dep-1.2*fr)*(i/4))
    placer(BOUCHE); placer(MARCHE, ry=1.8*onde(t,2,.3))
def travail(t):
    # se remonte : la griffe de frein lie l'arbre, le tambour est retenu, le ressort se tend, la caisse se tasse
    s = lis(t,.02,.12)*(1-lis(t,.9,.99))
    placer(CAISSE, dz=-1.6*s+.35*onde(t,24)*s, rx=.5*onde(t,12)*s+.9*s, ry=.25*onde(t,8)*s)
    a = crans(t, .1, .82, 16, 720.); tourner(ARBRE, x=a); tourner(SPIRE, x=a); tourner(TAMBOUR, x=1.6*onde(t,16)*s)
    clic = abs(math.sin(math.pi*min(max((t-.1)/.72,0),1)*16)); tourner(CLIQUET, x=7*clic)
    placer(GRIFFE_F, dx=1.4*(1-s)); placer(GRIFFE_D, dx=-1.4*(1-.0))
    tourner(FOURCHE, z=-16*s); tourner(TETE, x=10*s+2*onde(t,4)*s, z=-14*s, y=8*s)
    volets(8+30*s*(.6+.4*onde(t,8)), 8+16*s, 4+22*s*abs(onde(t,8)))
    for i, p in enumerate(ARC): tourner(p, x=(.9*onde(t,16,.1*i)*s+4*s)*(i/4))
    placer(BOUCHE, dy=-.8*abs(onde(t,8))*s); placer(MARCHE, ry=.5*onde(t,12)*s)
COUPS = (.08, .17, .38, .47, .55, .74)
def parle(t):
    n = sum(cligne(t, c, .022) for c in COUPS); g = sum(cligne(t, c+.045, .022) for c in COUPS)
    placer(BOUCHE, dy=-2.2*min(n,1)); volets(6+56*min(n,1)*(1 if t < .66 else .3), 6+56*min(g,1), 5+38*min(g,1))
    tourner(TETE, x=-6*min(n,1)+3*onde(t,2), z=10*onde(t), y=9*math.sin(math.pi*t)**2*onde(t,1,.25)); tourner(FOURCHE, z=7*onde(t))
    placer(CAISSE, rx=.5*n, ry=.4*onde(t,2)); k = sum(lis(t,c,c+.02) for c in COUPS); r_ = 5*k*(1-lis(t,.86,.98)); tourner(ARBRE, x=r_); tourner(SPIRE, x=r_); tourner(CLIQUET, x=5*min(n,1))
    tourner(TAMBOUR); placer(GRIFFE_F); placer(GRIFFE_D)
    for i, p in enumerate(ARC): tourner(p, x=1.6*n*(i/4))
    placer(MARCHE)
def froid(t):
    capote(.92+.02*onde(t)); placer(CAISSE, dz=-2.2, rx=.6+.15*onde(t), ry=.12*onde(t,1,.3))
    tourner(FOURCHE, z=10+2*onde(t)); tourner(TETE, x=20+2*onde(t), y=6); volets(50+6*onde(t,2), 56+6*onde(t,2,.2), 62)
    tourner(ARBRE, x=30); tourner(SPIRE, x=30); tourner(CLIQUET, x=0); placer(BOUCHE); placer(GRIFFE_F); placer(GRIFFE_D); tourner(TAMBOUR); placer(MARCHE)
def avec_compas(f): return lambda t: (f(t), compas())
def rouler(tr):
    for p, k in ROULE: tourner(p, z=360.*tr*k)
def avec_roues(f, n): return lambda t: (f(t), rouler(n*t))
repos, travail, parle, froid = [avec_roues(avec_compas(f), 0) for f in (repos, travail, parle, froid)]
marche = avec_roues(avec_compas(marche), TOURS)
AV = TOURS*2*math.pi*Rr*.01                   # mètres par cycle : les bandages ne glissent pas
cycle('repos', 6., repos); cycle('marche', AV/3., marche, avance=AV); cycle('travail', 4.5, travail); cycle('parle', 3.0, parle); cycle('froid', 7., froid)

exporter(dict(titre='Fiacre à ressort', espece='rouleur', metier='course de porte à porte, 0,6 th', resume='Une guérite verte sur trois roues : barillet ajouré au flanc droit, rouages de laiton sous vitre au flanc gauche, une tête compte-rues qui cligne de ses lanternes.', fiche='docs/bestiaire/rouleurs/fiacres-a-ressort.md', vitesse_nominale=3, places=2), taille=(130, 260, 250), tolerer=('Texte', 'Graduation'))
