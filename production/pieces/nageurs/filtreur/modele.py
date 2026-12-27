"""Petit-Cercle, Filtreur dit tonnelet (BES-NAG-FILT). Tambour Ø 90, largeur 55, seize nervures de 2,5 cm ; origine à la flottaison, axe à 30 cm.
Énergie : soute -> foyer à grille -> chaudron de cuivre à 3 bar (soupape, manomètre) -> cylindre à coulisse à 88 tr/min
-> pignon 12 / roue 96 (module 2 mm, entraxe 108 mm) -> tambour à 11 tr/min, qui nage et écume à la fois.
Le moteur et le train 12/96 sont dehors, à droite ; la vapeur y va par l'arbre creux fixe.
Rejet : fumée par l'axe creux et les deux cheminées à toile. Entretien : graisseurs des moyeux, vis des fonds, vanne de vidange, mèche d'amiante."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('filtreur', 'creature', tol=.07)
V = V3; rg = np.random.default_rng(231)
Z0 = 30.; C = V((0, 0, Z0))
W_T = 11/60.; W_P = -8*W_T          # tambour, pignon (tr/s autour de +X)

# ---------------- visserie légère
def rivets(P, N, r, mat='bronze', h=.8, nom='Rivets'):
    if r < .56:
        a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.12], [[0, 0, r*min(h, .8)]]]; F0 = [[j, (j+1) % 4, 4] for j in range(4)]
    else:
        a = np.arange(4)*np.pi/2+np.pi/4; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.15], np.c_[.66*r*np.cos(a), .66*r*np.sin(a), 0*a+.55*r*h]]; F0 = [[j, (j+1) % 4, 4+(j+1) % 4, 4+j] for j in range(4)]+[[4, 5, 6, 7]]
    Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = len(B)*i; Ff += [[k+j for j in f] for f in F0]
    if Vv: return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); tour('Vis', [(r*1.5, -r*.2), (r*1.5, r*.25), (r*1.05, r*.3), (r*1.0, r*1.1), (0, r*1.25)], F, mat, 6)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.5, mat, 1.1, 'Vis_couronne')
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.9), (r*1.0,r*1.1), (r*.8,r*2.2), (0,r*2.6)], repere(p, n), 'laiton', 8)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.06): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; return o
def bride(p, d, r, mat='fonte', n=6):
    F = repere(p, d); tour('Bride', [(r*.98,-r*.2), (r*1.55,-r*.2), (r*1.55,r*.2), (r*.98,r*.2)], F, mat, 8); couronne_vis(F, r*1.3, 4, r*.09, r*.2)
def robinet(p, d, n, r, mat='laiton'):
    F = repere(p, d); G = repere(p, n); tour('Corps_vanne', [(r*1.2,-r*2), (r*1.6,-r*.8), (r*1.6,r*.8), (r*1.2,r*2)], F, mat, 8); tour('Chapeau_vanne', [(r*1.1,r*.8), (r*1.1,r*2.2), (r*.45,r*2.4), (r*.45,r*4.6), (0,r*4.7)], G, mat, 6)
    q = V(p)+V(n).normalized()*r*4.3; Q = repere(q, n); tuyau('Volant', [Q@V((r*2*math.cos(a), r*2*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, 11)], r*.28, 'peinture_rouge', lisse=False, n=4, bouts=False)
    for i in range(3): a = 2*math.pi*i/3; barre('Bras_volant', q, Q@V((r*2*math.cos(a), r*2*math.sin(a), 0)), r*.16, 'peinture_rouge', 0, 4)
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets

def Rx(a): return Matrix.Translation(C)@Matrix.Rotation(a, 4, 'X')@Matrix.Translation(-C)
def pol(x, a, r): return V((x, r*math.cos(a), Z0+r*math.sin(a)))      # angle a depuis +Y (arrière) vers le haut
def axeX(nom, x0, x1, prof_r, mat, n=None):
    """solide de révolution autour de l'axe, profil [(r, x)]"""
    return tour(nom, prof_r, repere((0, 0, Z0), UX), mat, n)
def rond(nom, x0, x1, r, mat, n=None, bv=.3):
    return tour(nom, arrondir([(0,x0), (r,x0), (r,x1), (0,x1)], bv), repere((0,0,Z0), UX), mat, n)
def tube(pts, r, mat='cuivre', coude=2.5, n=6, nom='Tube'):
    return tuyau(nom, coudes(pts, coude) if coude else [V(p) for p in pts], r, mat, lisse=False, n=n)

FLOT = pivot('flottaison', (0, 0, 0))
AXE = pivot('axe', (0, 0, Z0), FLOT)

# ============================================================ TAMBOUR (rotor)
avant = set(bpy.data.objects)
# virole annulaire étanche (caisson de 70 L) : peau extérieure r 42,5, peau intérieure r 36
virole = tour('Virole', [(42.0,-27.5), (42.5,-27.0), (42.5,27.0), (42.0,27.5),
                         (39.6,27.5), (39.2,28.0), (38.2,28.0), (37.8,27.3), (36.0,27.0)],
              repere((0,0,Z0), UX), 'laiton', 52)
tour('Virole_bout', [(36.0,-27.0), (37.8,-27.3), (38.2,-28.0), (39.2,-28.0), (39.6,-27.5), (42.0,-27.5)], repere((0,0,Z0), UX), 'laiton', 52)
tour('Caisson', [(36.0,27.0), (36.0,-27.0)], repere((0,0,Z0), UX), 'peinture_verte', 52)
# seize nervures-pales brasées, bout poli, pied verdi
for k in range(16):
    a = 2*math.pi*k/16+.06; M_ = Rx(a)
    boite('Nervure', (0, 0, Z0+43.45), (54.2, .7, 2.4), 'laiton_mat', .2, M_, sans='-z')
    boite('Arete', (0, 0, Z0+44.72), (54.6, .62, .55), 'laiton', .16, M_, sans='-z')
    boite('Conge', (0, 0, Z0+42.6), (53.0, 2.4, .35), 'peinture_verte', .12, M_, sans='-z-x+x')
# coutures rivetées (Ø 3 mm au pas de 9) sur les deux bords et une couture longitudinale
P = []; N = []
for x in (-25.7, 25.7):
    for a in np.linspace(0, 2*np.pi, 138, endpoint=False):
        P.append(pol(x, a, 42.5)); N.append(V((0, math.cos(a), math.sin(a))))
a = 2*math.pi*.5/16+.06
for x in np.linspace(-23.5, 23.5, 30):
    for da in (-.022, .022): P.append(pol(x, a+da, 42.5)); N.append(V((0, math.cos(a+da), math.sin(a+da))))
rivets(P, N, .3, 'bronze', 1.0)
# pièces rapportées sur la virole et film d'huile
def secteur(nom, a0, a1, x0, x1, r, mat, na=6):
    Vv = []; F = []
    for i, a in enumerate(np.linspace(a0, a1, na)):
        e = math.sin(math.pi*(i+.35)/(na-.3))**.5
        xm = (x0+x1)/2+1.2*math.sin(5.1*a); h_ = (x1-x0)/2*e*(1+.12*math.sin(17*a))
        Vv += [pol(xm-h_, a, r), pol(xm+h_, a, r)]
    for i in range(na-1): F.append([2*i, 2*i+1, 2*i+3, 2*i+2])
    o = maillage(nom, Vv, F, mat)
    if o.data.polygons[0].normal.dot(o.data.polygons[0].center-V((o.data.polygons[0].center.x, 0, Z0))) < 0: o.data.flip_normals()
    return o
