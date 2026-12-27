# Lanterne murale : applique à filament de brai sous abat-jour émaillé et cage (ENE-ELEC-ECL-04).
# Organes : platine ajourée à quatre scellements, bras à crosse (panier du changeur), jambe carrée torsadée, tête sur rotule (le vent la balance), cage à écrou dessous.
# Chemin du courant : traversées de porcelaine dans le mur -> coupe-circuit (un pôle) -> isolateurs sur le bras -> boucle de goutte -> presse-étoupes de la coiffe -> douille.
# Repère : dos en y = 0, la façade est derrière ; z = 0 au bout du culot de cage.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('lanterne_murale', 'objet')

TY = -35.0                                   # axe vertical de la tête
C = lambda z=0.0: V3((0, TY, z))
AXE = repere((0, TY, 0), UZ)

def suie(o, s, h=0.0):
    o['suie'] = s; o['huile'] = h; return o
def anneau(nom, centre, R0, r, mat, n=20, m=4, axe=UZ):
    F = repere(centre, axe)
    return tuyau(nom, [F@V3((R0*math.cos(a), R0*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, n+1)], r, mat, lisse=False, n=m, bouts=False)

def v(p, n, r=.45, mat='acier', tete='carree'):   # visserie K-M05 en facettes comptées : tête carrée ou fendue
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if tete == 'carree': tour('Vis', [(r*1.25,-r*.3), (r*1.25,r*.85), (0,r*1.1)], F, mat, 4)
    else:
        tour('Vis', [(r*1.2,-r*.3), (r*1.12,r*.76), (0,r*.8)], F, mat, 5)
        maillage('Fente', [(-r,-r*.16,r*.74), (0,-r*.16,r*.85), (r,-r*.16,r*.74), (r,r*.16,r*.74), (0,r*.16,r*.85), (-r,r*.16,r*.74)], [(0,1,4,5), (1,2,3,4)], 'trou').matrix_world = F

def bloc(nom, c, d, mat):                   # petite pièce à arêtes vives : douze triangles
    return boite(nom, c, d, mat, 0) if False else maillage(nom, [V3(c)+V3((x*d[0], y*d[1], z*d[2]))/2 for x in (-1,1) for y in (-1,1) for z in (-1,1)],
        [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30)
def rond(nom, a, b, R0, mat, n=6):           # goujon court, bouts plats
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (R0,0), (R0,L), (0,L)], repere(a, b-a), mat, n)

# ================= 1. PLATINE DE FONTE au mur
def mur(y):                                  # repère d'une tôle dans le plan XZ à la profondeur y
    return base3((0, y, 0), UX, -UY)
contour = [(-5.6,6), (5.6,6), (7.5,8), (7.5,23), (5.8,25), (5.8,31), (7.5,33), (7.5,54.5), (5,57), (-5,57), (-7.5,54.5), (-7.5,33), (-5.8,31), (-5.8,25), (-7.5,23), (-7.5,8)]
def lumiere(x, z0, z1, a=.75):              # ajour oblong : moins de fonte à porter, et la pluie s'en va
    return [(x-a,z0+a), (x,z0), (x+a,z0+a), (x+a,z1-a), (x,z1), (x-a,z1-a)]
suie(plaque('Platine', [contour, lumiere(-5.0,40.5,51.5), lumiere(5.0,40.5,51.5)], 1.2, mur(-0.6), 'fer_noir', .2), .4)
suie(balayage('Nervure', [(x*.86, -1.15, 31.5+(z-31.5)*.95) for x, z in contour], [(-.55,-.1), (0,.42), (.55,-.1)], 'fonte', haut=-UY, ferme=True), .6)
# quatre vis de scellement : trois d'origine, fendues ; la quatrième remplacée par ce qu'on avait (laiton, tête carrée)
for x, z in ((-5.7,54.0), (5.7,54.0), (-5.6,8.8)):
    v((x, -1.15, z), -UY, .72, 'acier', 'fendue')
v((5.6, -1.15, 8.8), -UY, .72, 'laiton', 'carree')
tour('Rondelle_greffe', [(1.45, 0), (1.45, .28), (0, .3)], repere((5.6,-1.05,8.8), -UY), 'cuivre', 6)
# coulures de rouille sous les têtes de vis
for x, z, L, w in ((-5.7,53.2,5.5,.55), (5.9,53.2,3.0,.4), (-5.5,8.1,1.8,.5)):
    maillage('Coulure', [(x-w/2,-1.215,z), (x+w/2,-1.215,z), (x+w*.12,-1.185,z-L), (x-w*.1,-1.185,z-L*.8)], [(0,3,2,1)], 'tole_rouillee')
