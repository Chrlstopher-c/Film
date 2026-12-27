# Le Concierge-dormant (BES-FIX-PORTE), PTE-VI-2207. Porte P3, passage 1000 x 2200, face extérieure en y = 0.
# Silhouette : porche de fonte trop haut, boîte de laiton au toit dissymétrique, porte-voix qui pend à droite, dalle qui avance.
# Masses : tête-linteau lourde (esprit), deux jambages noirs ; romaine et tambour en bosse à droite, rail de clés à gauche.
# Énergie : 110 V (K-N07) sur porcelaine -> moteur à cuivre -> étage droit -> vis sans fin -> roue du pivot ; barillet de 30 h ; chaleur par les ouïes.
# Geste : la dalle cède, le fléau trotte, les volets s'ouvrent en éventail, l'oeil descend, la mâchoire claque, le battant tourne.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca as M_
from archi import grille_huit
import random; rnd = random.Random(2207)
demarrer('concierge', 'creature', tol=.035)

_dev = M_._developpante
M_._developpante = lambda m, z, **k: _dev(m, z, **dict(k, k=2))   # flancs à deux points : la denture reste lisible, le budget tient
_pq = M_.plaque   # roues découpées à l'emporte-pièce : pas de chanfrein, le budget passe aux rouages visibles
M_.plaque = lambda nom, c, ep, Mx, mat, biseau=.05: _pq(nom, c, ep, Mx, mat, 0. if nom.startswith(('Roue', 'Pignon', 'Rouage')) else biseau)
_tour = M_.tour   # boîtiers de cadran à vingt pans : à 12 cm de rayon, la corde ne se voit pas
M_.tour = lambda nom, pr, Mx, mat, n=None, *a: _tour(nom, pr, Mx, mat, 20 if nom in ('Boitier', 'Verre') and n is None else n, *a)
LA, LM, CU, BZ, FN, FO, AC, AP, VERT = 'laiton', 'laiton_mat', 'cuivre', 'bronze', 'fer_noir', 'fonte', 'acier', 'acier_poli', 'peinture_verte'
TAU = 2*math.pi
FACE = -UY

def F(x, z, y, roll=0.):
    """repère d'une platine verticale : x = X monde, y local = Z monde, z local = vers la rue"""
    return base3((x, y, z), UX, FACE) @ Matrix.Rotation(roll, 4, 'Z')
def B(nom, x0, x1, y0, y1, z0, z1, mat, bv=.3):
    return boite(nom, ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2), (x1-x0, y1-y0, z1-z0), mat, bv)
def V(p, n=FACE, r=.45, mat=AC, t='carree'):
    """vis légère : quatre pans chanfreinés ; les grosses têtes fendues gardent leur fente"""
    if r >= .95 or (r >= .75 and t == 'fendue'): return vis(V3(p), n, r, mat, t, rondelle=False)
    a, c = r*.95, r*.6; o = maillage('Vis', [(-a,-a,-r*.3), (a,-a,-r*.3), (a,a,-r*.3), (-a,a,-r*.3), (-c,-c,r*.9), (c,-c,r*.9), (c,c,r*.9), (-c,c,r*.9)], [(4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=30.)
    o.matrix_world = repere(V3(p), n, (p[0]*7+p[2]*13) % 1.5)
def riv(pts, n=FACE, r=.45, mat=BZ):
    """têtes rondes à quatre pans (douze triangles), une seule pièce"""
    a = np.linspace(0, TAU, 4, endpoint=False)
    base = np.array([[r*1.08*math.cos(t), r*1.08*math.sin(t), -r*.25] for t in a]+[[r*.75*math.cos(t), r*.75*math.sin(t), r*.48] for t in a]+[[0, 0, r*.7]])
    Q = np.array(V3(n).to_track_quat('Z', 'Y').to_matrix()); VV = []; FF = []
    for i, p in enumerate(pts):
        o = i*9; VV.append(base@Q.T+np.array(p))
        for j in range(4): k = (j+1) % 4; FF += [[o+j, o+k, o+4+k, o+4+j], [o+4+j, o+4+k, o+8]]
    maillage('Rivets', np.concatenate(VV), FF, mat, lisse=70.)
def lig(a, b, pas=4.5, r=.45, mat=BZ, n=FACE):
    a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/(pas*1.17)))+1); riv([a.lerp(b, i/(k-1)) for i in range(k)], n, r, mat)
def cyl(nom, a, b, r, mat, n=8, bv=.15): return barre(nom, a, b, r, mat, bv, n)
def disque(nom, x, z, y, r, ep, mat, n=24, trou_=0.):
    pr = [(trou_, 0), (r-.3, 0), (r, .3), (r, ep-.3), (r-.3, ep), (trou_, ep)]
    return tour(nom, pr, F(x, z, y), mat, n)
def lueur(o, i): o['intensite'] = i; return o
def rondo(x, z, y, r0, r1, ep, mat, n=24):
    return tour('Lunette_anneau', [(r0, 0), (r1, 0), (r1, ep*.6), (r1-.6, ep), (r0+.4, ep), (r0, ep*.5)], F(x, z, y), mat, n)

# ======================================================== 1. SEUIL ET DALLE A ROMAINE
# cadre de cornière scellé au sol, la dalle flotte dedans
for x0, x1, y0, y1 in ((-58, -55.4, -62, 0), (55.4, 58, -62, 0), (-58, 58, -62, -60.4)):
    B('Corniere_seuil', x0, x1, y0, y1, 0, 2.4, FN)
B('Seuil_fonte', -52, 52, -.6, 13, 0, 3.0, FO, .4)
for x in np.linspace(-46, 46, 9): V((x, 1.6, 3.0), UZ, .5)
for x in (-56.7, 56.7):
    for y in (-56, -40, -24, -8): V((x, y, 2.4), UZ, .6, BZ if (x > 0 and y == -24) else AC)
dalle = pivot('dalle', (0, -30, 0))
with pris(dalle):
    B('Dalle_tole', -55.2, 55.2, -60.2, -.8, 1.3, 2.3, 'plaque_sol', .25)
    B('Nez_dalle', -54, 54, -60.6, -59, 1.0, 2.4, AP, .2)
    # stries : larmes en quinconce, effacées en deux ovales
    k = 0
    for i, y in enumerate(np.linspace(-55, -5, 9)):
        for j, x in enumerate(np.arange(-49+(i % 2)*4.5, 50, 9.)):
            use = any(((x-cx)/13.)**2 + ((y+28)/21.)**2 < 1 for cx in (-19, 19))
            a = .7 if (i+j) % 2 else -.7; c, s = math.cos(a)*2.6, math.sin(a)*2.6; h = 2.42 if use else 2.8
            if any(((x-cx)/9.)**2 + ((y+28)/16.)**2 < 1 for cx in (-19, 19)): continue
            maillage('Strie', [(x-c, y-s, 2.25), (x+s*.2, y-c*.2, 2.25), (x+c, y+s, 2.25), (x-s*.2, y+c*.2, 2.25), (x-c*.5, y-s*.5, h), (x+c*.5, y+s*.5, h)], [(0,1,5,4), (1,2,5), (2,3,4,5), (3,0,4)], AP if use else FN, lisse=20.)
    for cx in (-19, 19):   # coups de semelle : longues rayures claires dans le sens de la marche
        for i in range(13):
            x = cx+rnd.uniform(-8.5, 8.5); y = -28+rnd.uniform(-9, 9); l = rnd.uniform(2.5, 6.0)*(1-abs(x-cx)/16); w = rnd.uniform(.15, .4); d = rnd.uniform(-.8, .8)
            maillage('Rayure', [(x, y-l, 2.2), (x+w, y, 2.4), (x+d, y+l, 2.2), (x-w, y, 2.4)], [(0, 1, 2, 3)], AC)
    for x in (-51, 51):
        for y in (-55, -6): V((x, y, 2.3), UZ, .7, BZ, 'fendue')

# tringle de pesée : de l'angle de la dalle jusqu'au fléau, devant le jambage droit
with pris(dalle):
    cyl('Chape_dalle', (54, -3, 2.0), (54, -3, 8), 1.3, FN)
tige = pivot('tringle', (54, -3, 8))
with pris(tige):
    cyl('Tringle_pesee', (54, -3, 6), (54, -3, 98), .7, AP)
    for z in (30, 62): collier((54, -3, z), UZ, .75, BZ)
for z in (30, 70):
    B('Guide_tringle', 52.4, 56, -3.6, .6, z-1.2, z+1.2, BZ, .25); V((56.0, -1.5, z), UX, .4)