W16 = 2*math.pi/16
# deux cercles de tonneau en fer, serrés par-dessus la virole : ils raidissent le caisson et portent les chocs de quai
for x in (-19.0, 19.0):
    tour('Cercle_fer', [(42.3,-1.9), (43.3,-1.5), (43.3,1.5), (42.3,1.9)], repere((x,0,Z0), UX), 'fer_noir', 64)
    A_ = (np.arange(16)+.5)*W16+.06
    rivets([pol(x, a, 43.3) for a in A_], [pol(0, a, 1)-C for a in A_], .75, 'laiton', 1.0)
# tôle de reprise clouée (virole percée l'hiver dernier)
secteur('Reprise', 11*W16+.1, 11*W16+.34, 3, 17, 42.75, 'cuivre', 2)
P = [pol(x, 11*W16+.1+.24*t, 42.8) for x in (3.7, 16.3) for t in (.06,.28,.5,.72,.94)]+[pol(x, 11*W16+a_, 42.8) for x in (6.8, 10, 13.2) for a_ in (.115, .325)]
rivets(P, [(p-V((p.x,0,Z0))).normalized() for p in P], .5, 'acier')
# caisson : bouchon de sonde
F = base3(pol(-12, 7*W16+.25, 42.4), UX, pol(0, 7*W16+.25, 1)-C)
tour('Bouchon', [(3.0,0), (3.0,.7), (2.3,.8), (1.4,.8), (1.4,1.7), (0,1.8)], F, 'bronze', 6)
# ---- les deux fonds ajourés : cinq bras courbes du moyeu à la couronne
def fond(x, s, phase):
    ext = cercle(0, 0, 37.0, 48); trous = []
    for i in range(5):
        a0 = phase+i*2*math.pi/5; pas = 2*math.pi/5; q = []
        for r in np.linspace(8.3, 33.5, 7): t = max(0, r-12)/21.5; q.append((r, a0+.5*t*t+1.9/r))
        for u in np.linspace(.08, .92, 6): q.append((34.2, a0+.5+1.9/34+u*(pas-3.8/34)))
        for r in np.linspace(33.5, 8.3, 7): t = max(0, r-12)/21.5; q.append((r, a0+pas+.5*t*t-1.9/r))
        q.append((8.0, a0+pas*.5))
        trous.append([(r*math.cos(a), r*math.sin(a)) for r, a in q])
    Mx = base3((x, 0, Z0), UY*s, UX*s)
    plaque('Fond', [ext]+trous, .7, Mx, 'laiton_mat', 0.)
    for t in trous:   # bord rabattu des ajours, poli par les mains
        tuyau('Ourlet', [Mx@V((u, v, .3)) for u, v in t[::2]+[t[0]]], .42, 'laiton', lisse=False, n=4, bouts=False)
    for i in range(5):
        a = phase+i*2*math.pi/5
        pts = [(r*math.cos(a+.5*((r-12)/21.5)**2 if r > 12 else a), r*math.sin(a+.5*((r-12)/21.5)**2 if r > 12 else a), .45) for r in np.linspace(9, 35.5, 8)]
        tuyau('Jonc', [Mx@V(p) for p in pts], .55, 'bronze', lisse=False, n=4)
        rivets([Mx@V((p[0], p[1], .95)) for p in pts[2:]], [UX*s]*6, .42, 'acier')
    rivets([Mx@V((35.7*math.cos(a), 35.7*math.sin(a), .35)) for a in np.linspace(0, 2*np.pi, 60, endpoint=False)], [UX*s]*60, .34, 'bronze')
    couronne_vis(base3((x+s*.35, 0, Z0), UY*s, UX*s), 6.4, 8, .38, 0, 'acier', a0=.3)
    # anneau boulonné de la couronne d'étanchéité
    P = [pol(s*28.0, a, 40.9) for a in np.linspace(0, 2*np.pi, 32, endpoint=False)+.04]
    rivets([p+V((-s*.56, 0, 0)) for p in P], [UX*s]*len(P), .7, 'acier', 1.2)
for s, ph in ((1, .35), (-1, 1.1)): fond(s*26.9, s, ph)
# moyeux tournants (manchons sur l'axe fixe)
for s in (1,-1):
    tour('Moyeu', [(3.9, -.4), (7.6, -.4), (7.6, .5), (7.9, .6), (7.9, 1.5), (6.8, 1.7), (6.2, 3.0), (3.9, 3.0)], repere((s*26.9, 0, Z0), UX*s), 'bronze', 16)
# ---- la greffe : fond de marmite d'alcôve, riveté sur un ajour du fond gauche
AG = math.radians(146); CG = pol(-27.5, AG, 24.5); FG = base3(CG, pol(0, AG, 1)-C, -UX)
tour('Marmite', [(0,1.7), (6.5,1.55), (9.2,1.1), (9.8,.4), (11.6,.35), (11.8,-.3), (9.6,-.4), (0,-.2)], FG, 'fer_blanc', 36)
tour('Marmite_fond', [(6.0,1.55), (5.6,2.0), (4.8,1.75)], FG, 'cuivre', 36)
couronne_vis(FG, 10.7, 14, .42, .38, 'cuivre')
for s in (1,-1):
    tuyau('Oreille', [FG@V((s*11.2, -2.6, .2)), FG@V((s*14.0, -1.8, .9)), FG@V((s*14.0, 1.8, .9)), FG@V((s*11.2, 2.6, .2))], .55, 'fer_noir', lisse=False, n=6)
rivets([FG@V((3.4*math.cos(a), 3.4*math.sin(a), 1.68)) for a in np.arange(5)*1.2566], [FG.to_3x3()@UZ]*5, .4, 'acier')

TAMB = rotor(virole, W_T, parent=FLOT)
attacher([o for o in set(bpy.data.objects)-avant if o is not virole and o is not TAMB and o.parent is None], TAMB)

# roue de 96 boulonnée au moyeu gauche
XG = 28.9      # dehors, sur la face droite : le train se lit du quai et se graisse sans ouvrir le tambour
FR = repere((XG, 0, Z0), UX)
RT = roue('Roue_96', .2, 96, 1.3, FR, 'laiton', W_T, parent=FLOT, trou=3.9, bras=6, moyeu=5.6, jante=7.9, k=2)
with pris(RT):
    tour('Entretoise', [(3.9,26.4-XG), (6.6,26.4-XG), (6.6,-.6), (3.9,-.6)], FR, 'bronze', 20)
    couronne_vis(repere((XG+.65, 0, Z0), UX), 4.9, 6, .38, 0)
    couronne_vis(repere((XG+.65, 0, Z0), UX), 8.7, 12, .26, 0, 'acier')

