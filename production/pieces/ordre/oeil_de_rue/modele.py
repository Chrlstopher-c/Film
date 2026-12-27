import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
# Œil de rue BES-ORD-OEIL, « le Miroir ». Origine : point de scellement, le mur est le plan y = 0, le corps sort vers -Y.
# Parti de forme : au bout d'une potence de fer, un grand oeil rond à deux paupières de tôle, penché sur la rue ;
# dessous, une petite boîte à cadran posée sur un pivot de bronze ; l'asymétrie : phare étroit à droite, horlogerie
# à gauche du bras, contrepoids derrière. Energie : 110 V -> barillet -> échappement -> cames 37 et 41 -> secteur.
# Geste : un cran, un arrêt, jamais dans l'ordre attendu ; au seuil, l'aiguille monte, le poinçon tombe, le jeton file.
demarrer('oeil_de_rue', 'objet')
import math

_tour, _boite, _tuyau = tour, boite, tuyau
def tour(nom, profil, Mx, mat, n=None, mod=None):        # budget d'objet : moins de côtés sur les petites pièces
    if n is not None and n >= 10: n = max(9, int(n*(.9 if n >= 18 else .78)))
    return _tour(nom, profil, Mx, mat, n, mod)
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if max(dims) <= 4.5: biseau = 0.
    return _boite(nom, centre, dims, mat, biseau, Mx, sans) if biseau else pave(nom, centre, dims, mat, Mx)
def pave(nom, centre, dims, mat, Mx=None):
    c = V3(centre); h = V3(dims)/2; V = [c+V3((h.x*i, h.y*j, h.z*k)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = maillage(nom, V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=30)
    if Mx is not None: o.matrix_world = Mx
    return o

def prisme(nom, ext, inn, ep, Mx, mat, dos=True):
    """bande fermée ou ouverte entre deux contours de même longueur, extrudée de ep (très peu de triangles)"""
    n = len(ext); V = [(x, y, z) for z in (ep/2, -ep/2) for L in (ext, inn) for x, y in L]; F = []
    for i in range(n-1):
        a, b = i, i+1
        F.append((a, b, n+b, n+a))
        if dos: F.append((2*n+b, 2*n+a, 3*n+a, 3*n+b))
        F.append((b, a, 2*n+a, 2*n+b))
    o = maillage(nom, V, F, mat, lisse=20); o.matrix_world = Mx; return o

def engrenage(nom, m, z, ep, Mx, mat, ri, tours=0., arc=None, parent=None, inscrit=True, fin=False, pointu=None, scie=False):
    """roue dentée économe : module et entraxe vrais, une seule face plane (celle qu'on voit) et les flancs ; inscrite au registre"""
    rp = m*z/2; ra = rp+m; rr = rp-1.16*m; pas = 2*math.pi/z
    idx = range(z) if arc is None else range(int(round(arc[0]/pas)), int(round(arc[1]/pas)))
    pr = [(rr, -.34), (ra, 0.), (rr, .34)] if (fin if pointu is None else pointu) else [(rr, -.36), (ra, -.13), (ra, .13), (rr, .36)]
    if scie: pr = [(rr, -.5), (ra, 0.)]                   # dents en pointe, deux sommets par dent (roues minuscules)
    E = [(r*math.cos(i*pas+d*pas), r*math.sin(i*pas+d*pas)) for i in idx for r, d in pr]
    if arc is None: I = [(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(0, 2*math.pi, 9)[:-1]]
    else: I = [(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(math.atan2(E[0][1], E[0][0]), math.atan2(E[-1][1], E[-1][0]), 14)]
    n = len(E); ferme = arc is None; face = ep/2 if fin else -ep/2      # z de la face montrée
    V = [(x, y, ep/2) for x, y in E]+[(x, y, -ep/2) for x, y in E]
    F = [(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n if ferme else n-1)]
    k = len(V); zf = face
    V += [(x, y, zf) for x, y in I]; base = 0 if fin else n
    contour = [base+i for i in range(n)]
    if ferme:
        V2 = list(range(k, k+len(I)))
        # couronne : contour denté relié au trou par quartiers
        for q in range(len(I)):
            a0 = q*n//len(I); a1 = (q+1)*n//len(I)
            f = [contour[t % n] for t in range(a0, a1+1)]+[V2[(q+1) % len(I)], V2[q]]
            F.append(f if fin else f[::-1])
    else:
        V2 = list(range(k, k+len(I))); f = contour+V2[::-1]; F.append(f if fin else f[::-1])
    o = maillage(nom, V, F, mat, lisse=20); o.matrix_world = Mx
    r = o
    if tours:
        import anim; r = anim.rotor(o, tours, parent=parent)
    if inscrit: ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy()))
    return o, r

def anneau(nom, r0, r1, e, Mx, mat, n=24):
    """couronne plate (boîtier, lunette)"""
    return tour(nom, [(r0, 0), (r1, 0), (r1, e), (r0, e), (r0, 0)], Mx, mat, n)

def tete(p, n, r=.55, mat='acier'):
    """boulon carré économe"""
    M_ = repere(p, n, p[0]+p[2]*.7); c = [(r*1.2, 0), (0, r*1.2), (-r*1.2, 0), (0, -r*1.2)]
    V = [M_@V3((x, y, -r*.2)) for x, y in c]+[M_@V3((x*.9, y*.9, r*1.1)) for x, y in c]
    return maillage('Boulon', V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], mat, lisse=30)

def barre(nom, a, b, r, mat, bv=0, n=None):
    a, b = V3(a), V3(b); L_ = (b-a).length; return tour(nom, [(0, 0), (r, 0), (r, L_), (0, L_)], repere(a, b-a), mat, n or 6)

def graisseur(p, n, r=.45):
    tour('Graisseur', [(r*.5, -.3), (r*.5, r*.8), (r*1.1, r*1.4), (r*1.0, r*2.4), (0, r*2.7)], repere(p, n), 'laiton', 6)

def clou(P, N, r, mat='bronze'):
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); b = len(V)
        for k in range(5): a = k*1.2566; V.append(tuple(M_@V3((r*math.cos(a), r*math.sin(a), -r*.2))))
        V.append(tuple(M_@V3((0, 0, r*.75))))
        for k in range(5): F.append((b+k, b+(k+1) % 5, b+5))
    return maillage('Rivets', V, F, mat, lisse=70)