# ======================================================== 2. DORMANT : deux jambages de fonte (160 x 120), pattes scellées
for s in (-1, 1):
    x0, x1 = sorted((s*50, s*66))
    B('Jambage', x0, x1, 0, 12, 0, 228, FO, .7)
    B('Socle_jambage', x0-1.5 if s < 0 else x0-.0, x1+.0 if s < 0 else x1+1.5, -2.2, 13, 0, 24, FO, .8)
    B('Moulure_socle', x0-1.0 if s < 0 else x0, x1 if s < 0 else x1+1.0, -2.8, 13, 23, 27, FN, .6)
    B('Chapiteau', x0-2 if s < 0 else x0, x1 if s < 0 else x1+2, -3, 14, 216, 222, FN, .8)
    B('Chapiteau2', x0-3 if s < 0 else x0, x1 if s < 0 else x1+3, -4, 15, 221.5, 228, FO, .8)
    for dx in (-4.2, 0, 4.2):   # cannelures
        if not (s > 0): cyl('Cannelure', (s*58+dx, -.2, 30), (s*58+dx, -.2, 214), 1.25, FN, 6, .3)
    for z in (34, 210):
        for dx in (-5.4, 5.4): V((s*58+dx, 0, z), FACE, .9, AC)
    lig((s*51.6, 0, 30), (s*51.6, 0, 214), 13, .5, BZ)
    lig((s*64.4, 0, 30), (s*64.4, 0, 214), 13, .5, BZ)
    for i, z in enumerate((18, 80, 148, 206)):   # pattes scellées à la brique
        B('Patte', min(s*65, s*74.5), max(s*65, s*74.5), 8, 10.4, z-5, z+5, FN, .5)
        V((s*71.5, 8, z+2.2), FACE, 1.1, BZ if (i, s) == (2, 1) else AC); V((s*71.5, 8, z-2.2), FACE, .9, AC)
    # tableau intérieur : feuillure et joint d'amiante graphitée
    B('Joint_amiante', s*49.4 if s > 0 else -50.6, s*50.6 if s > 0 else -49.4, 9.2, 11.4, 3, 221, 'mailles', .3)
B('Traverse_haute', -50.5, 50.5, 0, 12, 222.6, 228, FO, .4)
B('Joint_haut', -50, 50, 8, 11.4, 221.8, 223.2, 'mailles', .2)
# gâches en face des verrous, côté droit
for z in (58, 140, 196):
    B('Gache', 49.0, 53.5, 3.6, 11.4, z-4.2, z+4.2, BZ, .5); V((51.5, 3.6, z+2.6), FACE, .5); V((51.5, 3.6, z-2.6), FACE, .5)
# matricule en Grille à huit sur le jambage droit, plaque de propriété
grille_huit('2207', F(60, 175, -.3), vertical=True, pas=1.6, r=.38)
plaque_id((58, -.1, 64), FACE, [('PTE-VI-2207', 1.7), ('LA FONDERIE', 1.5)], 15, 7)
# burette d'entretien pendue à son crochet (jambage gauche, côté rue)
cyl('Crochet', (-63, .5, 58), (-63, -5, 58), .55, FN); cyl('Crochet_bec', (-63, -5, 58), (-63, -5, 61), .5, FN)
tour('Burette', arrondir([(0, 0), (4.4, 0), (4.8, .8), (4.8, 8), (3.6, 10), (1.2, 11.2), (1.2, 12.6), (0, 12.8)], .4), repere((-63, -5.5, 43), UZ), CU, 14)
tuyau('Anse_burette', [(-63, -5.5, 55), (-63, -7.8, 57.6), (-63, -5, 59.2), (-63, -3.2, 55), (-63, -3.8, 51)], .45, LM, n=5)
cyl('Bec_burette', (-64.5, -8, 51), (-70, -12, 62), .35, LA, 6)
cyl('Collet_bec', (-63, -6.5, 49), (-64.8, -8.2, 51.5), .9, LA, 6)

# ======================================================== 3. RAIL A CLES (jambage gauche) : chariot à chaîne
XR = -58.
for z in (86, 204):
    B('Equerre_rail', XR-4.5, XR+4.5, -4.5, .5, z-2, z+2, BZ, .6); V((XR-3, -4.5, z), FACE, .55); V((XR+3, -4.5, z), FACE, .55)
for dx in (-2.6, 2.6): cyl('Rail_cle', (XR+dx, -4, 84), (XR+dx, -4, 206), .85, LA, 8)
pig = []
for z in (90, 200):
    o = plaque('Pignon_chaine', [[(r_*math.cos(TAU*(i+d)/12), r_*math.sin(TAU*(i+d)/12)) for i in range(12) for d, r_ in ((-.3, 2.7), (0, 3.7), (.3, 2.7))], cercle(0, 0, 1.0, 8)], .7, F(XR, z, -3.2), AC, .05); pig.append(pivot('pignon_cle', (XR, -3.2, z), None, FACE)); attacher(o, pig[-1])
    cyl('Axe_pignon', (XR, -1, z), (XR, -4.2, z), .9, AP)
for dx in (-3.35, 3.35): tuyau('Brin_chaine', [V3((XR+dx, -3.2, 90)), V3((XR+dx, -3.2, 200))], .42, FN, lisse=False, rayons=None, n=5)
for dx in (-3.35, 3.35): riv([(XR+dx, -3.6, z) for z in np.arange(93, 199, 3.2)], FACE, .55, AC)
chariot = pivot('chariot_cle', (XR, -4, 150))
with pris(chariot):
    B('Chariot', XR-4.4, XR+4.4, -7.2, -2.4, 146, 156, LM, .7)
    for dx in (-2.6, 2.6):
        for z in (147.5, 154.5): disque('Galet', XR+dx, z, -7.0, 1.3, 1.0, AP, 10)
    V((XR, -7.2, 151), FACE, 1.0, BZ, 'fendue')
    cyl('Bras_cle', (XR, -6.5, 148), (XR, -13, 146), .9, BZ)
cles = pivot('trousseau', (XR, -13, 146), chariot)
with pris(cles):
    tuyau('Anneau_cles', [V3((XR+5*math.sin(t), -13, 141+5*math.cos(t))) for t in np.linspace(0, TAU, 22)], .5, LA, lisse=False, n=5, bouts=False)
    for i, (a, L_, m) in enumerate(((-.9, 20, LM), (-.45, 26, AC), (.02, 18, BZ), (.48, 23, LA), (.92, 16, AC))):
        p = V3((XR+5*math.sin(a), -13-.35*(i % 3), 141-5*math.cos(a))); q = p+V3((math.sin(a)*2.5, 0, -L_))
        tuyau('Anneau_cle', [p+V3((2.4*math.sin(t), 0, -1.6+2.4*math.cos(t))) for t in np.linspace(0, TAU, 10)], .6, m, lisse=False, n=4, bouts=False)
        cyl('Tige_cle', p+V3((0, 0, -3.6)), q, .75, m, 6, .1)
        B('Panneton', q.x, q.x+3.6, q.y-.5, q.y+.5, q.z-.2, q.z+2.2, m, .2); B('Panneton2', q.x, q.x+2.6, q.y-.5, q.y+.5, q.z+3.0, q.z+4.4, m, .15)

# ======================================================== 4. ROMAINE ET TAMBOUR (jambage droit)
XB = 63.
B('Fond_romaine', 52, 75, -2.5, .6, 92, 158, FN, .6)
for x0, x1, z0, z1 in ((52, 54.2, 92, 158), (72.8, 75, 92, 158), (52, 75, 92, 95), (52, 75, 154.5, 158), (52, 75, 119.5, 121.5)):
    B('Cadre_romaine', x0, x1, -11.5, -2.2, z0, z1, LM, .5)
for x in (53.1, 73.9):
    for z in (93.4, 108, 121, 139, 156): V((x, -11.5, z), FACE, .65, BZ if z == 139 else AC)
# fléau gradué sur couteau, curseur poussé par came
cyl('Support_couteau', (57, -2, 128), (57, -7, 128), 1.0, FN)
plaque('Couteau', [[(-1.8, -3.4), (1.8, -3.4), (0, 0)]], 3.0, F(57, 128.6, -7), AP, .15)
flau = pivot('fleau', (57, -7, 129.2), None, FACE)
with pris(flau):
    B('Fleau', 53.6, 73.2, -8.2, -6.0, 128.6, 131.0, LA, .35)
    for i, x in enumerate(np.arange(58.5, 72.5, 1.4)):
        B('Trait', x-.12, x+.12, -8.35, -8.0, 129.6 - (.8 if i % 5 == 0 else 0), 130.8, 'encre', 0.001)
    disque('Contrepoids_tare', 54.8, 129.8, -8.8, 2.4, 3.2, FO, 14)
av = set(bpy.data.objects); cyl('Bielle_pesee_tete', (55, -7, 129), (54, -3, 97.5), .45, AP, 6); viser(set(bpy.data.objects)-av, flau, (55, -7, 129), tige, (54, -3, 97.5))
curseur = pivot('curseur', (62, -7.2, 131), flau)
with pris(curseur):
    B('Curseur', 60.4, 63.6, -9.2, -5.4, 127.6, 132.6, BZ, .5); cyl('Aiguille_curseur', (62, -8, 132), (62, -8, 135.6), .35, 'peinture_rouge', 6)
    V((62, -9.2, 130), FACE, .6, AC, 'fendue')
came = pivot('came', (67, -4, 146), None, FACE)
with pris(came):
    plaque('Came', [[((5.2+1.9*math.sin(t)**3+.8*math.cos(2*t))*math.cos(t), (5.2+1.9*math.sin(t)**3+.8*math.cos(2*t))*math.sin(t)) for t in np.linspace(0, TAU, 26, endpoint=False)], cercle(0, 0, 1.1, 8)], 1.6, F(67, 146, -5), BZ, .2)
    for a in (0, 2.1, 4.2): V((67+3*math.cos(a), -5.8, 146+3*math.sin(a)), FACE, .5)