# plaque d'émail du district : numéro de lampe et tension (texte dessiné par le jeu)
suie(tour('Email_lampe', [(6.7,0), (6.7,.3), (6.4,.5), (0,.5)], repere((0,-1.15,16), -UY), 'peinture_creme', 16), .8)
suie(anneau('Cerclage_email', (0,-1.35,16), 6.85, .42, 'tole_rouillee', 16, 3, -UY), .7)
panneau('prop_lampe', (0,-1.72,16), (0,-1,0), 12.6)
for x in (-5.4, 5.4): v((x, -1.6, 16), -UY, .34, 'acier', 'fendue')
maillage('Eclat_email', [(2.6,-1.67,10.6), (4.4,-1.67,11.2), (5.3,-1.67,12.9), (3.9,-1.63,12.2), (3.3,-1.67,11.5)], [(0,1,2,3,4)], 'fonte')
# compte des ampoules rendues, rayé à la pointe par celui qui les change : sept
def trait(x0, z0, x1, z1, w=.2):
    d = V3((x1-x0, 0, z1-z0)).normalized(); e = V3((d.z, 0, -d.x))*w/2; A, B = V3((x0,-1.19,z0)), V3((x1,-1.23,z1))
    maillage('Coche', [A-e, B-e*.4, B+e*.4, A+e], [(0,1,2,3)], 'acier_poli')
for i in range(4): trait(-6.6+i*.55, 36.4+.15*(i % 2), -6.5+i*.55, 38.6-.1*i)
trait(-7.0, 36.7, -4.5, 38.2)
for i in range(2): trait(-6.5+i*.6, 33.6, -6.4+i*.6, 35.6)

# ================= 2. BRAS de fer forgé, jambe de force, fourche
sec = lambda a, b: [(-a, -b+.3), (-a+.3, -b), (a-.3, -b), (a, -b+.3), (a, b-.3), (a-.3, b), (-a+.3, b), (-a, b-.3)]
suie(boite('Douille_bras', (0,-2.0,48), (8.2, 1.8, 7.0), 'fonte', .35), .6)
suie(bloc('Collet', (0,-3.6,48), (4.0, 1.8, 3.9), 'fonte'), .5)
for x in (-3.0, 3.0):
    for z in (45.8, 50.2): v((x, -2.9, z), -UY, .46, 'acier', 'carree')
suie(balayage('Bras', [(0,-3.5,48), (0,-31,48), (0,-37.6,48)], sec(1.15, 1.35), 'fer_noir'), .5)
# jambe de force : carré torsadé à chaud (raide au flambage), deux boulons
P0, P1 = V3((0,-1.4,25.5)), V3((0,-23.5,47.2))
d_ = (P1-P0).normalized(); w_ = d_.cross(UX); Vj = []; L_ = (P1-P0).length
ts = [0, .14] + list(np.linspace(.2, .8, 17)) + [.86, 1]
for t in ts:
    th = math.radians(450)*min(1, max(0, (t-.2)/.6))
    for k in range(4):
        a = th+math.pi/4+k*math.pi/2; Vj.append(P0+d_*(L_*t)+(UX*math.cos(a)+w_*math.sin(a))*1.15)
suie(maillage('Jambe', Vj, [(i*4+k, i*4+(k+1)%4, i*4+4+(k+1)%4, i*4+4+k) for i in range(len(ts)-1) for k in range(4)], 'fer_noir', lisse=30), .3)
suie(bloc('Patte_jambe', (0,-1.7,25.2), (4.6, 1.2, 4.2), 'fonte'), .6)
for x in (-1.5, 1.5): v((x,-2.3,24.5), -UY, .42, 'acier', 'fendue')
for x in (-1, 1):
    bloc('Joue_jambe', (x*1.35,-23.0,47.2), (.5, 3.6, 3.0), 'fer_noir')
    v((x*1.58,-23.0,47.2), (x,0,0), .55, 'acier', 'carree')
