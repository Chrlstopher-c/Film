# Enseigne du syndicat des Bras (SOC-FACT-SYND) : la pince d'un Bras réformé, boulonnée sous le bout de la poutre de la loge.
# Énergie : la gravité de la gueuse de 12 kg et le ressort de rappel ouvrent les mors ; la traction du câble, donnée
# depuis l'atelier, les referme. Transformation : câble sur secteur (rayon 140), deux roues de 17 dents, module 20 mm,
# entraxe 340, qui obligent les mors à bouger ensemble et en sens contraires. Mouvement : 63 degrés par mors.
# Chaleur perdue : aucune vapeur, la pièce est morte ; seul le frottement des axes, dans l'huile noire qui goutte.
# Entretien : graisseurs sur les deux axes, ligature du câble, rechargement à la soudure du mors droit.
# Repos : ouverte vers le sol (la demi-nuit). Fixation en y = 0 (platine de poutre), l'objet avance vers -Y ; z = 0 à la pointe des mors.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('pince_ouverte', 'objet', tol=.14)

def use(o, suie=None, huile=None):
    if suie is not None: o['suie'] = suie
    if huile is not None: o['huile'] = huile
    return o
def plan(y): return base3((0, y, 0), UX, -UY)       # plaque dans le plan XZ : contour (x, z), épaisseur selon Y
def tete(p, n, r=.9, mat='acier'):                  # tête carrée en dix triangles
    Mx = repere(p, n, (p[0]*7+p[2]*13) % 1.5)
    V = [Mx@V3((q*math.cos(math.pi/2*i), q*math.sin(math.pi/2*i), h)) for q, h in ((r*1.25, -r*.3), (r*1.0, r*1.0)) for i in range(4)]
    maillage('Vis', V, [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)]+[(4, 5, 6, 7)], mat, lisse=25)
def tub(nom, pts, r, mat, n=5): return tuyau(nom, pts, r, mat, lisse=False, n=n)
def graisse(p, n, r=1.1): tour('Graisseur', [(r*.55, -r*.6), (r*.55, r*.7), (r, r*1.2), (r*.8, r*2.2), (0, r*2.5)], repere(p, n), 'laiton', 6)
def bloc(nom, c, d, mat):                            # pavé à arêtes vives : douze triangles
    return maillage(nom, [V3(c)+V3((x*d[0], y*d[1], z*d[2]))/2 for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)],
        [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, lisse=25)
def arete(o):                                       # plaque à simple chanfrein plat : pas d'arête cassée inutile
    o.data.extrude += o.data.bevel_depth; o.data.bevel_depth = 0; return o

ZP, XG, YM = 46.0, 17.0, -62.0          # axes des mors, demi-entraxe, plan des mors
AXE = (0, -1, 0)
mg = pivot('mors_g', (-XG, YM, ZP), None, AXE)
md = pivot('mors_d', (XG, YM, ZP), None, AXE)
ouvrir = 65.0

# ============================ 1. POUTRE de la loge (le bout), platine en y = 0, jambe de force, œillet du câble
for z, e in ((127.0, 2.0), (149.0, 2.0)): use(boite('Aile', (0, -43.5, z), (13, 87, e), 'fer_noir', .4), .6)
use(boite('Ame', (0, -43.5, 138), (2.2, 87, 21), 'fer_noir', .3), .5)
for y in (-7, -38, -79):
    for s in (-1, 1): bloc('Raidisseur', (s*3.6, y, 138), (5.4, 1.2, 21), 'fer_noir')
for s in (-1, 1):
    rivets_ligne((s*4.6, -4, 150.0), (s*4.6, -84, 150.0), UZ, 27.0, 1.2, 'fer_noir')
    rivets_ligne((s*4.6, -4, 126.0), (s*4.6, -84, 126.0), -UZ, 27.0, 1.2, 'fer_noir')
boite('Bout_poutre', (0, -87.3, 138), (13, 1.6, 24), 'tole_rouillee', .3)
for x, z in ((-4, 131), (4, 131), (-4, 145), (4, 145)): tete((x, -88.0, z), -UY, 1.2, 'acier')
P = [(-13, 90), (13, 90), (16, 96), (16, 146), (12, 150), (-12, 150), (-16, 146), (-16, 96)]
trou = lambda x, z, r: cercle(x, z, r, 10)
use(plaque('Platine_mur', [P, trou(9, 116, 2.6)], 2.0, plan(-1.0), 'fonte', .4), .6)
for x in (-11, 11):
    for z in (96, 143): tete((x, -2.0, z), -UY, 1.5, 'acier' if (x, z) != (11, 96) else 'bronze')
