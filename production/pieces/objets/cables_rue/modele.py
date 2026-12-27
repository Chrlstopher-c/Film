# Câbles de rue : botte de câbles et de fines conduites tendue d'une façade à l'autre (ENE-ELEC-CAB-03, câble sous plomb).
# Gauche (x = -480) : côté salle, le courant entre par des pipes de porcelaine. Droite : côté postes.
# Porteur d'acier (tendu au tendeur à lanterne) -> câble sous plomb agrafé + tuyau de vapeur calorifugé pendu à trois tiges.
# Fils nus et isolés ligaturés sur cloches de porcelaine, deux peignes de fonte à bagues qui tiennent la botte,
# un départ coupé pour impayé qui pend, un piquage de Souffleurs, un manchon de réparation, une purge au point bas.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('cables_rue', 'objet')

# ---------------- outils
def chainette(noeuds, fleches, pas=40.):
    """noeuds : points portés ; fleches : flèche de chaque travée. Rend le tracé (parabole, indiscernable de la chaînette)"""
    out = [V3(noeuds[0])]
    for a, b, f in zip(noeuds, noeuds[1:], fleches):
        a, b = V3(a), V3(b); k = max(3, int(round(abs(b.x-a.x)/pas)))
        for t in np.linspace(0, 1, k+1)[1:]: out.append(a.lerp(b, float(t))-UZ*(4*f*t*(1-t)))
    return out
def a_x(P, x):
    """point du tracé à l'abscisse x"""
    for a, b in zip(P, P[1:]):
        if a.x <= x <= b.x: return a.lerp(b, (x-a.x)/max(b.x-a.x, 1e-6))
    return V3(P[-1])
def fil(nom, P, r, mat, n=5): return tuyau(nom, P, r, mat, lisse=False, n=n)
def bague(p, axe, ri, e, l, mat, n=6, nom='Bague'):
    return tour(nom, [(ri, -l/2), (ri+e, 0), (ri, l/2)], repere(p, axe), mat, n)
