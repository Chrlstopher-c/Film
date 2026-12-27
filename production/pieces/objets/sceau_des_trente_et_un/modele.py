# Sceau des Trente et Un (POL-GOU-02) : presse d'essai, copie d'exercice de la maison de la grille.
# Énergie : le bras qui tourne la manivelle de 300. Transformation : roue d'acier de 31 logements au module 8, crémaillère
# de 40 dents ; chaque dent montée fait descendre la presse d'un pas (25,1 mm), un logement vide la laisse tenue par le
# cliquet. Seize dents font les 402 mm de course. Mouvement : translation de la matrice sur le cuivre, relevée par la
# bascule à contrepoids. Chaleur perdue : frottement aux guides et choc du saut. Entretien : godets graisseurs, clavettes
# de rechange, éclisse sur le col de cygne fêlé.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('sceau_des_trente_et_un', 'objet')
rng = np.random.default_rng(31)
co, si, pi = math.cos, math.sin, math.pi

def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):      # tête carrée ou fendue, sans rondelle
    Mv = repere(p, n); o = [boite('Vis', (0, 0, r*.3), (1.6*r, 1.6*r, r*.8), mat, 0, Mx=Mv, sans='-z')]
    if tete == 'fendue': boite('Fente_vis', (0, 0, r*.72), (1.6*r, r*.35, r*.12), 'trou', 0, Mx=Mv, sans='-z')
# poinçon : chaque lettre est faite de coups droits (grille 2 x 4)
TRAITS = {'A':'0004 0424 2420 0222', 'C':'2404 0400 0020', 'D':'0004 0414 1423 2321 2110 1000', 'E':'2404 0400 0020 0212',
 'G':'2404 0400 0020 2022 2212', 'H':'0004 2024 0222', 'I':'1014', 'L':'0400 0020', 'M':'0004 0412 1224 2420', 'N':'0004 0420 2024',
 'O':'0004 0424 2420 2000', 'P':'0004 0424 2422 2202', 'R':'0004 0424 2422 2202 0220', 'S':'2404 0402 0222 2220 2000', 'T':'0424 1410', 'X':'0024 0420', 'U':'0400 0020 2024',
 '0':'0004 0424 2420 2000', '1':'1014 0314', '2':'0424 2422 2202 0200 0020', '3':'0424 2420 2000 0222', '4':'0402 0222 2420', '5':'2404 0402 0222 2220 2000',
 '6':'2404 0400 0020 2022 2202', '7':'0424 2410', '8':'0004 0424 2420 2000 0222', '9':'2000 2024 2404 0402 0222'}
def frappe(txt, x, z, y, h, mat='encre', ang=0.0):
    """mot centré en (x, z) sur la face y, lettres de hauteur h"""
    u = h/4; pas = 3.1*u; L = pas*len(txt)-1.1*u; ca, sa = co(ang), si(ang); V_, F = [], []
    for i, c in enumerate(txt):
        for t in TRAITS.get(c, '').split():
            ax, az, bx, bz = (int(k) for k in t); A = V3((i*pas-L/2+ax*u, 0, az*u-h/2)); Bb = V3((i*pas-L/2+bx*u, 0, bz*u-h/2))
            d = (Bb-A).normalized(); n = V3((-d.z, 0, d.x))*u*.46; A -= d*u*.3; Bb += d*u*.3; k = len(V_)
            for w_, q_ in enumerate((A-n, Bb-n, Bb+n, A+n)): V_.append((x+q_.x*ca-q_.z*sa, y+(.033 if w_ >= 2 else 0), z+q_.x*sa+q_.z*ca))
            F.append((k, k+1, k+2, k+3))
    if V_: maillage('Poincon', V_, F, mat)

