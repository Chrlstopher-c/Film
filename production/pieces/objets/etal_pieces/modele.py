"""Étal de pièces détachées : doigts triés par taille, optiques en casiers, ressorts pendus, main de tôle en enseigne.
Énergie : le bras du marchand sur la manivelle du banc d'essai. Transformation : roue de 24 sur pignon de 12, dynamo.
Mouvement : le pignon tourne deux fois par tour de manivelle. Chaleur perdue : la dynamo à ailettes et l'ampoule témoin.
Entretien : graisseur sur les paliers, burette sur le comptoir. Un client essaie un œil avant de le payer."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('etal_pieces', 'objet')
from mathutils import Matrix
import meca

def pave(nom, centre, dims, mat, Mx=None):
    """pavé à 12 triangles"""
    c, h = np.array(centre, float), np.array(dims, float)/2
    V = [tuple(c+h*(x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def fer(nom, a, b, c=4., mat='fer_noir'):
    a, b = V3(a), V3(b); d = b-a; return pave(nom, (0, 0, 0), (c, c, d.length), mat, repere((a+b)/2, d))
def rond(nom, a, b, r, mat, n=4):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, n)
def clous(pts, n, r=.9, mat='bronze'):
    for p in pts:
        F = repere(p, n); q = r*1.15
        maillage('Rivet', [tuple(F@V3(v)) for v in ((q, 0, -.1), (0, q, -.1), (-q, 0, -.1), (0, -q, -.1), (0, 0, r*.65))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat, lisse=75.)

XG, XD = -128., 108.       # axes des poteaux
YF, YB = -58., 68.         # poteaux avant et arrière
YC0, YC1 = -62., -14.      # comptoir
ZT = 88.                   # dessus du comptoir

# ------------------------------------------------------------ comptoir : cadre de fer, façade de tôles dépareillées
for x in (XG, XD):
    for y in (YF, YC1-4):
        fer('Pied', (x, y, 0), (x, y, ZT-1), 5)
boite('Plateau', ((XG+XD)/2, (YC0+YC1)/2, ZT-.6), (XD-XG+12, YC1-YC0+2, 2.4), 'tole', .6)
for y in (YF, YC1-4):
    fer('Lisse', (XG, y, 24), (XD, y, 24), 3.5)
for x in (XG, XD):
    fer('Traverse', (x, YF, 24), (x, YC1-4, 24), 3.5)
    fer('Echarpe', (x, YF, 26), (x, YC1-4, ZT-6), 2.2)
# trois panneaux de façade, dont un refait
for x0, x1, mat in ((XG, -52, 'peinture_bleue'), (-52, 30, 'tole_rouillee'), (30, XD, 'peinture_bleue')):
    pave('Facade', ((x0+x1)/2, YF-2.4, 56), (x1-x0-1.2, 1.0, 58), mat)
    clous([(x, YF-3.0, z) for x in (x0+5, x1-5) for z in (81,)], -UY)
for x in (-52, 30):
    pave('Couvre_joint', (x, YF-3.0, 56), (5, .8, 60), 'fer_noir')
# cornière de laiton usée où les clients posent les coudes, polie à deux endroits
pave('Corniere', ((XG+XD)/2, YC0-1.2, ZT-.4), (XD-XG+12, 1.0, 3.4), 'laiton_mat')
for x, l in ((-40, 34), (62, 22)): pave('Usure', (x, YC0-1.9, ZT), (l, .5, 2.2), 'laiton')
P = repere((-90, YF-3.3, 45), -UY, .12)
plaque('Rapiece', [[(-17, -12), (15, -14), (18, 11), (-14, 14)]], .7, P, 'zinc', 0)
for u, v in ((-13, -9), (11, -10), (14, 7), (-10, 10)): clous([P@V3((u, v, .4))], -UY, 1.4, 'acier')

# ------------------------------------------------------------ plateaux à doigts, inclinés vers le client : petits, moyens, grands
Y0, Z0, PENTE = -61., ZT+4.5, math.radians(20)
U = V3((0, math.cos(PENTE), math.sin(PENTE))); N = V3((0, -math.sin(PENTE), math.cos(PENTE)))
def doigt(x, v, L, mat, mat2='laiton'):
    """trois phalanges, deux rotules, un bout arrondi. v = distance depuis le bord avant"""
    o = V3((x, Y0, Z0))+U*v
    r = L*.11; y = 0.
    for k, (f, g) in enumerate(((.42, 1.0), (.33, .86), (.25, .72))):
        a, b = o+U*(y+(.3 if k else 0))+N*r*.7, o+U*(y+L*f-.3)+N*r*.7
        d = b-a; h = r*g*.8
        F = base3(a, UX, d)
        V = [F@V3((i*h*q, j*h*q, z)) for z, q in ((0, 1), (d.length, .82)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        maillage('Phalange', [tuple(p) for p in V], ([(0, 3, 2, 1)] if k == 0 else [])+([(4, 5, 6, 7)] if k == 2 else [])+[(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=50.)
        if k == 2:
            t = b+U*r*.7
            maillage('Bout_doigt', [tuple(F@V3((i*h*.82, j*h*.82, d.length-.4))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]+[tuple(t)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat2, lisse=60.)
        y += L*f
        if k < 2:
            c = o+U*y+N*r*.7; w = r*g*1.15
            rond('Rotule_doigt', c-UX*w, c+UX*w, r*g*.85, mat2, 4)
def bac(x0, x1, v1, nom, marque):
    c = V3(((x0+x1)/2, Y0, Z0))
    F = base3(c, UX, N)                       # X = gauche droite, Y = montée
    pave('Fond_bac', (0, v1/2, -.8), (x1-x0, v1, 1.6), 'fer_blanc', F)
    for x in (-(x1-x0)/2, (x1-x0)/2): pave('Joue_bac', (x, v1/2, 1.2), (1.2, v1, 4), 'tole', F)
    pave('Rive_bac', (0, v1, 1.6), (x1-x0+1.2, 1.2, 4.8), 'tole', F)
    pave('Butee', (0, -.2, .8), (x1-x0+1.2, 1.2, 3), 'laiton_mat', F)
    pave('Etiquette', (0, -1.1, -1.4), (16, .6, 6), 'laiton', F)
    clous([F@V3(((i-(marque-1)/2)*3.6, -1.5, -1.4)) for i in range(marque)], F.to_3x3()@V3((0, -1, 0)), 1.25, 'fer_noir')
    pave('Cale_ar', ((x0+x1)/2, Y0+v1*math.cos(PENTE)-3, (ZT+Z0+v1*math.sin(PENTE)-3)/2), (3, 2, Z0+v1*math.sin(PENTE)-ZT-2), 'fer_noir')
    pave('Cale_av', ((x0+x1)/2, Y0+1.5, ZT+1.6), (x1-x0-4, 2, 4), 'fer_noir')
bac(-132, -87, 30, 'P', 1)
for i in range(5): doigt(-126+i*8.4, 3 + (12 if i % 2 else 0), 12, 'fer_noir' if i != 2 else 'cuivre')
bac(-83, -26, 36, 'M', 2)
for i in range(5):
    if i != 3: doigt(-76+i*10.6, 3 + (2.5 if i == 4 else 0), 22, 'acier' if i != 1 else 'tole_rouillee')
bac(-22, 44, 44, 'G', 3)
for i, m in enumerate(('fer_noir', 'fonte', 'acier', 'fer_noir')):
    doigt(-12+i*15.5, 4 + (2.5 if i == 2 else 0), 34, m)

# ------------------------------------------------------------ banc d'essai des optiques : manivelle, 36 sur 12, dynamo
MX, MZ, MY = 96., 107., -55.
m = .4; z1, z2 = 24, 12
def engrenage(nom, m, z, ep, Mx, mat, parent, bras=0, trou=1.0):
    """roue à développante sans biseau (deux fois moins de triangles que roue), inscrite au registre du contrôle"""
    o = plaque(nom, meca._developpante(m, z, bras=bras, trou=trou, k=2), ep, Mx, mat, 0)
    attacher([o], parent)
    meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
A = repere((MX, MY, MZ), -UY)
B, ph = engrener(A, m, z1, z2, math.radians(148), 0)
ca, cb = A.translation.copy(), B.translation.copy()
gr = pivot('manivelle', tuple(ca)); pg = pivot('pignon', tuple(cb))
engrenage('Roue24', m, z1, 1.6, A, 'laiton', gr, bras=3, trou=1.0)
engrenage('Pignon12', m, z2, 2.0, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', pg, trou=.5)
with pris(gr):
    rond('Arbre_m', ca+V3((0, -3, 0)), ca+V3((0, 6, 0)), 1.2, 'acier_poli', 6)
    fer('Bras_manivelle', ca+V3((-1, -2.6, 0)), ca+V3((20, -2.6, -7)), 2.6, 'fer_noir')
    rond('Poignee', ca+V3((20, -3, -7)), ca+V3((20, -12, -7)), 2.0, 'acier_poli', 7)
    rond('Ecrou_m', ca+V3((0, -3, 0)), ca+V3((0, -4.6, 0)), 2.0, 'bronze', 6)
with pris(pg):
    rond('Arbre_p', cb+V3((0, -2, 0)), cb+V3((0, 14, 0)), .65, 'acier_poli', 6)
pave('Platine_banc', ((ca.x+cb.x)/2, MY+4.6, ZT+19), (27, 2.2, 38), 'fonte')
clous([(x, MY+3.4, z) for x in (MX-14, MX+8) for z in (ZT+4, ZT+34)], -UY, 1.1, 'acier')
rond('Palier_m', (ca.x, MY+3.4, ca.z), (ca.x, MY+1.6, ca.z), 2.6, 'bronze', 8)
rond('Graisseur', (ca.x, MY+4.6, ZT+37.5), (ca.x, MY+4.6, ZT+41), 1.1, 'laiton', 6)
pave('Semelle_banc', (ca.x-8, MY+10, ZT+1.4), (32, 18, 2), 'fonte')
# dynamo derrière le pignon, ailettes
F = repere((cb.x, MY+8.5, cb.z), UY)
tour('Dynamo', [(0, -3), (5, -3), (5.6, 0), (5.6, 16), (4, 18), (0, 18)], F, 'fer_noir', 8)
for z in (6,): tour('Ailette', [(5.4, z-.6), (7.6, z), (5.4, z+.6)], F, 'cuivre', 8)
fer('Berceau', (cb.x, MY+15, ZT+1), (cb.x, MY+15, cb.z-4), 5, 'fonte')

def optique(p, d, r, verre='email_blanc', brisee=False):
    """barillet de laiton, lentille bombée, pupille : un œil"""
    F = repere(p, d)
    tour('Barillet', [(0, 0), (r, 0), (r, r*.9), (r*.78, r*.9)], F, 'laiton' if not brisee else 'fer_noir', 7)
    tour('Lentille', [(r*.86, r*.84), (r*.52, r*1.2)], F, verre, 7)
    tour('Pupille', [(r*.54, r*1.19), (0, r*1.34)], F, 'encre' if not brisee else 'fer_noir', 7)
# douille d'essai sur la platine et son témoin
p = V3((MX-8, MY+7, ZT+44))
rond('Col_douille', (p.x, p.y-2, ZT+36), (p.x, p.y-2, ZT+43), 1.4, 'laiton_mat', 6)
optique((p.x, p.y, p.z), -UY, 4.6, 'lampe')
tuyau('Fil_essai', [(cb.x, MY+22, cb.z), (cb.x+5, MY+16, ZT+30), (p.x, p.y+1, p.z)], .5, 'bitume', lisse=False, n=3)
lampe((p.x, p.y-10, p.z), 12., (1.0, 0.66, 0.3), 2.0)
# burette d'entretien posée à côté
F = repere((58, -30, ZT+.5), UZ)
tour('Burette', [(0, 0), (5, 0), (5.4, 1), (4.6, 9), (1.4, 12), (1.2, 14)], F, 'laiton_mat', 8)
rond('Bec', (58, -30, ZT+13), (66, -34, ZT+19), .45, 'laiton', 4)

# ------------------------------------------------------------ portique : quatre poteaux, ressorts pendus
for x in (XG, XD):
    fer('Poteau_av', (x, YF, ZT), (x, YF, 191), 4.5)
    fer('Poteau_ar', (x, YB, 0), (x, YB, 197), 5)
    fer('Lien', (x, YF, 188), (x, YB, 193), 3.5)
    fer('Gousset', (x, YB, 165), (x, YB-28, 191), 2.4)
    if x == XG: fer('Longrine', (x, YC1-4, 24), (x, YB, 24), 3.5)
    pave('Manchon', (x, YF, ZT+4), (7.5, 7.5, 8), 'fonte'); clous([(x, YF-3.8, ZT+4)], -UY, 1.1)
fer('Poutre_av', (XG-6, YF, 189), (XD+6, YF, 189), 4.5)
fer('Poutre_ar', (XG-6, YB, 196), (XD+6, YB, 196), 4)
rond('Tringle', (XG, YF-5, 181), (XD, YF-5, 181), .9, 'laiton', 5)
for x in (XG+1, -44, 44, XD-1): fer('Patte_tringle', (x, YF, 188), (x, YF-5, 181), 1.4)
def ressort_pendu(x, L, R, r, spires, mat, etiq=None):
    y, z = YF-5, 181.
    k = int(spires*6)
    t = np.linspace(0, 2*math.pi*spires, k+1)
    pts = [(x, y, z+1.2)]+[(x+R*math.cos(a+.4), y+R*math.sin(a+.4), z-4-L*a/(2*math.pi*spires)) for a in t]+[(x, y, z-L-6), (x, y, z-L-9)]
    tuyau('Ressort', pts, r, mat, lisse=False, n=3)
    if etiq:
        pave('Ticket', (x, y, z-L-12), (9, .5, 7), 'fer_blanc')
for x, L, R, r, s, mat, e in ((-112, 36, 6.0, 1.0, 4, 'acier', '3'), (-95, 24, 4.4, .75, 3, 'acier', None), (-80, 44, 4.8, .85, 5, 'fer_noir', None),
                             (38, 18, 3.6, .6, 3, 'acier_poli', None), (60, 40, 5.6, 1.0, 4, 'acier', '5'), (80, 26, 4.0, .7, 3, 'cuivre', None)):
    ressort_pendu(x, L, R, r, s, mat, e)

# ------------------------------------------------------------ casier des yeux, au fond
CX0, CX1, CZ0, CZ1, CY = -100., 62., 92., 172., 66.
pave('Dos_casier', ((CX0+CX1)/2, CY+8, (CZ0+CZ1)/2), (CX1-CX0, 1.2, CZ1-CZ0), 'tole_rouillee')
nx, nz = 4, 3
dx, dz = (CX1-CX0)/nx, (CZ1-CZ0)/nz
for i in range(nx+1):
    pave('Montant_c', (CX0+i*dx, CY, (CZ0+CZ1)/2), (2.0 if i in (0, nx) else 1.2, 17, CZ1-CZ0+2), 'fer_noir' if i in (0, nx) else 'tole')
for k in range(nz+1):
    pave('Rayon_c', ((CX0+CX1)/2, CY, CZ0+k*dz), (CX1-CX0+3, 17.6, 1.6), 'tole')
for x in (CX0+3, CX1-3):
    fer('Pied_casier', (x, CY, 0), (x, CY, CZ0), 4)
    fer('Attache', (XG if x < 0 else XD, YB, 120), (x, CY+6, 120), 2.4)
vides = {(1, 0), (3, 2), (1, 2), (3, 1)}
for i in range(nx):
    for k in range(nz):
        c = V3((CX0+(i+.5)*dx, CY-4, CZ0+(k+.5)*dz))
        if (i, k) in vides: continue
        if (i, k) == (2, 0):       # case à rebut : deux petites optiques, dont une crevée
            optique((c.x-6, c.y, CZ0+5.0), (0, -1, .15), 5.0, brisee=True); optique((c.x+6, c.y+2, CZ0+4.2), (.3, -1, 0), 4.2)
        else:
            r = (6.0, 8.0, 9.6)[2-k]
            optique((c.x, c.y, c.z), -UY, r)
            pave('Cuvette', (c.x, c.y+1, CZ0+k*dz+(dz/2-r*.82)/2), (r*1.1, 6, dz/2-r*.82+1.2), 'fonte')
# ------------------------------------------------------------ pièces pendues aux flancs : un avant-bras, une jambe
def membre(x, y, zh, a, b, mat, pied=False):
    rond('Crochet', (x, y, zh+9), (x, y, zh), .6, 'acier', 4)
    rond('Rotule', (x-4, y, zh-2), (x+4, y, zh-2), 3.6, 'laiton', 6)
    for s in (-1, 1): fer('Flasque', (x+s*3, y, zh-3), (x+s*2.4, y+1, zh-a), 2.2, mat)
    rond('Verin_m', (x, y-3.4, zh-8), (x, y-2, zh-a*.6), 2.0, 'fer_noir', 6)
    rond('Tige_m', (x, y-2, zh-a*.6), (x, y, zh-a), .9, 'acier_poli', 3)
    zc = zh-a
    rond('Coude', (x-4.4, y+1, zc), (x+4.4, y+1, zc), 3.0, 'bronze', 6)
    tour('Gaine', [(0, 0), (4.6, 0), (6.6, b*.28), (2.8, b), (0, b)], repere((x, y+1, zc-1), (0, -.05, -1)), mat, 6)
    ze = zc-b
    if pied:
        boite('Pied_m', (x, y-6, ze-3.5), (13, 25, 7), 'fonte', 1.6)
    else:
        rond('Poignet', (x-3.4, y+2.4, ze), (x+3.4, y+2.4, ze), 2.0, 'laiton', 6)
        for i in (-1, 0, 1):
            fer('Doigt_m1', (x+i*2.6, y+2.4, ze), (x+i*4.0, y+1.8, ze-8), 1.8, 'acier')
            fer('Doigt_m2', (x+i*4.0, y+1.8, ze-8), (x+i*3.4, y-1, ze-13), 1.4, 'acier')
for x, y in ((XG, -12), (XG, 24)):
    pass
fer('Barre_g', (XG-12, YF, 172), (XG-12, YB, 172), 2.4)
fer('Barre_d', (XD+12, YF, 172), (XD+12, YB, 172), 2.4)
for x in (XG, XD):
    s = -1 if x == XG else 1
    for y in (YF, YB): fer('Bras_barre', (x, y, 172), (x+s*13, y, 172), 2.4)
membre(XG-12, -16, 162, 34, 36, 'tole')
membre(XD+12, 18, 162, 52, 56, 'laiton_mat', pied=True)

# ------------------------------------------------------------ enseigne : la main de tôle, une optique dans la paume
M = base3((-10, YF-1, 183), UX, -UY)
pts = [(-15, 1), (15, 1), (15, 8), (20, 13), (20, 22), (20, 37), (16.5, 40), (12, 40), (9, 37), (9, 24), (6, 24), (6, 39), (2.5, 42), (-2.5, 42), (-6, 39), (-6, 24),
       (-9, 24), (-9, 36), (-12, 39), (-16.5, 39), (-19, 35), (-19, 22), (-22, 18), (-32, 28), (-36, 29), (-39, 25), (-37, 21), (-24, 9), (-15, 7)]
pts = [(u*1.35, v*1.09) for u, v in pts]
plaque('Main', [pts], 2.0, M, 'peinture_rouge', .5)
pave('Poignet_e', (0, 3.6, 1.6), (43, 6, 1.4), 'laiton', M)
clous([M@V3((u, 3.6, 2.3)) for u in (-15,)], -UY, 1.2, 'acier')
optique(M@V3((0, 17, 1)), -UY, 9.6)
for u in (-11, 11): fer('Etai', M@V3((u, 3, -2)), (-10+u, YF+16, 189), 1.8)
fer('Traverse_etai', (-24, YF+16, 189), (4, YF+16, 189), 2)
for x in (-22, 2): fer('Appui_etai', (x, YF, 189), (x, YF+17, 189), 2)

# ------------------------------------------------------------ vrac : caisse de rebut devant, tout au poids
BX, BY = -76., -72.
pave('Fond_vrac', (BX, BY, 29), (60, 18, 1.4), 'tole_rouillee')
for dy in (-9, 9): pave('Flanc_vrac', (BX, BY+dy, 36), (61, 1.0, 14), 'tole_rouillee')
for dx_ in (-30, 30): pave('Bout_vrac', (BX+dx_, BY, 36), (1.0, 18, 14), 'fer_noir')
for x in (BX-26, BX+26):
    fer('Console_vrac', (x, YF-1, 28), (x, BY-8, 28), 2.2)
    fer('Jambe_vrac', (x, YF-1, 10), (x, BY, 28), 2.2)
rng = np.random.default_rng(7)
for i in range(6):
    x = BX-23+i*9.4; z = 40+rng.uniform(0, 1.2); y = BY+rng.uniform(-4, 4)
    a = V3((x, y, z)); d = V3((rng.uniform(-1, 1), rng.uniform(-.5, .5), rng.uniform(-.2, .7))).normalized()
    fer('Rebut', a-d*4, a+d*7, rng.uniform(2, 3.2), ('acier', 'tole_rouillee', 'laiton_mat', 'fonte')[i % 4])
pave('Fond_tas', (BX, BY, 35), (58, 16.5, 11), 'fonte')

# ------------------------------------------------------------ textes, matricule, lampe
pave('Tole_bareme', (-6, YF-3.2, 52), (38, .8, 47), 'fer_noir')
panneau('tarif_bareme_pieces', (-6, YF-4.0, 52), -UY, 36)
for x in (-23, 11):
    for z in (73,): clous([(x, YF-3.6, z)], -UY, 1.1, 'acier')
pave('Tole_tampon', (86, CY-9.5, 144), (36, .8, 26), 'fer_noir')
fer('Patte_tampon', (68, CY-8, 144), (62, CY-8, 144), 2)
fer('Patte_tampon2', (XD, YB, 144), (100, CY-9, 144), 2)
panneau('aff_tampon', (86, CY-10.1, 144), -UY, 34)
plaque_id((70, YF-2.8, 68), -UY, [('23', 5.6)], 18, 10)
# lampe à abat-jour, pendue à la poutre avant
rond('Fil_l', (20, YF+4, 189), (20, YF+4, 170), .5, 'bitume', 4)
fer('Patte_l', (20, YF, 189), (20, YF+4.5, 189), 1.6)
F = repere((20, YF+4, 164), UZ)
tour('Abat', [(0, 7.2), (1.6, 7), (4, 5.6), (11, 0), (11.6, -.6), (9.6, -.2), (2, 4.6)], F, 'peinture_verte', 10)
tour('Ampoule', [(2.4, 6.0), (3.2, 3), (2.4, -.4), (0, -1.4)], F, 'lampe', 7)
lampe((20, YF+4, 163), 80., (1.0, 0.62, 0.26), 9.0)

# ------------------------------------------------------------ jeu
ancre('poste', (-20, 22, 0), (0, -1, 0), metier='marchand')
ancre('interaction', (-20, -82, 100), (0, -1, 0), action='acheter_piece')
ancre('interaction', (MX+20, -68, 100), (0, -1, 0), action='essayer_optique')
for i in range(3): ancre('file', (-30-i*6, -120-i*65, 0), (0, 1, 0), rang=i)
ancre('accroche', (XD+6, YF, 189), (0, -1, 0), sorte='lanterne')
def pose(t, a):
    tourner(gr, y=360*a*t); tourner(pg, y=-360*a*t*z1/z2)
cycle('repos', 6, lambda t: (tourner(gr, y=4*onde(t)), tourner(pg, y=-8*onde(t))))
cycle('travail', 1.6, lambda t: pose(t, 1))
boite_col((-10, -38, 46), (250, 52, 92)); boite_col((-19, CY, 88), (170, 18, 176))
for x in (XG, XD):
    for y in (YF, YB): boite_col((x, y, 96), (6, 6, 192))
exporter(dict(titre='Étal de pièces détachées', resume="Doigts triés par taille, optiques en casiers, ressorts pendus ; on essaie l'œil à la manivelle avant de payer.",
              fiche='docs/ville/vie-de-rue/marches-huile-et-charbon.md', metier='marchand'), taille=(280, 160, 230))