# ================================ 1. SCELLEMENT : platine, boulons carrés, coulure de rouille
plaque('Platine', [[(-11, -19), (11, -19), (12.5, -15), (12.5, 14), (8, 20), (-8, 20), (-12.5, 14), (-12.5, -15)]], 2.0, base3((0, -1.0, 0), UX, -UY), 'fonte', .35)
for x, z in ((-9, 14.5), (9, 14.5), (-9, -14.5), (9, -14.5)):
    tete((x, -1.9, z), -UY, 1.05, 'acier' if x > 0 else 'fonte')
for x, L_c, w in ((-9.0, 3.4, 1.4), (8.8, 2.2, 1.0)):   # coulures de rouille sous les boulons (V03)
    maillage('Coulure', [(x-w, -2.02, -15.2), (x+w, -2.02, -15.2), (x+.2, -2.02, -15.2-L_c)], [(0, 1, 2)], 'tole_rouillee')
plaque_id((0, -2.05, -9.5), -UY, [('4-0238', 1.8)], 8.0, 3.0)

# ================================ 2. POTENCE : col de fer, jambe de force, colliers
P0 = V3((0, -1.6, 0)); AXE = V3((0, -66, 0))
tour('Embase_col', [(5.4, 0), (5.4, .9), (3.9, 1.4), (3.2, 3.4), (2.6, 3.6)], repere(P0, -UY), 'fonte', 12)
barre('Col', P0+V3((0, -1.4, 0)), (0, -62.6, 0), 2.6, 'fer_noir', n=10)
balayage('Jambe', [(0, -1.8, -16.5), (0, -38, -2.0)], [(-.8, -1.3), (.8, -1.3), (.8, 1.3), (-.8, 1.3)], 'fer_noir')
tour('Volute', [(2.9, -1.1), (3.7, -1.1), (3.7, 1.1), (2.9, 1.1), (2.9, -1.1)], repere((0, -13.2, -6.8), UX), 'fer_noir', 10)
boite('Patte_jambe', (0, -2.6, -17), (5, 1.6, 4), 'fonte', .3); tete((0, -3.4, -18), -UY, .6)
for y in (-38.,):
    tour('Collier_col', [(2.55, -1.0), (3.25, -1.0), (3.25, 1.0), (2.55, 1.0)], repere((0, y, 0), -UY), 'laiton_mat', 9)
    tete((0, y, 3.15), UZ, .55)