# budget serré (5 000 triangles) : barres, blocs et boulons réduits à ce qui se voit
def tige(nom, a, b, r, mat, n=4): return tuyau(nom, [V3(a), V3(b)], r, mat, lisse=False, n=n)
def bloc(nom, centre, dims, mat, Mx=None):
    h = V3(dims)/2; V = [(sx*h.x, sy*h.y, sz*h.z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat)
    o.matrix_world = (Mx if Mx is not None else Matrix.Identity(4))@Matrix.Translation(V3(centre)); return o
def cercle_(p, axe, r, l, mat, n=7, nom='Collier'): return tour(nom, [(r*.74, -l/2), (r*1.04, -l*.28), (r*1.04, l/2)], repere(p, axe), mat, n)   # une seule peau, lèvre rentrée : elle mord ce qu'elle serre
def boulon(p, n, r, mat='acier'):
    V = [(sx*r*k, sy*r*k, z) for k, z in ((1.1, -r*.3), (.85, r*.9)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = maillage('Boulon', V, [(4,5,6,7)]+[(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], mat); o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return o
def grave(txt, Mx, h, mat='encre'):
    o = texte(txt, Mx, h, mat, ep=0); o.data.resolution_u = 2; return o

# ---------------- le porteur (acier), ses deux yeux et son tendeur
MG, MD = V3((-477, 0, 97)), V3((477, 0, 80))
P_m = chainette([MG, MD], [40], 68)
def m(x): return a_x(P_m, x)
T0, T1 = 318., 366.                                     # tendeur à lanterne
fil('Porteur', [p for p in P_m if p.x < T0]+[m(T0)], .75, 'acier', 4)
fil('Porteur', [m(T1)]+[p for p in P_m if p.x > T1], .75, 'acier', 4)
u = (m(T1)-m(T0)).normalized()
for dz in (1.9, -1.9): tige('Joue_tendeur', m(T0)+u*6+UZ*dz, m(T1)-u*6+UZ*dz, .65, 'fer_noir')
for x, s in ((T0, 1), (T1, -1)):
    p = m(x)+u*7*s
    bloc('Ecrou_tendeur', (0,0,0), (4, 3.2, 5.4), 'fonte', base3(p, u, UZ))
    tige('Vis_tendeur', m(x)-u*s*1, p+u*s*6, 1.05, 'acier_poli', 5)

# ---------------- les deux consoles
X = 463.                                                # plan des traverses
BRAS = {-1: (80., 50.), 1: (63., 34.)}                  # hauteur des deux traverses
for s in (-1, 1):
    zh, zb = BRAS[s]; z0, z1 = zb-28, zh+26
    ct = [(-17, z0), (17, z0), (22, z0+9), (22, z1-22), (8, z1-9), (8, z1), (-8, z1), (-8, z1-9), (-20, z1-19), (-20, z0+6)]
    plaque('Platine', [[(y, z) for y, z in ct]], 1.6, base3((s*479.2, 0, 0), UY, UX), 'fonte', 0)
    for y, z in ((-15, z0+6), (-4, z1-4), (16, z1-23)): boulon((s*478.5, y, z), (-s,0,0), 1.4)
    for z in (zh, zb):
        bloc('Traverse', (s*X, 0, z), (4.6, 78, 4.6), 'fer_noir')
        for y in (-11, 11): bloc('Bras', (s*(X+7.8), y, z), (15.6, 2.4, 3.4), 'fer_noir')
    for y in (-11, 11): tige('Jambe', (s*478.8, y, zb-22), (s*(X+1), y, zb-1.5), 1.3, 'fer_noir')
    # oeil du porteur
    M_ = MG if s < 0 else MD
    tige('Oeil', (s*479, 0, M_.z), M_, 1.1, 'acier')

# pipes de porcelaine dans les murs : le bec regarde en bas pour que l'eau ne remonte pas
def pipe_mur(s, y, z, r):
    tour('Pipe', [(r*1.9, -.3), (r*1.25, 6.2), (r*.7, 6.0)], repere((s*479, y, z), (-s, 0, -.25)), 'porcelaine', 5)
    return V3((s*475, y, z-.9))

# cloches de porcelaine sur tige, et fils ligaturés dans leur gorge
def cloche(s, y, niveau):
    z = BRAS[s][niveau]+2.3; p = V3((s*X, y, z))
    tour('Cloche', [(2.0, -.4), (3.8, 1.6), (1.75, 5.6), (2.7, 6.8), (0, 8.7)], repere(p, UZ), 'porcelaine', 6)
    return p+UZ*5.6
def depart(s, y, niveau, r, mat, yw, zw, lien='cuivre'):
    """cloche + ligature + bretelle jusqu'à la pipe du mur. Rend le point où le fil quitte la gorge"""
    g = cloche(s, y, niveau); d = -1 if y > 0 else 1; q = g+V3((0, d*(1.7+r), 0))
    cercle_(g+UZ*.1, UZ, 2.0+r*1.6, 1.4, lien, 6, 'Ligature')
    w = pipe_mur(s, yw, zw, r)
    fil('Bretelle', [q, V3((s*(X+7), (y+yw)/2, min(q.z, zw)-9)), w+V3((-s*2, 0, -1.8)), w+V3((s*3, 0, .6))], r, mat, 3)
    return q

# ---------------- peignes de fonte : ce qui fait la botte
XA, XB = -196., 232.
def trou_de(x, dy, dz): return m(x)+V3((0, dy, dz))
def peigne(x, trous, contour):
    c = m(x)
    plaque('Peigne', [[(y, z) for y, z in contour]]+[cercle(y, z, r+.7, 6) for y, z, r in trous], 1.4, base3((c.x, 0, c.z), UY, UX), 'fonte', 0)
    for y, z, r in trous: tour('Bague_peigne', [(r*.75, -1.6), (r*.93+1.15, 1.6)], repere(c+V3((0, y, z)), UX), 'porcelaine', 6)
peigne(XA, [(0, -9, 2.2), (-8, -5, 1.45), (8, -17, 1.5)], [(-12.5, -8), (-6, 2), (6, 2), (5, -8), (13, -13), (12, -22), (2, -22), (-3, -13), (-10, -11)])
peigne(XB, [(0, -9, 2.2), (-8, -5, 1.45), (-7, -18, 1.1)], [(-13, -6), (-7, 2), (6, 2), (5, -14), (-3, -23), (-11, -23), (-12, -13)])

# ---------------- câble sous plomb : des murs au porteur, agrafé
wg = pipe_mur(-1, -3, 68, 2.2); wd = pipe_mur(1, -3, 54, 2.2)
def sous(x): return m(x)-UZ*9
P_pb = [wg+V3((-2.5, 0, .7)), wg, V3((-462, -2, 66)), V3((-447, -1, 76)), sous(-425)]
P_pb += [sous(p.x) for p in P_m[::2] if -390 < p.x < 390]+[sous(425), V3((447, -1, 64)), V3((462, -2, 53)), wd, wd+V3((2.5, 0, .7))]
fil('Cable_plomb', P_pb, 2.2, 'zinc', 6)
for i, x in enumerate((-418, -340, -131, -20, 150, 290, 410)):
    a, b = m(x), sous(x)
    bloc('Agrafe', (a+b)/2, (3.0 if i != 4 else 1.2, 4.9, (a.z-b.z)+3.4), 'tole' if i != 4 else 'cuivre')   # l'une d'elles : un fil de cuivre, pas l'agrafe réglementaire
# manchon de plomb étamé : entaille rebouchée
c = sous(-96); tour('Manchon_etain', [(2.1, -8), (3.6, -3), (2.9, 2), (3.3, 6), (2.1, 8)], repere(c, m(-80)-m(-112)), 'fer_blanc', 6)

# ---------------- vapeur fine calorifugée, pendue au porteur par trois tiges
SUSP = [(-268., 34.), (-8., 33.), (262., 34.)]
NV = [V3((-477, 15, 36))]+[m(x)+V3((0, 9, -d)) for x, d in SUSP]+[V3((477, 15, 19))]
P_v = chainette(NV, [6, 9, 9, 6], 92)
fil('Vapeur', P_v, 3.4, 'toile', 6)
for (x, d), p in zip(SUSP, NV[1:-1]):
    h = m(x)
    cercle_(h, m(x+10)-m(x-10), 1.3, 2.6, 'fer_noir', 4, 'Crochet')
    tuyau('Tige_susp', [h, h+V3((0, 9, -3)), p+UZ*3.4], .65, 'fer_noir', lisse=False, n=4)
    cercle_(p, UX, 3.8, 4.5, 'fer_noir', 7, 'Berceau'); boulon(p+V3((0, -3.4, 0)), -UY, .9)
for x in (-405, -335, -180, 100, 178, 390):   # feuillards qui serrent la toile
    cercle_(a_x(P_v, x), a_x(P_v, x+8)-a_x(P_v, x-8), 3.55, 1.8, 'acier', 6, 'Feuillard')
fil('Pansement_corps', [a_x(P_v, -148), a_x(P_v, -122)], 3.95, 'laine_laitier', 6)   # pansement de toile neuve
for s, z in ((-1, 36), (1, 19)):
    tour('Bride_mur', [(6.6, -.4), (6.6, 1.4), (4.6, 1.8), (3.3, 4)], repere((s*479, 15, z), (-s,0,0)), 'fonte', 6)
    for a in (45, 225): boulon((s*477.6, 15+5.6*math.cos(math.radians(a)), z+5.6*math.sin(math.radians(a))), (-s,0,0), .8)
# purge au point bas : le condensat doit sortir, sinon il gèle et fend le tuyau
pb = min((p for p in P_v if -150 < p.x < 200), key=lambda p: p.z); c = V3((pb.x, pb.y, pb.z))
bague(c, UX, 3.25, 1.4, 6.5, 'bronze', 7, 'Te_purge')
tour('Purgeur', [(1.9, 0), (1.9, 4.2), (2.6, 4.6), (2.6, 8.2), (1.2, 8.8), (1.0, 12.8), (.55, 13.2)], repere(c-UZ*3.8, -UZ), 'laiton', 6)
v = c-UZ*10.2
tige('Tige_volant', v, v-UY*6.4, .55, 'acier_poli')
F = repere(v-UY*6.2, -UY)
tuyau('Volant_purge', [F@V3((3.8*math.cos(a), 3.8*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, 9)], .6, 'peinture_rouge', lisse=False, n=4, bouts=False)
for a in (0, math.pi/2): tige('Rayon', F@V3((3.8*math.cos(a), 3.8*math.sin(a), 0)), F@V3((-3.8*math.cos(a), -3.8*math.sin(a), 0)), .4, 'peinture_rouge')
bec = c-UZ*17
for dx, L, r in ((0, 19, 1.5), (-2.2, 10, 1.0), (1.9, 6, .8)):   # glaçons sous le bec et le corps
    tour('Glacon', [(r, 0), (r*.62, L*.35), (r*.4, L*.45), (.04, L)], repere(bec+V3((dx, 0, .6 if not dx else 5.0)), -UZ), 'verre', 4)
vapeur(bec-UZ*13, -UZ, debit=.3, taille=.03, vitesse=.2, genre='goutte', rythme=.4)
vapeur(bec, (0, -.3, -1), debit=.5, taille=.1, vitesse=.6, rythme=.12)

# ---------------- les fils sur cloches
# B : départ isolé au bitume, rabouté : la moitié droite n'est plus que de la toile grise
qg = depart(-1, -31, 0, 1.45, 'bitume', -13, 74); qd = depart(1, -29, 0, 1.45, 'toile', -13, 58)
P_b = chainette([qg, trou_de(XA, -8, -5), trou_de(XB, -8, -5), qd], [25, 66, 22], 66)
xr = -52.; pr = a_x(P_b, xr)
fil('Fil_B', [p for p in P_b if p.x < xr]+[pr], 1.65, 'bitume', 4)
fil('Fil_B_greffe', [pr]+[p for p in P_b if p.x > xr], 1.5, 'toile', 4)
t = (a_x(P_b, xr+10)-a_x(P_b, xr-10)).normalized()
tour('Raccord', [(1.3, -9), (2.4, -7.5), (2.0, -5), (2.0, 5), (2.4, 7.5), (1.2, 9)], repere(pr, t), 'cuivre', 6)
for k in (-6.6, 6.6): boulon(pr+t*k+V3((0, -1.9, 0)), -UY, .8)
# C : fil de cuivre nu, raide, tout en haut
qg = depart(-1, 31, 0, .6, 'cuivre', 4, 92, 'acier'); qd = depart(1, 29, 0, .6, 'cuivre', 4, 76, 'acier')
P_c = chainette([qg, qd], [27], 80); fil('Fil_C', P_c, .9, 'cuivre', 3)
# D : la grande boucle molle, posée sans peigne jusqu'à XB
qg = depart(-1, -24, 1, 1.1, 'bitume', -11, 42); qd = depart(1, -31, 1, 1.1, 'bitume', -11, 28)
P_d = chainette([qg, trou_de(XB, -7, -18), qd], [80, 17], 58); fil('Fil_D', P_d, 1.55, 'bitume', 4)

# ---------------- conduite de cuivre (air des outils) : rigide, raccords à écrous tous les trois mètres
za, zb_ = 57, 41
P_a = chainette([V3((-478, 6, za)), trou_de(XA, 8, -17), V3((478, 6, zb_))], [9, 50], 74)
fil('Conduite_air', P_a, 1.8, 'cuivre', 4)
for x, mat in ((-330, 'laiton'), (-30, 'laiton'), (258, 'fonte')):
    cercle_(a_x(P_a, x), a_x(P_a, x+8)-a_x(P_a, x-8), 2.4, 6, mat, 6, 'Raccord_air')
for s, z in ((-1, za), (1, zb_)): tour('Bride_air', [(3.4, -.3), (3.4, 1.2), (2.2, 1.6), (1.4, 3.5)], repere((s*479, 6, z), (-s,0,0)), 'laiton_mat', 5)

# ---------------- le départ coupé
qg = depart(-1, 25, 1, 1.5, 'zinc', 6, 40)
XC = 96.; C0 = m(XC)+V3((0, 4.6, -4))
P_f = chainette([qg, C0], [52], 70); fil('Cable_coupe', P_f, 1.5, 'zinc', 4)
bague(m(XC), UX, .65, 1.0, 3, 'fer_noir', 5, 'Crochet'); tige('Pendard', m(XC), C0+UZ*1.2, .55, 'fer_noir')
bague(C0, UX, 1.4, .9, 3.4, 'fer_noir', 6, 'Collier_coupe'); boulon(C0+V3((0, -2.0, 0)), -UY, .7)
pendant = pivot('pendant', C0, None, (0, 1, 0), (1, 0, 0))
with pris(pendant):
    Q = [C0, C0+V3((9, .6, -7)), C0+V3((13, 1.5, -26)), C0+V3((12, 2.5, -56)), C0+V3((16, 3, -88)), C0+V3((22, 1, -112)), C0+V3((21, -1, -128))]
    fil('Bout_coupe', Q, 1.5, 'zinc', 5)
    e = Q[-1]; d = (Q[-1]-Q[-2]).normalized()
    # gaine de plomb éclatée, toile, bitume, puis les brins de cuivre
    tour('Gaine_ouverte', [(1.4, -1), (2.1, 1.6), (2.6, 3.4), (1.9, 2.6)], repere(e, d), 'zinc', 6)
    tour('Toile_nue', [(1.55, 0), (1.55, 5.2), (1.1, 5.8)], repere(e, d), 'toile', 6)
    tour('Bitume_nu', [(1.15, 5), (1.1, 8), (0, 8.4)], repere(e, d), 'bitume', 5)
    s_ = d.orthogonal().normalized()
    for i in range(5):
        r_ = Matrix.Rotation(i*1.26+.2, 4, d)@s_; L = (8, 12, 7, 13, 9)[i]
        tuyau('Brin', [e+d*7+r_*.5, e+d*(8+L*.45)+r_*(1.2+L*.18), e+d*(8+L*.8)+r_*(1.6+L*.42)-d*(i % 3)], .28, 'cuivre', lisse=False, n=3)
    # plomb de la Fonderie et plaque : la coupure est signée
    a = Q[3]; bague(a, Q[4]-Q[2], 1.35, .65, 1.4, 'acier', 6, 'Fil_scelle')
    g = a+V3((-7.5, -2.6, -11))
    for x in (-5, 5): tuyau('Fil_plaque', [a+V3((x*.1, -1.6, 0)), g+V3((x, 0, 6.6))], .22, 'acier', lisse=False, n=4)
    F = base3(g, UX, -UY)
    plaque('Plaque_coupe', [[(-10, -7.5), (10, -7.5), (10, 5.5), (7, 8), (-7, 8), (-10, 5.5)], cercle(-5, 6.2, .7, 6), cercle(5, 6.2, .7, 6)], .5, F, 'email_blanc', 0)
    bloc('Bandeau', (0, 3, .28), (18.4, 4.6, .14), 'peinture_rouge', F)
    grave('COUPÉ', F@Matrix.Translation((0, 3, .55)), 3.9, 'email_blanc')
    grave('IMPAYÉ', F@Matrix.Translation((0, -2.2, .42)), 3.7)
    tour('Plomb', [(0, -.5), (1.6, -.4), (1.6, .5), (0, .7)], repere(a+V3((2.6, -1.4, -3.2)), -UY), 'zinc', 6)
    tuyau('Fil_plomb', [a+V3((.4, -1.5, -.3)), a+V3((2.6, -1.4, -2))], .2, 'acier', lisse=False, n=3)
# l'autre moitié, restée chez l'abonné
qd = depart(1, 27, 1, 1.5, 'zinc', 6, 27)
moignon = pivot('moignon', qd+V3((-22, 0, -10)), None, (0, 1, 0), (1, 0, 0))
fil('Depart_coupe', [qd, qd+V3((-10, -.3, -3)), qd+V3((-22, 0, -10))], 1.5, 'zinc', 5)
with pris(moignon):
    a = qd+V3((-22, 0, -10)); S = [a, a+V3((-13, 0, -14)), a+V3((-19, 0, -33)), a+V3((-20, 0, -50))]
    fil('Moignon', S, 1.5, 'zinc', 5)
    tour('Capot_bitume', [(1.3, -2), (2.3, .5), (2.0, 3.2), (0, 4.2)], repere(S[-1], -UZ), 'bitume', 6)
    bague(S[-1]-UZ*.8, UZ, 1.9, .65, 1.2, 'cuivre', 6, 'Ligature_capot')

# ---------------- le piquage des Souffleurs : une pince à dents sur le cuivre nu, un fil fin qui rentre chez quelqu'un
xp = 302.; c = a_x(P_c, xp)
for s in (1, -1):
    pts = [(-4.5, s*.45), (-3, s*1.5), (-1.5, s*.45), (0, s*1.5), (1.5, s*.45), (3, s*2.2), (9, s*4.2), (9, s*5.6), (1.5, s*4), (-3.5, s*3.2)]
    plaque('Machoire', [pts[::-s]], 1.3, base3(c, UX, -UY), 'acier' if s > 0 else 'tole_rouillee', 0)
tour('Axe_pince', [(0, -1.3), (.9, -1.2), (.9, 1.2), (0, 1.3)], repere(c+V3((2.4, 0, 0)), UY), 'laiton', 5)
qp = c+V3((8.6, 0, -4.6)); wp = V3((478.8, 20, 44))
tuyau('Fil_vole', chainette([qp, V3((398, 25, 12)), V3((455, 23, 36)), wp], [12, 4, 2], 46), .32, 'cuivre', lisse=False, n=3)
vapeur(c, (0, -.2, -1), debit=.25, taille=.03, vitesse=1.1, genre='etincelles', rythme=.15)

# ---------------- étiquettes pendues à leur boucle de fil (numéro de salle et de départ, frappé)
def etiquette(P, x, r, contour, mat, lignes, chute=7.):
    a = a_x(P, x); t = a_x(P, x+8)-a_x(P, x-8)
    p = pivot('etiquette', a, None, (0, 1, 0), (1, 0, 0))
    with pris(p):
        cercle_(a, t, r+.25, 1.2, 'acier', 5, 'Boucle')
        g = a+V3((0, -r-.3, -r-chute))
        tuyau('Attache', [a+V3((0, -r+.25, -.2)), g+V3((0, 0, chute*.35))], .22, 'acier', lisse=False, n=3)
        F = base3(g, UX, -UY); plaque('Etiquette', [contour], .35, F, mat, 0)
        for txt, y, h in lignes: grave(txt, F@Matrix.Translation((0, y, .34)), h)
    return p
h6 = [(7.5*math.cos(a), 7.5*math.sin(a)-2.5) for a in np.linspace(math.pi/2, math.pi/2+2*math.pi, 11)[:-1]]
e1 = etiquette(P_pb, -300, 2.2, h6, 'laiton', [('41', -.4, 4.6), ('D 6', -5.3, 3.2)])
e2 = etiquette(P_b, XB-58, 1.45, [(-6, -9), (6, -9), (6, 1.5), (3.5, 4), (-3.5, 4), (-6, 1.5)], 'zinc', [('110 V', -3.4, 3.4)], 6)
e3 = etiquette(P_d, -300, 1.1, [(-4, -5), (4, -6), (5, 2), (0, 4), (-4, 2)], 'laiton_mat', [('6·88', -1.6, 2.6)], 5)

# plaque de pose sur la console de la salle
F = base3((-X, -12.3, 50), UX, -UY); bloc('Plaque_pose', (0, -.2, .1), (12, 3.2, .5), 'laiton_mat', F)
grave('41-6', F@Matrix.Translation((0, -.2, .52)), 2.4)

# ---------------- ancres
ancre('accroche', (-479, 0, 60), (-1, 0, 0), pour='façade', bout='salle')
ancre('accroche', (479, 0, 46), (1, 0, 0), pour='façade', bout='postes')
ancre('accroche', tuple(sous(40)-UZ*2.4), (0, 0, -1), pour='lanterne')

# ---------------- le vent : le bout coupé balance, les plaques suivent
def pose(t):
    tourner(pendant, z=3.5*onde(t)+1.2*onde(t, 2, .3), x=1.6*onde(t, 1, .25))
    tourner(moignon, z=5*onde(t, 1, .4))
    for i, p in enumerate((e1, e2, e3)): tourner(p, x=7*onde(t, 2, i*.31), z=2*onde(t, 1, i*.2))
cycle('repos', 5.0, pose)
exporter(dict(titre='Câbles de rue', resume='Une botte de fils et de conduites d\'une façade à l\'autre ; un départ coupé pour impayé pend au milieu.', fiche='docs/energie/reseau-electrique/cables-et-tableaux.md'), au_sol=False, taille=(960, 0, 0), tolerer=('Texte',))