# ============================================================ AXE FIXE (tout le reste penche avec lui)
with pris(AXE):
    # arbre creux et fût de décantation Ø 18, deux chicanes, frettes
    rond('Arbre', -33.5, -17, 3.7, 'acier', 20)
    rond('Arbre_d', 22, 33.5, 3.7, 'acier', 20)
    tour('Fut', [(0,-18), (6,-17.8), (8.4,-16.8), (9,-15.5), (9,19.5), (8.4,20.8), (6,21.8), (0,22)], repere((0,0,Z0), UX), 'cuivre', 36)
    for x in (-15, -5.5, 8, 18.5):
        tour('Frette', [(8.9,-.9), (9.6,-.7), (9.6,.7), (8.9,.9)], repere((x,0,Z0), UX), 'bronze', 36)
        couronne_vis(repere((x,0,Z0), UX), 0, 0, .1)
        rivets([pol(x, a, 9.55) for a in np.arange(14)*.45], [pol(0,a,1)-C for a in np.arange(14)*.45], .34, 'laiton')
    for x in (-18, 22): couronne_vis(repere((x,0,Z0), UX*(1 if x > 0 else -1)), 5.6, 7, .42, -.1)
    # niveau à flotteur sur l'avant du fût
    tube([(0, -8.2, 33.5), (0, -10.8, 33.5), (0, -10.8, 25), (0, -8.2, 25)], .45, 'laiton', 1.2)
    barre('Verre_niv', (0,-10.8,26), (0,-10.8,32.5), .85, 'verre_ambre', n=8)
    for z in (26, 32.5): barre('Bague_niv', (0,-10.8,z-.45), (0,-10.8,z+.45), 1.15, 'laiton', n=8)
    plaque_id((10.5, -9.15, 31), -UY, [('8 L  VIDE AU BARIL', 1.0)], 12, 2.6)
    # flasques de suspension (pendule)
    for y in (-9.6, 9.6):
        tube([(20.4, y*.35, Z0), (20.4, y, 21), (20.4, y, 3), (17.0, y*.85, 1.5)], 1.0, 'fer_noir', 3.0, 6)
    tour('Collier_susp', [(3.6,-1.2), (5.6,-1.0), (5.6,1.0), (3.6,1.2)], repere((20.4,0,Z0), UX), 'fer_noir', 16)
    for x in (-18.4,):
        Mx = base3((x, 0, Z0), -UZ, UX)
        plaque('Flasque', [capsule(21.5, 6.2, 8.5), cercle(0,0,3.8,14), cercle(10.5, 0, 2.6,10), cercle(16, -3.4, 1.4,8), cercle(16, 3.4, 1.4,8)], 1.3, Mx, 'fer_noir', .35)
        for u, v in ((5,3.8), (5,-3.8), (20,6), (20,-6), (25,0)): vis(Mx@V((u, v, .65 if x > 0 else -.65)), UX*(1 if x > 0 else -1), .6, 'bronze')
    # ---- chaudron de cuivre Ø 23, deux calottes et une bride
    BC = V((-1.0, .5, 10.5))
    tour('Chaudron', [(0,-11.2), (4.5,-10.6), (8.4,-8.0), (10.6,-4.2), (11.2,-1.2), (11.2,1.2), (10.6,4.2), (8.4,8.0), (4.5,10.4), (0,11)], repere(BC, UZ), 'cuivre', 32)
    tour('Bride_ch', [(11.0,-1.2), (12.3,-1.0), (12.3,1.0), (11.0,1.2)], repere(BC, UZ), 'bronze', 32)
    couronne_vis(repere(BC+UZ*1.0, UZ), 11.75, 22, .34, 0, 'acier')
    for x in (-18.4, 20.4):
        s = 1 if x > 0 else -1
        barre('Traverse', (x, 0, 11), (BC.x+s*11.0, 0, 11), 1.4, 'fer_noir', n=8)
    # lest de plomb 8 kg, sanglé dessous
    boite('Lest', (-1, .5, -2.6), (15, 13, 4.4), 'fonte', 1.4)
    for x in (-6, 4):
        tube([(x, -7.2, 8), (x, -7.0, -5.2), (x, 7.8, -5.2), (x, 8.0, 8)], .65, 'fer_noir', 2.0, 6)
    # soupape à levier, manomètre, purge
    tour('Siege', [(1.5,0), (1.5,2.2), (2.0,2.4), (2.0,3.0), (.6,3.2), (.6,5.0), (0,5.0)], repere((4.5,-7.4,17.0), (0,-.45,1)), 'laiton', 10)
    barre('Levier_soup', (4.5,-9.4,21.4), (-4.5,-9.4,22.4), .35, 'acier', n=6); tour('Contrepoids', [(0,-1.4), (1.5,-1.0), (1.5,1.0), (0,1.4)], repere((-4.6,-9.4,22.4), UX), 'fonte', 10)
    Mm = repere((8.0, -10.9, 14.5), (.55,-.83,.1))
    cadran(Mm, 3.0, 6, 3.6, 3.0, 20, animer=(.04, 2.2))
    barre('Col_mano', (5.0,-6.8,14.0), Mm@V((0,0,1.4)), 1.0, 'laiton', n=8)
    tube([(8.0,-10.6,14.4), (5.0,-6.8,14.0)], .6, 'laiton', 0)
    robinet((-7, -8.6, 4.5), UX, -UY, .55)
    tube([(-8.5,-4,5), (-9,-8.6,4.5), (-5,-8.6,4.5), (-4.5,-9.2,-1)], .5, 'cuivre', 1.2, 6)
    # ---- foyer, face à l'ajour droit : caisson, grille Ø 12, braises
    boite('Foyer', (13.6, 0, 6.5), (9.0, 15.6, 15), 'fonte', .8, sans='+x')
    boite('Fond_foyer', (15.0, 0, 6.5), (1, 12, 12), 'trou', .2)
    tour('Cadre_foyer', [(6.0,0), (7.6,0), (7.6,1.0), (6.9,1.4), (6.0,1.4)], repere((18.0,0,7), UX), 'fonte', 28)
    couronne_vis(repere((19.0,0,7), UX), 7.0, 8, .42, 0, 'bronze')
    lit = []
    for i in range(24):
        y = rg.uniform(-5.2, 5.2); z = rg.uniform(1.2, 5.2+1.8*(1-abs(y)/5.2))
        r = rg.uniform(.8, 1.5); tour('Braise', [(0,-r), (r,0), (0,r)], repere((rg.uniform(15.8,17.4), y, z), rg.normal(size=3)), 'braise' if i % 4 else 'charbon', 5)
    lueur = tour('Lit', [(5.9,0), (0,.1)], repere((15.62,0,7), UX), 'braise', 20); lueur['intensite'] = .35
    for y in np.linspace(-4.4, 4.4, 6):
        h = math.sqrt(36-y*y)-.1; barre('Barreau', (18.3, y, 7-h), (18.3, y, 7+h), .34, 'fer_noir', n=5)
    barre('Sommier', (18.3,-6,5.6), (18.3,6,5.6), .45, 'fer_noir', n=5)
    for y in (-6.6, 6.6): barre('Charniere', (19.0,y*.55,14.9), (19.0,y*.55+1.6,14.9), .6, 'acier', n=8)
    # carneau : la fumée monte dans l'arbre creux, à droite et à gauche
    tube([(12, 3, 13.5), (14, 3, 20), (25, 1.5, 23), (27, 0, 28)], 1.9, 'fer_noir', 3.0, 10)
    tube([(-6, 5, 19.5), (-10, 6.5, 22), (-17.5, 6.5, 22.5), (-20, 2, 28)], 1.6, 'fer_noir', 2.5, 8)
    for p, d in (((19,2.3,21.4), (11,-1.5,3)), ((-13.5,6.5,22.2), (-1,0,0))): bride(p, d, 1.9 if p[0] > 0 else 1.6, 'fonte', 6)
    # ---- soute à braise (4 kg) derrière le chaudron
    boite('Soute', (6, 14.2, 7), (17, 7, 11), 'tole', .5, sans='+z')
    boite('Soute_bord', (6, 10.9, 12.6), (18, .9, 1.0), 'fer_noir', .25); boite('Soute_bord', (6, 17.6, 12.6), (18, .9, 1.0), 'fer_noir', .25)
    for i in range(24):
        r = rg.uniform(1.3, 2.2); tour('Braisette', [(0,-r), (r*1.1,rg.uniform(-.2,.3)*r), (0,r*.9)], repere((rg.uniform(-1.2,13.2), rg.uniform(12,16.4), rg.uniform(10.4,13.2)), rg.normal(size=3)), 'charbon', 5)
    boite('Soute_fond', (6,14.2,10), (16,6,1), 'charbon', .2)
    for x in (-1.6, 13.6): rivets([V((x, 17.72, z)) for z in np.linspace(2.6, 11, 5)], [UY]*5, .45, 'bronze')
    tube([(1,11,18), (1,14,13)], .8, 'fer_noir', 0, 6); tube([(12,11,13), (20,2,13)], .7, 'fer_noir', 0, 6)
    texte('SOUTE 4 KG', base3((6, 17.75, 6), -UX, UY), 1.7, 'peinture_creme')