# ================================ 3. PIVOT DE BRONZE, secteur denté (module 1 mm, 100 dents) et pignon
tour('Palier', [(2.4, -3.6), (4.6, -3.6), (5.0, -3.0), (4.3, -2.4), (4.3, 2.4), (5.0, 3.0), (4.6, 3.6), (2.4, 3.6)], repere(AXE, UZ), 'bronze', 11)
graisseur((3.0, -63, 3.2), V3((.5, .5, .7)), .7)
tete((-3.3, -63.2, 3.5), UZ, .5)
lacet = pivot('lacet', AXE)
M_SECT = Matrix.Translation(AXE+V3((0, 0, -5.4)))
with pris(lacet):
    engrenage('Secteur', .1, 224, .9, M_SECT, 'laiton', 10.0, arc=(math.radians(10), math.radians(170)), scie=True)
    for a in (14, 90, 166):
        d = V3((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        balayage('Rai', [AXE+V3((0, 0, -5.75))+d*3.0, AXE+V3((0, 0, -5.75))+d*10.4], [(-.75, -.35), (.75, -.35), (.75, .35), (-.75, .35)], 'laiton_mat')
    tour('Moyeu_secteur', [(2.3, -6.2), (3.7, -6.2), (3.7, -4.2), (2.9, -3.5), (2.3, -3.5)], repere(AXE, UZ), 'laiton_mat', 12)
    # collerette tournante au-dessus du palier : porte la tête
    tour('Table', [(2.3, 3.5), (6.6, 3.5), (6.6, 4.8), (5.6, 5.4), (2.3, 5.4)], repere(AXE, UZ), 'laiton_mat', 16)
# pignon de 12 dents sur la potence, mené par la tige des cames
PIG = V3((0, -54.2, -5.4))
pign = pivot('pignon_secteur', PIG)
with pris(pign):
    engrenage('Pignon_secteur', .1, 12, 1.1, Matrix.Translation(PIG)@Matrix.Rotation(-math.pi/2+math.pi/12, 4, 'Z'), 'acier', .18, scie=True)
    barre('Axe_pignon', PIG+V3((0, 0, -1.4)), PIG+V3((0, 0, 4.0)), .28, 'acier_poli', n=6)
    boite('Manivelle', PIG+V3((0, 1.0, -1.2)), (.7, 2.6, .4), 'laiton', .05)
boite('Chaise_pignon', PIG+V3((0, 0, 3.6)), (2.6, 3.0, 2.2), 'fonte', .3)

# ================================ 4. TUBE A JETON : dans l'axe, voyant de verre, puis collecteur vers le mur
tour('Manchon', [(2.0, -8.6), (2.5, -8.6), (2.5, -7.2), (2.0, -6.0)], repere(AXE, UZ), 'laiton', 12)
tour('Voyant', [(2.05, -15.0), (2.05, -8.4)], repere(AXE, UZ), 'verre', 12)
for a in (30, 150):
    d = V3((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))*2.2
    barre('Colonnette', AXE+d+V3((0, 0, -15.2)), AXE+d+V3((0, 0, -8.0)), .28, 'laiton', n=5)
tour('Manchon_bas', [(1.35, -17.0), (2.5, -16.4), (2.5, -14.8), (2.0, -14.8)], repere(AXE, UZ), 'laiton', 12)
tuyau('Collecteur', coudes([AXE+V3((0, 0, -16.4)), (0, -66, -21), (4.6, -55, -21), (5.2, -5, -21), (5.2, 0.2, -30)], 4.0), 1.5, 'bronze', lisse=False, n=6)
boite('Rustine', (4.95, -33, -21), (3.7, 4.2, 3.7), 'tole', .8)
for y in (-33,): tete((5.0, y, -19.2), UZ, .35)
tour('Clapet', [(2.3, -1.2), (2.3, 1.2), (1.6, 1.4)], repere((5.2, -8, -21), UY), 'bronze', 10)
barre('Levier_clapet', (7.0, -8, -20.4), (10.4, -8, -22.6), .28, 'acier', n=5)
boite('Contrepoids_clapet', (10.6, -8, -22.8), (1.7, 1.7, 1.9), 'fonte', .4)
# attache du tube au col
balayage('Etrier', [(5.0, -14, -20), (2.0, -14, -1.6)], [(-.3, -.8), (.3, -.8), (.3, .8), (-.3, .8)], 'fer_noir', haut=UY)
balayage('Etrier', [(4.6, -50, -20.4), (1.6, -48, -1.6)], [(-.3, -.8), (.3, -.8), (.3, .8), (-.3, .8)], 'fer_noir', haut=UY)
det = pivot('detente', AXE+V3((-2.2, 0, -10.6)), axe=(0, 1, 0))
with pris(det): barre('Detente', AXE+V3((-2.4, 0, -10.6)), AXE+V3((.1, 0, -10.6)), .28, 'acier', n=4)
barre('Support_detente', AXE+V3((-2.3, 0, -10.6)), AXE+V3((-1.8, 1.1, -10.6)), .28, 'laiton', n=4)
jet = pivot('jeton', AXE+V3((0, 0, -9.6)))
with pris(jet):
    tour('Jeton', [(0, -.65), (1.5, -.65), (1.5, .65), (0, .65)], base3(AXE+V3((0, 0, -9.6)), UX, V3((0, -.5, .86))), 'laiton', 12)

# ================================ 5. HORLOGERIE sur la potence (fixe) : barillet, échappement, cames 37 et 41
H = V3((0, -36, 9.6))
boite('Carter', H+V3((-1.4, 0, 0)), (6.6, 18, 13.6), 'peinture_noire', .7, sans='')
boite('Semelle', (0, -36, 2.8), (8.4, 16, 1.4), 'fonte', .3)
for y in (-43, -29): tete((2.6, y, 3.4), UZ, .55)
# flanc gauche ouvert : train de remontage module 2 mm (moteur -> pignon 12 / roue 30 -> pignon 12 / grande roue 48 du barillet)
def flanc(x, y, z, a=0.): return base3((x, y, z), V3((0, math.cos(a), math.sin(a))), UX)
al = math.radians(60); wd = .5; wc = -wd*12/30; wa = -wc*12/48
GA = (-39.2, 9.8); GB = (-33.2, 9.8); GD = (GB[0]+4.2*math.cos(al), GB[1]+4.2*math.sin(al))
def rayons(r, x, c, r0, r1, n, mat):
    for k in range(n):
        d = V3((0, math.cos(k*2*math.pi/n+.4), math.sin(k*2*math.pi/n+.4)))
        attacher(balayage('Rai_roue', [V3((x, *c))+d*r0, V3((x, *c))+d*r1], [(-.4, -.22), (.4, -.22), (.4, .22), (-.4, .22)], mat, haut=UX), r)
def moyeu(r, x, c, ray, mat):
    o = tour('Moyeu_roue', [(ray, -.5), (ray*.75, .5), (0, .7)], repere((x, *c), -UX), mat, 8)
    if r: attacher(o, r)
o, r = engrenage('Grande_roue', .2, 48, .7, flanc(-5.5, *GA), 'laiton', 3.55, wa, pointu=True)
rayons(r, -5.85, GA, 1.0, 3.75, 5, 'laiton'); moyeu(r, -5.9, GA, 1.3, 'bronze')
o, r = engrenage('Pignon_A', .2, 12, .9, flanc(-5.5, *GB, math.pi+math.pi/12), 'acier_poli', .25, wc, scie=True)
o, r = engrenage('Roue_C', .2, 30, .5, flanc(-6.5, *GB, al), 'cuivre', 1.9, wc, scie=True)
rayons(r, -6.75, GB, .5, 2.05, 4, 'cuivre'); moyeu(r, -6.9, GB, .8, 'laiton')
o, r = engrenage('Pignon_moteur', .2, 12, .7, flanc(-6.5, *GD, al+math.pi+math.pi/12), 'acier_poli', .25, wd, scie=True)
moyeu(r, -7.0, GD, .55, 'laiton')
for c, x in ((GA, -6.9), (GB, -7.5), (GD, -7.9)): barre('Arbre', (-4.5, *c), (x, *c), .3, 'acier_poli', n=5)
# pont de laiton qui tient les arbres
balayage('Pont', [(-7.15, *GA), (-7.15, *GB), (-7.15, *GD)], [(-.45, -.18), (.45, -.18), (.45, .18), (-.45, .18)], 'laiton_mat', haut=UX)
X = 2.7
# barillet (ressort de 30 h) et son rochet
tour('Barillet', [(0, 0), (3.8, 0), (3.8, .5), (3.4, .5), (3.4, 2.0), (3.8, 2.0), (3.8, 2.5), (0, 2.5)], repere((1.6, -30.8, 8.4), UX), 'laiton', 11)
for y_, z_ in ((-39.8, 8.6), (-39.8-.05*24.5*.866, 8.6+.05*24.5*.5), (-39.8+.05*26.5*.94, 8.6+.05*26.5*.342)): barre('Arbre', (1.4, y_, z_), (3.0, y_, z_), .3, 'acier_poli', n=5)
# flanc droit : même arbre que la grande roue du barillet, roue de 30 et pignon de 12 (module 2 mm) devant la platine
al2 = math.radians(140); GR = (-30.8, 8.4); GP = (GR[0]+4.2*math.cos(al2), GR[1]+4.2*math.sin(al2))
o, r = engrenage('Roue_sortie', .2, 30, .5, flanc(5.0, *GR, al2), 'laiton', 1.6, -wd*12/30*(-12/48), fin=True, scie=True)
rayons(r, 5.25, GR, .5, 1.75, 4, 'laiton'); moyeu_d = tour('Moyeu_droit', [(.8, 0), (.6, .8), (0, 1.0)], repere((5.0, *GR), UX), 'bronze', 7); attacher(moyeu_d, r)
o, r = engrenage('Pignon_sortie', .2, 12, .5, flanc(5.0, *GP, al2+math.pi+math.pi/12), 'acier_poli', .25, -(-wd*12/30*(-12/48))*30/12, fin=True, scie=True)
barre('Arbre', (1.4, *GR), (6.3, *GR), .3, 'acier_poli', n=5); barre('Arbre', (1.4, *GP), (5.5, *GP), .3, 'acier_poli', n=5)

# cames : pignon 12, roues 37 et 41, module 0,5 mm (R-M03)
PC = V3((X, -39.8, 8.6)); w = 1/72.
def mz(c, ang=0.): return base3(c, V3((0, math.cos(ang), math.sin(ang))), UX)
engrenage('Pignon_12', .05, 12, .5, mz(PC), 'acier', .14, w, fin=True, scie=True)
for nom, z_, ang, mat in (('Came_37', 37, math.radians(150), 'laiton'), ('Came_41', 41, math.radians(20), 'bronze')):
    a = .05*(12+z_)/2; c = PC+V3((0, math.cos(ang), math.sin(ang)))*a
    o, r = engrenage(nom, .05, z_, .35, mz(c, ang+math.pi+math.pi/z_+ang*12/z_), mat, .3, -w*12/z_, fin=True, scie=True)
    # la came : disque excentré porté par la roue, et son toucheau sur le palonnier
    d = tour('Lobe', [(0, .17), (.62, .17), (.62, .6), (0, .6)], Matrix.Translation(V3((0, 0, 0))), 'acier_poli', 8)
    d.matrix_world = base3(c+V3((0, .2, .1)), UY, UX); attacher(d, r)
    barre('Toucheau', c+V3((.45, .15, .9)), (X+.5, -39.8, 12.6), .16, 'acier', n=4)
barre('Palonnier', (X+.5, -42.2, 12.6), (X+.5, -37.4, 12.6), .28, 'acier_poli', n=5)
barre('Axe_palonnier', (1.6, -39.8, 12.6), (X+.8, -39.8, 12.6), .3, 'laiton', n=5)
barre('Tringle', (X+.4, -41.8, 12.6), PIG+V3((1.0, 2.1, -1.2)), .3, 'acier', n=5)
# balancier de l'échappement, qui bat
B = V3((X+.2, -34.6, 13.0))
bal = tour('Balancier', [(2.0, -.2), (2.45, -.2), (2.45, .2), (2.0, .2), (2.0, -.2)], base3(B, UY, UX), 'laiton', 14)
rb = oscillant(bal, 1.1, 2.0)
s = boite('Serge', (0, 0, 0), (4.2, .35, .25), 'acier', .05); s.matrix_world = base3(B, UY, UX); attacher(s, rb)
barre('Axe_bal', (1.6, -34.6, 13.0), (X+.7, -34.6, 13.0), .28, 'acier_poli', n=5)
# platine avant ajourée : lunette rectangulaire autour du mécanisme ouvert
for y, z, l, h in ((-36, 16.0, 18, 1.0), (-36, 3.6, 18, 1.0), (-44.6, 9.8, 1.0, 13.4), (-27.4, 9.8, 1.0, 13.4)):
    pave('Lunette', (3.9, y, z), (1.2, l, h), 'laiton')
for y, z in ((-44.6, 3.8),): tete((4.5, y, z), UX, .42)
# moteur de remontage 110 V et câble depuis les isolateurs de la platine
tour('Moteur', [(0, 0), (2.4, 0), (2.8, .5), (2.8, 6.0), (2.2, 6.6), (0, 6.6)], repere((-1.4, -33.5, 18.6), -UY), 'cuivre', 12)
boite('Berceau', (-1.4, -36.6, 16.6), (4.6, 5.2, 1.4), 'fonte', .25)
for y in (-36.6,): tour('Frette', [(2.85, -.45), (3.1, -.45), (3.1, .45), (2.85, .45)], repere((-1.4, y, 18.6), UY), 'fer_noir', 12)
for x in (-6.5, -3.0):
    tour('Isolateur', [(1.2, 0), (1.2, .5), (.7, .8), (1.3, 1.4), (.75, 2.0), (1.1, 2.6), (0, 3.0)], repere((x, -1.9, 9.0), -UY), 'porcelaine', 5)
    if x < -4: tuyau('Cable', [(x, -4.0, 9.0), (x, -12, 8.0), (-2.2, -33.6, 19)], .55, 'bitume', n=4)
    else: barre('Borne', (x, -2.0, 9.0), (x, -6.4, 9.0), .35, 'laiton', n=5)

# ================================ 6. LA TETE : boîte à cadran et poinçon, contrepoids (tourne avec le lacet)
with pris(lacet):
    boite('Boite', (0, -66, 12.4), (16, 11.6, 14.2), 'peinture_verte', .9)
    boite('Corniche', (0, -66, 19.8), (17.2, 12.6, 1.2), 'laiton_mat', .3)
    boite('Plinthe', (0, -66, 5.7), (17.0, 12.4, 1.0), 'laiton_mat', .25)
    for x in (-7.2, 7.2):
        for z in (7.6, 17.6) if x < 0 else (17.6,): tete((x, -71.8, z), -UY, .42, 'acier' if x < 0 else 'bronze')
    clou([(-8.02, y, z) for y, z in ((-70, 7.4), (-62, 17.4))], [(-1, 0, 0)]*2, .42)
    # cadran : émail, seuil rouge à 1 mm
    D = base3((-2.6, -71.85, 12.6), UX, -UY)
    tour('Email', [(4.3, .12), (0, .12)], D, 'email_blanc', 20)
    anneau('Lunette_cadran', 4.3, 5.2, .75, D, 'laiton', 17)
    for k in range(13):
        a = math.radians(210-k*20); c, sn = math.cos(a), math.sin(a); r0 = 2.9 if k % 3 == 0 else 3.4; e = .11
        m_ = 'encre_rouge' if k >= 8 else 'encre'
        maillage('Trait', [(r0*c+e*sn, r0*sn-e*c, .125), (3.95*c+e*sn, 3.95*sn-e*c, .125), (3.95*c-e*sn, 3.95*sn+e*c, .125), (r0*c-e*sn, r0*sn+e*c, .125), (r0*c, r0*sn, .06)], [(0, 1, 2, 3), (0, 4, 1)], m_).matrix_world = D
    # fenêtre du poinçon, à droite : trois roues à poinçons et le marteau
    anneau('Lunette_poincon', 2.1, 2.8, .7, base3((4.9, -71.8, 14.2), UX, -UY), 'laiton_mat', 11)
    tour('Fond_poincon', [(2.1, .05), (0, .05)], base3((4.9, -71.8, 14.2), UX, -UY), 'trou', 14)
    for k, z_ in ((1, 14.2),): tour('Roue_poincon', [(0, -.35), (.85+k*.12, -.35), (.85+k*.12, .35), (0, .35)], repere((4.9, -72, z_-.3), UX), 'acier', 6)
    # ouïes de la porte basse et matricule
    for z in (7.7, 8.9): pave('Ouie', (3.8, -71.85, z), (5.6, .4, .55), 'trou')
    pave('Visite', (8.1, -66, 12.4), (.3, 6.0, 8.4), 'tole')
    for y, z in ((-68.2, 9.2),): tete((8.3, y, z), UX, .35)
    # aiguille d'acier bleui
    aig = pivot('aiguille', (-2.6, -72.35, 12.6), lacet, axe=(0, -1, 0), x=(1, 0, 0))
with pris(aig):
    maillage('Aiguille', [(-.28, -1.1, 0), (.28, -1.1, 0), (.07, 3.9, 0), (-.07, 3.9, 0)], [(0, 1, 2, 3)], 'encre').matrix_world = base3((-2.6, -72.4, 12.6), UX, -UY)@Matrix.Rotation(math.radians(120), 4, 'Z')
    barre('Axe_aiguille', (-2.6, -71.8, 12.6), (-2.6, -72.5, 12.6), .2, 'acier', n=4)
    tour('Chapeau', [(.6, -.3), (.6, .3), (.3, .55), (0, .55)], repere((-2.6, -72.4, 12.6), -UY), 'laiton', 8)
marteau = pivot('poincon', (7.6, -72.2, 16.4), lacet)
with pris(marteau):
    barre('Manche', (7.6, -72.2, 16.4), (5.1, -72.5, 16.8), .34, 'acier', n=5)
    boite('Tete_poincon', (5.0, -72.6, 16.5), (1.6, 1.0, 1.9), 'fer_noir', .25)
    tour('Axe_marteau', [(.65, -.6), (.65, .6), (0, .6)], repere((7.6, -72.2, 16.4), -UY), 'laiton', 8)
with pris(lacet):
    boite('Palier_marteau', (7.6, -71.6, 16.4), (1.3, 1.2, 1.3), 'fonte', .2)
    # contrepoids de fonte derrière la boîte
    barre('Queue', (-3, -61, 9), (-4.5, -53.5, 9), .9, 'fer_noir', n=8)
    tour('Contrepoids', [(0, -2.6), (2.4, -2.6), (3.6, -1.7), (3.6, 1.7), (2.4, 2.6), (0, 2.6)], repere((-4.6, -53, 9), UY), 'fonte', 12)
    tete((-4.6, -50.3, 9), UY, .7)
    # fourche qui porte la coupe
    for sx in (-1, 1):
        balayage('Fourche', [(sx*7.6, -66, 19.8), (sx*13.5, -66, 21.6), (sx*17.6, -68, 28), (sx*17.6, -69.5, 39.5)], [(-.55, -1.4), (.55, -1.4), (.55, 1.4), (-.55, 1.4)], 'fer_noir', haut=UY)
        tete((sx*10, -66, 21.05), UZ, .55)

# ================================ 7. LA COUPE : miroir creux, volet, lame au foyer, phare étroit
C = V3((0, -69.5, 39)); ti = math.radians(20); N = V3((0, -math.cos(ti), -math.sin(ti)))
site = pivot('site', C, lacet, axe=N, x=(1, 0, 0))
MC = base3(C, UX, N); L = lambda x, y, z: MC@V3((x, y, z))
with pris(site):
    # corps : fond bombé de laiton, virole, bord roulé
    tour('Dos', [(0, -8.6), (6, -8.2), (11.5, -6.4), (14.8, -3.8), (15.9, -1.6)], MC, 'laiton_mat', 18)
    tour('Virole', [(15.9, -1.6), (15.9, 1.0), (15.3, 1.0)], MC, 'laiton', 18)
    tour('Bord', [(15.4, .8), (16.2, 1.0), (16.0, 1.9), (14.9, 1.9), (14.5, .9)], MC, 'laiton', 18)
    # le miroir : argent essuyé au centre, jauni autour
    tour('Miroir_centre', [(6.8, -2.7), (0, -3.5)], MC, 'acier_poli', 18)
    tour('Miroir', [(14.6, 1.0), (11.0, -1.3)], MC, 'laiton', 18); tour('Miroir_iris', [(11.0, -1.3), (6.8, -2.7)], MC, 'acier_poli', 18)
    tour('Calotte', [(0, -10.6), (3.6, -10.3), (4.4, -9.4), (5.6, -8.0)], MC, 'cuivre', 12)
    for k in range(5):
        a = k*math.pi/2.5+.3
        tete(L(13.0*math.cos(a), 13.0*math.sin(a), -5.0), (MC.to_3x3()@V3((math.cos(a)*.5, math.sin(a)*.5, -.85))).normalized(), .34, 'bronze')
    clou([L(15.95*math.cos(k*math.pi/12), 15.95*math.sin(k*math.pi/12), -.3) for k in range(0, 24, 3)], [MC.to_3x3()@V3((math.cos(k*math.pi/12), math.sin(k*math.pi/12), 0)) for k in range(0, 24, 3)], .42)
    # pièce rapportée : une tôle plus sombre boulonnée de travers sur le dos (un coup de pierre)
    q = repere(L(-8.6, 6.4, -6.6), MC.to_3x3()@V3((-.42, .32, -.85)), .4)
    plaque('Greffe', [[(-3.4, -2.6), (2.8, -3.0), (3.6, 1.8), (-.6, 3.2), (-3.0, 1.6)]], .4, q, 'tole_rouillee', .1)
    for p in ((-2.6, -1.8), (2.2, -2.2), (2.6, 1.3), (-2.3, 1.2)): tete(q@V3((p[0], p[1], .2)), q.to_3x3()@UZ, .34)
    # tourillons de la coupe dans la fourche
    for sx in (-1, 1):
        tour('Tourillon', [(0, 15.4), (1.9, 15.4), (1.9, 16.8), (1.3, 17.0), (1.3, 18.8), (0, 18.8)], repere(C, UX*sx), 'bronze', 7)
        tete(C+V3((sx*18.8, 0, 0)), UX*sx, .8)
    # trois bras à vis de réglage vers le foyer (14 cm), lame noircie et lame d'ombre
    for k, a in enumerate((math.radians(90), math.radians(210), math.radians(330))):
        p0 = L(15.0*math.cos(a), 15.0*math.sin(a), 1.4); p1 = L(2.0*math.cos(a), 2.0*math.sin(a), 10.6)
        barre('Bras_foyer', p0, p1, .36, 'acier', n=5)
        tete(L(15.0*math.cos(a), 15.0*math.sin(a), 1.9), N, .5, 'laiton')
    tour('Porte_lame', [(1.6, 10.0), (2.4, 10.0), (2.4, 11.65), (1.6, 11.65), (1.6, 10.0)], MC, 'laiton', 12)
    boite('Lame_foyer', (0, 0, 10.5), (3.6, .8, .2), 'fer_noir', .05, Mx=MC)
    boite('Lame_ombre', (0, 0, 11.6), (3.6, .8, .2), 'fer_noir', .05, Mx=MC)
    tour('Ecran', [(2.2, 11.1), (3.3, 11.3), (1.8, 12.4), (0, 12.7)], MC, 'fer_noir', 12)
    # tringle fine de la lame jusqu'au dos, vers l'aiguille
    barre('Tringle_lame', L(0, -.6, 10.4), L(0, -1.4, -3.4), .18, 'acier_poli', n=4)
    # grille de fil (deux fils croisés, bas)
    for y in (-8.5,):
        barre('Fil', L(-12.0, y, .9), L(12.0, y, .9), .14, 'fer_noir', n=4)
    barre('Fil', L(-6.5, -13.2, 1.2), L(-6.5, 13.2, 1.2), .14, 'fer_noir', n=4)

    # ---- phare étroit à droite : tube, lentille, obturateur à disque
    PH = base3(L(21.6, 5.0, -2.0), UX, N); Lp = lambda x, y, z: PH@V3((x, y, z))
    tour('Phare', [(0, -5.2), (2.4, -4.8), (3.5, -3.0), (3.5, 4.0), (4.1, 4.6), (4.1, 5.8), (3.3, 5.8), (3.3, 4.6)], PH, 'fer_noir', 14)
    for z in (-1.6,): tour('Ailette', [(3.45, z), (4.3, z+.1), (4.3, z+.35), (3.45, z+.45)], PH, 'fonte', 14)
    tour('Lentille', [(3.3, 4.8), (2.2, 5.6), (0, 6.0)], PH, 'verre', 14)
    tour('Foyer_phare', [(3.6, 2.7), (1.4, 2.6), (0, 3.4)], PH, 'arc', 10)
    tour('Cerclage', [(3.5, 1.4), (4.0, 1.4), (4.0, 3.0), (3.5, 3.0)], PH, 'laiton', 14)
    balayage('Bride_phare', [L(14.3, 4.5, -4.6), Lp(-3.3, -.6, -1.2)], [(-.5, -1.1), (.5, -1.1), (.5, 1.1), (-.5, 1.1)], 'fer_noir', haut=N)
    tete(L(15.0, 4.6, -3.6), UX, .5)
    tuyau('Fil_phare', [Lp(0, 0, -5.0), Lp(1.0, -4.0, -7.0), L(19.0, -8.0, -7.0), L(17.4, -1.0, -3.0), L(17.6, 0, 0)], .4, 'bitume', n=3)
    obt = pivot('obturateur', Lp(0, 4.6, 6.4), site, axe=N, x=(1, 0, 0))
    lamp_p = Lp(0, 0, 6.6); lampe(lamp_p, 320, (1.0, .86, .62), 16.0, d=N, angle=24, parent=site, groupe='signal')
with pris(obt):
    tour('Obturateur', [(0, 0), (3.6, 0), (3.6, .3), (0, .3)], base3(Lp(0, 4.6, 6.2)+MC.to_3x3()@V3((4.4, -.8, 0)), UX, N), 'tole', 12)
    barre('Bras_obt', Lp(0, 4.6, 6.35), Lp(4.0, 3.8, 6.35), .4, 'acier', n=5)
    tour('Axe_obt', [(.7, -.5), (.7, .6), (0, .6)], base3(Lp(0, 4.6, 6.4), UX, N), 'laiton', 8)
with pris(site):
    barre('Potelet_obt', Lp(0, 3.3, 5.2), Lp(0, 4.7, 6.2), .45, 'fer_noir', n=5)

# ---- le volet : deux coquilles de laiton pivotant sur les tourillons ; ouvertes, elles font deux paupières
OH, OB = 46., 56.
def paupiere(nom, s, mat, ouvert):
    """s=+1 : haute, -1 : basse. modélisée fermée, puis ouverte"""
    p = pivot(nom, C, site, axe=N, x=(1, 0, 0))
    def P(u, v, R_=16.65):
        return L(R_*math.cos(u), R_*math.sin(u)*math.sin(s*v), R_*math.sin(u)*math.cos(v)*(.82 if math.cos(v) > 0 else 1.))
    U = np.linspace(0, math.pi, 11); Vv = [math.radians(a) for a in (1.0, 27, 54, 80)]
    with pris(p):
        for R_, m_, inv, suf in ((16.65, mat, False, ''), (16.3, 'fer_noir', True, '_revers')):
            V = [P(u, v, R_) for u in U for v in Vv]; F = []
            for i in range(10):
                for j in range(3):
                    k = i*4+j; f = (k, k+4, k+5, k+1)
                    F.append(f if (s > 0) == inv else f[::-1])
            maillage(nom+suf, V, F, m_, lisse=60)
        tuyau(nom+'_ourlet', [P(u, Vv[0], 16.6) for u in U], .5, 'laiton' if s < 0 else 'laiton_mat', lisse=False, n=4)
        clou([P(u, Vv[2], 16.7) for u in U[2:9:2]], [(P(u, Vv[2])-C).normalized() for u in U[2:9:2]], .4, 'acier')
        for sx in (-1, 1): tour('Oreille', [(2.5, 16.4), (2.5, 17.0), (0, 17.0)], repere(C, UX*sx), 'laiton_mat', 9)
    bpy.context.view_layer.update(); tourner(p, x=-s*ouvert); bpy.context.view_layer.update(); p['repos'] = [list(r) for r in p.matrix_local]
    return p
haut = paupiere('volet_haut', 1, 'laiton', OH)
bas_ = paupiere('volet_bas', -1, 'laiton_mat', OB)
with pris(site):     # ressort d'ouverture, côté gauche
    tuyau('Ressort', [L(-17.3-.5*math.cos(u*22), -3-8*u+.5*math.sin(u*22), -4.5) for u in np.linspace(0, 1, 13)], .2, 'acier', lisse=False, n=3)
    barre('Patte_ressort', L(-13.6, -10.6, -4.5), L(-17.4, -11, -4.5), .3, 'bronze', n=4)
    barre('Queue_volet', L(-17.3, 0, 0), L(-17.3, -3, -4.5), .4, 'acier', n=4)

# ================================ 8. liaisons, levier à came, usure
with pris(site):
    barre('Levier_volet', C+V3((-18.6, 0, 0)), L(-17.6, -9.5, -1.0), .4, 'acier', n=5)
tuyau('Gaine_cadran', [(-6.5, -60.6, 17), (-12.5, -56, 24), (-13.0, -61, 30), L(-9, -6, -7.6)], .5, 'mailles', n=5, parent=None) if False else None
with pris(lacet):
    tuyau('Gaine_lame', [(-4, -61, 18), (-5, -55, 28), L(0, -1.4, -10.0)], .75, 'bitume', n=5)
    tour('Presse_gaine', [(1.1, 0), (1.1, 1.2), (.8, 1.5)], repere((-4, -60.4, 17), (0, .6, .8)), 'laiton', 8)
for x, y, z in ((0, -46, 2.6), (0, -22, 2.6)):
    pass
tete((0, -56, 2.4), UZ, .5)
# crochet de la cape des Souffleurs : un anneau sous la potence
tour('Anneau', [(1.2, -.3), (1.8, -.3), (1.8, .3), (1.2, .3), (1.2, -.3)], repere((0, -27, -3.8), UX), 'fer_noir', 8)

# ================================ 9. ANCRES ET EMETTEURS
ancre('regard', L(0, 0, 10.5), N, parent=site)
ancre('prise_courant', (-4.8, -4.5, 9.0), (0, -1, 0))
ancre('interaction', (0, -66, -15.5), (0, -1, 0), action='decrocher_jeton')
ancre('interaction', (3.0, -63.0, 4.6), (0, -1, 0), action='graisser')
ancre('accroche', (0, -27, -5.4), (0, 0, -1), sorte='cape')
vapeur(L(0, -16.0, 1.0), (0, 0, -1), debit=.1, taille=.02, vitesse=.6, genre='goutte', rythme=.2, parent=site)

# ================================ 10. CYCLES
ratio = 224./12.
def E(u): u = max(0., min(1., u)); return u*u*(3-2*u)
def cran(t, T, angles, d=.75):
    """angle de lacet : un arrêt de T/len par position, mouvement bref avec léger rebond"""
    n = len(angles); s = (t % 1.)*T; D = T/n; k = int(s//D) % n; u = s-int(s//D)*D
    a0 = angles[k-1]; a1 = angles[k]
    if u < d: x = u/d; return a0+(a1-a0)*E(x)*1.0+(a1-a0)*.06*math.sin(math.pi*max(0, (x-.6)/.4))
    return a1
def tete_pose(a, incl=0., volet=0., aigu=0., coup=0., jeton=0., obtu=0.):
    tourner(lacet, z=a); tourner(pign, z=-a*ratio)
    tourner(site, x=incl)
    tourner(haut, x=OH*volet); tourner(bas_, x=-OB*volet)
    tourner(aig, z=-aigu)
    tourner(marteau, y=-coup*19)
    placer(jet, dz=-jeton); tourner(det, z=70*min(1., jeton*2.))
    tourner(obt, z=obtu)
def repos(t):
    a = cran((t+1.2/24.) % 1., 24., [0., -38., 57., -66.])
    s = t*24.; tic = s % 6.
    # pendant l'arrêt, la lame chauffe : l'aiguille grimpe un peu puis retombe
    aigu = 22*E((tic-.8)/4.6)*(1-E((tic-5.5)/.5))
    # la paupière lourde cligne une fois par tour
    v = .0 if not 14.0 < s < 14.7 else math.sin(math.pi*(s-14.0)/.7)
    tete_pose(a, incl=3.5*math.sin(2*math.pi*t*4+.0)*0+(4 if 6 <= s < 12 else -3 if 18 <= s < 23 else 0)*E(min(1, tic/.7)), volet=v, aigu=aigu)
cycle('repos', 24., repos)
def travail(t):
    s = t*6.
    a = 26*E(s/.6)*(1-E((s-5.2)/.8))
    incl = 9*E((s-.1)/.6)*(1-E((s-5.2)/.8))
    aigu = 112*E((s-.7)/1.1)*(1-E((s-4.4)/1.0))
    coup = E((s-1.9)/.12)*(1-E((s-2.15)/.35))
    jeton = 6.0*E((s-2.3)/.35)*(1-E((s-5.6)/.01))
    if s >= 5.6: jeton = 0.
    ob = 0.
    for t0 in (2.5, 3.0, 3.5):                       # trois éclats du phare
        if t0 <= s < t0+.3: ob = 0.
    ob = -100*(E((s-2.2)/.15)-E((s-2.55)/.1)+E((s-2.8)/.1)-E((s-3.1)/.1)+E((s-3.35)/.1)-E((s-4.6)/.25))
    v = max(0., math.sin(math.pi*(s-3.9)/.35)) if 3.9 < s < 4.25 else (math.sin(math.pi*(s-4.35)/.35) if 4.35 < s < 4.7 else 0.)
    tete_pose(a, incl=incl, volet=v, aigu=aigu, coup=coup, jeton=jeton, obtu=-ob if False else ob)
cycle('travail', 6., travail)
def parle(t):
    s = t*3.; v = 0.
    for t0, d, h in ((.2, .25, 1.), (.55, .25, 1.), (1.4, .5, .6), (2.3, .2, 1.)):
        if t0 < s < t0+d: v = h*math.sin(math.pi*(s-t0)/d)
    tete_pose(0., volet=v)
cycle('parle', 3., parle)
def peur(t):
    k = E(t/.18)*(1-E((t-.82)/.18))
    tete_pose(-12*k+1.5*onde(t, 9)*k, incl=-34*k, volet=.55*k+.04*onde(t, 11)*k, aigu=40*k)
cycle('peur', 4., peur)
def froid(t):
    k = .5-.5*math.cos(2*math.pi*t)
    tete_pose(5*k, incl=7*k, volet=.38*k, aigu=-10*k)
cycle('froid', 9., froid)

exporter(dict(titre='Œil de rue', espece='fixe de surveillance', metier='compte les corps trop tièdes', fiche='docs/bestiaire/ordre-et-police/oeil-de-rue.md'), au_sol=False, taille=(0, 90, 0))