# crosse forgée au bout du bras : le changeur y pend son panier d'ampoules ; la peinture y est usée jusqu'au fer
tuyau('Crosse', [(0,-37.0,48), (0,-39.4,48.2), (0,-40.9,49.5), (0,-40.9,51.3), (0,-39.8,52.3), (0,-38.5,51.9), (0,-38.3,50.8)], .62, 'fer_noir', lisse=False, n=5, rayons=[1.3,1.15,1,1,.95,.85,.7])
tuyau('Crosse_usee', [(0,-40.55,49.15), (0,-40.9,49.5), (0,-40.9,50.6)], .68, 'acier_poli', lisse=False, n=5, bouts=False)
ancre('accroche', (0,-39.8,49.2), (0,0,1), pour='panier_ampoules')
# fourche au bout du bras, axe de rotule goupillé
boite('Tete_fourche', (0,TY,47.5), (3.4, 3.4, 2.2), 'fer_noir', .45)
for x in (-1.2, 1.2): suie(boite('Joue_fourche', (x,TY,45.6), (.7, 2.6, 3.2), 'fer_noir', .3), .3, .5)
rond('Axe_rotule', (-2.4,TY,45.2), (2.4,TY,45.2), .55, 'acier_poli', 6)
v((1.6,TY,45.2), UX, .62, 'acier', 'carree')
tour('Tete_axe', [(.95,0), (.95,.4), (0,.55)], repere((-1.55,TY,45.2), -UX), 'acier', 6)
tuyau('Goupille', [(-2.2,TY,46.1), (-2.25,TY,45.2), (-2.35,TY-.5,44.1)], .17, 'laiton', lisse=False, n=4)
tour('Graisseur', [(.3,-.3), (.3,.3), (.55,.6), (.55,1.1), (0,1.35)], repere((0,TY-.6,48.6), UZ), 'laiton', 6)

# ================= 3. COUPE-CIRCUIT de porcelaine, sur un seul pôle
suie(boite('Coupe_circuit', (0,-2.8,37), (7.0, 3.4, 10.4), 'porcelaine', .6), .5)
bloc('Gorge_fusible', (0,-4.52,37), (2.0, .12, 6.4), 'trou')
for z in (40.6, 33.4):
    bloc('Borne', (0,-4.75,z), (3.4, .55, 1.5), 'laiton'); v((.9 if z > 37 else -.9,-5.0,z), -UY, .42, 'acier', 'fendue')
# le plomb d'origine a fondu : moignons, et un cordon de maillechort tortillé à la place (réparation de fortune)
for a, b in (((0,-4.85,40.0), (.1,-4.95,38.6)), ((0,-4.85,34.0), (-.15,-4.9,35.1))):
    tuyau('Plomb_fondu', [a, b], .2, 'zinc', lisse=False, n=5, rayons=[1, 1.7])
for k in (0, math.pi):
    tuyau('Cordon', [(-1.2+.24*math.cos(k+t*20), -5.1+.24*math.sin(k+t*20), 40.6-t*7.2) for t in np.linspace(0, 1, 13)], .2, 'cuivre' if k else 'acier_poli', lisse=False, n=3)
for z in (40.6, 33.4): tuyau('Brin', [(-1.2,-5.0,z), (-.9,-5.2,z)], .18, 'cuivre', lisse=False, n=5)
bloc('Borne_sortie', (3.75,-2.9,33.6), (.8, 1.6, 1.6), 'laiton')
bloc('Borne_entree', (1.9,-2.9,42.35), (1.6, 1.6, .6), 'laiton')

# ================= 4. TRAVERSÉES, ISOLATEURS, CÂBLE gainé de brai
def cable(pts, r=.5): return suie(tuyau('Cable', lissage(pts, int(len(pts)*1.2)), r*1.08, 'bitume', lisse=False, n=4), .3)
def ligature(p, d, r=.62, mat='cuivre'): tour('Ligature', [(r*.72,-.4), (r,0), (r*.72,.4)], repere(p, d), mat, 4)
for s in (-1, 1):
    x = s*3.1
    # pipe de porcelaine : bec vers le bas, la pluie ne remonte pas
    tour('Embase_pipe', [(1.55,0), (1.55,.6), (.9,1.0)], repere((x,-1.15,55.4), -UY), 'porcelaine', 6)
    suie(tuyau('Pipe', [(x,-1.4,55.4), (x,-2.8,56.7), (x,-4.2,58.0), (x,-5.6,57.6), (x,-6.1,56.0), (x,-6.1,55.0)], .95, 'porcelaine', lisse=False, n=6), .35)
    tour('Bec', [(.6,.05), (1.3,.1), (1.3,.6), (.9,.9)], repere((x,-6.1,54.6), UZ), 'porcelaine', 6)