# ============================================================ MOTEUR ET PIGNON (pendus au collet droit, à l'air)
ex = V((0, .5, -.87)).normalized()
loc = FR.to_3x3().inverted()@ex; ang = math.atan2(loc.y, loc.x)
B, ph = engrener(FR, .2, 96, 12, ang)
PC = B.translation.copy()
PG = roue('Pignon_12', .2, 12, 1.7, B@Matrix.Rotation(ph, 4, 'Z'), 'acier_poli', W_P, parent=AXE, trou=.55)
XM = 31.6
AP = repere((XM, PC.y, PC.z), UX)
disq = tour('Plateau_manivelle', [(0,-.55), (2.05,-.55), (2.2,-.3), (2.2,.3), (2.05,.55), (0,.55)], AP, 'bronze', 20)
MAN = rotor(disq, W_P, parent=AXE)
pin = V((XM, PC.y+1.7, PC.z))
with pris(MAN):
    barre('Maneton', pin, pin+V((1.8,0,0)), .55, 'acier_poli', n=8)
    couronne_vis(repere((XM+.6, PC.y, PC.z), UX), 1.0, 3, .25, 0)
    rivets([V((XM+.6, PC.y-1.7, PC.z))], [UX], .9, 'acier', .6)
# coulisse (le maneton glisse dans la lumière horizontale, la tige suit la hauteur exacte)
xc = XM+1.35
cou = plaque('Coulisse', [rectangle(6.6, 2.4, 1.1), rectangle(5.0, 1.15, .55)], .7, base3((xc, PC.y, PC.z), UY, UX), 'acier', .15)
tig = barre('Tige_piston', (xc, PC.y, PC.z-1.1), (xc, PC.y, PC.z-11.0), .6, 'acier_poli', n=8)
PIS = piston(tour('Tige_guide', [(0,-.1), (.65,-.1), (.65,.6), (0,.7)], repere((xc, PC.y, PC.z-1.9), UZ), 'laiton', 8), 3.4, abs(W_P), .5, parent=AXE)
attacher([cou, tig], PIS)
with pris(AXE):
    barre('Arbre_pignon', (28.0, PC.y, PC.z), (31.6, PC.y, PC.z), .55, 'acier_poli', n=8)
    tour('Palier_pignon', [(.55,-.55), (1.6,-.5), (1.8,0), (1.6,.5), (.55,.55)], repere((30.45, PC.y, PC.z), UX), 'bronze', 14)
    graisseur((30.45, PC.y+1.6, PC.z), UY, .5)
    barre('Chaise', (30.45, PC.y-1.0, PC.z+.8), (31.6, 3.0, 26.0), .95, 'fer_noir', n=8)
    # cylindre vertical Ø 5,4 et sa boîte à tiroir
    zc = PC.z-13.2
    tour('Cylindre', arrondir([(0,0), (3.1,0), (3.1,.8), (2.6,1.0), (2.6,6.4), (3.1,6.6), (3.1,7.4), (1.0,7.6), (.9,8.6), (.5,8.7)], .15), repere((xc, PC.y, zc), UZ), 'fonte', 18)
    for z in (.4, 7.0): couronne_vis(repere((xc, PC.y, zc+z), UZ if z > 3 else -UZ), 2.6, 6, .28, .4, 'bronze')
    for z in (2.6, 4.6): tour('Cercle_cyl', [(2.55,-.35), (2.95,-.25), (2.95,.25), (2.55,.35)], repere((xc, PC.y, zc+z), UZ), 'laiton', 18)
    boite('Tiroir', (xc, PC.y+3.6, zc+4), (3.0, 2.2, 5.4), 'fonte', .5)
    tube([(31.6, 5.0, 27.0), (30.4, 13.0, 19.0), (30.4, 11.0, zc+1.0), (xc, PC.y+1.5, zc+1.0)], .9, 'fer_noir', 2.5, 6)
    # vapeur : du chaudron par l'arbre creux (fixe), ressortie au collet ; échappement par le même chemin
    tube([(-7, 2.5, 20.5), (6, 3.5, 24), (16, 1.5, 28), (23, .5, 29.5)], .85, 'cuivre', 2.5)
    tube([(32.6, 3.5, 27.5), (34.6, 9.0, 23.0), (34.4, 12.6, 16.0), (xc, PC.y+4.6, zc+4)], .85, 'cuivre', 2.5)
    bride((34.5, 10.8, 19.5), (-.05,.45,-.9), .85, 'laiton', 4)
    tube([(xc, PC.y+4.4, zc+1.4), (31.4, PC.y+6.6, zc+1.4), (31.2, 11.0, 24.0), (31.6, 3.5, 28.0)], .65, 'fer_noir', 2.0)