tour('Oeillet', [(2.6, -1.2), (3.9, -.8), (3.9, .8), (2.6, 1.2)], repere((9, -2.0, 116), -UY), 'laiton_mat', 14)
# jambe de force : deux fers plats et leurs boulons
for s in (-1, 1):
    use(balayage('Jambe', [V3((s*3.6, -1.6, 99)), V3((s*3.6, -44, 127))], [(-1.1, -2.6), (1.1, -2.6), (1.1, 2.6), (-1.1, 2.6)], 'fer_noir', haut=UX), .5)
    tete((s*4.9, -5.0, 101.2), V3((s, 0, 0)), 1.1); tete((s*4.9, -40.5, 124.6), V3((s, 0, 0)), 1.1)
barre('Entretoise_jambe', (-3.8, -22, 112.5), (3.8, -22, 112.5), 1.1, 'acier')

# ============================ 2. POIGNET : bride sous la poutre, deux flasques, les axes et leurs paliers
use(boite('Bride', (0, -62, 123.2), (46, 17, 4.8), 'fonte', .8), .5, .2)
for x in (-18, -7, 7, 18):
    for y in (-68, -56): tete((x, y, 120.8), -UZ, 1.3, 'acier' if (x, y) != (-18, -68) else 'laiton_mat')
def flasque(y, mat, ep):
    ext = [(-22, 121.5), (-12, 121.5), (12, 121.5), (22, 121.5), (20, 100), (13, 82), (24, 60), (27, 45), (22, 35), (12, 34), (6, 46),
           (0, 49), (-6, 46), (-12, 34), (-22, 35), (-27, 45), (-24, 60), (-13, 82), (-20, 100)]
    jours = [[(-13, 112), (-3, 112), (-3, 92), (-9, 86)], [(3, 112), (13, 112), (9, 86), (3, 92)], [(-9, 74), (9, 74), (12, 62), (0, 55), (-12, 62)]]
    use(arete(plaque('Flasque', [ext]+jours, ep, plan(y), mat, .4)), .45, .3)
flasque(-56.3, 'fer_noir', 2.4); flasque(-67.7, 'fonte', 2.4)
for x, z in ((-16, 116), (16, 116), (-10, 80), (10, 80)):
    barre('Entretoise', (x, -69, z), (x, -55, z), 1.5, 'acier', n=6); tete((x, -68.9, z), -UY, 1.1, 'bronze')
for s in (-1, 1):
    x = s*XG
    use(barre('Axe', (x, -41.5, ZP), (x, -76.0, ZP), 3.0, 'acier_poli', .4, 6), .1, 1.0)
    for y, d in ((-54.6, 1), (-69.4, -1)):
        use(tour('Palier', [(3.0, 0), (6.2, 0), (6.2, 1.3), (4.6, 2.2), (3.0, 2.2)], repere((x, y, ZP), (0, d, 0)), 'bronze', 6 if d < 0 else 6), .2, .8)
    graisse((x, -68.9, ZP+5.0), -UY)
# minium resté dans les creux des flasques
for s in (-1, 1):
    tub('Minium', [(s*19, -69.0, 100), (s*14.0, -69.0, 86), (s*13.0, -69.0, 82), (s*19, -69.0, 70), (s*23.0, -69.0, 58)], .45, 'peinture_rouge', 4)