cyl('Axe_came', (67, -2, 146), (67, -7, 146), .9, AP)
cyl('Suiveur', (67, -6.5, 139.5), (64, -6.5, 133.5), .5, AC, 6); cyl('Axe_suiveur', (64, -6, 133.8), (73.4, -6, 133.8), .7, AP, 6)
disque('Galet_suiveur', 67, 139.6, -6, 1.3, 1.4, AP, 10)
# grand cadran de lecture au-dessus
cadran(F(58.5, 147, -8.6), 4.2, 200, 160, 145, divisions=10, animer=None)
cyl('Col_cadran', (58.5, -2, 147), (58.5, -8.8, 147), 1.6, LM)
# tambour des passages : deux bobines, ruban de fer-blanc, poinçons
bob = []
for i, (x, r) in enumerate(((58.6, 5.2), (68.6, 3.7))):
    p = pivot('bobine%d' % i, (x, -6, 107), None, FACE); bob.append(p)
    with pris(p):
        disque('Enroulement', x, 107, -4.6, r, 3.6, 'fer_blanc', 20)
        plaque('Joue_bobine', [cercle(0, 0, r+.9, 20), cercle(0, 0, 1.1, 8)]+[[( (r*.55)*math.cos(a)+r*.2*math.cos(t), (r*.55)*math.sin(a)+r*.2*math.sin(t)) for t in np.linspace(0, TAU, 7, endpoint=False)] for a in (0, 2.09, 4.18)], .5, F(x, 107, -8.6), LM, .1)
        V((x, -8.9, 107), FACE, 1.0, BZ, 'fendue')
    cyl('Axe_bobine', (x, -2, 107), (x, -8.6, 107), .7, AP)
B('Ruban_haut', 58.6, 68.6, -7.2, -5.6, 112.0, 112.25, 'fer_blanc', .02)
tuyau('Ruban', [V3((58.6, -6.4, 112.15)), V3((63.4, -6.4, 114.6)), V3((68.6, -6.4, 110.7))], .18, 'fer_blanc', n=4)
poinc = pivot('poincon', (63.4, -6.4, 116))
with pris(poinc):
    cyl('Poincon', (63.4, -6.4, 115.0), (63.4, -6.4, 119.0), .9, AC, 8); cyl('Pointe', (63.4, -6.4, 113.8), (63.4, -6.4, 115.2), .25, AP, 5)
B('Guide_poincon', 61.6, 65.2, -7.4, -2, 117.2, 119.4, FN, .3)
# plomb de scellé
tuyau('Fil_plomb', [(70.5, -11.5, 95), (71, -13, 90), (73, -12, 92.5), (73.8, -11.3, 95)], .15, AC, n=4); tour('Plomb', arrondir([(0, 0), (1.3, .3), (1.3, 1.6), (0, 1.9)], .3), repere((71.2, -13, 88.6), UZ), 'zinc', 8)

# ======================================================== 5. BATTANT sur crapaudine
XH, YH = -49.6, 11.
porte = pivot('porte', (XH, YH, 0))
with pris(porte):
    B('Ame_battant', -49.2, 49.2, 6.6, 9.8, 4.6, 221.2, VERT, .5)
    # cadre de fer noirci
    for x0, x1, z0, z1 in ((-49.4, -41.8, 4, 221.6), (41.8, 49.4, 4, 221.6), (-41.8, 41.8, 4, 17), (-41.8, 41.8, 213, 221.6), (-41.8, 41.8, 103, 110), (-41.8, 41.8, 163, 169)):
        B('Cadre', x0, x1, 5.2, 10.4, z0, z1, FN, .6)
    lig((-45.6, 5.2, 10), (-45.6, 5.2, 216), 9.5, .75, BZ); lig((45.6, 5.2, 10), (45.6, 5.2, 216), 9.5, .75, BZ)
    lig((-38, 5.2, 10.5), (38, 5.2, 10.5), 9.5, .75, BZ); lig((-38, 5.2, 217), (38, 5.2, 217), 9.5, .75, BZ)
    lig((-38, 5.2, 106.5), (38, 5.2, 106.5), 9.5, .6, BZ)
    # panneau bas embouti, sous la lucarne
    plaque('Emboutissage', [rectangle(74, 25, 6), rectangle(68, 19, 4)], 2.0, F(0, 30.5, 5.9), VERT, .7)
    # trois plaques de poussée à trois hauteurs (petits, gabarits, veilleurs)
    for x, z, w, h in ((19, 30.5, 19, 13), (31, 90.0, 14, 16), (-28, 207, 17, 9)):
        y0 = 5.2 if z > 200 else 6.6
        plaque('Poussee', [rectangle(w, h, 3)], .9, F(x, z, y0-.3), LA, .25)
        for sx in (-1, 1):
            for sz in (-1, 1): V((x+sx*(w/2-1.8), y0-.75, z+sz*(h/2-1.8)), FACE, .45, BZ, 'fendue')
    
    # greffe : tôle rapportée, vis dépareillées, de travers
    G = F(-20, 30, 5.3, .12)
    plaque('Greffe', [rectangle(25, 19, 2.5)], .6, G, 'tole_rouillee', .2)
    for i, (a, b) in enumerate(((-10, -7), (0, -7.6), (10, -7), (-10.4, 7), (1, 7.4), (10, 6.8), (-10.6, 0), (10.6, .4))):
        V(G @ V3((a, b, .3)), FACE, (.75, .55, .9)[i % 3], (AC, BZ, AC, LM)[i % 4], 'carree' if i % 3 else 'fendue')
    # plaque de pied
    B('Bas_de_porte', -40, 40, 4.4, 5.6, 5, 15.5, LM, .4); lig((-37, 4.4, 8), (37, 4.4, 8), 6, .5, AC); lig((-37, 4.4, 13), (37, 4.4, 13), 9, .5, AC)
    # poignée à gauche des verrous
    for z in (102, 124): cyl('Embase_poignee', (37, 7.0, z), (37, -.5, z), 1.5, LM, 8); disque('Rosace', 37, z, 7.0, 3.2, 1.8, LM, 12)
    cyl('Poignee', (37, -.6, 99.5), (37, -.6, 126.5), 1.5, AP, 10, .5)
    # --------------------------- judas-oeil
    XJ, ZJ, SJ = -5., 186., 1.2
    disque('Bride_oeil', XJ, ZJ, 6.8, 18.5, 2.2, LM, 28)
    for i in range(10):
        a = TAU*(i+.5)/10; V((XJ+16.4*math.cos(a), 4.6, ZJ+16.4*math.sin(a)), FACE, .9, BZ if i == 7 else AC)
    rondo(XJ, ZJ, 4.8, 11.2, 14.4, 4.6, LA, 28)
    disque('Fond_orbite', XJ, ZJ, 5.0, 11.4, .6, 'trou', 20)
oeil = pivot('oeil', (XJ, 5.0, ZJ), porte)
with pris(oeil):
    G = F(XJ, ZJ, 5.0) @ Matrix.Scale(SJ, 4)
    tour('Canon_oeil', [(0, 0), (8.0, 0), (8.6, 1.2), (8.6, 4.6), (7.4, 5.2), (7.4, 8.0), (8.2, 8.6), (8.2, 10.4), (6.6, 10.8), (6.0, 9.4), (0, 9.2)], G, LA, 24)
    tour('Iris', [(2.1, 9.1), (6.1, 9.1), (6.1, 9.7), (2.1, 10.0)], G, FN, 20)
    for i in range(6):   # lames de diaphragme
        a = TAU*i/6
        maillage('Lame_iris', [(5.9*math.cos(a), 5.9*math.sin(a), 9.35), (2.6*math.cos(a+1.1), 2.6*math.sin(a+1.1), 10.3), (5.9*math.cos(a+.9), 5.9*math.sin(a+.9), 9.35)], [(0, 2, 1)], AC).matrix_world = G
    lueur(tour('Pupille', [(0, 9.0), (2.2, 9.2), (1.7, 10.0), (0, 10.5)], G, 'lueur', 16), .65)
    tour('Reflet', [(0, 0), (.8, 0), (0, .5)], F(XJ-1.0, ZJ+1.2, -7.2), 'email_blanc', 8)
    for i in range(8):
        a = TAU*i/8+.2; V((XJ+7.9*SJ*math.cos(a), -5.6, ZJ+7.9*SJ*math.sin(a)), V3((math.cos(a), -.15, math.sin(a))), .42, BZ)
clapet = pivot('clapet', (XJ, -1.6, ZJ+15.4), porte)
with pris(clapet):
    plaque('Clapet', [[(12.0, -7.4), (13.4, -2.6), (9.0, 1.0), (-9.0, 1.0), (-13.4, -2.6), (-12.0, -7.4), (-6, -5.2), (0, -4.4), (6, -5.2)]], 1.0, F(XJ, ZJ+15.4, -9.4), BZ, .3)
    riv([(XJ+x, -10.0, ZJ+15.4+z) for x, z in ((-9, -2.2), (-3, -1.4), (3, -1.4), (9, -2.2))], FACE, .6, AC)
    for x in (-10, 10): cyl('Patte_clapet', (XJ+x, -9.2, ZJ+15.4), (XJ+x, -1.4, ZJ+15.6), .7, BZ, 6)
with pris(porte):
    cyl('Axe_clapet', (XJ-12.5, -1.6, ZJ+15.5), (XJ+12.5, -1.6, ZJ+15.5), .75, AP, 8)
    for x in (-12.5, 12.5): cyl('Palier_clapet', (XJ+x, -1.6, ZJ+15.5), (XJ+x, 7.0, ZJ+15.5), 1.0, FN, 8)
