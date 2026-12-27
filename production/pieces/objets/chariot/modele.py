"""Chariot à bras de livraison : deux grandes roues de fer, brancards, pièces détachées arrimées.
180 x 90 x 95 cm. Le long côté est la face (-Y) ; les brancards sont vers +X (sens de marche), la queue vers -X.
Énergie : les bras du porteur. Transformation : brancards, essieu carré sur ressorts à lames, roues à huit rais.
Mouvement : roulement ; le compteur de course (roue de 24 sur le moyeu, pignon de 12) tourne avec la roue et
facture la distance. Chaleur perdue : moyeux et sabot de frein. Entretien : graisseurs aux moyeux, rai remplacé
et éclissé, bandage rapporté, longeron éclissé sous la charge."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca
demarrer('chariot', 'objet')
rg = np.random.default_rng(417)

XA, R, YR = -22.0, 40.0, 36.0          # essieu, rayon de roue, plan médian des roues
ZL = 52.0                              # axe des longerons
ZF = 55.6                              # dessus du plateau

meca_tour = tour
def tour(nom, profil, Mx, mat, n=None, mod=None):
    if n and nom not in ('Bandage', 'Jante', 'Polie', 'Moyeu'): n = min(n, max(5, int(n*.7)))
    return meca_tour(nom, profil, Mx, mat, n, mod)
def fondre(o, grav):
    """la gravure fait corps avec la pièce qui la porte"""
    import bmesh
    bpy.context.view_layer.update(); mats = list(o.data.materials); bm = bmesh.new(); bm.from_mesh(o.data)
    me = grav.data.copy(); me.transform(o.matrix_world.inverted()@grav.matrix_world); m = grav.data.materials[0]
    if m not in mats: mats.append(m); o.data.materials.append(m)
    for f in me.polygons: f.material_index = mats.index(m)
    bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(grav); bm.to_mesh(o.data); bm.free()
def pave(nom, c, d, mat, Mx=None):
    c, h = np.array(c, float), np.array(d, float)/2
    V = [tuple(c+h*(x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def rond(nom, a, b, r, mat, n=5):
    a, b = V3(a), V3(b); L = (b-a).length
    return meca_tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, min(n, 5))
def plat(nom, a, b, l, e, mat, n=UY):
    """fer plat de a à b : largeur l dans le plan, épaisseur e selon n"""
    a, b = V3(a), V3(b); d = b-a; F = base3((a+b)/2, d, V3(n))
    return pave(nom, (0, 0, 0), (d.length, l, e), mat, F)
def clous(pts, n, r=.7, mat='acier'):
    for p in pts:
        F = repere(p, n)
        maillage('Rivet', [tuple(F@V3(v)) for v in ((r, 0, -.1), (0, r, -.1), (-r, 0, -.1), (0, -r, -.1), (0, 0, r*.7))],
                 [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat, lisse=75.)

def vis(p, n, r=.8, mat='acier', tete='carree', rondelle=False):
    """tête carrée (K-M05), dix triangles"""
    F = repere(p, n, (p[0]*.7+p[2]*1.3) % 1.5); c = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    maillage('Vis', [tuple(F@V3((x*q, y*q, h))) for q, h in ((r, -.15), (r*.8, r*.85)) for x, y in c],
             [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)], mat, lisse=30.)
def graisseur(p, n, r=.6):
    n = V3(n); p = V3(p)
    tour('Graisseur', [(r*1.3, -.2), (r*.7, r), (r, r*1.6), (0, r*2.4)], repere(p, n), 'laiton', 6)
G = {'0': '10 30 41 45 36 16 05 01 10', '1': '14 26 20', '2': '05 16 36 45 44 00 40', '4': '30 36 02 42', '7': '06 46 10', '-': '13 33', ' ': '',
     'A': '00 26 40|12 32', 'C': '45 36 16 05 01 10 30 41', 'D': '00 06 26 44 42 20 00', 'E': '40 00 06 46|03 33', 'G': '45 36 16 05 01 10 30 41 43 23',
     'K': '00 06|46 02 40', 'L': '06 00 40', 'M': '00 06 23 46 40', 'O': '10 30 41 45 36 16 05 01 10', 'P': '00 06 36 45 44 33 03', 'R': '00 06 36 45 44 33 03|23 40',
     'S': '45 36 16 05 04 13 33 42 41 30 10 01', 'T': '06 46|26 20', 'U': '06 01 10 30 41 46', 'I': '20 26'}
def grave(txt, Mx, h, mat='encre'):
    """gravure à plat, centrée : rubans dans le plan X (droite), Y (haut) de Mx"""
    k = h/6.; e = h*.085; x = -(len(txt)*5.6-1.6)*k/2; V = []; F = []
    for c in txt:
        for trait in G.get(c, '').split('|'):
            P = [V3((x+int(q[0])*k, int(q[1])*k-h/2, 0)) for q in trait.split()]
            for p, q in zip(P, P[1:]):
                d = (q-p).normalized(); n = V3((-d.y, d.x, 0))*e; d = d*e*.7; i = len(V)
                V += [tuple(Mx@v) for v in (p-d-n, q+d-n, q+d+n, p-d+n)]; F.append([i, i+1, i+2, i+3])
        x += 5.6*k
    return maillage('Gravure', V, F, mat)

# ================================================================ roues
def anneau(nom, r0, r1, l, mat, Mx, n=20):
    return tour(nom, [(r0, -l/2), (r1, -l/2), (r1, l/2), (r0, l/2), (r0, -l/2)], Mx, mat, n)
roues = []
for s in (-1, 1):
    c = V3((XA, s*YR, R)); piv = pivot('roue_g' if s < 0 else 'roue_d', tuple(c), None, (0, 1, 0)); roues.append(piv)
    with pris(piv):
        F = repere(c, (0, s, 0))
        tour('Bandage', [(37.8, -2.5), (40.0, -2.5), (40.0, 2.5), (37.8, 2.5)], F, 'fer_noir', 20)
        tour('Jante', [(37.8, -2.5), (34.6, -1.8), (34.6, 1.8), (37.8, 2.5)], F, 'tole_rouillee' if s > 0 else 'fonte', 20)
        if s > 0:      # rivet de bandage, ressorti par la route
            d = V3((math.cos(.99), 0, math.sin(.99))); plat('Boulon_bandage', c+d*34.0, c+d*40.4, 1.4, 1.4, 'acier')
        if s < 0: tour('Polie', [(39.6, -1.5), (40.12, 0), (39.6, 1.5)], F, 'acier', 20)
        for i in range(8):
            a = math.radians(22.5+45*i); d = V3((math.cos(a), 0, math.sin(a)))
            neuf = (s < 0 and i == 6)
            plat('Rai', c+d*7, c+d*35.2, 4.2 if not neuf else 4.6, 1.8, 'acier' if neuf else 'fer_noir')
            clous([c+d*35.0+V3((0, s*1.85, 0))], (0, s, 0), .9, 'bronze' if i % 3 else 'acier')
            if neuf:      # rai remplacé : éclisse boulonnée sur le moignon
                plat('Eclisse', c+d*9+V3((0, s*1.3, 0)), c+d*19+V3((0, s*1.3, 0)), 5.4, .9, 'tole_rouillee')
                for t in (10.8, 17.2): vis(c+d*t+V3((0, s*1.75, 0)), (0, s, 0), .85, 'laiton')
        tour('Moyeu', [(0, -4.2), (8.2, -4.2), (9.0, -2.4), (9.0, 2.4), (6.4, 3.0), (4.6, 6.4), (0, 6.4)], F, 'fonte', 8)
        tour('Frette', [(8.8, -.8), (9.5, -.4), (9.5, .4), (8.8, .8)], repere(c, (0, s, 0)), 'bronze', 10)
        for i in range(3):
            a = math.radians(90+120*i); vis(c+V3((math.cos(a)*5.8, s*3.0, math.sin(a)*5.8)), (0, s, 0), .75, 'acier')
        if s < 0: graisseur(c+V3((0, s*5.2, 5.2)), (0, 0, 1), .6)
    # bandage rapporté : pièce de tôle rivée sur la jante (roue de face)
    if s < 0:
        with pris(piv):
            for k, a in enumerate(np.linspace(math.radians(134), math.radians(146), 3)):
                p = c+V3((math.cos(a)*36.2, -2.1, math.sin(a)*36.2))
                pave('Rapiece_jante', (0, 0, 0), (4.6, .8, 2.6), 'acier', base3(p, (-math.sin(a), 0, math.cos(a)), (0, -1, 0)) if False else Matrix.Translation(p)@Matrix.Rotation(-a-math.pi/2, 4, 'Y'))
                if k in (0, 2): clous([p+V3((0, -.4, 0))], (0, -1, 0), .9, 'bronze')

# chapeau d'essieu côté +Y : écrou carré et goupille
for s in (1,):
    rond('Bout_essieu', (XA, 42.0, R), (XA, 44.2, R), 2.6, 'acier', 8)
    pave('Ecrou', (XA, 43.4, R), (6.4, 2.2, 6.4), 'bronze', Matrix.Identity(4))
    rond('Goupille', (XA, 44.3, R-3.4), (XA, 44.3, R+3.4), .45, 'acier_poli', 4)

# ================================================================ essieu et ressorts
pave('Essieu', (XA, 0, R-1.0), (5.0, 70, 5.0), 'fer_noir')
for s in (-1, 1):
    rond('Fusee', (XA, s*34, R), (XA, s*43, R), 2.2, 'acier_poli', 8)
    y = s*27
    for k, (L_, z) in enumerate(((21, R+2.3), (31, R+4.4))):     # lames étagées
        pts = [(XA+t*L_, y, z+(t*t-.3)*3.4*L_/31) for t in (-1, -.5, 0, .5, 1)]
        V = []
        for p in pts: V += [(p[0], y-2.2, p[2]-.55), (p[0], y+2.2, p[2]-.55), (p[0], y+2.2, p[2]+.55), (p[0], y-2.2, p[2]+.55)]
        F = [[4*i+j, 4*i+(j+1) % 4, 4*i+4+(j+1) % 4, 4*i+4+j] for i in range(4) for j in range(4)]+[[0, 3, 2, 1], [16, 17, 18, 19]]
        maillage('Lame', V, F, 'fer_noir' if k != 1 else 'acier', lisse=30.)
    pave('Bride_ressort', (XA, y, R+3.0), (4.2, 5.8, 7.6), 'tole')
    for dx in (-30.5, 30.5):
        plat('Jumelle', (XA+dx, y, R+6.8), (XA+dx, y, ZL-2), 3.0, 5.2, 'fer_noir', (0, 1, 0))
        pave('Axe_ressort', (XA+dx, y, R+6.8), (1.8, 7.2, 1.8), 'bronze')

# ================================================================ longerons, brancards, plateau
def rail(y):
    pts = [(-90, y, ZL), (40, y, ZL), (50, y, ZL+2.5), (62, y*.97, ZL+10.5), (73, y*.95, ZL+16), (88.5, y*.95, ZL+17)]
    balayage('Longeron', pts, [(-1.8, -3.0), (1.8, -3.0), (1.8, 3.0), (-1.8, 3.0)], 'peinture_verte')
for s in (-1, 1):
    rail(s*27)
    # éclisse sous la charge (longeron fendu, refait) et ses vis dépareillées
    if s < 0:
        pave('Eclisse_long', (XA+4, -29.1, ZL), (22, .9, 5.4), 'tole_rouillee')
        for i, x in enumerate((-27, -18, -9)): vis((x, -29.55, ZL+(1.4 if i % 2 else -1.4)), (0, -1, 0), .9, 'laiton' if i == 2 else 'acier')
    for x in ((-84, 30) if s < 0 else (-84,)): clous([(x, s*28.8, ZL)], (0, s, 0), .8, 'bronze')
    # poignée : manchon de porcelaine poli et bague d'arrêt
    tour('Manchon', [(2.0, 0), (2.9, .6), (2.5, 4), (2.8, 9), (2.4, 13), (2.9, 14.6), (1.8, 15.4)], repere((75.3, s*25.65, ZL+17), UX), 'porcelaine', 6)
    tour('Bague_p', [(2.0, 0), (3.3, 0), (3.3, 1.6), (2.0, 1.6)], repere((73.5, s*25.65, ZL+16.9), UX), 'laiton', 6)
    rond('Embout', (88.2, s*25.65, ZL+17), (90.2, s*25.65, ZL+17), 2.2, 'laiton_mat', 6)
rond('Traverse_tirage', (66, -26.3, ZL+12), (66, 26.3, ZL+12), 1.6, 'fer_noir', 8)
rond('Traverse_polie', (66, -9, ZL+12), (66, 11, ZL+12), 1.75, 'acier_poli', 8)
for x in (-87, -50, 8, 40): pave('Traverse', (x, 0, ZL-.6), (4, 52, 4), 'fer_noir')
# plateau : trois tôles, la troisième refaite
for x0, x1, mat in ((-90, -46, 'tole'), (-46, 4, 'tole_rouillee'), (4, 42, 'tole')):
    pave('Plateau', ((x0+x1)/2, 0, ZF-.6), (x1-x0-.3, 62, 1.2), mat)
    for x in (x0+3,): clous([(x, y, ZF) for y in ((-27, 27) if x0 > 0 else (-27,))], UZ, .8, 'fer_noir')
# cornière de rive, usée au chargement (queue)
for s in (-1, 1): pave('Corniere', (-24, s*31.3, ZF-.5), (132, 1.4, 3.0), 'fer_noir')
pave('Rive_usee', (-90.2, 0, ZF-.4), (1.6, 61, 2.4), 'acier_poli')

# ridelles : montants et lisse
for s in (-1, 1):
    for x in (-87, -62, -12, 34):
        pave('Montant', (x, s*31.8, (ZF+68)/2), (1.8, 1.8, 74-ZF), 'fer_noir')
    tuyau('Lisse', [(-90, s*31.8, 70.4), (-87, s*31.8, 71), (34, s*31.8, 71), (40.5, s*31.8, 70)], 1.15, 'fer_noir', lisse=False, n=6)
    if s < 0: tuyau('Lisse_polie', [(-60, s*31.8, 71), (-34, s*31.8, 71)], 1.25, 'acier', lisse=False, n=6)

# ridelle de tête : tôle percée de deux ouïes de prise, cadre et plaque
F = base3((41.5, 0, 70), (0, 1, 0), (1, 0, 0))     # local x = +Y monde, y = +Z
plaque('Tete', [[(-31, -15), (31, -15), (31, 12), (24, 18), (-24, 18), (-31, 12)], [(-25, 8), (-13, 8), (-13, 12), (-25, 12)], [(13, 8), (25, 8), (25, 12), (13, 12)]], 1.2, F, 'peinture_verte', .15)
for y in (-29.5, 29.5): pave('Montant_t', (40.6, y, 68), (3, 3, 33), 'fer_noir')
tuyau('Cadre_tete', [(41.5, -31, 80), (41.5, -24, 88), (41.5, 24, 88), (41.5, 31, 80)], 1.1, 'fer_noir', lisse=False, n=6)
clous([(42.1, y, z) for y in (-28, 28) for z in (58, 78)], UX, .8, 'bronze')
plq = pave('Plaque', (42.3, 0, 71), (.8, 38, 14), 'laiton_mat')
for y, z in ((-16.5, 66), (16.5, 66), (-16.5, 76), (16.5, 76)): clous([(42.7, y, z)], UX, .9, 'fer_noir')
for t, z, h in (('MESSAGER 4-0112', 74, 3.2), ('CASSE AU PORTEUR', 68.2, 2.4)): fondre(plq, grave(t, base3((42.72, 0, z), UY, UX), h))

# ================================================================ béquilles : repliées en marche
bq = pivot('bequille', (38, 0, ZL-3), None, (0, 1, 0))
with pris(bq):
    rond('Axe_bq', (38, -29.6, ZL-3), (38, 29.6, ZL-3), 1.0, 'acier', 6)
    for s in (-1, 1):
        plat('Jambe', (38, s*23.5, ZL-2), (41.5, s*23.5, 2.2), 3.6, 2.2, 'fer_noir')
        pave('Patin', (42, s*23.5, 1.1), (8, 5.6, 2.2), 'fonte')
        pave('Usure_patin', (46.1, s*23.5, .9), (.6, 4.6, 1.4), 'acier')
    rond('Entretoise', (40.3, -23.5, 18), (40.3, 23.5, 18), 1.0, 'fer_noir', 6)
    plat('Croisillon', (40.2, -23, 20), (38.8, 23, 42), 2.2, .8, 'fer_noir', (1, 0, 0))
for s in (-1, 1): pave('Chape_bq', (38, s*26.5, ZL-3.4), (4.6, 2.0, 5.4), 'tole')

# ================================================================ frein à sabot, levier à la tête
for s in (-1, 1):
    a = math.radians(24); c = V3((XA, s*YR, R)); d = V3((math.cos(a), 0, math.sin(a)))
    pc = c+d*41.6
    pave('Sabot', (0, 0, 0), (3.4, 5.4, 11), 'bronze', base3(pc, d, (0, 1, 0)) @ Matrix.Rotation(math.pi/2, 4, 'X') if False else Matrix.Translation(pc)@Matrix.Rotation(-a, 4, 'Y'))
    pave('Porte_sabot', (0, 0, 0), (1.8, 4.0, 13), 'fonte', Matrix.Translation(c+d*44)@Matrix.Rotation(-a, 4, 'Y'))
    plat('Bras_sabot', c+d*43.5, (21, s*YR, 46), 3.0, 1.6, 'fer_noir')
rond('Arbre_frein', (21, -39, 46), (21, 39, 46), 1.3, 'acier', 8)
for y in (-27, 27): pave('Palier_frein', (21, y, 47.5), (4.4, 4.4, 5), 'bronze')
plat('Biellette', (21, -30.4, 46), (25, -30.4, 40), 2.6, 1.0, 'fer_noir')
rond('Tringle_frein', (25, -31, 40), (47, -31, 46.5), .7, 'acier', 6)
rond('Levier', (47, -31, 44), (52, -31, 80), 1.1, 'fer_noir', 6)
rond('Poignee_frein', (51.4, -31, 76), (52.5, -31, 84), 1.6, 'laiton', 8)
rond('Pivot_levier', (47, -32.5, 49.5), (47, -26, 49.5), 1.0, 'bronze', 6)
pave('Secteur', (48.5, -29.6, 55), (7, .8, 9), 'tole_rouillee')

# ================================================================ compteur de course sur la fusée gauche
YG = -43.0
A = repere((XA, YG, R), (0, -1, 0))
m = .4; z1, z2 = 24, 12
B, ph = engrener(A, m, z1, z2, math.radians(62), 0)
cb = B.translation.copy()
pg = pivot('pignon', tuple(cb), None, (0, 1, 0))
def engrenage(nom, z, ep, Mx, mat, parent, **k):
    o = plaque(nom, meca._developpante(m, z, k=1, **k), ep, Mx, mat, 0)
    attacher([o], parent); meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy())); return o
engrenage('Roue24', z1, 1.2, A, 'laiton', roues[0], trou=2.6)
engrenage('Pignon12', z2, 1.4, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', pg, trou=.7)
# porte-roue : entretoise qui lie la roue de 30 au moyeu
with pris(roues[0]):
    tour('Canon', [(2.6, 0), (4.0, 0), (4.0, 1.4), (2.6, 1.4)], repere((XA, -42.4, R), UY), 'bronze', 12)
with pris(pg):
    rond('Arbre_pignon', (cb.x, -42.0, cb.z), (cb.x, -45.0, cb.z), .7, 'acier_poli', 6)
# bras fixe claveté sur la fusée, qui porte le pignon et le cadran
d = (cb-V3((XA, YG, R))).normalized()
plat('Bras_compteur', (XA, -44.6, R)-d*0 if False else V3((XA, -44.6, R))-d*3.0, V3((cb.x, -44.6, cb.z))+d*9.0, 3.4, 1.0, 'tole')
rond('Moyeu_fixe', (XA, -42.6, R), (XA, -45.6, R), 2.4, 'acier', 8)
pave('Clavette', (XA, -45.6, R), (1.3, .8, 6.2), 'laiton')
ck = V3((cb.x, -44.6, cb.z))+d*8.0
tour('Boite_compteur', [(0, 0), (4.6, 0), (4.6, 1.2), (4.0, 1.8), (0, 1.8)], repere((ck.x, -44.2, ck.z), (0, -1, 0)), 'laiton_mat', 14)
F = repere((ck.x, -45.9, ck.z), (0, -1, 0))
tour('Cadre_cadran', [(3.9, -.4), (4.1, .5), (3.4, .5), (3.3, .1)], F, 'laiton', 14)
tour('Fond_cadran', [(3.4, .1), (0, .1)], F, 'email_blanc', 14)
for i in range(4):
    a = math.radians(-120+80*i); u = V3((math.sin(a), 0, math.cos(a))); c = V3((ck.x, -46.02, ck.z))
    plat('Graduation', c+u*2.3, c+u*3.1, .25, .08, 'encre_rouge' if i > 2 else 'encre', (0, 1, 0))
plat('Aiguille', (ck.x-.4, -46.2, ck.z-.5), (ck.x+1.9, -46.2, ck.z+1.7), .4, .12, 'encre', (0, 1, 0))
rond('Axe_aig', (ck.x, -46.0, ck.z), (ck.x, -46.5, ck.z), .55, 'laiton', 6)
rond('Plomb', (ck.x+4.0, -45.0, ck.z-1), (ck.x+7.0, -45.0, ck.z-4.6), .25, 'acier', 4)
rond('Plomb_disque', (ck.x+7.0, -44.6, ck.z-4.8), (ck.x+7.0, -45.6, ck.z-4.8), 1.1, 'fonte', 8)

# ================================================================ la charge
def caisse(x0, x1, y0, y1, h, mat):
    for y in (y0, y1): pave('Caisse_c', ((x0+x1)/2, y, ZF+h/2), (x1-x0, 1.0, h), mat)
    for x in (x0, x1): pave('Caisse_c', (x, (y0+y1)/2, ZF+h/2), (1.0, y1-y0, h), mat)
    for x in (x0, x1):
        for y in (y0, y1): pave('Coin', (x, y, ZF+h/2+.4), (2.4, 2.4, h+.8), 'fer_noir')
    for y in (y0-.6, y1+.6): pave('Frette_c', ((x0+x1)/2, y, ZF+h-2), (x1-x0+1, .5, 1.8), 'fer_noir')
# 1. casier à optiques (queue)
caisse(-86, -54, -25, 8, 13, 'tole_rouillee')
for x in (-75.3, -64.6): pave('Cloison', (x, -8.5, ZF+5), (.8, 32, 10), 'tole')
def oeil(p, d, r, casse=False):
    F = repere(p, d)
    tour('Barillet', [(0, 0), (r, 0), (r, r*.9), (r*.76, r*.9)], F, 'laiton' if not casse else 'fer_noir', 8)
    tour('Lentille', [(r*.82, r*.84), (r*.5, r*1.2)], F, 'verre_ambre', 6)
    tour('Pupille', [(r*.52, r*1.19), (0, r*1.36)], F, 'encre', 6)
for i, x in enumerate((-80.6, -70, -59.3)):
    for j, y in enumerate((-17,)):
        pass
        rond('Socle_oeil', (x, y, ZF-.2), (x, y, ZF+13.2), 1.8, 'fonte', 4)
        oeil((x, y, ZF+12.4), (rg.uniform(-.25, .25), -.45-rg.uniform(0, .3), 1), 4.4 if i < 2 else 3.8, i == 2)
# 2. réservoir de tête neuf (petit tambour couché sur cales)
for x in (-40, -10):
    pave('Cale', (x, -9, ZF+2.0), (4, 24, 4), 'fonte')
F = repere((-46, -9, ZF+13), UX)
tour('Tambour', [(0, 0), (8.6, .4), (11.0, 2.4), (11.0, 39.6), (8.6, 41.6), (0, 42)], F, 'cuivre', 16)
for z in (8,): tour('Cercle_t', [(11.0, z-1), (11.6, z-.8), (11.6, z+.8), (11.0, z+1)], F, 'laiton', 10)
rond('Piquage', (-28, -9, ZF+23), (-28, -9, ZF+28), 2.4, 'laiton_mat', 8)
rond('Bride_p', (-28, -9, ZF+27.6), (-28, -9, ZF+29.0), 4.0, 'bronze', 8)
for a in range(4): vis((-28+3.0*math.cos(a*math.pi/2+.7), -9+3.0*math.sin(a*math.pi/2+.7), ZF+29.0), UZ, .55, 'acier', rondelle=False)
rond('Bouchon', (-4.2, -9, ZF+13), (-1.6, -9, ZF+13), 3.4, 'bronze', 6)
# 3. roue dentée de rechange (module 8 mm, 30 dents), calée contre la tête
Fr = base3((-74.5, -34.0, 63), (1, 0, 0), (0, -1, 0))
dents = [(q*math.cos(2*math.pi*(i+f)/14), q*math.sin(2*math.pi*(i+f)/14)) for i in range(14) for f, q in ((0, 12.3), (.16, 15.0), (.46, 15.0), (.62, 12.3))]
plaque('Roue_rechange', [dents, cercle(0, 0, 3.2, 8)]+[cercle(7.4*math.cos(a), 7.4*math.sin(a), 3.0, 5) for a in (1.0, 3.1, 5.2)], 2.6, Fr, 'laiton_mat', 0)
tour('Moyeu_rechange', [(3.2, -1.8), (5.4, -1.8), (5.4, 1.8), (3.2, 1.8)], Fr, 'bronze', 10)
rond('Broche_r', (-74.5, -31, 63), (-74.5, -37.5, 63), 1.6, 'acier_poli', 5)
pave('Traverse_r', (-74.5, -31.6, 63), (27, 1.0, 3), 'fer_noir')
# 4. tête de rechange : crâne de fonte, deux optiques éteintes, couronne de cinq échappements (K-T03)
HX, HY = 14, -7
tour('Crane', [(0, -.2), (9.5, -.2), (12.6, 4), (12.6, 15), (10.6, 21), (6, 25.4), (0, 26.6)], repere((HX, HY, ZF), UZ), 'tole', 12)
tour('Collier', [(12.4, 3.2), (13.4, 3.6), (13.4, 5.4), (12.4, 5.8)], repere((HX, HY, ZF), UZ), 'laiton', 16)
for dx in (-5.2, 5.2): oeil((HX+dx, HY-10.6, ZF+14.5), (dx*.035, -1, 0), 4.4, dx > 0)
for k, z in enumerate((7.0, 8.8)): pave('Ouie', (HX, HY-12.35, ZF+z), (9, .8, .9), 'encre')
for i in range(5):
    a = math.radians(90+72*i); p = V3((HX+5.6*math.cos(a), HY+5.6*math.sin(a), ZF+23.6))
    rond('Echappement_t', p, p+V3((1.6*math.cos(a), 1.6*math.sin(a), 7.5)), 1.5, 'cuivre', 5)
# 4b. avant-bras et main, adossés à la tête
p0, p1 = V3((-4, 14, ZF+2.2)), V3((21, 13, ZF+27))
for s in (-1, 1): plat('Joue_bras', p0+V3((0, s*3.0, 0)), p1+V3((0, s*3.0, 0)), 5.6, 1.0, 'fer_noir', (0, 1, 0))
for p, r in ((p0, 4.6), (p1, 3.2)):
    rond('Rotule_m', p+V3((0, -4.6, 0)), p+V3((0, 4.6, 0)), r*.75, 'laiton', 7)
    vis(p+V3((0, -4.6, 0)), (0, -1, 0), .9, 'acier')
u = (p1-p0).normalized(); w = V3((-u.z, 0, u.x))
rond('Verin_m', p0+u*2+w*3.4, p0.lerp(p1, .58)+w*3.4, 2.0, 'bronze', 8)
rond('Tige_m', p0.lerp(p1, .55)+w*3.4, p1+w*1.2, .8, 'acier_poli', 6)
ph_ = p1+u*5.2
pave('Paume', (0, 0, 0), (7, 8.4, 3.4), 'acier', base3(ph_, u, w))
for j, y in enumerate((-2.9, 0, 2.9)):
    a = ph_+u*3.2+V3((0, y, 0)); b = a+u*4.4+w*(.4 if j != 1 else 1.4); c = b+u*1.6-w*3.0
    plat('Phal', a, b, 1.9, 2.1, 'acier', (0, 1, 0)); plat('Phal', b, c, 1.6, 1.8, 'fer_noir', (0, 1, 0))
    rond('Noeud', b+V3((0, -1.3, 0)), b+V3((0, 1.3, 0)), 1.15, 'laiton', 6)
# 5. tibia debout à la queue, contre la ridelle : le plus haut de la charge
q0, q1 = V3((-80, 20, ZF+1)), V3((-69, 20, 92.0))
tour('Pied_j', [(0, 0), (6.4, 0), (6.4, 2.2), (3.0, 4.4), (0, 4.4)], repere((-80.5, 20, ZF), UZ), 'fonte', 10)
for s in (-1, 1): plat('Flanc_j', q0+V3((0, s*3.2, 2)), q1+V3((0, s*3.2, 0)), 3.4, 1.0, 'fer_noir', (0, 1, 0))
rond('Cheville', q0+V3((0, -5, 4)), q0+V3((0, 5, 4)), 2.2, 'bronze', 8)
rond('Genou', q1+V3((0, -5.2, 0)), q1+V3((0, 5.2, 0)), 3.6, 'laiton', 12)
for s in (-1, 1): vis(q1+V3((0, s*5.2, 0)), (0, s, 0), 1.1, 'acier', rondelle=False)
rond('Verin_j', q0.lerp(q1, .12), q0.lerp(q1, .62), 2.4, 'fonte', 8)
rond('Tige_j', q0.lerp(q1, .6), q0.lerp(q1, .93), 1.0, 'acier_poli', 6)
# 6. ressort de rechange
pts = [(-4+6.4*math.cos(t), -20+6.4*math.sin(t), ZF+1.2+t*.62) for t in np.linspace(0, 6*math.pi, 22)]
tuyau('Ressort_rechange', pts, 1.0, 'acier', lisse=False, n=3)
# 7. bouquet de tubes courts, coiffés
for i, (y, z) in enumerate(((-25, 2.0), (-20.4, 2.0))):
    rond('Tube_court', (13, y, ZF+z), (37, y, ZF+z), 2.6, 'laiton' if i == 2 else 'cuivre', 6)

# ================================================================ arrimage : sangles de mailles, tendeurs à cliquet
def sangle(x, pts, xt=0.):
    balayage('Sangle', pts, [(-2.0, -.3), (2.0, -.3), (2.0, .3), (-2.0, .3)], 'mailles', haut=UX)
    pave('Tendeur', (x, -32.6, 62), (5.2, 2.0, 5.6), 'laiton')
    rond('Cliquet', (x-3.6, -33.6, 62), (x+3.6, -33.6, 62), .75, 'acier', 6)
    plat('Levier_c', (x, -34.0, 62.5), (x+1, -34.6, 56.5), 1.6, .6, 'acier_poli')
    for y in (-32.0, 32.0): pave('Crochet_s', (x, y, 55), (1.4, 1.4, 4.4), 'fer_noir')
sangle(-33, [(-33, -32.6, 55), (-33, -32.6, 71.6), (-33, -20, 78.2), (-33, -9, ZF+24.8), (-33, 2, 78.6), (-33, 32.8, 72.4), (-33, 32.4, 55)])
sangle(23, [(23, -32.6, 55), (23, -32.6, 72), (23, -16, ZF+14), (23, -13, ZF+21), (23, -7, ZF+23.6), (23, -1, ZF+21), (23, 4, ZF+15), (23, 32.8, 72), (23, 32.4, 55)])

# étiquettes de livraison, fer-blanc et fil
def etiquette(p, txt, a):
    p = V3(p); q = p+V3((math.sin(a)*2, -.6, -6))
    rond('Fil', p, q, .18, 'acier', 3)
    Fe = Matrix.Translation(q+V3((0, -.2, -2.6)))@Matrix.Rotation(a*.6, 4, 'Y')
    et = pave('Etiquette', (0, 0, 0), (9, .35, 5.6), 'fer_blanc', Fe)
    fondre(et, grave(txt, base3(Fe@V3((0, -.185, -.2)), Fe.to_3x3()@UX, (0, -1, 0)), 1.9, 'encre'))
etiquette((-61, -25.8, ZF+11), '0112-7', .12)
etiquette((31, -32.9, 71), 'DU 0417', -.2)

tuyau('Cable_queue', [(-89, -31.8, 70), (-90, -16, 63), (-90.4, 0, 61.4), (-90, 16, 63), (-89, 31.8, 70)], .7, 'mailles', lisse=False, n=3)

# ================================================================ jeu
ancre('poignee', (83, -25.6, ZL+17), (0, -1, 0), cote='gauche')
ancre('poignee', (83, 25.6, ZL+17), (0, -1, 0), cote='droite')
ancre('interaction', (-20, -50, 60), (0, -1, 0), action='examiner')
ancre('interaction', (ck.x, -48, ck.z), (0, -1, 0), action='lire_compteur')
collision(boite_col((-24, 0, 62), (132, 66, 40)), seul=True)
for s in (-1, 1): collision(boite_col((XA, s*36, 40), (70, 9, 76)), seul=True)
collision(boite_col((66, 0, 62), (48, 56, 14)), seul=True)

def rouler(t):
    for p in roues: tourner(p, z=360*t)
    tourner(pg, z=-360*t*z1/z2)
    tourner(bq, z=84)            # repliées vers la queue, sous le plateau : le porteur marche devant
cycle('repos', 1.0, lambda t: None)
cycle('marche', 2.4, rouler, avance=round(2*math.pi*R/100, 3))



exporter(dict(titre='Chariot à bras', resume="Chariot de messagerie à deux roues de fer, chargé de pièces détachées ; le compteur sur le moyeu facture chaque tour au porteur", fiche='docs/ville/vie-de-rue/accessoires-de-rue.md', metier='porteur'), taille=(180, 90, 95))