# traverse et poulies-isolateurs au milieu du bras
boite('Traverse', (0,-16.5,49.7), (10.6, 2.0, .8), 'fer_noir', .2)
bloc('Bride_traverse', (0,-16.5,48), (3.0, 2.4, 3.4), 'fer_noir')
for x in (-1.62, 1.62): v((x,-16.5,48), (1 if x > 0 else -1,0,0), .45, 'acier', 'carree')
for s in (-1, 1):
    x = s*4.2
    rond('Broche', (x,-16.5,49.6), (x,-16.5,55.4), .42, 'acier', 5)
    suie(tour('Isolateur', [(1.7,0), (2.25,.6), (2.0,1.3), (1.15,1.9), (1.15,2.6), (2.0,3.2), (1.8,4.3), (0,4.9)], repere((x,-16.5,50.1), UZ), 'porcelaine', 7), .35 if s > 0 else .65)
    anneau('Attache', (x,-16.5,52.25), 1.5, .5, 'bitume', 8, 3)
    ligature((x+s*.2,-18.3,52.2), (1,0,0), .72)
# pôle gauche : droit du mur à l'isolateur
cable([(-3.1,-6.1,55.2), (-3.4,-6.4,52.2), (-5.2,-9.5,50.6), (-5.8,-14,52.0), (-5.5,-17.2,52.3), (-4.2,-18.4,52.2)])
# pôle droit : par le coupe-circuit
cable([(3.1,-6.1,55.2), (3.0,-6.2,50), (2.2,-5.0,45), (1.9,-3.4,43.4), (1.9,-2.9,42.4)])
cable([(3.9,-2.9,33.6), (5.6,-4.0,33.8), (6.4,-6.5,38), (6.2,-10,47), (5.9,-14,51.6), (5.6,-17.2,52.3), (4.2,-18.4,52.2)])
for p, d in (((1.9,-2.95,42.9), UZ), ((4.4,-3.05,33.6), (1,-.3,0))): ligature(p, d, .66, 'laiton')
# boucles de goutte jusqu'aux presse-étoupes de la coiffe ; la gauche a été épissée après une brûlure
G = {}
for s in (-1, 1):
    pts = [V3((s*4.2,-18.4,52.2)), V3((s*3.6,-19.8,48)), V3((s*3.9,-21.3,40.5)), V3((s*3.7,-23.4,34.9)), V3((s*3.1,-25.8,35.2)), V3((s*2.8,-27.4,37.2)), V3((s*2.7,-29.6,38.6))]
    cable(pts); G[s] = pts
a, b = G[-1][2], G[-1][1]; m = a.lerp(b, .35)
tuyau('Epissure', [a.lerp(b, .08), m, a.lerp(b, .72)], .82, 'toile', lisse=False, n=7, rayons=[.8, 1.05, .8])
for t in (.12, .66): ligature(a.lerp(b, t), b-a, .86)
vapeur(tuple(G[1][3]+V3((0,0,-.5))), (0,0,-1), .15, .012, .1, 'goutte', .25)