# --------------------------- tige à crémaillère : la roue des verrous dans sa lucarne
    ZW = 126.
    B('Fond_lucarne', -25, 25, 5.6, 7.0, 51, 96, FN, .2)
    for x in (-20, -10, 10, 20):
        for z in (55, 92): V((x, 5.6, z), FACE, .7, BZ)
    plaque('Cadre_lucarne', [rectangle(58, 53, 6), rectangle(47, 43, 4)], 4.0, F(0, 73, 4.8), LM, .6)
    for x in np.linspace(-25.8, 25.8, 7):
        for z in (49.0, 97.0): V((x, 2.8, z), FACE, .65, AC)
    for x in (-26.4, 26.4):
        for z in (61, 73, 85): V((x, 2.8, z), FACE, .65, BZ if (x < 0 and z == 73) else AC)
R1, PH = 7.2, 0.
A = F(-6, 73, 3.4)
rp = pivot('roue_verrou', (-6, 3.4, 73), porte, FACE)
with pris(rp):
    roue('Roue_verrou', .4, 60, 1.6, A, LA, trou=1.6, bras=5)
    disque('Moyeu_roue', -6, 73, 2.8, 3.4, 2.4, BZ, 12)
    for a in (math.radians(90), math.radians(-90), math.radians(0)):
        cyl('Maneton', (-6+11.2*math.cos(a), 1.2, 73+11.2*math.sin(a)), (-6+11.2*math.cos(a), 3.4, 73+11.2*math.sin(a)), .75, AP, 8)
Bm, p2 = engrener(A, .4, 60, 18, math.radians(-22))
mx, _, mz = Bm.translation
mp = pivot('pignon_verrou', Bm.translation, porte, FACE)
with pris(mp):
    roue('Pignon_verrou', .4, 18, 2.0, Bm @ Matrix.Rotation(p2, 4, 'Z'), AC, trou=.7)
    V((mx, Bm.translation.y-1.2, mz), FACE, .8, BZ, 'fendue')
with pris(porte):
    cyl('Arbre_roue', (-6, 6.4, 73), (-6, 1.4, 73), 1.1, AP, 10)
    cyl('Arbre_pignon', (mx, 6.4, mz), (mx, 1.8, mz), .9, AP, 8)
    # moteur miniature du pignon, derrière la lucarne, à bobinage de cuivre visible
    disque('Moteur_verrou', mx, mz, 6.0, 5.0, 1.8, CU, 16)
    # traverse portant le pignon
    B('Pont_verrou', -25.5, 25.5, 4.8, 5.8, 52.4, 55.6, BZ, .3)
    for x in (-21, -8, 9, 21): V((x, 4.8, 54), FACE, .5)
    # tringle verticale des verrous, guidée
    for z in (60, 88): B('Guide_tringle_v', 20.6, 26.4, 2.6, 5.8, z-1.6, z+1.6, BZ, .3)
tr = pivot('tringle_verrou', (23.5, 3.6, 73), porte)
with pris(tr):
    cyl('Tringle_verrous', (23.5, 3.6, 52), (23.5, 3.6, 198), .9, AP, 8)
    for z in (56, 140, 196): B('Chape_verrou', 21.6, 25.4, 2.0, 5.2, z-1.8, z+1.8, LM, .4)
with pris(porte):
    for z in (112, 168, 188):   # guides des tringles hors lucarne
        B('Guide_v', 20.8, 26.2, 2.4, 5.6, z-1.2, z+1.2, BZ, .3); V((23.5, 2.4, z), FACE, .4)
av = set(bpy.data.objects); cyl('Biellette', (23.5, 1.9, 73), (5.2, 1.6, 73), .7, BZ, 6); viser(set(bpy.data.objects)-av, tr, (23.5, 1.9, 73), rp, (5.2, 1.6, 73))
# trois verrous : pênes d'acier qui sortent vers la gâche
pene = []
for z in (58, 140, 196):
    with pris(porte):
        for x in (31.5, 44.5):
            B('Cavalier', x-1.8, x+1.8, 1.8, 6.0, z-4.4, z+4.4, FN, .5); V((x, 1.8, z+3), FACE, .55); V((x, 1.8, z-3), FACE, .55)
        B('Platine_pene', 28.5, 48.5, 4.6, 5.6, z-3.4, z+3.4, LM, .3)
    p = pivot('pene%d' % len(pene), (40, 3, z), porte); pene.append(p)
    with pris(p):
        B('Pene', 24, 51.2, 2.4, 4.6, z-2.0, z+2.0, AP, .45)
        B('Tenon_pene', 23.4, 26.4, 1.4, 3.4, z-2.8, z+2.8, BZ, .4); V((25, 1.4, z), FACE, .8)
        cyl('Levier_pene', (25, 2.4, z), (23.5, 2.8, z), .7, BZ, 6)
# --------------------------- mâchoire de verrous (la bouche)
XM, ZM = -17., 0.
with pris(porte):
    B('Gueule_fond', -28, 17, 5.4, 6.8, 130, 152.5, 'trou', .2)
    for x0, x1, z0, z1 in ((-32, -28, 125, 158), (17, 21, 125, 158)):
        B('Montant_gueule', x0, x1, .8, 6.8, z0, z1, FO, 1.0)
        for z in (128, 155): V(((x0+x1)/2, .8, z), FACE, .9, BZ)
    B('Levre_haute', -32, 21, .4, 6.8, 152.0, 159.5, FO, 1.4)
    lig((-29, .4, 156), (18, .4, 156), 5.4, .65, BZ)
    # dents hautes : pênes carrés chanfreinés, fixes
    for i, x in enumerate(np.linspace(-24.6, 13.8, 7)):
        h = (9.5, 12.0, 10.2, 12.8, 10.0, 11.4, 8.8)[i]; m = LA if i == 4 else AC
        plaque('Dent_haute', [[(-2.7, 0), (2.7, 0), (1.9, -h*.55), (.35, -h), (-.35, -h), (-1.9, -h*.55)]], 2.8, F(x, 152.4, 2.6), m, .4)
        V((x, 1.2, 150.4), FACE, .55, BZ)
mach = pivot('machoire', (-5.5, 2.6, 132), porte)
with pris(mach):
    B('Levre_basse', -27.8, 16.8, .6, 5.4, 124.5, 131.5, FO, 1.4)
    lig((-25, .6, 127.5), (14, .6, 127.5), 5.6, .6, BZ)
    for i, x in enumerate(np.linspace(-21.4, 10.6, 6)):
        h = (10.8, 9.0, 12.2, 9.6, 11.4, 10.0)[i]
        plaque('Dent_basse', [[(-2.5, 0), (2.5, 0), (1.7, h*.55), (.3, h), (-.3, h), (-1.7, h*.55)]], 2.4, F(x, 131.2, 2.8), AC, .35)
    for x in (-30, 19):
        B('Tenon_machoire', min(x, x+3*(1 if x < 0 else -1)), max(x, x+3*(1 if x < 0 else -1)), .0, 2.0, 125.5, 130.5, BZ, .3)
# cames de mâchoire : deux disques excentrés de part et d'autre
cm_ = []
for x in (-36.2, 26.6):
    with pris(porte):
        cyl('Axe_came_m', (x, 5.6, 128), (x, .2, 128), .9, AP, 8); disque('Plot_came', x, 128, 5.2, 3.2, 1.4, LM, 12)
    p = pivot('came_m', (x, 2, 128), porte, FACE); cm_.append(p)
    with pris(p):
        disque('Came_machoire', x, 128, 1.6, 4.6, 2.0, BZ, 18)
        cyl('Ergot', (x+(2.8 if x < 0 else -2.8), 1.6, 128), (x+(2.8 if x < 0 else -2.8), -1.0, 128), .9, AC, 8)
        V((x, -.4, 128), FACE, .8, AC, 'fendue')
    a_ = (x+(2.8 if x < 0 else -2.8), -.6, 128); b_ = (x+(7.0 if x < 0 else -7.0), .4, 128)
    av = set(bpy.data.objects); cyl('Bielle_machoire', a_, b_, .7, AP, 6); viser(set(bpy.data.objects)-av, p, a_, mach, b_)
# charnières / crapaudine
with pris(porte):
    for z in (22, 112, 204):
        B('Penture', -49.2, -22 if z != 112 else -38, 3.8, 5.4, z-3, z+3, FN, .6)
        for x in np.arange(-46, -24 if z != 112 else -40, 7.0): V((x, 3.8, z), FACE, .95, AC)
    cyl('Pivot_bas', (XH, YH, 0), (XH, YH, 9), 2.0, AP, 12, .3)
    B('Sabot_bas', -49.4, -45, 5.6, 12.6, 4, 11, BZ, .7)
    cyl('Arbre_haut', (XH, YH, 212), (XH, YH, 251), 1.6, AP, 12)
    B('Sabot_haut', -49.4, -45, 5.6, 12.6, 212, 221, BZ, .7)