# ============================================================ MOYEUX EXTÉRIEURS, CHEMINÉES, TÊTE
def toile(p0, d, r, L):
    """pare-flammes : double toile de laiton cerclée"""
    F = repere(p0, d); tour('Toile', [(r*.7,0), (r,.3), (r,L-.3), (r*.7,L)], F, 'mailles', 12)
    for z in (0, L*.5, L): tour('Cercle_toile', [(r*.7,z-.3), (r*1.2,z-.2), (r*1.2,z+.2), (r*.7,z+.3)], F, 'laiton', 12)
    for a in np.arange(6)*math.pi/3: barre('Montant_toile', F@V((r*1.08*math.cos(a), r*1.08*math.sin(a), 0)), F@V((r*1.08*math.cos(a), r*1.08*math.sin(a), L)), .17, 'fer_noir', n=4)
def bout_moyeu(s, xe):
    """collet fixe en bout d'arbre : bride, té, graisseur"""
    F = repere((s*30.3, 0, Z0), UX*s)
    tour('Collet', arrondir([(3.7,0), (6.3,0), (6.3,1.5), (4.6,1.8), (4.6,3.4), (5.2,3.6), (5.2,4.4), (3.7,4.6)], .2), F, 'laiton', 12)
    couronne_vis(F, 5.3, 6, .36, 1.6, 'acier', a0=.5)
    tour('Te', arrondir([(0,-2.9), (2.6,-2.9), (3.1,-2.2), (3.1,2.2), (2.6,2.9), (0,2.9)], .4), repere((s*xe, 0, Z0), UX), 'bronze', 16)
    graisseur((s*xe, -2.9, Z0), -UY, .55)
def cheminee_(pts, haut_dir, nom):
    tube(pts, 2.0, 'fer_noir', 3.0, 12, nom)
with pris(AXE):
    bout_moyeu(-1, 34.6); bout_moyeu(1, 33.8)
    # cheminée gauche, tordue par un choc de péniche, emmanchée
    g0 = V((-34.6, 0, Z0)); g1 = V((-35.4, .2, 44.0)); g2 = V((-38.6, 1.6, 52.4))
    tube([g0, g1, g2], 2.2, 'fer_noir', 4.0, 12)
    bride((-35.0,0,37.5), (-.06,0,1), 2.2, 'fonte', 6)
    dg = (g2-g1).normalized()
    toile(g2, dg, 2.9, 6.4)
    tg = g2+dg*6.4
    tour('Chapeau', [(0,0), (4.6,0), (6.6,.2), (6.6,1.0), (2.4,3.8), (.8,4.3), (.8,5.4), (0,5.5)], repere(tg, dg), 'cuivre', 16)
    # cheminée droite
    d0 = V((33.8, 0, Z0)); d2 = V((33.8, 0, 53.0))
    barre('Cheminee_d', d0, d2, 2.2, 'fer_noir', n=14)
    for z in (37.5, 47.0): bride((33.8,0,z), UZ, 2.2, 'fonte' if z < 40 else 'laiton_mat', 6)
    toile(d2, UZ, 2.9, 6.4)
    tour('Chapeau', [(0,0), (4.6,0), (6.6,.2), (6.6,1.0), (2.4,3.8), (.8,4.3), (.8,5.4), (0,5.5)], repere((33.8,0,59.4), UZ), 'cuivre', 16)
    for s_, x, zt, y in ((-1, -38.3, 51.8, 1.5), (1, 33.8, 52.6, 0)):
        tube([(s_*31.5, -4.6, 33), (x, y-2.4, zt-1.0)], .3, 'acier', 0, 5)   # hauban
    # anneau de gaffe, sur la patte arrière du collet gauche
    tube([(-31.8, 3.5, 33.5), (-32.4, 8.0, 36.8)], .9, 'fer_noir', 0, 8)
    AN = V((-32.6, 9.8, 38.2)); u_ = V((0,.78,.62)); v_ = V((0,-.62,.78))
    tuyau('Anneau_gaffe', [AN+u_*2.6*math.cos(a)+v_*2.6*math.sin(a) for a in np.linspace(0, 2*math.pi, 21)], .62, 'acier_poli', lisse=False, n=8, bouts=False)

# ---------------- tête de moyeu Ø 9 : boîte de laiton, lentille à volet, sélénium, sifflet
TX = 39.6; T = V((TX, -.6, Z0))
def AV(z): return V((TX, z, Z0))
FT = repere(T, -UY)      # local Z = vers l'avant
K_T = 1.3; P_T = V((36.5, -.6, Z0))
def agr(p): return P_T+(V(p)-P_T)*K_T+V((1.8, -3.0, 0))
avant_tete = set(bpy.data.objects); hors_tete = []
with pris(AXE):
    hors_tete.append(barre('Col_tete', (34, 0, Z0), (38.6, 0, Z0), 3.2, 'bronze', n=14))
    tour('Boite_tete', arrondir([(0,-4.6), (2.6,-4.4), (4.0,-3.4), (4.5,-2.0), (4.5,3.0), (5.0,3.2), (5.0,4.4), (4.4,4.8), (3.5,4.8), (3.2,4.0)], .25), FT, 'laiton', 32)
    for z in (-1.9, 1.4): tour('Cerclage', [(4.45,z-.45), (4.8,z-.3), (4.8,z+.3), (4.45,z+.45)], FT, 'laiton_mat', 32)
    couronne_vis(FT, 4.7, 10, .24, 4.6, 'acier', a0=.2)
    rivets([FT@V((4.5*math.cos(a), 4.5*math.sin(a), -.2)) for a in np.linspace(0, 6.28, 24)], [FT.to_3x3()@V((math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 6.28, 24)], .28, 'bronze')
    # fond sensible : sélénium 7 x 7 sous la lentille
    tour('Retine', [(4.1,4.05), (0,4.05)], FT, 'trou', 28)
    pts = [FT@V((.66*i, .66*j, 4.1)) for i in range(-3, 4) for j in range(-3, 4)]
    rivets(pts, [-UY]*49, .3, 'email_blanc', .5)
    tour('Iris', [(3.55,4.2), (2.75,4.55), (2.55,4.35), (3.5,4.0)], FT, 'fer_noir', 28)
    tour('Lentille', [(3.52,4.5), (2.8,5.3), (1.9,5.75), (0,6.0)], FT, 'verre', 28)
    tour('Jonc_lent', [(3.2,4.4), (3.55,4.5), (3.55,5.25), (3.2,5.35)], FT, 'laiton', 28)
    tour('Blanc_oeil', [(3.5,5.3), (4.5,4.9), (4.55,4.7)], FT, 'email_blanc', 28)
    # casquette contre les éclaboussures
    for i, a in enumerate(np.linspace(.62, 2.52, 9)):
        pass
    Vv = []; Ff = []
    for a in np.linspace(.55, 2.6, 12):
        c, s_ = math.cos(a), math.sin(a); l = 7.6+1.4*math.sin((a-.55)/2.05*math.pi)
        Vv += [FT@V((5.0*c, 5.0*s_, 3.4)), FT@V((5.7*c, 5.7*s_, l)), FT@V((6.05*c, 6.05*s_, l)), FT@V((5.35*c, 5.35*s_, 3.4))]
    for i in range(11):
        k = 4*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]
    Ff += [[3,2,1,0], [44,45,46,47]]
    o = maillage('Casquette', Vv, Ff, 'peinture_verte', lisse=40.)
    tuyau('Bord_casquette', [FT@V((5.9*math.cos(a), 5.9*math.sin(a), 7.6+1.4*math.sin((a-.55)/2.05*math.pi))) for a in np.linspace(.55, 2.6, 16)], .32, 'laiton', lisse=False, n=6)
    # petit moteur du volet et son câble
    boite('Moteur_volet', (TX+4.9, .2, Z0-1.2), (2.4, 4.2, 3.0), 'fer_noir', .7)
    tour('Poulie', [(0,-.4), (1.1,-.4), (.8,0), (1.1,.4), (0,.4)], repere((TX+5.6,-2.4,Z0-1.2), UY), 'bronze', 10)
    tube([(TX+6.6,-2.4,Z0-1.2), (TX+6.9,-4.9,Z0+1.0), (TX+5.0,-6.1,Z0+3.3)], .2, 'acier', 0, 5)
    # courant : pile sèche de sélénium -> câble gainé vers le fût
    hors_tete.append(flexible([(40.8, -.6, 27.4), (36.0, 7.0, Z0-5), (31.5, 3.0, Z0-2)], .55, 'fer_noir', colliers=False))
    plaque_id((TX, -.2, Z0-4.75), (0,0,-1), [('FILT 0231', 1.2), ('À LA FONDERIE', .7)], 7.6, 3.2, haut=UY)