# ================= 5. TÊTE suspendue à la rotule : coiffe, abat-jour, douille, ampoule, cage
rot = pivot('rotule', (0,TY,45.2))
with pris(rot):
    boite('Oreille', (0,TY,44.4), (1.6, 2.4, 3.0), 'fonte', .55)
    # coiffe de fonte à huit pans, ouïes de tirage : la chaleur sort là
    F8 = repere((0,TY,0), UZ, math.pi/8)
    suie(tour('Coiffe', [(6.6,33.0), (7.1,33.4), (7.1,34.0), (6.7,34.4), (6.7,39.8), (7.6,40.2), (7.6,40.9), (5.2,42.2), (2.2,42.9), (1.8,43.6), (0,43.7)], F8, 'fonte', 8), .55)
    ap = 6.7*math.cos(math.pi/8)
    for ang in (0, 180, 225, 315):
        a = math.radians(ang); n_ = V3((math.cos(a), math.sin(a), 0)); e = V3((-math.sin(a), math.cos(a), 0))*1.8
        for z in (35.6, 37.1, 38.6):
            q = lambda d, dz, k=1: C(z+dz)+n_*(ap+d)+e*k
            maillage('Ouie', [q(.03,-.35,-.95), q(.03,-.35,.95), q(.03,.4,.95), q(.03,.4,-.95)], [(0,1,2,3)], 'trou')
            maillage('Auvent', [q(-.05,.75,-1), q(-.05,.75,1), q(.75,.2,1), q(.75,.2,-1), q(-.05,.4,-1), q(-.05,.4,1)], [(3,2,1,0), (4,5,2,3), (0,4,3), (1,2,5)], 'fonte')
    # presse-étoupes, à l'arrière de la coiffe
    for s in (-1, 1):
        d = V3((0,1,-.45)).normalized(); e = V3((s*2.7,-29.3,38.55))
        tour('Presse_etoupe', [(1.25,-1.4), (1.25,.3), (1.0,.45), (1.0,.9), (.62,1.05)], repere(e, d), 'laiton', 6)
    # plaque de coiffe : la consigne du souffleur de verre
    bloc('Plaque_id', (0,TY-ap-.06,37.1), (5.9,.16,2.7), 'laiton')
    t = texte('CULOT RENDU', base3((0,TY-ap-.16,37.1), UX, -UY), .68); t.data.resolution_u = 1
    for x in (-2.55, 2.55): v((x,TY-ap-.12,38.0), -UY, .17, 'acier', 'fendue')

    # abat-jour : tôle émaillée verte dehors, blanche dedans, jonc de rive ; un coup de pierre à l'avant gauche
    A0 = -2.25
    def bosse(fort):
        def f(a, k):
            d = np.angle(np.exp(1j*(a-A0))); return -fort[k]*np.exp(-(d/.17)**2)
        return f
    ext_p = [(6.6,33.3), (8.6,33.0), (10.0,31.9), (14.6,29.7), (18.0,26.8), (19.9,23.8)]
    int_p = [(19.6,23.4), (15.6,27.4), (9.8,31.1), (8.4,31.9), (1.9,32.2)]
    suie(tour('Abat_jour', ext_p, AXE, 'peinture_verte', 32, bosse(np.array([0,0,0,.05,.45,1.25]))), .5)
    suie(tour('Reflecteur', int_p, AXE, 'email_blanc', 32, bosse(np.array([1.25,.3,0,0,0]))), .3)
    pts = []
    for a in np.linspace(0, 2*math.pi, 33):
        d = math.atan2(math.sin(a-A0), math.cos(a-A0)); r = 19.82-1.25*math.exp(-(d/.17)**2); pts.append((r*math.cos(a), TY+r*math.sin(a), 23.6))
    suie(tuyau('Jonc', pts, .52, 'fer_noir', lisse=False, n=3, bouts=False), .35)
    # halo bruni au-dessus de la douille, dessus et dessous
    suie(tour('Halo_dessus', [(6.8,33.42), (8.65,33.1), (10.0,32.02)], AXE, 'tole_rouillee', 32), .9)
    suie(tour('Halo_dessous', [(9.8,31.03), (8.4,31.83), (2.0,32.15)], AXE, 'tole_rouillee', 12), .8)
    # éclats d'émail sur la bosse : le fer à nu rouille
    from mathutils.bvhtree import BVHTree
    ab = bpy.data.objects['Abat_jour']; bpy.context.view_layer.update(); W = ab.matrix_world
    arbre = BVHTree.FromPolygons([W@q.co for q in ab.data.vertices], [list(f.vertices) for f in ab.data.polygons])
    def surf(a, r, lev=.05):
        q = V3((r*math.cos(a), TY+r*math.sin(a), 60)); return arbre.ray_cast(q, -UZ)[0]+V3((0,0,lev))
    for a, r, t in ((A0-.03, 18.4, 1.25), (A0+.15, 19.1, .65), (A0-.19, 17.2, .4), (.35, 19.1, .5)):
        n = 9; q = [surf(a+(t/r)*math.cos(2*math.pi*i/n)*(1+.34*math.sin(i*2.7)), r+t*.6*math.sin(2*math.pi*i/n)*(1+.3*math.cos(i*4.1)), -.03) for i in range(n)]
        c = surf(a, r, .045); maillage('Eclat', q+[c], [(i, (i+1) % n, n) for i in range(n)], 'tole_rouillee')
    # pièce de fer-blanc rivetée sur une fente
    ks = [-7, -6, -5, -4]; rr = [11.0, 14.6, 17.8]; pas = 2*math.pi/32        # sommets pris sur les arêtes des facettes
    def arete(k, r, lev):
        z = float(np.interp(r, [q[0] for q in ext_p], [q[1] for q in ext_p])); return V3((r*math.cos(k*pas), TY+r*math.sin(k*pas), z+lev))
    V = [arete(k, r, .42) for k in ks for r in rr]        # assez haute pour que les niveaux lointains de l'abat-jour ne la traversent pas; V[0] = V[0].lerp(V[1], .2)
    F = [(i*3+j, i*3+j+1, (i+1)*3+j+1, (i+1)*3+j) for i in range(3) for j in range(2)]
    suie(maillage('Rustine', V, F, 'tole', lisse=20), .45)
    # la fente qui a fait poser la pièce, arrêtée par un trou percé à son bout avant qu'elle n'atteigne la rive
    fente = [(-1.13, 17.6, .16), (-1.10, 18.3, .13), (-1.125, 18.8, .11), (-1.095, 19.25, .06)]
    Vf = [surf(a+k*w/r_, r_, .05) for a, r_, w in fente for k in (-1, 1)]
    maillage('Fente_emaillee', Vf, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(fente)-1)], 'encre')
    c = surf(-1.095, 19.3, .07); maillage('Trou_arret', [surf(-1.095+.36*math.cos(t)/19.3, 19.3+.36*math.sin(t), -.03) for t in np.linspace(0, 2*math.pi, 7)[:-1]]+[c], [(i, (i+1) % 6, 6) for i in range(6)], 'trou')
    for p in (V[1].lerp(V[4], .5), V[4].lerp(V[7], .5), V[7].lerp(V[10], .5), V[9].lerp(V[10], .35), V[10].lerp(V[11], .3), V[5].lerp(V[8], .5), V[2].lerp(V[5], .5), V[0].lerp(V[1], .5), V[1].lerp(V[2], .7), V[11].lerp(V[8], .15)):
        tour('Rivet', [(.55,-.58), (.4,.2), (0,.32)], repere(p, V3((p.x*.5, (p.y-TY)*.5, 14))), 'cuivre', 4)
    # raccord, douille de porcelaine, culot vissé
    tour('Raccord', [(2.1,29.6), (2.1,32.4)], AXE, 'laiton_mat', 6)
    suie(tour('Douille', [(1.6,24.2), (3.0,24.3), (3.3,25.1), (2.9,25.6), (2.9,28.9), (3.6,29.3), (3.6,30.1), (1.8,30.4)], AXE, 'porcelaine', 8), .4)
    for x in (-1, 1): v((x*2.85, TY, 27.3), (x,0,0), .42, 'laiton', 'fendue')
    filet = [(2.15,21.6)]+[(2.6 if i % 2 else 2.25, 21.9+i*.46) for i in range(6)]+[(2.2,24.5)]
    tour('Culot', filet, AXE, 'laiton', 6)
    # ampoule de 70, filament de brai plié en épingle ; le haut a noirci
    suie(tour('Ampoule_noircie', [(2.66,19.05), (2.3,20.5), (2.2,22.0)], AXE, 'vitre_sale', 10), .9)
    tour('Ampoule', [(0,8.2), (1.65,8.6), (2.75,9.8), (3.4,11.6), (3.5,13.6), (3.38,15.8), (2.72,19.2), (2.2,19.6)], AXE, 'verre', 10)
    tour('Pied_verre', [(2.25,21.95), (.5,19.5), (.55,18.2), (0,18.0)], AXE, 'verre', 6)
    fil = [(-.55,TY,18.4), (-1.35,TY,16.2), (-1.75,TY,13.2), (-1.0,TY,11.2), (0,TY,10.6), (1.0,TY,11.2), (1.75,TY,13.2), (1.35,TY,16.2), (.55,TY,18.4)]
    o = tuyau('Filament', fil, .3, 'lampe', lisse=False, n=4); o['intensite'] = 1.0
    for s in (-1, 1): tuyau('Support_fil', [(s*.3,TY,21.4), (s*.55,TY,18.3)], .1, 'acier', lisse=False, n=4)
    # bride fixe sous le réflecteur, charnière derrière, boulon à oeil et écrou à oreilles devant
    anneau('Bride_cage', (0,TY,31.2), 8.4, .5, 'fer_noir', 12, 3)
    anneau('Cercle_ouvrant', (0,TY,29.9), 8.5, .5, 'fer_noir', 16, 3)
    for x, m in ((-1.3,'fer_noir'), (0,'acier'), (1.3,'fer_noir')):
        rond('Charniere', (x-.6, TY+8.75, 30.55), (x+.6, TY+8.75, 30.55), .72, m, 4)
    suie(rond('Axe_charniere', (-2.3, TY+8.75, 30.55), (2.3, TY+8.75, 30.55), .3, 'acier_poli'), .2, .8)
    for y, z in ((TY-9.3, 30.6),):
        rond('Boulon_oeil', (0,y,27.7), (0,y,31.5), .34, 'acier_poli')
        bloc('Patte_boulon', (0,TY-8.9,29.9), (1.6, 1.5, .9), 'acier_poli'); bloc('Patte_bride', (0,TY-8.9,31.3), (1.8, 1.5, .5), 'acier_poli')
        tour('Ecrou_oreilles', [(0,28.35), (.5,28.4), (.85,28.65), (.85,29.55)], repere((0,y,0), UZ), 'acier_poli', 6)
        for s in (-1, 1): plaque('Oreille_ecrou', [[(0,-.35), (1.3,-.1), (1.55,.7), (1.0,1.15), (.2,.45)]], .35, base3((0,y,29.1), (s,0,0), (0,s,0)), 'acier_poli', .08)
    # huit barreaux, deux cercles, cul de cage ; un barreau cassé remplacé par une tringle de cuivre ligaturée
    prof = [(8.5,29.9), (9.0,24.0), (9.1,17.0), (8.6,11.0), (7.0,6.4), (4.4,3.8), (1.4,3.0)]
    for i in range(8):
        a = math.radians(i*45+22.5); P = [V3((r*math.cos(a), TY+r*math.sin(a), z)) for r, z in prof]
        if i != 5:
            suie(tuyau('Barreau', P, .36, 'fer_noir', lisse=False, n=4), .25)
        else:
            tuyau('Moignon_haut', P[:2], .34, 'fer_noir', lisse=False, n=5); tuyau('Moignon_bas', P[4:], .34, 'fer_noir', lisse=False, n=5)
            o = V3((math.cos(a), math.sin(a), 0))*.55
            tuyau('Tringle', [P[0].lerp(P[1], .45)+o, P[1]+o, P[2]+o*1.5, P[3]+o, P[4]+o, P[4].lerp(P[5], .55)+o*.6], .36, 'cuivre', lisse=False, n=5)
            for p, q in ((P[0].lerp(P[1], .75), P[1]-P[0]), (P[4]+o*.5, P[5]-P[3])):
                ligature(p+o*.45, q, .85, 'acier'); tuyau('Bout_fil', [p+o*1.2, p+o*2.3+V3((0,0,-.9))], .13, 'acier', lisse=False, n=4)
    for R0, z in ((9.2,20.5), (8.45,10.2)): anneau('Cercle_cage', (0,TY,z), R0, .42, 'fer_noir', 16, 3)
    suie(tour('Cul_cage', [(0,0), (.9,.15), (1.15,.9), (.55,1.5), (.6,2.0), (2.1,2.4), (2.1,3.3), (1.2,3.7), (0,3.75)], AXE, 'laiton_mat', 6), .3)
    lampe((0,TY,14), 80, (1.0,.62,.26), 9.0, parent=rot, groupe='logis')
    vapeur((0,TY+2,44), (0,0,1), .25, .06, .25, 'chaleur', parent=rot)
    ancre('interaction', (0,TY-10.5,31), (0,-1,0), parent=rot, action='changer_ampoule')

cycle('repos', 6.0, lambda t: tourner(rot, x=1.1*onde(t)+.35*onde(t, 3, .15)))
exporter(dict(titre='Lanterne murale', resume='applique à filament sous abat-jour émaillé et cage, alimentée par deux pipes de porcelaine et un coupe-circuit rafistolé', fiche='docs/energie/reseau-electrique/eclairage-public.md'), au_sol=False, taille=(40, 55, 60))