# ============================ 3. MORS de forge : 70 cm de l'axe à la pointe, deux roues dentées solidaires
def mors(p, s, roue_M, phase):
    o = V3((s*XG, YM, ZP))
    W = lambda u, v, y=0.0: V3((o.x+s*u, YM+y, ZP+v))           # u vers l'extérieur
    ext = [(-2, 9), (-14, 11), (-28, 8), (-45, 1), (-58, -8), (-69, -20), (-74, -32), (-70, -42), (-60, -46), (-55, -44),
           (-60, -40), (-61, -33), (-58, -28), (-53, -27), (-54, -22), (-47, -19), (-48, -14), (-39, -12), (-40, -8), (-30, -7), (-20, -9), (-11, -10), (-2, -10), (6, -8), (10, -2), (10, 4), (6, 8)]
    pts = [(-s*u, v) for u, v in ext]
    # contour en (x, z) monde ; u négatif = extérieur pour le mors gauche
    C = [(o.x-s*u*-1 if False else o.x+s*(-u), ZP+v) for u, v in ext]
    with pris(p):
        use(plaque('Mors', [C, cercle(o.x, ZP, 3.0, 12)], 6.2, plan(YM), 'fer_noir', .9), .5, .35)
        # nervure forgée sur les deux faces, goutte de minium dans la gorge
        G = [(-3, 2), (-16, 3), (-33, -1), (-48, -8), (-61, -18), (-66, -30), (-63, -39)]
        for y in (-3.3, 3.3):
            use(tub('Nervure', [(o.x-s*u, YM+y, ZP+v) for u, v in G], 1.1, 'acier' if y < 0 else 'fer_noir', 5), .35, .2)
        use(tub('Gorge_minium', [(o.x-s*u, YM-3.35, ZP+v-2.6) for u, v in G[1:-1]], .55, 'peinture_rouge', 4), .5)
        # moyeu, clavette, bouton de bout d'axe
        tour('Moyeu_mors', [(3.0, 0), (9.0, 0), (9.0, 1.2), (7.4, 2.0), (3.0, 2.0)], repere((o.x, YM-3.0, ZP), -UY), 'fonte', 22)
        for i in range(4):
            a = i*math.pi/2+.4*s; tete((o.x+5.6*math.cos(a), YM-5.0, ZP+5.6*math.sin(a)), -UY, .75, 'acier' if i else 'laiton_mat')
        tour('Chapeau_axe', [(0, 0), (3.6, 0), (3.6, 2.2), (2.4, 3.4), (0, 3.6)], repere((o.x, -75.4, ZP), -UY), 'acier', 8)
        bloc('Clavette', (o.x, -76.6, ZP+2.8), (1.4, 2.4, 1.4), 'bronze')
        # pointe durcie, polie par les prises
        for k, (u, v) in enumerate(((-58, -44.2), (-53.6, -26.8), (-47.3, -18.8), (-39.3, -11.8))):
            bloc('Cran', (o.x-s*u, YM, ZP+v), (3.0 if k else 5.0, 7.0, 1.6 if k else 2.2), 'acier_poli')
        # roue de synchronisation
        g = roue('Roue_'+('g' if s < 0 else 'd'), 2.0, 17, 5.0, roue_M@Matrix.Rotation(phase, 4, 'Z'), 'laiton' if s < 0 else 'bronze', trou=3.0, bras=5)
        use(arete(g), .3, .55)
        tour('Moyeu_roue', [(3.0, -3.6), (6.0, -3.6), (6.0, 3.6), (3.0, 3.6)], repere((o.x, -50.0, ZP), -UY), 'acier', 16)

Mg = base3((-XG, -50.0, ZP), UX, -UY)
Md, ph = engrener(Mg, 2.0, 17, 17, 0.0)
mors(mg, -1, Mg, 0.0)
mors(md, 1, Md, ph)

# ---- mors droit rechargé à la soudure, rapiécé ; mors gauche frappé de son numéro
with pris(md):
    for k in range(5):
        a = V3((XG+61.5+k*.0, YM-3.6, ZP-14-k*4.4))
        pts = [(XG+59+2.2*k-.45*k*k, YM-3.7-.1*(k % 2), ZP-12-4.6*k), (XG+66+1.0*k-.35*k*k, YM-3.9, ZP-15.5-4.6*k)]
        tub('Cordon', [pts[0], (V3(pts[0])+V3(pts[1]))/2+V3((0, -.3, .9)), pts[1]], 1.05-.05*k, 'acier' if k % 2 else 'fer_blanc', 4)
    use(plaque('Rapiece', [[(XG+24, ZP+7.6), (XG+39, ZP+2.6), (XG+40, ZP-6), (XG+27, ZP-4)]], .8, plan(YM-3.45), 'tole_rouillee', .2), .2)
    for u, v in ((27, 4.5), (36.5, .6), (37.5, -3.6), (28.5, -1.6)): tete((XG+u, YM-3.9, ZP+v), -UY, .8, 'laiton_mat' if u == 36.5 else 'acier')