# crapaudine au sol et collier haut (fixes)
tour('Crapaudine', arrondir([(2.1, 0), (6.0, 0), (6.0, 2.4), (4.2, 3.0), (4.2, 4.4), (2.1, 4.4)], .3), repere((XH, YH, 0), UZ), BZ, 16)
for a in (0.3, 2.4, 4.5): V((XH+5*math.cos(a), YH+5*math.sin(a), 2.4), UZ, .6)
tour('Collier_haut', arrondir([(1.8, 0), (3.8, 0), (3.8, 4), (1.8, 4)], .3), repere((XH, YH, 222), UZ), BZ, 16)
graisseur((XH+1.0, YH-3.6, 224), FACE, .6)
# débrayage carré de 9, côté intérieur, avec sa clé
B('Debrayage_platine', -46, -36, 12, 14, 232, 240, BZ, .5)

# ======================================================== 6. LINTEAU PENSANT : caisson de laiton riveté 150 x 42 x 30
Z0, Z1, YF, YB = 227., 269., -15., 13.
# caisson : fond, dessus, côtés, arrière ; la face avant est découpée pour les lucarnes
B('Linteau_dessous', -75, 75, YF, YB, Z0, Z0+3, LM, .6)
B('Linteau_dessus', -75, 75, YF, YB, Z1-3, Z1, LM, .6)
B('Linteau_arriere', -75, 75, YB-2.4, YB, Z0, Z1, FN, .5)
for x0, x1 in ((-75, -71.5), (71.5, 75)):
    B('Linteau_flanc', x0, x1, YF, YB, Z0, Z1, LM, .6)
# face avant : une tôle percée de trois lucarnes
plaque('Face_linteau', [rectangle(150, 42, 1.0), rectangle(46, 30, 3, x=-46, y=0), cercle(0, -0.5, 8.6, 32), rectangle(34, 32, 3, x=45, y=-1)], 1.6, F(0, 248, YF+.8), BZ, .5)
for x in (-75+1.5, -21.5, -15.0, 18, 26, 73.5):
    if abs(x) > 16: lig((x, YF, 230), (x, YF, 266), 7.0, .55, BZ)
lig((-72, YF, 230), (72, YF, 230), 6.5, .5, BZ); lig((-72, YF, 266), (72, YF, 266), 6.5, .5, BZ)
for x0, x1 in ((-78, 78),):
    B('Larmier', x0, x1, YF-3, YB+2, Z1-1, Z1+3, FN, .9)
    B('Cymaise', -77, 77, YF-2, YB+1, Z0-2.6, Z0+1.2, FN, .9)
for x in np.arange(-66, 67, 12.): B('Denticule', x-2.4, x+2.4, YF-1.8, YF+2, Z0-5.6, Z0-2.0, FO, .6) if abs(x) < 1 or abs(x) > 4 else None

plaque('Rustine_linteau', [rectangle(9, 30, 2)], .7, F(22.5, 248.5, YF-.2, .05), 'tole_rouillee', .2)
for i, (x, z) in enumerate(((19.5, 236), (25.3, 236.6), (19.9, 261), (25.6, 261), (22.4, 249))): V((x, YF-.6, z), FACE, (.8, .55, .9, .6, .7)[i], (AC, BZ, AC, LM, AC)[i], 'carree' if i % 2 else 'fendue')

# --------- lucarne gauche : moteur, train droit 12/40, vis sans fin, roue du pivot, barillet
B('Fond_gauche', -70, -23, -2.0, 11.0, 231, 265, 'trou', .2)
AA = F(XH-7.1, 248, -9.4)
rw = pivot('roue_40', (XH-7.1, -9.4, 248), None, FACE)
with pris(rw):
    roue('Roue_40', .4, 40, 1.8, AA, LA, trou=1.2, bras=5); disque('Moyeu40', XH-7.1, 248, -11.6, 2.4, 2.4, BZ, 12)
Bm2, p3 = engrener(AA, .4, 40, 12, math.radians(0))
px, pyy, pz = Bm2.translation
pw = pivot('pignon_12', Bm2.translation, None, FACE)
with pris(pw):
    roue('Pignon_12', .4, 12, 2.6, Bm2 @ Matrix.Rotation(p3, 4, 'Z'), AC, trou=.55); V((px, pyy-1.6, pz), FACE, .8, BZ, 'fendue')
cyl('Arbre_40', (XH-7.1, -1.0, 248), (XH-7.1, -12, 248), 1.1, AP, 10); cyl('Arbre_12', (px, -1.0, pz), (px, -11.4, pz), .8, AP, 8)
# moteur à courant continu : culasse, bobinage de cuivre, ailettes
tour('Carcasse_moteur', arrondir([(0, 0), (6.4, 0), (6.4, 3.4), (5.0, 4.2), (0, 4.2)], .4), F(px, pz, -7.2), FN, 18)
for y in (-8.0, -9.4, -10.8): tour('Ailette_moteur', [(6.3, 0), (7.6, 0), (7.6, .55), (6.3, .55)], F(px, pz, y), FN, 18)
for i in range(8):
    a = TAU*i/8; cyl('Bobine_cuivre', (px+4.4*math.cos(a), -11.0, pz+4.4*math.sin(a)), (px+4.4*math.cos(a), -12.4, pz+4.4*math.sin(a)), 1.2, CU, 6)
for dx in (-4.5, 4.5): cyl('Borne', (px+dx, -8, pz+6), (px+dx, -8, pz+9), .9, 'porcelaine', 8); V((px+dx, -8, pz+9), UZ, .5, LA)
# vis sans fin : dans l'axe de l'arbre du 40 (horizontal), tangente à la roue de 60 dents (module 2) calée sur l'arbre du pivot
WZ, XV = 248., XH-7.1
tuyau('Vis_sans_fin', [V3((XV+1.25*math.cos(t), 8.4+t*.1, WZ+1.25*math.sin(t))) for t in np.linspace(0, 12*math.pi, 49)], .28, AC, lisse=False, n=4)
cyl('Ame_vis', (XV, -2, WZ), (XV, 14.4, WZ), 1.05, AP, 8)
rz = pivot('roue_pivot', (XH, YH, WZ), porte)
with pris(rz):
    plaque('Roue_bronze_pivot', M_._developpante(.2, 60, trou=1.7), 2.0, Matrix.Translation((XH, YH, WZ)), BZ, 0.)
    tour('Moyeu_pivot', [(0, 0), (3.0, 0), (3.0, 3.6), (0, 3.6)], repere((XH, YH, WZ-1.8), UZ), BZ, 12)
# limaille de bronze sous le carter
for i in range(5): x = XH+rnd.uniform(-5, 5); V((x, -15.8+rnd.uniform(-.6, .6), 228.25), UZ, .3, BZ)
# barillet : tambour à ressort spiral visible, carré de remontage
tour('Barillet', arrondir([(6.8, 0), (8.4, 0), (8.4, 3.8), (6.8, 3.8), (6.8, 1.2), (0, 1.2)], .3), F(-32.5, 251, -8.6), BZ, 24)
tuyau('Spiral', [V3((-32.5+(1.4+t*.32)*math.cos(t), -10.4, 251+(1.4+t*.32)*math.sin(t))) for t in np.linspace(0, 5*TAU*.5*1.15, 80)], .28, AC, lisse=False, n=4)
disque('Carre_remontage', -32.5, 251, -12.4, 1.5, 3.0, AP, 4)
cyl('Arbre_barillet', (-32.5, -1.0, 251), (-32.5, -13, 251), .9, AP, 8)
for a in (math.radians(40), math.radians(160), math.radians(280)): V((-32.5+7.6*math.cos(a), -12.4, 251+7.6*math.sin(a)), FACE, .7)
cyl('Cliquet', (-27, -11.6, 262), (-28.5, -11.6, 257.2), .6, BZ, 6); V((-27, -11.6, 262), FACE, .8)
plaque('Cadre_g', [rectangle(50, 34, 4), rectangle(44, 29, 3)], 1.2, F(-46, 248, YF-.5), LM, .35)
for x in (-70, -46, -22):
    for z in (232.5, 263.5):
        V((x, YF-1.1, z), FACE, .8, BZ)
cyl('Barreau_lucarne', (-46, YF-.4, 232), (-46, YF-.4, 264), .45, FN, 6)

# --------- hublot central : fente de lumière, esprit, trois volets
disque('Fond_esprit', 0, 247.5, -7.0, 9.0, 1.0, 'trou', 24)
tour('Fut_esprit', [(9.6, 0), (8.8, 0), (8.8, 6.4), (9.6, 6.4)], F(0, 247.5, -7.6), BZ, 24)
lueur(disque('Lueur_esprit', 0, 247.5, -7.9, 8.6, .6, 'lueur', 24), 1.7)
pup = pivot('pupille_esprit', (0, -10.5, 247.5))
with pris(pup):
    tour('Pupille_esprit', arrondir([(0, 0), (3.1, 0), (2.6, 1.0), (0, 1.4)], .3), F(0, 247.5, -9.4), FN, 16)
    tour('Eclat_esprit', [(0, 0), (.75, 0), (0, .5)], F(-.9, 248.4, -10.3), 'email_blanc', 8)
    cyl('Tige_pupille', (0, -9.6, 247.5), (0, -8.0, 247.5), .5, AC, 6)