# volet : paupière de tôle, ouverte relevée vers l'extérieur
PV = V((TX+4.3, -6.55, Z0+3.3))
VOLET = pivot('volet', agr(PV), AXE)
def volet_pts():
    c = V((TX, -6.9, Z0)); 
    return c
with pris(VOLET):
    c0 = V((TX, -6.95, Z0)); d = c0-V((PV.x, c0.y, PV.z)); th = math.radians(108)
    cv = V((PV.x, c0.y, PV.z))+V((d.x*math.cos(th)+d.z*math.sin(th), 0, -d.x*math.sin(th)+d.z*math.cos(th)))
    Fv = base3(cv, UX, -UY)
    plaque('Volet', [cercle(0, 0, 4.5, 24)], .4, Fv, 'laiton_mat', .12)
    tuyau('Volet_nerf', [Fv@V((2.6*math.cos(a), 2.6*math.sin(a), .25)) for a in np.linspace(.3, 2.84, 10)], .22, 'laiton', lisse=False, n=5)
    barre('Volet_bras', cv, V((PV.x, cv.y, PV.z)), .45, 'acier', n=6)
    for a in (-.5, .9, 2.4, 4.2): rivets([Fv@V((1.6*math.cos(a), 1.6*math.sin(a), .2))], [-UY], .3, 'acier')
with pris(AXE):
    barre('Axe_volet', (PV.x, -4.8, PV.z), (PV.x, -7.5, PV.z), .45, 'acier_poli', n=8)

# sifflet Ø 8 mm (grossi en cuivre : tube, lumière, languette) et son levier
with pris(AXE):
    FS = repere((TX-.6, .4, Z0+4.2), (-.18, -.12, 1))
    tour('Sifflet', [(1.5,0), (1.5,.9), (.8,1.2), (.8,2.6), (1.25,2.9), (1.25,4.1), (.55,4.25), (.55,4.9), (1.25,5.1), (1.25,7.4), (.9,7.8), (0,7.9)], FS, 'cuivre', 14)
    tour('Lumiere', [(1.27,5.3), (1.27,5.9)], FS, 'trou', 14)
    tour('Ecrou_siff', [(1.75,0), (1.75,.8), (1.0,.85)], FS, 'laiton', 6)
    hors_tete.append(tube([agr((TX-1.8, 2.2, Z0+3.6)), (36, 4.2, Z0+7.5), (31, 4.5, Z0+5)], .45, 'cuivre', 1.5, 6))
SIF = pivot('levier_sifflet', agr(FS@V((0, 0, 2.0))+V((.7,0,0))), AXE)
with pris(SIF):
    a = FS@V((0,0,2.0))+V((.7,0,0))
    barre('Levier_siff', a, a+V((4.4, -.3, 1.0)), .38, 'acier', n=6)
    tour('Pommeau', [(0,-.8), (.8,-.4), (.8,.4), (0,.8)], repere(a+V((4.7,-.3,1.05)), UX), 'peinture_rouge', 8)

# la tête est agrandie d'un bloc (l'œil doit se lire depuis le quai)
bpy.context.view_layer.update()
S_T = Matrix.Translation(agr((0, 0, 0)))@Matrix.Scale(K_T, 4)
for o in set(bpy.data.objects)-avant_tete:
    if o.type in ('MESH', 'CURVE') and o not in hors_tete:
        o.data.transform(o.matrix_world.inverted()@S_T@o.matrix_world)

# ============================================================ RACLOIR, GOULOTTE, CLOCHETTE (sur l'axe fixe)
AR = math.radians(36)
PC0 = pol(0, AR, 45.25)
dr = pol(0, AR, 1)-C; tg = V((0, -math.sin(AR), math.cos(AR)))   # radial, sens du tambour
pout = (dr*1.0-tg*.28).normalized()
H = pol(0, AR, 48.6)-tg*.6    # charnière de la lame
with pris(AXE):
    for s in (1,-1):
        x = s*30.9
        bras_ = [V((x, 3.5, Z0+2.5)), V((x, 17, Z0+17)), V((x, H.y+3.6, H.z-2.2)), V((x, H.y, H.z))]
        tuyau('Bras_racloir', coudes(bras_, 6), 1.15, 'fer_noir', lisse=False, n=8)
        tour('Oeil_bras', [(1.0,-1.2), (2.0,-1.0), (2.0,1.0), (1.0,1.2)], repere((x, H.y, H.z), UX), 'bronze', 12)
        boite('Patte_bras', (x, 3.4, Z0+2.6), (2.2, 4.0, 4.0), 'fer_noir', .5)
        vis((x+s*1.15, 3.4, Z0+2.6), UX*s, .7, 'bronze')
        # équerre haute pour le ressort
        tube([(x, 17, Z0+17), (x, 24, Z0+36), (s*29.6, H.y-6, H.z+7)], .7, 'fer_noir', 3.0, 6)
    barre('Axe_lame', (-32.3, H.y, H.z), (33.3, H.y, H.z), .9, 'acier', n=10)
    # entretoise arrière : la goulotte repose dessus
    G0 = pol(0, AR, 49.6)-tg*3.0
    def gz(x): return -1.6*(x+29)/58.
    pts = [V((x, G0.y, G0.z+gz(x))) for x in (-28.6, -10, 10, 28.6)]
    balayage('Goulotte', pts, [(-2.6,1.6), (-2.2,1.9), (-1.7,-.6), (0,-1.2), (1.7,-.6), (2.2,1.9), (2.6,1.6), (2.0,-1.2), (0,-1.9), (-2.0,-1.2)], 'laiton', haut=UZ)
    for x, q in ((-28.6, gz(-28.6)), (28.6, gz(28.6))):
        boite('Joue_goulotte', (x, G0.y, G0.z+q-.1), (.8, 5.0, 3.6), 'laiton_mat', .25)
        s = 1 if x > 0 else -1
        tube([(s*30.9, H.y, H.z), (s*29.0, G0.y, G0.z+q-.6)], .7, 'fer_noir', 0, 6)
    barre('Huile_goulotte', (-27.5, G0.y, G0.z+gz(-27.5)-.75), (27.5, G0.y, G0.z+gz(27.5)-.75), .7, 'verre_ambre', n=8)
    # descente vers l'arbre creux : bec, vanne, conduite jusqu'au collet droit
    bec = V((28.0, G0.y+.5, G0.z+gz(28)-1.6))
    dp = [bec, bec+V((3.6, .5, -2.5)), V((35.6, G0.y-4, G0.z-9)), V((36.0, 15, Z0+13)), V((34.6, 4.0, Z0+3.0)), V((33.8, 2.0, Z0+1.5))]
    tuyau('Descente', coudes(dp, 4), 1.15, 'cuivre', lisse=False, n=10)
    bride(tuple(dp[2].lerp(dp[3], .5)), tuple(dp[3]-dp[2]), 1.15, 'bronze', 6)
    robinet((36.0, 15, Z0+13), (0,-.75,-.65), UX, .9)
    # vidange en bout : bec sous le collet droit
    tube([(33.8, 0, Z0-2.6), (33.8, 0, Z0-6), (33.8, -3.5, Z0-7.5)], .8, 'cuivre', 1.5, 8)
    robinet((33.8, 0, Z0-5.0), UZ, UX, .6)