with pris(mg):
    o_ = texte('BRF-4-2291', base3((-XG-29, YM-3.25, ZP+4.4), V3((1, 0, .2)).normalized(), -UY), 3.6, 'laiton_mat', .12)
    o_['suie'] = .1; o_.data.resolution_u = 1; o_.data.extrude = 0

# ============================ 4. CÂBLE : secteur à gorge sur l'axe droit, poulie de renvoi, œillet, départ vers l'atelier
R_ = 14.0
def secteur(c, a0, a1, y, mat):
    x0, z0 = c; n = 12; A = [math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    ext = [(x0+R_*1.08*math.cos(a), z0+R_*1.08*math.sin(a)) for a in A]+[(x0+5*math.cos(a), z0+5*math.sin(a)) for a in A[::-1]]
    am = math.radians((a0+a1)/2)
    jour = [(x0+r*math.cos(am+d), z0+r*math.sin(am+d)) for r, d in ((11.6, -.45), (11.6, .45), (7.4, .25), (7.4, -.25))]
    use(plaque('Secteur', [ext, jour], 2.6, plan(y), mat, .4), .3, .3)
with pris(md):
    secteur((XG, ZP), 158, 262, -73.0, 'laiton_mat')
    tour('Moyeu_secteur', [(3.0, -1.8), (6.4, -1.8), (6.4, 1.8), (3.0, 1.8)], repere((XG, -73.0, ZP), -UY), 'laiton', 16)
    # câble enroulé sur le secteur et serre-câble
    arc = [(XG+R_*1.1*math.cos(math.radians(a)), -73.0, ZP+R_*1.1*math.sin(math.radians(a))) for a in range(180, 253, 12)]
    tub('Cable_secteur', arc, .65, 'acier', 5)
    for k in (0, 1):
        a = math.radians(244+k*8); c = V3((XG+R_*1.1*math.cos(a), -73.9, ZP+R_*1.1*math.sin(a)))
        bloc('Serre_cable', c, (2.6, 2.4, 1.6), 'fonte'); tete(c+V3((0, -1.2, 0)), -UY, .5)
xc = XG-R_*1.1
use(tub('Cable', [(xc, -73.0, ZP), (xc, -73.0, 80), (xc, -73.0, 111.0), (xc, -71.6, 114.8), (xc, -68.0, 116.6), (xc+1.0, -60, 116.8), (7.0, -30, 116.4), (9.0, -8, 116), (9.0, 1.5, 116)], .65, 'acier', 5), .25, .5)
# épissure ligaturée au cuivre, un brin qui rebique
tour('Ligature', [(.65, -3.0), (1.3, -2.4), (1.0, -1.8), (1.35, -1.2), (1.0, -.6), (1.35, 0), (1.0, .6), (1.35, 1.2), (.65, 3.0)], repere((xc, -73.0, 70), UZ), 'cuivre', 8)
tub('Brin', [(xc+.5, -73.4, 73), (xc+1.8, -74.6, 75.6), (xc+3.6, -74.8, 75.0)], .18, 'acier', 3)
tour('Poulie', [(1.2, -1.2), (4.2, -1.2), (4.2, -.8), (3.0, 0), (4.2, .8), (4.2, 1.2), (1.2, 1.2)], repere((xc, -68.0, 113.0), UX), 'laiton', 18)
barre('Axe_poulie', (xc-3.0, -68, 113), (xc+3.0, -68, 113), 1.1, 'acier_poli', n=8)
for s in (-1, 1): bloc('Chape_poulie', (xc+s*2.2, -68, 117), (1.1, 4.0, 10.5), 'fer_noir')

# ============================ 5. RESSORT de rappel : torsion sur l'axe gauche, une branche au poignet, l'autre au mors
pts = []
for i in range(int(5.5*7)+1):
    t = i/7.0; a = -2*math.pi*t; pts.append(V3((-XG+6.2*math.cos(a), -70.3-t*1.9, ZP+6.2*math.sin(a))))
p0 = pts[0]; p1 = pts[-1]
tub('Ressort_torsion', [V3((-XG+2, -68.6, ZP+18))]+pts+[V3((-XG-9.5, p1.y, ZP-4))], .8, 'acier', 4)
barre('Ergot', (-XG+2, -67, ZP+18.6), (-XG+2, -72, ZP+18.6), 1.3, 'bronze', n=8)
with pris(mg):
    barre('Ergot_mors', (-XG-10, -64, ZP-5), (-XG-10, p1.y-1.5, ZP-5), 1.2, 'bronze', n=8)

# ============================ 6. CONTREPOIDS : bras à l'arrière, sur l'axe gauche, gueuse de 12 kg pendue droite
LX, LZ = 16.0, -25.0                                                # bout du bras, relatif à l'axe
with pris(mg):
    use(plaque('Bras_gueuse', [[(-XG-4, ZP+5), (-XG+4, ZP+5), (-XG+LX+2.6, ZP+LZ+1.6), (-XG+LX, ZP+LZ-3), (-XG+LX-3, ZP+LZ-1.6), (-XG-5, ZP-3)], cercle(-XG, ZP, 3.0, 12), cercle(-XG+LX, ZP+LZ, .75, 8)], 2.0, plan(-42.6), 'fer_noir', .4), .4, .4)
    tour('Moyeu_bras', [(3.0, -2.0), (5.6, -2.0), (5.6, 2.0), (3.0, 2.0)], repere((-XG, -42.6, ZP), -UY), 'fonte', 14)
ex, ez = -XG+LX, ZP+LZ
gu = pivot('gueuse', (ex, -38.6, ez), mg, AXE)
with pris(gu):
    barre('Goupille', (ex, -44.5, ez), (ex, -36.6, ez), .9, 'acier', n=8)
    for y in (-40.6,):
        tub('Anse', [(ex-2.4, y, ez-4.6), (ex-2.0, y, ez-1.0), (ex, y, ez+1.4), (ex+2.0, y, ez-1.0), (ex+2.4, y, ez-4.6)], .7, 'fer_noir', 5)
    # gueuse de fonte à dépouille, comme sortie du sable
    g = tour('Gueuse', [(0, 0), (5.2, 0), (6.0, 1.0), (5.6, 14.0), (4.6, 16.6), (0, 17.0)], repere((ex, -40.6, ez-4.6-16.4), UZ), 'fonte', 8); use(g, .6, .2)
    tour('Cerclage', [(5.4, -1.0), (6.4, -1.0), (6.4, 1.0), (5.4, 1.0)], repere((ex, -40.6, ez-14.0), UZ), 'tole_rouillee', 8)
    t_ = texte('12', base3((ex, -47.0, ez-9.2), UX, -UY), 5.4, 'laiton_mat', .12); t_.data.resolution_u = 1; t_.data.extrude = 0
    tete((ex, -46.8, ez-15.0), -UY, .6, 'cuivre')

# ============================ 7. VÉRIN D'HUILE VIDÉ : toujours boulonné, tige rentrée, orifices bouchés, plus d'huile
VA, VB = V3((31.0, -61.5, 112)), V3((33.0, -61.5, 79))
boite('Chape_verin', (25.6, -62, 114), (11, 12.4, 5), 'fonte', .6)
barre('Axe_chape', (31, -66.6, 112.6), (31, -56.6, 112.6), 1.5, 'acier', n=8)
d_ = (VB-VA).normalized()
use(tour('Fut_verin', [(0, -3.4), (2.4, -3.4), (2.6, -1.4), (4.6, -.4), (4.6, 4), (4.0, 4.6), (4.0, 27), (4.8, 27.6), (4.8, 31), (2.0, 31.6), (0, 31.6)], repere(VA, d_), 'laiton_mat', 16), .35, .9)
barre('Tige_morte', VA+d_*31, VA+d_*39, 1.4, 'acier_poli', n=10)
tour('Chape_libre', [(1.0, -1.6), (2.8, -1.6), (2.8, 1.6), (1.0, 1.6)], repere(VA+d_*41, UY), 'acier', 10)
for k in (6.0, 24.0):
    p = VA+d_*k+V3((0, -4.6, 0))
    tour('Bouchon', [(1.6, -.8), (1.9, .6), (1.9, 1.6), (0, 2.0)], repere(p, -UY), 'acier', 6)
for k in (8.0, 22.0): collier(VA+d_*k, d_, 4.5, 'fer_noir')
use(tub('Durite_coupee', [VA+d_*24+V3((2.6, -3.0, 0)), VA+d_*24+V3((7.0, -3.4, -3)), VA+d_*24+V3((8.0, -3.0, -10)), VA+d_*24+V3((6.6, -2.8, -15))], 1.3, 'bitume', 6), .4, .9)
tour('Raccord_coupe', [(0, 0), (1.6, 0), (1.6, 2.0), (.9, 2.6)], repere(VA+d_*24+V3((6.6, -2.8, -14.0)), (-.2, 0, -1)), 'laiton', 6)

# ============================ 8. PLAQUES : inventaire et location, vissées sur le flasque avant
boite('Tasseau', (-12.5, -69.6, 101.0), (18, 2.0, 15), 'fer_noir', .3)
av_ = set(bpy.data.objects)
plaque_id((-13.0, -70.64, 101.0), -UY, [('INV. 4-2291', 2.8), ('PIÈCE MORTE', 2.05), ('À LA FONDERIE', 1.85), ('0,1 TH PAR JOUR', 1.75)], 23.5, 13.5)
for o in set(bpy.data.objects)-av_:
    if o.type == 'FONT': o.data.resolution_u = 1; o.data.extrude = 0
for x in (-23.4, -2.6): tete((x, -70.65, 101.0), -UY, .7, 'acier')
# plomb du contrôleur, pendu à son fil
tub('Fil_plomb', [(-22.5, -70.6, 95.4), (-24.5, -71.8, 90), (-22.6, -71.6, 86.2)], .22, 'acier', 3)
tour('Plomb', [(0, -1.0), (1.8, -.6), (1.8, .6), (0, 1.0)], repere((-22.5, -71.6, 85.4), -UY), 'zinc', 10)

# ============================ 9. HUILE noire sous les axes : coulures figées et goutte au bout
for x, y, l, w in ((-XG+1.5, -68.95, 9.0, 1.6), (-XG-2.0, -68.95, 5.0, 1.0), (XG-1.0, -68.95, 8.0, 1.5), (XG+2.6, -68.95, 4.5, .9)):
    z = ZP-5.6
    o = maillage('Coulure', [(x-w, y, z), (x+w, y, z), (x+w*.35, y, z-l*.7), (x+w*.5, y, z-l), (x-w*.3, y, z-l*.85), (x-w*.45, y, z-l*.4)], [(0, 5, 4, 3, 2, 1)], 'bitume', lisse=10); o['huile'] = 1.0
vapeur((-XG, -66, ZP-8), (0, 0, -1), .12, .01, .1, 'goutte', .15)

# ============================ 10. ANCRES et CYCLES
ancre('interaction', (-13, -71, 101), (0, -1, 0), action='lire_plaque')
ancre('interaction', (9.0, -1.0, 116), (0, -1, 0), action='tirer_cable')

def pose(a):   # a : fermeture en degrés (0 = ouverte, au repos)
    tourner(mg, z=a); tourner(md, z=-a); tourner(gu, z=-a)
def ferme(t):  # le câble tire : départ lent (inertie de la gueuse), choc et petit rebond
    u = min(t/.82, 1.0); a = ouvrir*(u*u*(3-2*u))
    if t > .82: a = ouvrir-4.0*abs(math.sin(math.pi*(t-.82)/.18*2))*(1-t)/.18
    pose(a)
def ouvre(t):  # on lâche le câble : la gueuse emporte les mors, dépassement puis rattrapage
    if t < .6: a = ouvrir*(1-(t/.6)**2)
    else: v = (t-.6)/.4; a = -7.0*math.sin(3*math.pi*v)*(1-v)**1.5
    pose(a)
def repos(t):  # tic d'articulation au vent : un frémissement, puis un claquement de jeu
    tic = 2.2*math.sin(math.pi*(t-.55)/.08)*(1-(t-.55)/.08) if .55 < t < .63 else 0.0
    pose(.6*math.sin(2*math.pi*t)+.4*math.sin(6*math.pi*t)+tic)
cycle('repos', 5.0, repos)
cycle('ferme', 3.0, ferme, boucle=False)
cycle('ouvre', 3.0, ouvre, boucle=False)

exporter(dict(titre='Pince ouverte', resume='enseigne du syndicat des Bras : pince de forge réformée sous le bout de la poutre de la loge, mors ouverts vers le sol',
    fiche='docs/societe/factions/syndicat-des-bras.md'), au_sol=False, taille=(190, 90, 150), tolerer=('Coulure', 'Texte', 'Brin'))