_boite = boite
def boite(nom, centre, dims, mat, biseau=0, Mx=None, sans=''):         # arêtes vives : un pavé de douze triangles
    if biseau >= .5: return _boite(nom, centre, dims, mat, biseau, Mx, sans)
    c, h = V3(centre), V3(dims)/2
    V_ = [c+V3((h.x*i, h.y*j, h.z*k)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    if Mx is not None: V_ = [Mx@v for v in V_]
    F = {'-x': (0, 1, 3, 2), '+x': (4, 6, 7, 5), '-y': (0, 4, 5, 1), '+y': (2, 3, 7, 6), '-z': (0, 2, 6, 4), '+z': (1, 5, 7, 3)}
    return maillage(nom, V_, [f for k_, f in F.items() if k_ not in sans], mat)
_barre = barre
def barre(nom, a, b, r, mat, bv=0, n=None):
    return _barre(nom, a, b, r, mat, bv if bv >= .5 else 0, n=min(n or 8, 10 if r > 4 else 8 if r > 2.2 else 6))
def couronne_vis(Mx, R0, n, r, z=0.0, mat='acier', tete='carree', a0=0.0):
    for k in range(n): a = a0+2*pi*k/n; vis(Mx@V3((R0*co(a), R0*si(a), z)), Mx.to_3x3()@UZ, r, mat, tete)

def av(x, z, y): return base3((x, y, z), UX, -UY)                    # repère de face : x = X, y = Z, z vers l'avant
def face(nom, contours, y, ep, mat, b=0): return plaque(nom, contours, ep, av(0, 0, y), mat, b)
def cyl_y(nom, x, z, y0, y1, r, mat, n=10, b=.12): return barre(nom, (x, y0, z), (x, y1, z), r, mat, b, n=n)
def peau(nom, pts, y, mat):                                            # pastille à une face, vue de l'avant (ou de l'arrière si y > 0 du col)
    return maillage(nom, [(x, y+(.07 if k == 0 else 0), z) for k, (x, z) in enumerate(pts)], [list(range(len(pts)))], mat)
def tache(x, z, y, rx, rz, mat, n=4, ep=.06):
    return peau('Tache', [(x+rx*(1+rng.uniform(-.35, .35))*co(2*pi*k/n), z+rz*(1+rng.uniform(-.35, .35))*si(2*pi*k/n)) for k in range(n)], y+.015, mat)

# ---------------------------------------------------------------- cotes de la denture
M = .8; Z = 31; RP = M*Z/2; P = pi*M; PAS = 360.0/Z
XW, ZW = -14.4, 96.0; XR = XW+RP; ZR = ZW+P/2                        # axe de la roue, ligne primitive de la crémaillère
XD = 22.0; COURSE = 16*P
MONTEES = [0, 1, 3, 5, 7, 8, 10, 13, 15, 17, 19, 21, 23, 25, 27, 29]  # seize logements occupés, quinze vides
LAITON = 8
assert len(MONTEES) == 16

# ---------------------------------------------------------------- table de fonte et ses deux jambages
face_top = [[(-54, -38), (52, -38), (52, 37), (-54, 37)], [(XR-1.0, -2.0), (XR+3.2, -2.0), (XR+3.2, 2.0), (XR-1.0, 2.0)]]
plaque('Table', face_top, 4.0, base3((0, 0, 56), UX, UZ), 'fonte', .5)
for y in (-36.5, 35.5): boite('Ceinture', (-1, y, 51.5), (102, 2.2, 6), 'fonte', .4)
for x in (-44.0, 42.0):
    # jambage : flasque en A ajourée, dans le plan YZ
    plaque('Jambage', [[(-35, 0), (-25, 0), (-20, 16), (0, 27), (20, 16), (25, 0), (35, 0), (31, 30), (33, 54.4), (-33, 54.4), (-31, 30)],
                       [(-25, 34), (-4, 34), (-4, 48), (-27, 48)], [(4, 34), (25, 34), (27, 48), (4, 48)]], 4.0, base3((x, 0, 0), UY, UX), 'fonte', .5)
    for y in (-30, 30):
        boite('Patin', (x, y, 1.2), (9, 12, 2.4), 'fonte', .4)
        vis((x+3.0, y, 2.4), UZ, 1.1, 'fer_noir')
    for y in (-22.0, 22.0): vis((x+(2.0 if x > 0 else -2.0), y, 51.5), UX if x > 0 else -UX, .7, 'acier')
barre('Entretoise', (-44, 24, 14), (42, 24, 14), 1.4, 'fer_noir', n=8)
barre('Entretoise', (-44, -24, 14), (42, -24, 14), 1.4, 'fer_noir', n=8)
boite('Tablette', (24, 0, 16), (34, 49, 1.2), 'tole', .2)
# caisse aux clavettes et aux cales, sur la tablette
boite('Caisse', (28, -10, 20.5), (18, 14, 8), 'tole_rouillee', .5)
boite('Couvercle', (29.5, -8.5, 25.0), (18.6, 14.6, 1.1), 'tole', .3)
for k in range(2):
    barre('Clavette_rechange', (13+k*.4, -16+k*4.2, 17.0), (19, -14.5+k*3.9, 17.0), .45, 'acier', n=5)

# ---------------------------------------------------------------- col de cygne : âme ajourée et deux semelles
ext = [(-41, 57.6), (-40, 80), (-41, 104), (-39, 128), (-31, 142), (-18, 149.2), (8, 149.6), (30, 147), (44, 144), (44, 136)]
intr = [(34, 135.5), (16, 137), (-6, 137.5), (-19, 135), (-27, 126), (-29.5, 108), (-27, 86), (-21, 66), (-12, 57.6)]
face('Col', [ext+intr, [(-36.5, 66), (-28, 66), (-33.5, 84), (-36, 82)], [(-37, 108), (-33.5, 106), (-33.5, 124), (-36, 126)],
             [(-13, 141), (4, 141.5), (4, 145), (-13, 144.5)], [(12, 141.3), (26, 140.5), (26, 143.5), (12, 144.5)]], 9.0, 4.0, 'fonte', .5)
sec = [(-.75, -4.6), (.75, -4.6), (.75, 4.6), (-.75, 4.6)]
def nervure(pts): balayage('Semelle', [(x, 9.0, z) for x, z in pts], sec, 'fonte', haut=UY)
nervure([(x+.5, z-.3) for x, z in ext[:-1]])
nervure(intr)
boite('Pied_col', (-26.5, 9, 58.9), (36, 14, 2.2), 'fonte', .4)
for x in (-42, -30, -18, -11):
    for y in (3.6, 14.4): vis((x, y, 60.0), UZ, .9, 'fer_noir')
# éclisse de fer rivée sur la fêlure du col, à la naissance du cou
Me = base3((-32.6, 6.7, 130.0), (.62, 0, .78), -UY)
boite('Eclisse', (0, 0, 0), (15, 5.4, .9), 'tole_rouillee', .25, Mx=Me)
for dx in (-5.6, -2.0, 2.0, 5.6):
    for dy in (-1.6, 1.6): vis(Me@V3((dx, dy, .45)), -UY, .55, 'acier' if dx < 5 else 'laiton_mat')
tuyau('Felure', [(-38.5, 6.9, 121), (-36, 6.9, 124), (-36.6, 6.9, 125.5)], .14, 'trou', lisse=False, n=4)
tuyau('Felure', [(-27.5, 6.9, 134.5), (-26.2, 6.9, 136.6), (-27, 6.9, 139)], .14, 'trou', lisse=False, n=4)

# ---------------------------------------------------------------- palier de l'arbre et guides de la crémaillère
face('Bras_palier', [capsule(1, 1, 1)] if False else [[(-33, 89), (XW, 90.8), (XW+4.2, 93), (XW+4.2, 99), (XW, 101.2), (-33, 103)],
                                                    [(-26, 93), (-20, 94), (-20, 98), (-26, 99)]], 9.0, 3.0, 'fonte', .4)
cyl_y('Palier', XW, ZW, 2.2, 14.5, 4.2, 'fonte', 14, .4)
cyl_y('Coussinet', XW, ZW, 1.5, 15.3, 2.6, 'bronze', 12)
couronne_vis(repere((XW, 14.5, ZW), UY), 3.4, 4, .55, 0, 'acier', a0=.6)
barre('Graisseur', (XW, 9, ZW+4.0), (XW, 9, ZW+6.0), .55, 'laiton', 0, n=6); barre('Chapeau', (XW, 9, ZW+5.7), (XW, 9, ZW+6.6), .85, 'laiton', 0, n=6)
# guide bas : deux mâchoires de fonte boulonnées à la table, joue avant démontable
for x0 in (XR-4.2, XR+2.9):
    boite('Machoire', (x0+.8 if x0 < XR else x0+.9, 1.6, 62.5), (1.7, 6.8, 9.4), 'fonte', .3)
face('Joue_guide', [[(XR-4.6, 59.5), (XR+5.0, 59.5), (XR+5.0, 64), (XR-4.6, 64)]], -2.0, 1.0, 'fer_noir', .2)
for x in (XR-3.3, XR+3.9): vis((x, -2.5, 61.7), -UY, .65, 'acier')
boite('Semelle_guide', (XR+1.0, 4, 58.7), (13, 10, 1.6), 'fonte', .3)
# guide haut : étrier pendu au col
boite('Etrier', (XR+1.0, 4.6, 135.0), (8.0, 6.0, 7.0), 'fonte', .4)
for x in (XR-2.0, XR+4.0):
    boite('Aile_etrier', (x, .2, 135.0), (1.8, 4.4, 5.0), 'fonte', .25)
face('Joue_guide', [[(XR-3.2, 133), (XR+5.2, 133), (XR+5.2, 137), (XR-3.2, 137)]], -2.3, .8, 'fer_noir', .2)
for x in (XR-2.0, XR+4.0): vis((x, -2.7, 135), -UY, .6, 'acier' if x < XR else 'bronze')

# ---------------------------------------------------------------- colonne-guide de la matrice
barre('Colonne', (41, 0, 58), (41, 0, 139), 1.7, 'acier', n=10)
cyl = lambda nom, z0, z1, r, mat: barre(nom, (41, 0, z0), (41, 0, z1), r, mat, .3, n=10)
cyl('Embase_col', 57.8, 61.5, 3.6, 'fonte'); cyl('Tete_col', 135.0, 141.0, 3.0, 'fonte')
boite('Patte_col', (38.5, 4.8, 139), (8, 9.5, 4.5), 'fonte', .4)
tache(41, 63.5, -1.47, 1.2, 1.6, 'bitume')

# ---------------------------------------------------------------- la roue (pivot 'roue')
R_ = pivot('roue', (XW, 0, ZW), None, -UY)
rr = RP-1.16*M; ra = RP+M; rb = RP*co(math.radians(14.5)); rf = 10.1
def inv(r): q = math.sqrt(max((r/rb)**2-1, 0)); return q-math.atan(q)
demi = pi/(2*Z)*.95+inv(RP)
def pol(r, a, t=0.0): return (XW+r*co(a)-t*si(a), ZW+r*si(a)+t*co(a))     # t : écart tangent
phi = [math.radians((j+.5)*PAS) for j in range(Z)]
with pris(R_):
    jante = []
    for a in phi:
        jante += [pol(rr, a, -.66), pol(rf, a, -.56), pol(rf, a, .56), pol(rr, a, .66)]
    trous = [jante]
    for k in range(4):
        a0 = 2*pi*k/4+.3; a1 = a0+2*pi/4
        trous.append([pol(8.7, a) for a in np.linspace(a0+.13, a1-.13, 4)]+[pol(4.8, a) for a in np.linspace(a1-.24, a0+.24, 2)])
    face('Moyeu_denture', trous, 0, 2.0, 'acier')
    cyl_y('Moyeu', XW, ZW, -2.3, 1.6, 3.5, 'acier', 12, 0)
    cyl_y('Arbre', XW, ZW, -18.5, 16.4, 1.8, 'acier_poli', 10)
    cyl_y('Entretoise_arbre', XW, ZW, -15.6, -2.0, 2.4, 'fer_noir', 10, .2)
    couronne_vis(repere((XW, -2.3, ZW), -UY), 2.8, 4, .42, 0, 'fer_noir', a0=.3)
    # fond des logements vides : ombre et graisse sèche
    for j in range(Z):
        if j not in MONTEES:
            a = phi[j]; peau('Fond_logement', [pol(rf-.02, a, -.5), pol(rf-.02, a, .5), pol(rf+.6, a, .5), pol(rf+.6, a, -.5)], -1.02, 'trou')
    # numéros frappés sur la jante
    for j in range(0, Z):
        x, z = pol(9.45, phi[j]); d = V3((-si(phi[j]-pi/2+pi/2), 0, co(phi[j])))
        if j % 5 == 0: frappe(str(j+1), x, z, -1.03, .85, 'encre', phi[j]-pi/2)
        elif j % 5 in (2, 3):
            peau('Coup', [pol(9.2, phi[j], -.09), pol(9.2, phi[j], .09), pol(9.75, phi[j], .09), pol(9.75, phi[j], -.09)], -1.01, 'trou')
# ---------------------------------------------------------------- les trente et un logements : un pivot par dent
for j in range(Z):
    a = phi[j]; x, z = pol(RP, a)
    D = pivot('dent_%02d' % (j+1), (x, 0, z), R_, -UY)
    if j not in MONTEES:
        ancre('accroche', (XW+(rf+.3)*co(a), -1.1, ZW+(rf+.3)*si(a)), (0, -1, 0), parent=D, sorte='dent', numero=j+1)
        continue
    fl = [rb, ra]
    g = [pol(rf+.02, a, -.6), pol(rr-.05, a, -.65)]+[pol(rr, a-demi)]+[pol(r, a-demi+inv(r)) for r in fl]
    g += [pol(r, a+demi-inv(r)) for r in fl[::-1]]+[pol(rr, a+demi), pol(rr-.05, a, .65), pol(rf+.02, a, .6)]
    with pris(D):
        laiton = j == LAITON
        face('Dent', [g], 0, 2.5 if not laiton else 2.3, 'laiton' if laiton else ('acier_poli' if j % 3 else 'acier'))
        # clavette : un coin passé en travers du talon, tête d'un côté
        K = base3((XW+10.65*co(a), -1.1 if j == 19 else -1.15, ZW+10.65*si(a)), (-si(a), 0, co(a)), -UY)
        if j == 19:                                                    # clavette perdue : un clou replié
            tuyau('Clou_replie', [K@V3((-1.0, 0, 0)), K@V3((.8, 0, .05)), K@V3((1.1, -.7, .1))], .2, 'tole_rouillee', lisse=False, n=4)
        else:
            maillage('Clavette', [K@V3((x_, y_, z_)) for x_, y_ in ((-.95, -.22), (1.3, -.42), (1.3, .46), (-.95, .2)) for z_ in (-.21, .21)], [(0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5), (6, 0, 1, 7), (1, 3, 5, 7)], 'bronze' if laiton else 'fer_noir')
# ---------------------------------------------------------------- manivelle de 300 et son talon
A0 = math.radians(114)
with pris(R_):
    def plat(nom, a, L, r0, r1, y, ep, mat):
        d = V3((co(a), 0, si(a))); n = V3((-si(a), 0, co(a))); c = V3((XW, 0, ZW))
        q = [c+n*r0, c-d*r0*.8, c-n*r0, c+d*L-n*r1, c+d*(L+r1*.9), c+d*L+n*r1]
        face(nom, [[(p.x, p.z) for p in q]], y, ep, mat, .4)
    plat('Manivelle', A0, 30.0, 3.6, 2.3, -16.6, 2.2, 'fer_noir')
    plat('Talon', A0+pi, 10.0, 3.0, 2.0, -16.6, 2.0, 'fer_noir')
    xt, zt = XW-10.5*co(A0), ZW-10.5*si(A0)
    cyl_y('Plomb', xt, zt, -19.3, -13.9, 3.8, 'fonte', 10, .5); vis((xt, -19.3, zt), -UY, 1.0, 'acier')
    cyl_y('Ecrou_arbre', XW, ZW, -19.4, -17.4, 2.3, 'laiton_mat', 6, .25)
    vis((XW, -19.4, ZW), -UY, .9, 'acier', tete='fendue')
    hx, hz = XW+30*co(A0), ZW+30*si(A0)
    cyl_y('Broche', hx, hz, -29.6, -15.6, .8, 'acier', 8)
    tour('Poignee', [(.9, 0), (2.0, .2), (2.0, 1.0), (1.45, 2.4), (1.35, 5.6), (1.9, 8.4), (1.8, 9.2), (.9, 9.4)], repere((hx, -19.0, hz), -UY), 'acier_poli', 8)
    cyl_y('Rondelle', hx, hz, -19.2, -17.4, 2.2, 'bronze', 10, .2)
    cyl_y('Bout_broche', hx, hz, -30.0, -28.3, 1.2, 'fer_noir', 6, .2)
    ancre('main', (hx, -24, hz), (0, -1, 0), parent=R_, cote='droite')

# ---------------------------------------------------------------- la presse : crémaillère, bras, matrice (pivot 'presse')
S = pivot('presse', (XR, 0, ZR), None, None)
with pris(S):
    pr_ = [(-P*20, -2.6)]
    for i in range(40): x = P*(i-20); pr_ += [(x+M*.35, -1.16*M), (x+M*1.05, M), (x+M*2.05, M), (x+M*2.75, -1.16*M)]
    plaque('Cremaillere', [(pr_+[(P*20, -2.6)])[::-1]], 2.2, base3((XR, 0, ZR), UZ, -UY), 'acier', 0)
    boite('Butee_haute', (XR+1.2, 0, ZR+50.4), (2.6, 3.0, 2.0), 'fer_noir', .3)
    boite('Butee_basse', (XR+1.6, 0, ZR-50.4), (3.0, 3.0, 2.0), 'fer_noir', .3)
    # la morsure : trois sauts au même endroit, métal mis à nu et copeaux de rouille
    for dz, rx in ((10*P, .9), (10*P+P, 1.1), (10*P+2.1*P, .7)):
        tache(XR+.55, ZW+dz-.6, -1.14, rx, .45, 'acier_poli', 7)
        tache(XR+1.7, ZW+dz-1.2, -1.13, .7, .8, 'tole_rouillee', 7)
    tache(XR+1.5, 72, -1.13, .7, 7, 'bitume', 10); tache(XR+1.4, 141, -1.13, .8, 3, 'bitume', 9)
    # bras porte-matrice : flasque moulée, moyeu sur la crémaillère, fourreau sur la colonne
    face('Bras', [[(XR+2.2, 108), (XR+2.2, 120), (XR+8, 119), (XD+4, 116.5), (41, 115.5), (41, 110), (XD-6, 109), (XR+9, 106)],
                  [(XR+6, 110.5), (XR+13, 111.5), (XR+13, 114.5), (XR+6, 115.5)]], 0, 2.8, 'fer_noir', .5)
    boite('Chape', (XR+2.6, 0, 114), (2.6, 4.2, 12.5), 'fer_noir', .4)
    for z in (110.5, 117.5): vis((XR+2.6, -2.1, z), -UY, .75, 'acier')
    cyl('Fourreau', 105.5, 119.5, 2.8, 'bronze'); cyl('Frette', 118.0, 120.2, 3.2, 'fer_noir')
    barre('Graisseur', (43.4, 0, 115), (45.6, 0, 115), .6, 'laiton', 0, n=6)
    barre('Tige', (XD, 0, 104), (XD, 0, 110.5), 3.0, 'acier', .3, n=12)
    barre('Collet', (XD, 0, 108.4), (XD, 0, 110.4), 4.4, 'fer_noir', .3, n=12)
    tour('Matrice', [(0, 101.0), (13.2, 101.0), (13.6, 101.5), (13.6, 103.6), (12.6, 104.3), (5.0, 105.2), (3.4, 106.6), (0, 106.6)],
         repere((XD, 0, 0), UZ), 'fonte', 16)
    for k in range(4):
        a = k*pi/2+.5; vis((XD+9*co(a), 9*si(a), 104.6), UZ, .75, 'acier' if k != 2 else 'bronze')
    # axe de la bascule
    cyl_y('Maneton', 6.0, 113.0, -1.0, 18.6, 1.1, 'acier_poli', 8)
    cyl_y('Galet', 6.0, 113.0, 14.8, 17.2, 1.75, 'bronze', 10, .2)

# ---------------------------------------------------------------- bascule à contrepoids (pivot 'bascule')
XL, ZL, YL = -35.0, 92.0, 16.0
ux, uz = 6.0-XL, 113.0-ZL; L0 = math.hypot(ux, uz); ux, uz = ux/L0, uz/L0
B = pivot('bascule', (XL, YL, ZL), None, -UY)
def q(l, t): return (XL+ux*l-uz*t, ZL+uz*l+ux*t)
cyl_y('Tenon', XL, ZL, 8.0, 19.6, 1.4, 'acier_poli', 10)
cyl_y('Bossage', XL, ZL, 10.5, 13.6, 3.0, 'fonte', 12, .3)
with pris(B):
    face('Levier', [[q(-17, -1.6), q(0, -3.4), q(38, -2.6), q(54, -2.6), q(54, 2.6), q(38, 2.6), q(0, 3.4), q(-17, 1.6)],
                    [q(44-4.5, -1.2), q(51.5, -1.2), q(51.5, 1.2), q(44-4.5, 1.2)],
                    [q(7, -1.1), q(30, -.8), q(30, .8), q(7, 1.1)]], YL, 2.0, 'fer_noir', .3)
    cyl_y('Moyeu_bascule', XL, ZL, 13.9, 18.4, 2.9, 'bronze', 12, .3)
    vis((XL, 19.3, ZL), UY, 1.2, 'acier')
    x, z = q(-15, 0)
    for k, (y0, y1, r) in enumerate(((11.6, 17.0, 7.4), (17.0, 21.0, 5.8))):
        cyl_y('Plomb_bascule', x, z, y0-.1, y1, r, 'fonte' if k != 1 else 'tole_rouillee', 10, .5)
    cyl_y('Boulon_plomb', x, z, 10.2, 22.6, 1.1, 'acier', 6, .2)

# ---------------------------------------------------------------- cliquet (tient la presse entre deux dents)
cx, cz = -8.4, 77.6
C = pivot('cliquet', (cx, 0, cz), None, -UY)
boite('Potence_cliquet', (-9.0, 4.4, 68), (2.6, 2.0, 22), 'fonte', .3)
boite('Pied_cliquet', (-7.0, 4.2, 59.3), (8, 5, 2.8), 'fonte', .3)
cyl_y('Axe_cliquet', cx, cz, -2.0, 5.0, .9, 'acier_poli', 8)
with pris(C):
    face('Cliquet', [[(cx-1.8, cz-.4), (cx-.2, cz-1.9), (XR-1.9, 71.4), (XR-.2, 70.6), (XR-.9, 73.4), (cx+1.0, cz+1.6), (cx-1.0, cz+1.7)]], -.1, 1.6, 'acier', .2)
    face('Queue_cliquet', [[(cx-1.2, cz+1.0), (cx-7.2, cz+3.6), (cx-7.6, cz+2.2), (cx-1.6, cz-.8)]], -.1, 1.4, 'acier', .2)
    cyl_y('Ecrou_cliquet', cx, cz, -2.6, -.6, 1.4, 'laiton_mat', 6, .2)
A_, Bz = V3((-9.0, -.1, 68.0)), V3((cx-5.4, -.1, cz+2.0))
tuyau('Ressort', [A_]+[A_.lerp(Bz, (k+1)/8)+V3(((-1)**k*.8, 0, 0)) for k in range(7)]+[Bz], .22, 'acier', lisse=False, n=4)
boite('Ergot', (-9.0, 1.8, 68.0), (1.2, 4.4, 1.2), 'fer_noir', .15)

# ---------------------------------------------------------------- plateau et feuille de cuivre
tour('Plateau', [(0, 57.8), (18.0, 57.8), (18.0, 59.0), (16.6, 60.2), (0, 60.2)], repere((XD, 0, 0), UZ), 'acier', 16)
for k in range(4):
    a = pi/4+k*pi/2; x, y = XD+17.2*co(a), 17.2*si(a)
    boite('Bride', (x, y, 59.1), (3.4, 3.4, 2.2), 'fer_noir', .3); vis((x, y, 60.2), UZ, .85, 'acier')
def empreinte(cx_, cz_, r0, r1, seul=MONTEES):
    pts = []
    for j in range(Z):
        a = phi[j]; h = pi/Z
        if j in seul: pts += [(a-h*.62, r0), (a-h*.34, r1), (a+h*.34, r1), (a+h*.62, r0)]
        else: pts += [(a-h*.62, r0), (a+h*.62, r0)]
    return [(cx_+r*co(a), cz_+r*si(a)) for a, r in pts]
plaque('Feuille', [empreinte(XD, 0, 11.6, 13.4)], .55, base3((0, 0, 60.4), UX, UZ), 'cuivre', 0)
# l'épreuve d'hier, pendue au bord de la table : les trous disent qui a refusé
tuyau('Crochet_epreuve', [(XD, -37.0, 55.0), (XD, -39.7, 53.6), (XD, -39.7, 47.6), (XD, -38.5, 46.5)], .45, 'fer_noir', lisse=False, n=5)
face('Epreuve', [empreinte(XD, 37.2, 11.4, 13.8), [(XD+.9*co(t), 46.8+.9*si(t)) for t in np.linspace(0, 2*pi, 7)[:-1]]], -39.0, .45, 'cuivre', 0)
tour('Frappe', [(7.6, 0), (8.4, .3), (9.2, 0)], repere((XD, -39.1, 37.2), -UY), 'laiton_mat', 16)
for k in range(5):                                                   # cinq traits, la marque de la Commune
    boite('Trait', (XD-3+k*1.5, -39.25, 37.2), (.5, .25, 6-abs(k-2)*1.1), 'laiton', 0)

# ---------------------------------------------------------------- râtelier : quinze encoches vides
YB = 33.0
for x in (7.5, 50.0):
    boite('Montant', (x, YB+2.0, 86.5), (2.6, 2.4, 61), 'fer_noir', .3)
    vis((x, YB+.8, 60.5), -UY, .8, 'acier')
face('Tableau', [[(5.0, 65), (59.0, 65), (59.0, 115), (32, 120), (5.0, 115)]], YB+.3, 1.2, 'peinture_bleue', .3)
for z in (65.6, 114.4): boite('Cornier', (32, YB-.5, z), (54.4, .8, 1.6), 'fer_noir', .2)
absents = [j+1 for j in range(Z) if j not in MONTEES]
noms = ['CENDR', 'PRESS', 'GALER', 'ARCAD', 'HAIE']
for i, num in enumerate(absents):
    col, lig = i % 5, i//5; x = 10.6+col*10.7; z = 107.0-lig*16.0
    # encoche en U de laiton : la forme d'un talon de dent
    face('Encoche', [[(x-3.4, z-2.6), (x+3.4, z-2.6), (x+3.4, z+5.2), (x+1.35, z+5.2), (x+.9, z+.6), (x-.9, z+.6), (x-1.35, z+5.2), (x-3.4, z+5.2)]],
         YB-1.0, 1.8, 'laiton_mat' if i != 11 else 'fer_blanc')
    peau('Fond_encoche', [(x-1.0, z+.7), (x+1.0, z+.7), (x+1.4, z+5.0), (x-1.4, z+5.0)], YB-.31, 'trou')
    dz = z-5.4+(rng.uniform(-.3, .3))
    boite('Plaque_nom', (x, YB-.45, dz), (9.8, .4, 4.6), 'email_blanc' if i == 6 else 'laiton', 0, sans='+y')
    frappe(noms[(i*2+i//5) % 5], x, dz+1.1, YB-.67, 1.65)
    frappe(str(num), x, dz-1.05, YB-.67, 1.9)
for x, z in ((7, 112.5), (57, 112.5), (7, 67.8), (57, 67.8)): vis((x, YB-.3, z), -UY, .8, 'acier')

# ---------------------------------------------------------------- plaque, godet à graisse, usure
boite('Plaque_maison', (-27, -37.8, 51.5), (30, .5, 5.2), 'laiton_mat', .12)
frappe('SCEAU DES 31', -27, 52.7, -38.07, 1.9); frappe('EXERCICE 17', -27, 50.1, -38.07, 1.7)
for x in (-41, -13): vis((x, -38.0, 51.5), -UY, .55, 'acier')
tour('Godet', [(0, 57.8), (4.0, 57.8), (4.6, 64.0), (4.0, 64.2), (3.6, 62.6), (0, 62.6)], repere((-37, -24, 0), UZ), 'fer_blanc', 8)
tour('Graisse', [(0, 62.4), (3.7, 62.6), (2.0, 63.1), (0, 63.0)], repere((-37, -24, 0), UZ), 'bitume', 8)
barre('Spatule', (-38, -24, 62.8), (-29, -28, 67.5), .45, 'acier', n=5)
boite('Plat_spatule', (0, 0, 0), (3.6, 1.6, .25), 'acier', .06, Mx=base3((-27.6, -28.6, 68.2), (9, -4, 4.7), UZ))
# clavettes de rechange en vrac et la sangle de mailles vide d'un délégué
for k, (x, y, a) in enumerate(((-24, -27, .3), (-19, -30, -.6), (-22, -22, 1.4), (-15, -25, 2.5))):
    d = V3((co(a), si(a), 0)); p = V3((x, y, 58.35))
    barre('Clavette', p-d*1.6, p+d*1.6, .42, 'bronze' if k == 2 else 'fer_noir', n=5)
tuyau('Sangle', [(-6, -30, 58.3), (-2, -33, 58.3), (-1, -38.4, 58.4), (-1.6, -39.0, 53), (-.6, -39.0, 47)], .5, 'mailles', lisse=False, n=4)
boite('Boucle_sangle', (-.5, -39.0, 45.8), (2.6, .7, 2.6), 'laiton_mat', .2)
# graisse sèche et rouille aux endroits que la main ne touche pas
for x, z, rx, rz in ((XR-3.4, 58.0, 2.4, 1.0), (XR+4.2, 60.0, 1.6, 1.4)): tache(x, z, -2.55, rx, rz, 'bitume')
for x, z, rx, rz in ((-32, 62.5, 4, 2.4), (-37.5, 103, 1.2, 4), (36, 141.5, 3, 1.4)): tache(x, z, 6.98, rx, rz, 'tole_rouillee', 9)
for x, z in ((-44, 30), (42, 12)):
    face('Coulure', [[(x-.9, z+4), (x+.2, z-5), (x+1.1, z+4)]], -33.2 if z > 20 else -33.2, .1, 'tole_rouillee', 0) if False else None
tache(30, 53.6, -38.05, 6, .7, 'tole_rouillee', 9)

ancre('interaction', (XW, -3.0, ZW+rr), (0, -1, 0), action='dent')
ancre('poste', (-20, -70, 0), (0, 1, 0), metier='greffier')

# ---------------------------------------------------------------- cycles
def descente(th):
    """course de la crémaillère (cm) pour un angle de roue th (degrés) : un pas par dent montée qui passe"""
    return P*sum(min(1.0, max(0.0, (th-((j+.5)*PAS-PAS/2))/PAS)) for j in MONTEES)
def poser(th, d, leve):
    tourner(R_, z=-th); placer(S, dz=-d)
    zp = 113.0-d; tourner(B, z=math.degrees(math.atan2(zp-ZL, 6.0-XL)-math.atan2(113.0-ZL, 6.0-XL)))
    tourner(C, z=-leve)
def cliq(d):                                                        # le bec saute à chaque pas
    f = (d/P) % 1.0; return 11.0*f if f < .999 else 0.0
def scelle(t):
    u = min(1.0, t/.9); th = 360.0*(.5*u+.5*float(lisse01(0, 1, u))); d = descente(th)
    choc = .5*math.sin(pi*min(1, max(0, (t-.9)/.1))) if t > .9 else 0.0
    poser(th, d-choc, cliq(d))
TH = 13*PAS                                                            # la roue s'arrête sur un pas entier
def saute(t):
    if t < .55:
        u = t/.55; th = TH*u*u*(3-2*u); d = descente(th); poser(th, d, cliq(d))
    else:
        u = (t-.55)/.45; d0 = descente(TH); k = min(1.0, u/.35)
        d = d0*(1-k*k) if u < .35 else 2.6*abs(math.sin(pi*(u-.35)/.22))*max(0.0, 1-(u-.35)/.65)
        th = TH-(34.0*math.sin(pi*u/.6)*(1-u*.4) if u < .6 else 0.0)
        poser(th, d, 24.0*(1-float(lisse01(.55, .9, u))))
cycle('scelle', 6.0, scelle, boucle=False)
cycle('saute', 3.0, saute, boucle=False)

exporter(dict(titre='Sceau des Trente et Un', resume='la presse d\'essai du sceau de la Commune : seize dents montées, quinze encoches vides.',
              fiche='docs/politique/gouverner-hautfourneau.md'), taille=(120, 75, 150))