# lame de bronze sur sa charnière : elle saute à chaque nervure (16 × 11 tr/min = 2,9 coups par seconde)
axl = tour('Fourreau', [(1.5,-27.6), (1.55,27.6)], repere(H, UX), 'bronze', 12)
LAME = oscillant(axl, .022, 16*W_T, 0., parent=AXE)
av_ = set(bpy.data.objects)
def lame_pt(t, x, e=0.): return V((x, 0, 0))+H.lerp(PC0, t)+dr*e
u = (PC0-H).normalized(); n_ = UX.cross(u); n_ = n_ if n_.dot(dr) > 0 else -n_
L = (PC0-H).length
Ml = base3((H+PC0)/2, UX, n_)
boite('Lame', (0, 0, 0), (55.0, L, .45), 'bronze', .12, Ml)
boite('Fil_lame', (0, 0, 0), (55.0, .7, .5), 'acier_poli', .1, base3(PC0-u*.3+n_*.05, UX, n_))
boite('Contre_lame', (0, 0, 0), (55.6, L*.42, .7), 'fer_noir', .2, base3(H.lerp(PC0, .25)+n_*.4, UX, n_))
rivets([H.lerp(PC0, .25)+n_*.75+V((x,0,0)) for x in np.linspace(-26, 26, 27)], [n_]*27, .48, 'laiton')
for x in (-22, 22):
    q = H.lerp(PC0, .42)+n_*.7+V((x,0,0))
    boite('Oreille_ressort', (q.x, q.y, q.z), (2.4, 1.6, 1.6), 'fer_noir', .3)
# l'huile raclée : un bourrelet sur le fil et des perles prêtes à tomber
q_ = PC0-u*.2+n_*.55
barre('Bourrelet_huile', q_+V((-26.5,0,0)), q_+V((26.5,0,0)), .5, 'verre_ambre', n=6)
for i, x in enumerate((-23.5, -14, -8.5, 3, 12.5, 24)):
    r = .75+.35*((i*.618) % 1.); tour('Perle', [(0,-r), (r,0), (r*.6,r*.9), (0,r*1.6)], repere(q_+V((x, 0, .25)), UZ), 'verre_ambre', 6)
attacher([o for o in set(bpy.data.objects)-av_ if o.parent is None], LAME)
with pris(AXE):
    for x in (-22, 22):
        q = H.lerp(PC0, .42)+n_*1.2+V((x,0,0)); t_ = q+(n_*1.0+dr*.3).normalized()*7.0
        ressort(q, t_, 1.35, .34, 4, 'acier')
        tube([t_, (x+(7.5 if x > 0 else -7.5), H.y-1.0, H.z+1.0)], .6, 'fer_noir', 0, 6)
        tour('Coupelle', [(0,0), (1.8,0), (1.8,.6), (0,.9)], repere(t_-(t_-q).normalized()*.3, t_-q), 'laiton', 10)
        barre('Bras_coupelle', t_, (x+(7.5 if x > 0 else -7.5), H.y, H.z), .55, 'fer_noir', n=6)
# levier de relevage (chaîne tendue)
LEV = pivot('relevage', (31.9, H.y, H.z), AXE)
with pris(LEV):
    p1 = V((33.0, H.y, H.z)); p2 = V((33.4, H.y-9, H.z+9.5))
    barre('Levier_releve', p1, p2, .65, 'acier', n=8); tour('Poignee', [(.6,0), (1.2,.5), (1.2,3.0), (.6,3.6), (0,3.7)], repere(p2, p2-p1), 'peinture_rouge', 10)
    tour('Came', [(0,-.6), (2.0,-.6), (2.0,.6), (0,.6)], repere(p1, UX), 'fer_noir', 12)

# clochette des huit litres, sous le bras gauche en col de cygne
CL = V((-33.4, 19.0, Z0+22.0))
with pris(AXE):
    tube([(-30.9, 14, Z0+14), (-33.4, 14, Z0+22), (-33.4, 19, Z0+24.5), (CL.x, CL.y, CL.z+.5)], .5, 'acier', 2.0, 6)
CLO = pivot('clochette', CL, AXE)
with pris(CLO):
    tour('Cloche', [(3.0,-6.2), (2.55,-5.8), (2.1,-4.2), (1.85,-2.2), (1.2,-1.0), (0,-.7)], repere(CL, UZ), 'laiton', 20)
    tour('Cloche_int', [(0,-1.4), (1.5,-2.4), (1.95,-4.6), (2.7,-6.1), (3.0,-6.2)], repere(CL, UZ), 'bronze', 20)
    barre('Belliere', CL, CL-UZ*.9, .45, 'acier', n=6); barre('Battant', CL-UZ*1.4, CL-UZ*6.3, .22, 'acier', n=5)
    tour('Boule', [(0,-.7), (.7,0), (0,.7)], repere(CL-UZ*6.6, UZ), 'acier', 8)
# fanion de banc : tôle émaillée numérotée
with pris(AXE):
    pf = V((-33.0, 4.0, Z0+5.0))
    tube([pf, (-34.0, 14.5, Z0+9.5)], .5, 'fer_noir', 0, 6)
    Mf = base3((-34.1, 15.5, Z0+9.8), -UY, -UX)
    plaque('Jeton_banc', [cercle(0,0,3.3,20), cercle(2.3,0,.4,8)], .35, Mf, 'email_blanc', .1)
    texte('31', Mf@Matrix.Translation((-.4,0,.2)), 2.6, 'encre_rouge')