for a in (0, math.pi/3, 2*math.pi/3): cyl('Croisillon', (-9.2*math.cos(a), -8.3, 247.5-9.2*math.sin(a)), (9.2*math.cos(a), -8.3, 247.5+9.2*math.sin(a)), .22, FN, 4)
tour('Verre_hublot', [(9.0, 0), (6, 1.6), (3, 2.4), (0, 2.6)], F(0, 247.5, -13.0), 'verre_ambre', 24)
rondo(0, 247.5, YF-1.6, 8.6, 11.6, 2.4, LA, 32)
plaque('Orbite', [[(19.0*math.cos(t), 19.0*math.sin(t)) for t in np.linspace(0, TAU, 8, endpoint=False)+TAU/16], cercle(0, 0, 9.4, 24)], 1.2, F(0, 247.5, YF-.2), FN, .35)
for i in range(12):
    a = TAU*(i+.5)/12; V((10.2*math.cos(a), YF-4.0, 247.5+10.2*math.sin(a)), FACE, .45, AC)
# volets : trois lames sur goujons, à 90, 210 et 330 degrés
vol = []
def lame(a):
    c, s = math.cos(a), math.sin(a)
    pivx, pivz = 14.6*c, 247.5+14.6*s
    # contour dans le repère (radial, tangent) depuis le goujon
    pts = [(2.0, 1.7), (-2.0, 2.6), (-10.0, 6.0), (-12.6, 3.2), (-13.2, 0), (-12.6, -3.2), (-10.0, -6.0), (-2.0, -2.6), (2.0, -1.7)]
    Q = [(u*c - v*s, u*s + v*c) for u, v in pts]
    return pivx, pivz, Q
for i, a in enumerate((math.radians(90), math.radians(210), math.radians(330))):
    px_, pz_, Q = lame(a)
    p = pivot('volet%d' % i, (px_, YF-4.6-i*.5, pz_), None, FACE); vol.append(p)
    with pris(p):
        plaque('Volet', [Q], .5, F(px_, pz_, YF-4.6-i*.55), LA, .18)
        cyl('Nervure_volet', (px_-2*math.cos(a), YF-5.0-i*.55, pz_-2*math.sin(a)), (px_-11*math.cos(a), YF-5.0-i*.55, pz_-11*math.sin(a)), .55, BZ, 5)
        V((px_, YF-4.6-i*.55-.2, pz_), FACE, 1.0, AC, 'fendue')
    cyl('Goujon_volet', (px_, YF, pz_), (px_, YF-4.6-i*.55, pz_), .8, AP, 8)
# fente orange sous le hublot : la nuit, on ne voit qu'elle
lueur(B('Fente_orange', -17, 17, YF-.5, YF+1.0, 231.8, 233.6, 'lueur', .2), 1.1)
plaque('Cadre_fente', [rectangle(39, 6, 2), rectangle(34.5, 2.2, 1)], 1.6, F(0, 232.7, YF-.8), FN, .4)
for x in (-19, 19): V((x*.97, YF-1.6, 232.7), FACE, .55, BZ)

# --------- lucarne droite : boîte à parole, anche, soufflet et sa manivelle
B('Fond_droit', 27.5, 63, -2.0, 11.0, 232, 264, 'trou', .2)
# boîte à parole : sommier + porte-vent
B('Sommier', 29, 61, -13, -2, 232.4, 237.0, BZ, .6)
for i in range(6): V((32+i*5.6, -13, 234.8), FACE, .55, AC)
folds = []
for i in range(5):
    z = 238.4 + i*3.4
    p = pivot('pli%d' % i, (44, -8, z)); folds.append(p)
    with pris(p):
        B('Pli_toile', 33.5, 54.5, -13.6, -3.4, z-1.75, z+1.75, 'toile', 1.0)
        tuyau('Cerclage', [V3((33.3, -13.5, z+.5)), V3((54.7, -13.5, z+.5))], .4, LA, lisse=False, n=5)
top = pivot('plateau_soufflet', (44, -8, 256.0))
with pris(top):
    B('Plateau_soufflet', 32, 56, -14.4, -2.6, 253.2, 257.4, LM, .7)
    for x in (34, 44, 54): V((x, -14.4, 256), FACE, .6, BZ)
    B('Lest', 38, 50, -11, -5, 257.0, 259.6, FO, .5)
    cyl('Chape_soufflet', (50, -14.4, 256), (50, -15.6, 256), 1.0, AC, 8)
# manivelle et bielle au-dessus, à droite
cyl('Arbre_manivelle', (58.5, -1, 252), (58.5, -13, 252), 1.0, AP, 8)
mn = pivot('manivelle', (58.5, -11.5, 252), None, FACE)
with pris(mn):
    disque('Plateau_manivelle', 58.5, 252, -12.6, 4.2, 2.0, BZ, 18)
    cyl('Maneton_m', (58.5-2.8, -14, 252), (58.5-2.8, -16.4, 252), .8, AP, 8); V((58.5, -14.7, 252), FACE, .9, AC, 'fendue')
av = set(bpy.data.objects); cyl('Bielle_soufflet', (55.7, -16.0, 252), (47.6, -16.0, 257.7), .65, AC, 6); viser(set(bpy.data.objects)-av, mn, (55.7, -16.0, 252), top, (50, -16.0, 256))
# anche : lamelle sur cadre
for x in (63.4, 66.0, 68.6): cyl('Lame_anche', (x, -12.6, 234), (x, -12.6, 246 - (x-63)*.8), .5, LA, 6)
B('Sommier_anche', 62, 69.8, -13, -2, 232.4, 235, BZ, .4); B('Chapeau_anche', 62, 69.8, -13, -2, 245, 247.4, BZ, .4)
plaque('Cadre_d2', [rectangle(38, 36, 4), rectangle(33.6, 31.6, 3)], 1.2, F(45, 247, YF-.5), LM, .35)
for x in (27.4, 62.6):
    for z in (230.8, 263.2): V((x, YF-1.1, z), FACE, .8, BZ)

# --------- porte-voix à volets : sort du flanc droit, pend vers la rue
cyl('Depart_tube', (66, -13, 240), (66, -20, 240), 2.0, BZ, 10)
tour('Bride_tube', [(1.6, 0), (3.8, 0), (3.8, 1.4), (1.6, 1.4)], F(66, 240, -16.4), BZ, 14)
for a in (.8, 2.4, 3.9, 5.5): V((66+3*math.cos(a), -17.9, 240+3*math.sin(a)), FACE, .5)
pv = pivot('pavillon', (66, -22, 240))
with pris(pv):
    tour('Rotule', arrondir([(0, -3), (2.8, -2.4), (3.4, 0), (2.8, 2.4), (0, 3)], .4), repere((66, -22, 240), UZ), BZ, 14)
    tuyau('Col_de_cygne', [(66, -22, 240), (68, -28, 244), (72, -32, 243), (73.5, -34, 237)], 1.9, LA, n=8)
    D = V3((.42, -.66, -.62)).normalized(); O = V3((73.5, -34, 237))
    prof = [(1.7, 0), (2.2, 4), (2.9, 9), (4.2, 14), (6.2, 18), (9.2, 21.5), (11.0, 23.0), (10.6, 23.6), (8.6, 22.2), (5.6, 18.4), (3.5, 14), (2.3, 9), (1.3, 3), (1.2, 0)]
    tour('Pavillon', prof, repere(O, D), LA, 28)
    tour('Levre_pavillon', [(10.4, 23.0), (11.4, 23.2), (11.4, 24.0), (10.4, 24.2)], repere(O, D), 'cuivre', 32)
    tour('Frette_pav', [(3.0, 8.4), (3.6, 8.6), (3.7, 10), (3.1, 10.4)], repere(O, D), BZ, 16)
    tour('Frette_pav2', [(4.9, 15.2), (5.6, 15.6), (5.7, 16.6), (5.0, 17.0)], repere(O, D), BZ, 20)
    Rm = repere(O, D)
    for i in range(10): a = TAU*i/10; q = Rm@V3((11.2*math.cos(a), 11.2*math.sin(a), 23.6)); V(q, D, .45, BZ)
    vapeur(O+D*22+V3((0, 0, -7)), (0, 0, -1), debit=.15, taille=.01, vitesse=.6, genre='goutte', rythme=.25, parent=pv)

# --------- graisseurs, débrayage, flancs du linteau
graisseur((73, YF, 248), FACE, .7)
for s in (-1, 1):
    for z in (236, 248, 260):
        for y in (-9, 5): V((s*75, y, z), V3((s, 0, 0)), .8, AC)
    for y in (-11, 9): lig((s*75, y, 230), (s*75, y, 266), 4.6, .5, BZ, (s, 0, 0))

# ---- dos : contreventement du battant, débrayage et sa clé, trappe du linteau
with pris(porte):
    for a, b in (((-42, 11.0, 18), (42, 11.0, 102)), ((42, 11.0, 112), (-42, 11.0, 162))):
        cyl('Contrevent', a, b, 1.3, FN, 6, .3)
        riv([V3(a).lerp(V3(b), t)+V3((0, 1.2, 0)) for t in (.12, .38, .62, .88)], UY, .9, BZ)
    for z in (20, 106, 166, 217): riv([(x, 10.4, z) for x in (-42, -21, 0, 21, 42)], UY, .8, BZ)
    B('Platine_debrayage', 26, 40, 9.8, 11.6, 112, 128, BZ, .5); cyl('Carre_debrayage', (33, 11, 120), (33, 14.5, 120), .65, AC, 4)
    cyl('Cle_debrayage', (33, 14, 120), (33, 14, 108), .7, LA, 6); cyl('Croc_cle', (33, 11, 108), (33, 14.6, 108), .5, FN, 6)