# couvre-feu : volet de fonte relevé au-dessus du foyer, rabattu en cas de peur
CVP = V((19.3, 0, 15.2))
COUV = pivot('couvre_feu', CVP, AXE)
with pris(COUV):
    # construit relevé (ouvert), à 110°
    th = math.radians(112)
    def rot(p): d = p-CVP; return CVP+V((d.x*math.cos(th)-d.z*math.sin(th), d.y, d.x*math.sin(th)+d.z*math.cos(th)))
    c0 = V((19.6, 0, 7.6)); cv = rot(c0); n2 = rot(c0+UX)-cv
    Fc = base3(cv, UY, n2)
    plaque('Couvre_feu', [cercle(0,0,7.4,28)], .5, Fc, 'tole_rouillee', .15)
    for s in (1,-1): barre('Bras_couvre', rot(V((19.6, s*3.6, 14.0))), V((CVP.x, s*3.6, CVP.z)), .5, 'fer_noir', n=6)
    rivets([Fc@V((6.4*math.cos(a), 6.4*math.sin(a), .3)) for a in np.arange(10)*.628], [n2]*10, .45, 'fer_noir')
    barre('Axe_couvre', (CVP.x, -4.4, CVP.z), (CVP.x, 4.4, CVP.z), .42, 'acier', n=8)

# perle d'huile : glisse dans la goulotte (travail)
PERLE = pivot('perle', (-24, G0.y, G0.z+gz(-24)-.6), AXE)
with pris(PERLE):
    tour('Perle', [(0,-.75), (.6,-.5), (.8,0), (.5,.55), (0,.9)], repere((-24, G0.y, G0.z+gz(-24)-.6), UZ), 'verre_ambre', 8)

# ============================================================ lampes, émetteurs, ancres
lampe((20.5, 0, 6.5), 9., (1., .42, .12), 3.0, parent=AXE, groupe='signal')
lampe(tuple(agr((TX, -8.5, Z0-2))), 8., (1., .7, .35), 1.6, parent=AXE, groupe='signal')
vapeur((17.0, 0, 6), (1,0,.4), .4, .06, .25, 'braises', parent=AXE)
vapeur(tg_ := (V((-38.6,1.6,52.4))+(V((-38.6,1.6,52.4))-V((-35.4,.2,44))).normalized()*10.5), (-.15,.1,1), .6, .07, .5, 'fumee', rythme=1.47, parent=AXE)
vapeur((33.8, 0, 65.0), (0,0,1), .6, .07, .5, 'fumee', rythme=1.47, parent=AXE)
vapeur((4.5,-10.0,22.6), (0,-.5,1), .2, .04, .5, 'vapeur', rythme=.25, parent=AXE)
vapeur(tuple(agr(FS@V((0,-1.4,5.6)))), (0,-.6,1), .25, .04, 1.0, 'vapeur', rythme=.6, parent=AXE)
vapeur((28.0, G0.y+.5, G0.z-4), (0,0,-1), .3, .015, .4, 'goutte', rythme=1.0, parent=AXE)
vapeur((33.8, -3.8, Z0-8.0), (0,0,-1), .15, .012, .3, 'goutte', rythme=.3, parent=AXE)
ancre('regard', tuple(agr((TX, -6.9, Z0))), (0,-1,0), parent=AXE)
ancre('interaction', tuple(AN), (0,.78,.62), parent=AXE, action='gaffer')
ancre('interaction', (20.0, 0, 9), (1,0,0), parent=AXE, action='rallumer')
ancre('prise_vapeur', (-12, -7.5, 18), (-.3,-1,0), parent=AXE)

# ============================================================ cycles
def pose_marche(t):
    placer(FLOT, dz=.55*onde(t, 8), ry=1.1*onde(t, 2, .1))
    tourner(AXE, x=-9.5-2.0*onde(t, 2)-.6*onde(t, 8, .25))
    tourner(CLO, x=5*onde(t, 8, .2), y=4*onde(t, 6))
    tourner(VOLET, y=0)
def pose_travail(t):
    k = lisse_(min(1, max(0, min(t/.3, (1-t)/.18))))     # monte à 24°, tient, relâche
    placer(FLOT, dz=-1.6*k+.7*onde(t, 9), ry=2.2*k*onde(t, 3))
    tourner(AXE, x=-4-20*k-1.1*onde(t, 6)*k)
    d = max(0, min(1, (t-.55)/.25)); ring = onde((t-.55)*14) * max(0, 1-(t-.55)/.3) if t > .55 else 0.
    tourner(CLO, x=30*ring, y=8*ring)
    u = min(1., t/.62); placer(PERLE, dx=52*lisse_(u)*(1 if t < .9 else 0), dz=-1.45*lisse_(u)*(1 if t < .9 else 0)-(3.5*max(0, min(1, (t-.62)/.2)) if t < .9 else 0))
    tourner(VOLET, y=0)
def pose_repos(t):
    placer(FLOT, dz=.8*onde(t), ry=1.8*onde(t, 1, .25), rz=4*onde(t, 1, .1))
    tourner(AXE, x=-2.5-2.5*onde(t, 1, .4)-.8*onde(t, 3))
    b = max(0, 1-abs(t-.62)/.06)
    tourner(VOLET, y=-108*b)
    tourner(CLO, x=3*onde(t, 2)); tourner(LEV, x=0)
def pose_parle(t):
    syl = max(0, onde(t, 3))**.5 if t < .9 else 0.
    placer(FLOT, dz=.7*syl+.3*onde(t), ry=1.5*onde(t, 2))
    tourner(AXE, x=-5+5*syl, y=0, z=5*onde(t))
    tourner(SIF, y=-22*syl)
    tourner(VOLET, y=-108*max(0, onde(t, 4, .3))**3)
def pose_peur(t):
    k = lisse_(min(1, t/.18)) if t < .82 else lisse_((1-t)/.18); tr = onde(t, 11)*k
    placer(FLOT, dz=-21*k+.6*tr, ry=1.6*tr)
    tourner(AXE, x=-3+4*k+1.2*tr)
    tourner(VOLET, y=-108*k); tourner(COUV, y=112*k)
    tourner(LEV, x=8*tr); tourner(CLO, x=9*tr)
def pose_froid(t):
    placer(FLOT, dz=-7+.35*onde(t), ry=9+.6*onde(t, 1, .2), rx=3)
    tourner(AXE, x=-6+.5*onde(t))
    tourner(VOLET, y=-72-3*onde(t)); tourner(COUV, y=112)
    tourner(CLO, x=1.0*onde(t))
cycle('marche', 60/11., pose_marche, avance=.2*60/11.)
cycle('travail', 6.0, pose_travail)
cycle('repos', 5.0, pose_repos)
cycle('parle', 2.4, pose_parle)
cycle('peur', 3.6, pose_peur)
cycle('froid', 7.0, pose_froid)
exporter(dict(titre='Filtreur', nom_propre='Petit-Cercle', resume='Tambour de laiton qui dégraisse le canal en roulant', fiche='docs/bestiaire/nageurs/filtreurs.md', code='BES-NAG-FILT'), au_sol=False, taille=(0, 0, 90), tolerer=('Graduation',))