B('Trappe_dos', -58, -8, 12.6, 14.2, 233, 263, FN, .5); B('Platine_dos', 8, 58, 12.6, 13.4, 232, 265, FN, .4)
for x0, x1, z0, z1 in ((8, 58, 232, 234), (8, 58, 263, 265), (8, 10, 232, 265), (56, 58, 232, 265)): B('Cadre_dos', x0, x1, 13.0, 14.4, z0, z1, LM, .3)
for x0 in (-58,):
    for dx in (3, 25, 47):
        for z in (236, 260): V((x0+dx, 14.2, z), UY, 1.0, BZ if (dx, z) == (25, 236) else AC)
def rouage_dos():
    FD = lambda x, z, y: base3((x, y, z), -UX, UY); w = -.04; A = FD(45, 249, 14.8); ph = 0.; z1 = 56; cs = []
    for i, (z, ang) in enumerate(((56, 0), (18, 8), (34, -14))):
        if i: A, ph = engrener(A, .4, z1, z, math.radians(ang), ph); w = -w*z1/z; z1 = z
        c = A.translation; cs.append(c); roue('Rouage_d%d' % i, .4, z, 1.4, A@Matrix.Rotation(ph, 4, 'Z'), (LA, AC, LA)[i], tours=w, trou=1.0, **(dict(bras=5) if z > 20 else {}))
        cyl('Arbre_dos', (c.x, 13.0, c.z), (c.x, 17.4, c.z), 1.0, AP, 8); V((c.x, 17.4, c.z), UY, .9, BZ, 'fendue')
    cyl('Pont_dos', (cs[0].x, 16.9, cs[0].z), (cs[2].x, 16.9, cs[2].z), .7, LM, 6)
rouage_dos()
for x, z in ((10, 234), (56, 234), (10, 263), (56, 263)): V((x, 13.4, z), UY, 1.0, AC)
tuyau('Gaine_dos', [V3((-64, 13, 266)), V3((-50, 16, 256)), V3((-22, 16, 252)), V3((-14, 13, 238))], 1.0, FN, n=6)

# ======================================================== 7. TOIT PENTU dissymétrique, faîte décalé à gauche
XF, ZF = -20., 311.
for x0, z0, x1, z1 in ((-79, 272, XF, ZF), (XF, ZF, 79, 272)):
    a, b = V3((x0, 0, z0)), V3((x1, 0, z1)); d = b-a; L_ = d.length; u = d/L_
    if x0 < XF: nz = V3((-u.z, 0, u.x))
    else: nz = V3((u.z, 0, -u.x)) if u.z < 0 else V3((-u.z, 0, u.x))
    nz = nz if nz.z > 0 else -nz
    Mx = base3((a+b)/2 + V3((0, -1, 0)), u, nz)
    boite('Rampant', (0, 0, 0), (L_+2, 40, 1.8), 'zinc', .4, Mx)
    for y in (-18, -6, 6, 18):   # joints debout
        boite('Joint_debout', (0, y, 1.4), (L_+1, 1.0, 1.8), 'zinc', .2, Mx)
    for x in (-L_/2+2.5, L_/2-2.5):
        for y in (-14, -1, 11): V(Mx@V3((x, y, .9)), nz, .9, AC if y != -1 else BZ)
# rive avant
for a, b in (((-80, -21.4, 271.4), (XF, -21.4, 311)), ((XF, -21.4, 311), (80, -21.4, 271.4))):
    cyl('Rive', a, b, 1.8, FN, 8, .4)
    lig(V3(a)+V3((0, -1.8, 0)), V3(b)+V3((0, -1.8, 0)), 7, .55, BZ)
# tympan et pignon arrière
def tympan(y, ep, mat):
    plaque('Tympan', [[(-72, 272), (72, 272), (XF, 309)]], ep, base3((0, y, 0), UX, FACE), mat, .3)
tympan(-13.5, 1.6, FN); tympan(11.5, 1.6, FN)
for x in np.linspace(-66, 66, 14): riv([(x, -14.3, 274.5)], FACE, .55)
# cadran de poids dans le tympan : elle joue à l'annoncer
disque('Dos_poids', XF+2, 287.5, -13.6, 12.6, 2.0, FN, 28)
cadran(F(XF+2, 287.5, -15.4), 10.5, 200, 160, 0, divisions=40, animer=None)
for o in [o for o in bpy.data.objects if o.name.startswith('Aiguille') and o.name != 'Aiguille_curseur' and o.location.z > 270]: bpy.data.objects.remove(o)
aig_p = pivot('aiguille_poids', (XF+2, -20.7, 287.5), None, FACE)
with pris(aig_p):
    plaque('Aiguille_poids', [[(-2.4, -1.0), (0, -1.2), (8.4, 0), (0, 1.2), (-2.4, 1.0)]], .3, F(XF+2, 287.5, -20.7), 'peinture_rouge', .05)
    cyl('Canon_aiguille', (XF+2, -19.4, 287.5), (XF+2, -21.0, 287.5), 1.0, LA, 8); V((XF+2, -21.0, 287.5), FACE, 1.0, LA, 'fendue')
for i in range(12):
    a = TAU*i/12+.26; V((XF+2+11.8*math.cos(a), -15.5, 287.5+11.8*math.sin(a)), FACE, .55, BZ)
# rouage des heures : cinq roues en prise sur le tympan droit, sous un pont de laiton (le tic-tac derrière la tôle)
def rouage(nom, depart, chaine_, y, w, ep=1.3):
    A = F(depart[0], depart[1], y); ph = 0.; z1 = chaine_[0][0]
    for i, (z, ang) in enumerate(chaine_):
        if i:
            A, ph = engrener(A, .4, z1, z, math.radians(ang), ph); w = -w*z1/z; z1 = z
        c = A.translation; q = roue('Rouage_%s%d' % (nom, i), .4, z, ep, A@Matrix.Rotation(ph, 4, 'Z'), (LA, AC, LA, BZ, LA)[i % 5], tours=w, trou=.9, **(dict(bras=5 if z > 30 else 4) if z >= 24 else {}))
        with pris(q): disque('Moyeu_rouage', c.x, c.z, y+.2, 1.7 if z > 20 else 1.25, ep+.7, BZ if z > 20 else LM, 10)
        yield c
cs = list(rouage('h', (4.6, 285.3), [(44, 0), (16, -10), (30, 6), (14, -8), (20, -30)], -16.4, .045))
for c in cs:
    cyl('Arbre_rouage', (c.x, -13.6, c.z), (c.x, -18.2, c.z), .75, AP, 8); V((c.x, -18.2, c.z), FACE, .6, AC, 'fendue')
for a_, b_ in zip(cs[1:], cs[2:]): cyl('Pont_rouage', (a_.x, -18.0, a_.z), (b_.x, -18.0, b_.z), .55, LM, 6)
cyl('Pont_rouage', (cs[4].x, -18.0, cs[4].z), (47, -18.0, 274.0), .7, LM, 6); cyl('Pied_pont', (47, -18.6, 274.0), (47, -13.6, 274.0), .9, BZ, 8); V((47, -18.6, 274.0), FACE, .8, BZ)
# plaque émaillée « sabots »
panneau('cons_sabots', (-48, -14.6, 279), (0, -1, 0), 22)
B('Plaque_emaillee', -60, -36, -15.2, -13.8, 275.5, 282.8, 'email_blanc', .4)
for x in (-58.4, -37.6): V((x, -15.2, 279.2), FACE, .55, FN, 'fendue')
# faîtage, épi et lanterne de secours
cyl('Faitage', (XF, -22, 312), (XF, 22, 312), 2.6, LA, 10, .6)
for y in (-19, 0, 19): tour('Bague_faite', [(2.4, 0), (3.2, 0), (3.2, 2), (2.4, 2)], repere((XF, y-1, 312), UY), BZ, 10)
tour('Epi', arrondir([(0, 0), (2.4, 0), (2.4, 1.6), (.9, 3.0), (1.9, 4.6), (.6, 6.2), (0, 7.8)], .3), repere((XF, -19, 312), UZ), LM, 10)
# ouïe-cheminée sur le versant droit : sortie de l'air chaud
tour('Manchon', [(5.2, 0), (5.2, 17), (0, 17)], repere((34, 2, 280), UZ), 'tole', 16)
for z in (284, 291): tour('Bague_manchon', [(5.0, 0), (6.2, 0), (6.2, 1.6), (5.0, 1.6)], repere((34, 2, z), UZ), LM, 16)
tour('Chapeau', arrondir([(0, 22.4), (3.0, 22.0), (9.4, 19.2), (9.4, 18.4), (0, 19.8)], .3), repere((34, 2, 280), UZ), CU, 20)
for i in range(4):
    a = TAU*i/4+.4; cyl('Patte_chapeau', (34+4.8*math.cos(a), 2+4.8*math.sin(a), 296), (34+7*math.cos(a), 2+7*math.sin(a), 299), .5, FN, 4)
vapeur((33, 16, 250), (0, .6, 1), debit=.3, taille=.12, vitesse=.4, genre='chaleur')
vapeur((34, 2, 300), (0, 0, 1), debit=.25, taille=.08, vitesse=.5, genre='chaleur')
# isolateurs de porcelaine et câble 110 V, versant gauche
iso = []
for x, z in ((-70, 283.4), (-56, 292.6)):
    cyl('Tige_iso', (x, 4, z-3), (x-2.4, 4, z+5), .8, FN, 6)
    for k in range(2): tour('Isolateur', arrondir([(.8, 0), (2.8, .3), (1.7, 1.5), (.8, 1.7)], .2), repere((x-1.0-k*.55, 4, z+.5+k*1.8), (-.3, 0, 1)), 'porcelaine', 12)
    iso.append(V3((x-2.2, 4, z+5.4)))
tour('Traversee_cable', arrondir([(0, 0), (2.0, 0), (2.0, 3.4), (0, 3.4)], .4), repere((-75, 9, 279), UY), 'porcelaine', 10)
B('Patte_traversee', -76.5, -73.5, 8.4, 10.4, 268, 280, FN, .4)
tuyau('Cable_110a', [(-75, 12, 279), iso[0]+V3((0,0,.6)), (-63, 4, 291), iso[1]+V3((0,0,.6))], .75, FN, n=6)
tuyau('Cable_110b', [iso[1], (-52, -6, 290), (-64, -19, 276), (-75.5, -18, 264), (-76.5, -16, 252), (-72, -12, 246), (px-4.5, -6, pz+9.0)], .7, FN, n=6)
for z in (265, 252): B('Cavalier_cable', -78, -74.6, -18.4, -14.4, z-1, z+1, BZ, .3)

# ======================================================== 8. LAMPES ET ANCRES
lampe((0, -24, 240), puissance=45, portee=5.0, d=(0, -.6, -.8), angle=120)
lampe((0, -18, 250), puissance=15, portee=2.5)
lampe((XJ, -13, ZJ), puissance=4, portee=1.2, parent=porte)
ancre('porte', (0, 6, 2), (0, -1, 0), classe='P3', largeur=100, vers='interieur')
ancre('regard', (0, -10, 247.5), (0, -1, -.35))
ancre('regard', (XJ, -11, ZJ), (0, -1, 0), parent=oeil)
ancre('poignee', (37, -2.5, 113), (0, -1, 0), parent=porte)
ancre('interaction', (0, -30, 110), (0, -1, 0), action='entrer')
ancre('interaction', (-32.5, -16, 251), (0, -1, 0), action='remonter')
ancre('prise_courant', (-75, 10, 279), (-1, 0, .3))
ancre('poste', (-30, -70, 0), (0, 1, 0), metier='burette aux gonds')
for i in range(3): ancre('file', (-6, -40-i*62, 2 if i == 0 else 0), (0, 1, 0), rang=i)

# ======================================================== 9. CYCLES
def etat(volets=(0, 0, 0), machoire=0., oeil_=(0, 0), clap=0., porte_=0., verrou=0., dalle_=0., fleau=0., cur=0., aig=0., regard=(0., 0.), cle=0., trous=0., pav=0., soufflet=0., manv=0., came_=0., bobines=0., poincon=0., pig_=0.):
    for i, p in enumerate(vol): tourner(p, z=-volets[i])
    placer(mach, dz=-machoire); placer(pup, dx=regard[0], dz=regard[1])
    for p in cm_: tourner(p, z=machoire*14)
    tourner(oeil, x=oeil_[1], z=oeil_[0])
    tourner(clapet, x=-clap)
    tourner(porte, z=porte_)
    tourner(rz, z=0)
    for p in pene: placer(p, dx=-6.0*verrou)
    placer(tr, dz=-4.2*verrou)
    tourner(rp, z=-36*verrou); tourner(mp, z=36*60/18*verrou)
    placer(dalle, dz=-1.2*dalle_); placer(tige, dz=-1.2*dalle_)
    tourner(flau, z=-fleau); placer(curseur, dx=cur)
    tourner(came, z=came_)
    tourner(aig_p, z=-aig)
    placer(chariot, dz=cle); tourner(cles, y=trous)
    for p in pig: tourner(p, z=cle*15)
    tourner(pv, z=pav)
    for i, p in enumerate(folds): placer(p, dz=soufflet*(i+1)/6.0)
    placer(top, dz=soufflet)
    tourner(mn, z=manv)
    # le moteur ne tourne que quand le battant bouge ; rapport 40/12
    k = porte_*2.4
    tourner(rw, z=k); tourner(pw, z=-k*40/12)
    tourner(bob[0], z=bobines); tourner(bob[1], z=bobines*5.2/3.7)
    placer(poinc, dz=-poincon)

def sm(a, b, t): x = min(max((t-a)/(b-a), 0.), 1.); return x*x*(3-2*x)
def bosse(t, c, w): return math.exp(-((t-c)/w)**2)

def repos(t):
    w = math.sin(TAU*t)
    v = tuple(max(0., math.sin(TAU*(2*t-i*.14)))*14 for i in range(3))
    bl = bosse(t, .82, .025)
    etat(regard=(3.6*sm(.08, .2, t)*(1-sm(.36, .46, t))-3.6*sm(.54, .62, t)*(1-sm(.72, .8, t)), -1.8*sm(.54, .62, t)*(1-sm(.72, .8, t))), volets=tuple(54+v[i]-54*bl for i in range(3)), machoire=.9*bosse(t, .55, .03)+.5*(1-math.cos(TAU*t))*.5,
         oeil_=(14*math.sin(TAU*t), 7*math.sin(TAU*2*t+.6)-7*math.sin(.6)), clap=8*math.sin(TAU*t)**2+34*bl,
         cle=14*math.sin(TAU*t), trous=4*math.sin(TAU*3*t), pav=10*w, soufflet=2.8*math.sin(TAU*2*t),
         manv=360*2*t, came_=12*math.sin(TAU*t), aig=1.2*math.sin(TAU*5*t))
def pesee(t):
    d = sm(.0, .10, t)
    osc = math.exp(-max(t-.08, 0)*14)*math.sin(max(t-.08, 0)*70)
    return dict(dalle_=d, fleau=d*(5+4*osc), cur=d*(6.0+2.4*osc), aig=d*(196+18*osc), came_=d*110,
                bobines=sm(.16, .26, t)*40, poincon=1.6*bosse(t, .18, .025))
def ouvre(t):
    p = pesee(t)
    v = tuple(54+sm(.16+i*.04, .28+i*.04, t)*24 for i in range(3))
    ang = 100*sm(.42, .93, t) + 5*bosse(t, .93, .035) - 1.2*bosse(t, .985, .012)
    ang = min(ang, 103) if t < 1 else 100
    etat(regard=(1.0*sm(.3, .5, t), -3.8*sm(.0, .1, t)*(1-sm(.28, .45, t))), volets=v, machoire=4.6*bosse(t, .34, .035)+3.0*bosse(t, .42, .025), oeil_=(-16*sm(.14, .24, t)*(1-sm(.30, .40, t)), 16*sm(.12, .2, t)*(1-sm(.30, .42, t))),
         clap=44*sm(.20, .30, t), porte_=ang, verrou=sm(.30, .40, t), cle=-22*sm(.2, .45, t), trous=10*math.sin(TAU*5*t)*math.exp(-3*t),
         soufflet=2.8*math.sin(TAU*t), manv=360*t, pav=14*sm(.2, .4, t), **p)
def ferme(t):
    ang = 100*(1-sm(.02, .62, t)) + 3.2*bosse(t, .665, .025)
    if t >= 1: ang = 0
    d = 1-sm(.45, .62, t)
    v = tuple(78-24*sm(.74+i*.05, .86+i*.05, t) for i in range(3))
    etat(regard=(1.0*(1-sm(.6, .9, t)), 0), volets=v, porte_=ang, machoire=4.8*bosse(t, .74, .022)+4.2*bosse(t, .84, .022), verrou=1-sm(.70, .76, t),
         clap=44*(1-sm(.68, .78, t)), cle=-22*(1-sm(.6, .95, t)), trous=14*math.sin(TAU*7*t)*bosse(t, .72, .18),
         dalle_=d, fleau=5*d, cur=6*d, aig=196*d, came_=110*d, bobines=40, soufflet=-2.8*math.sin(TAU*t), manv=-360*t, pav=14*(1-sm(.5, .9, t)))
def parle(t):
    s = abs(math.sin(TAU*3*t))*(.55+.45*math.sin(TAU*t+1.1)**2)
    etat(regard=(3.0*math.sin(TAU*t), 1.2*math.sin(TAU*2*t)), volets=tuple(56+22*abs(math.sin(TAU*(2*t)+i*1.0))-22*abs(math.sin(i*1.0)) for i in range(3)),
         machoire=4.6*s, oeil_=(9*math.sin(TAU*t), 6*math.sin(TAU*2*t)), clap=26+8*math.sin(TAU*2*t),
         pav=40*math.sin(TAU*t), soufflet=2.8*math.sin(TAU*3*t), manv=360*3*t, trous=2*math.sin(TAU*6*t), aig=2*s)
cycle('repos', 5.0, repos)
cycle('ouvre', 3.6, ouvre, boucle=False)
cycle('ferme', 3.0, ferme, boucle=False)
cycle('parle', 3.0, parle)

exporter(dict(titre='Concierge', espece='Concierge-dormant', code='BES-FIX-PORTE', matricule='PTE-VI-2207',
              resume="Porte P3 qui pèse, reconnaît et parle : battant à oeil et mâchoire de verrous, linteau pensant à volets, romaine et porte-voix.",
              fiche='docs/bestiaire/fixes/portes-et-concierges.md'), taille=(170, 0, 318), tolerer=('Graduation',))
