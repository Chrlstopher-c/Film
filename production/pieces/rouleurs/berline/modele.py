"""Berline de la Verrière (BES-ROUL-BERL). Cabine blanche pendue par quatre lames en C à deux arceaux, sur un châssis noir et bas, quatre roues de 1 m.
Énergie : six caisses de batterie sous le plancher -> barres de cuivre -> rhéostat à échappement du museau -> flexibles -> un moteur lent par roue arrière,
pignon 12 / roue 120, module 2. Rejet : tiédeur des moteurs, carter qui goutte, évent d'hydrogène sous le châssis. Aucune fumée, aucun sifflet.
Au dos, à découvert, le train du remontoir (12/24, 12/30) mène le carré ; les deux hublots du museau montrent le rouage du rhéostat et celui de la came.
Entretien : graisseurs, vis carrées, trappes de caisses. La cabine ne touche pas le châssis : quatre lames, deux freins à huile, un câble lâche.
Roues et rouages des moteurs en rotor à 1,2 m/s (0,382 tr/s) ; cycle de marche à avance = 1, cabine en tangage de 2°.
Store relevé sous son coffre au repos, clos à froid ; le disque reste visible sous les lames : il bat une fois par seconde."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('berline', 'vehicule', tol=.55)
V = V3
# à l'échelle d'une rue : têtes à quatre pans, gravures plates, roues dentées sans chanfrein
import base, meca
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.62*r*np.cos(a), .62*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
_txt, _plq, _vis = base.texte, meca.plaque, meca.vis
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0; return o
def plaque_plate(nom, c, ep, Mx, mat, biseau=.05):
    o = _plq(nom, c, ep, Mx, mat, biseau)
    if nom.startswith(('Couronne', 'Roue', 'Pignon', 'Mobile')): o.data.bevel_depth = 0; o.data.extrude = ep/2
    return o
def vis_(p, n, r=.3, mat='acier', tete='carree', rondelle=False): return rivets([p], [n], r*1.3, mat, 1.0, 'Vis')
def graisseur(p, n, r=.45): return tour('Graisseur', [(r*.5,-r*.4), (r*.5,r*.6), (r*1.1,r*1.3), (r*1.0,r*2.4), (0,r*2.8)], repere(p, n), 'laiton', 6)
meca.plaque, meca.texte, meca.rivets, meca.vis, base.texte = plaque_plate, texte, rivets, vis_, texte   # visserie légère
vis = vis_

def tore(nom, c, R_, r, mat, nu=44, nv=10, ex=1.0):
    """tore d'axe X ; ex aplatit la section selon X"""
    c = V(c); Vv = []; F = []
    for i in range(nu):
        a = 2*math.pi*i/nu
        for j in range(nv):
            b = 2*math.pi*j/nv; q = R_+r*math.cos(b); Vv.append((c.x+r*ex*math.sin(b), c.y+q*math.cos(a), c.z+q*math.sin(a)))
    for i in range(nu):
        for j in range(nv):
            F.append((i*nv+j, ((i+1) % nu)*nv+j, ((i+1) % nu)*nv+(j+1) % nv, i*nv+(j+1) % nv))
    return maillage(nom, np.array(Vv), F, mat, lisse=70.)
def tube(nom, pts, r, mat, n=6, lis=False):
    if r < 1.3: n = min(n, 5 if r > .4 else 4)
    elif r < 2.5: n = min(n, 7)
    return tuyau(nom, [V(p) for p in pts], r, mat, lisse=lis, n=n)
def disque(nom, c, axe, r, ep, mat, n=None, b=.25):
    return tour(nom, [(0,-ep/2), (max(r-b,0),-ep/2), (r,-ep/2+b), (r,ep/2-b), (max(r-b,0),ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, n=None):
    return tour(nom, [(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def carres(pts, n, r=.5, mat='acier'):
    for p in pts: vis(p, n, r, mat, 'carree', False)
def tetes(pts, n, r=.45, mat='laiton_mat'): return rivets([V(p) for p in pts], [V(n)]*len(pts), r, mat)
def rang(a, b, k): a, b = V(a), V(b); return [a.lerp(b, (i+.5)/k) for i in range(k)]

# ============================ pivots
CAB = pivot('cabine', (0, 0, 240))
YR, YF, ZA = 100., -100., 50.
XW = 68.
W = 1.2/math.pi                                # tr/s : 1,2 m/s sur Ø 1 000

# ============================ 1. roues Ø 1000 : bourrelet de laine sous tresse, jante de fer, 22 rais, moyeu de bronze
for n_, sx, y in (('avg',-1,YF), ('avd',1,YF), ('arg',-1,YR), ('ard',1,YR)):
    c = V((sx*XW, y, ZA)); s = sx; F = repere(c, UX*s)
    disque('Bague_essieu', (sx*62.4, y, ZA), UX, 4.2, 2.4, 'laiton_mat', 12)
    moyeu = tour('Moyeu', [(0,-5), (6.5,-5), (7,-3), (11,-2), (11,.6), (8,1.4), (7.4,4.2), (5,5.2), (0,5.2)], F, 'bronze', 22)
    p = rotor(moyeu, W*s)
    with pris(p):
        tore('Tresse', c, 46.5, 3.5, 'mailles', 40, 6)
        for i in range(14):                                           # ligatures de la tresse ; trois anneaux rompus rapiécés au fil clair
            a = 2*math.pi*(i+.5)/14; m = Matrix.Translation(c)@Matrix.Rotation(a, 4, 'X')
            tube('Ligature', [m@V((x, 0, q)) for x, q in ((-3.3,44.6), (-2.6,49.4), (2.6,49.4), (3.3,44.6))], .45, 'acier', 4)
        a0 = {'avg': .7, 'avd': 2.9, 'arg': 4.4, 'ard': 5.6}[n_]
        for k in range(5):
            m = Matrix.Translation(c)@Matrix.Rotation(a0+.045*k, 4, 'X')
            tube('Rapiecage', [m@V((x, 0, q)) for x, q in ((-3.6,45.2), (-2.6,49.0), (2.6,49.0), (3.6,45.2))], .55, 'fer_blanc', 4)
        tour('Jante_fer', [(40.2,-2.4), (42.2,-3.4), (44.6,-3.6), (44.6,-2.2), (43.4,-1.6), (43.4,1.6), (44.6,2.2), (44.6,3.6), (42.2,3.4), (40.2,2.4), (40.2,-2.4)], F, 'fer_noir', 36)
        for q in (3.35*s,): tore('Filet_jante', c+UX*q, 42.3, .45, 'laiton', 36, 3)
        tetes([c+UX*s*3.3+V((0, 41*math.cos(2*math.pi*i/44), 41*math.sin(2*math.pi*i/44))) for i in range(22)], UX*s, .8, 'acier')
        for i in range(22):
            a = 2*math.pi*i/22; d = V((0, math.cos(a), math.sin(a))); e = V((0, -math.sin(a), math.cos(a)))
            tube('Rai', [c+d*7.0+UX*s*2.6+e*1.8, c+d*40.6-e*.6], .72, 'acier_poli', 5)
            tube('Ecrou_rai', [c+d*37.6-e*.45, c+d*40.8-e*.6], 1.15, 'laiton_mat', 4)
        anneau('Joue_moyeu', c+UX*s*2.6, UX, 8.6, 11.4, .9, 'laiton', 22)
        tour('Chapeau', [(0,5), (4.6,5), (4.6,6.6), (3.4,8), (1.6,8.6), (1.4,9.4), (0,9.8)], F, 'laiton', 22)
        tetes([c+UX*s*3.3+V((0, 10*math.cos(2*math.pi*i/11), 10*math.sin(2*math.pi*i/11))) for i in range(11)], UX*s, .65, 'acier')

# ============================ 2. châssis noir : longerons, traverses, essieux, fusées, arceaux
for s in (-1, 1):
    boite('Longeron', (s*31, -2, 33), (5, 252, 8), 'fer_noir', .7)
    carres([(s*33.7, y, 33) for y in (-112,-86,-66,62,74,112)], UX*s, .9)
    boite('Palier_arriere', (s*31, YR, 43), (8, 13, 15), 'fonte', 1.2); disque('Coussinet', (s*31, YR, ZA), UX, 6, 10, 'bronze', 14); graisseur((s*31, YR, 56), UZ, .9)
for y in (-124, -80, -52, 52, 80, 122): boite('Traverse', (0, y, 32), (67, 6, 6), 'fer_noir', .7)
for y in (-80, 80): boite('Traverse_arceau', (0, y, 34), (124, 6, 5), 'fer_noir', .8)
tube('Essieu_arriere', [(-66, YR, ZA), (66, YR, ZA)], 2.6, 'acier_poli', 10)
# essieu avant : poutre fixe, fusées à pivot, barre d'accouplement, levier de la came
tube('Poutre_avant', [(-56, YF, 41), (-40, YF, 39), (40, YF, 39), (56, YF, 41)], 2.8, 'fer_noir', 10)
for s in (-1, 1):
    boite('Semelle_avant', (s*31, YF, 38), (7, 12, 5), 'fonte', .8)
    disque('Pivot_fusee', (s*57, YF, 46), UZ, 3.4, 17, 'fonte', 12, .6); disque('Chapeau_fusee', (s*57, YF, 55.4), UZ, 2.4, 2, 'laiton', 12, .5); graisseur((s*57, YF, 56.4), UZ, .8)
    tube('Fusee', [(s*57, YF, ZA), (s*66, YF, ZA)], 2.4, 'acier', 10)
    tube('Levier_fusee', [(s*57, YF, 39.5), (s*52, YF+14, 36)], 1.3, 'acier', 8)
tube('Barre_accouplement', [(-52, YF+14, 36), (52, YF+14, 36)], 1.1, 'acier_poli', 8)
tube('Bielle_direction', [(14, YF+14, 36), (18, -122, 45)], .9, 'acier', 8)
tube('Arbre_direction', [(18, -122, 33), (18, -122, 47)], 1.4, 'acier', 8)

# arceaux d'acier Ø 40, à la hauteur des bouts de cabine
def profil_arc(y):
    D_ = [(-60,34), (-60,120), (-60,205), (-60,228), (-58,247), (-50,260), (-34,266), (0,268), (34,266), (50,260), (58,247), (60,228), (60,205), (60,120), (60,34)]
    return [V((x, y, z)) for x, z in D_]
for y in (-80., 80.):
    tube('Arceau', profil_arc(y), 2.0, 'acier', 10)
    for s in (-1, 1):
        for z, r in ((38,3.6), (120,2.7), (205,2.7)): disque('Bague_arceau', (s*60, y, z), UZ, r, 3.4 if z > 40 else 7, 'laiton_mat' if z > 40 else 'fonte', 6, 0)
        tube('Jambe_de_force', [(s*46, y, 35), (s*59.5, y, 74)], 1.2, 'fer_noir', 6)
        carres([(s*60, y-2.6 if y < 0 else y+2.6, 38)], UY*(1 if y > 0 else -1), .8)
    anneau('Bague_sommet', (0, y, 268), UX, 1.6, 3, 8, 'laiton', 12)
for s in (-1, 1):
    tube('Tirant', [(s*32, -80, 266.3), (s*32, 80, 266.3)], 1.0, 'acier', 8)
    for y in (-80, 80): anneau('Collier_tirant', (s*32, y, 266.3), UX, 1.2, 2.8, 3, 'laiton_mat', 10)

# ============================ 3. coffre aux six caisses (330 x 140 x 230), bas de caisse noirci à 40 cm exactement
ZN = 40.
boite('Fond_coffre', (0, 0, 13.2), (72, 98, 2.4), 'fer_noir', .5)
for y in (-48, 48):
    boite('Bout_bas', (0, y, (14+ZN)/2), (72, 3, ZN-14), 'peinture_noire', .4)
    boite('Bout_haut', (0, y, (ZN+47)/2), (72, 3, 47-ZN), 'email_blanc', .4)
for i in range(6):
    y = -40+16*i; tire = 5 if i == 4 else 0
    boite('Caisse', (-1.5-tire, y, 26), (66, 13.6, 23), 'tole_rouillee' if i == 1 else 'tole', .8)
    boite('Poignee_caisse', (-35.4-tire, y, 30), (2, 7, 2), 'acier', .5)
    for q in (-4.6, 4.6): disque('Borne', (-34.8-tire, y+q, 20), UX, 1.15, 2.4, 'cuivre' if q < 0 else 'laiton', 4)
    for q in (-15, 15): boite('Contact', (q, y, 38.4), (5, 6, 2), 'cuivre', .3)
for x in (-15, 15):
    boite('Barre_cuivre', (x, -1, 40), (2.4, 94, 1.3), 'cuivre', .3)
for y in (-32, -16, 0, 16, 32): boite('Cloison_coffre', (-34.5, y-0, 26), (3, 1.4, 25), 'fer_noir', .3)
boite('Glissiere_haute', (-34.5, 0, 39.3), (4, 96, 2), 'fer_noir', .4); boite('Glissiere_basse', (-34.5, 0, 14.6), (4, 96, 2), 'acier_poli', .4)
for s in (-1, 1):
    boite('Jupe_haute', (s*36, 0, (ZN+47)/2), (2.2, 99, 47-ZN), 'email_blanc', .5)
    tube('Jonc_bas_de_caisse', [(s*37.4, -49.5, 46.6), (s*37.4, 49.5, 46.6)], .8, 'laiton', 8)
    tetes(rang((s*37.1, -48, 43.4), (s*37.1, 48, 43.4), 13), UX*s, .55)
# flanc droit : trappe fermée à vis carrées ; flanc gauche : ouvert sur les caisses, trappe rabattue
boite('Trappe_droite', (35.8, 0, (14+ZN)/2), (2.2, 96, ZN-14), 'peinture_noire', .6)
for y in (-30, 0, 30): boite('Nervure_trappe', (37.1, y, 27), (.8, 4, 20), 'peinture_noire', .3)
carres([(37.1, y, z) for y in (-45,-15,15,45) for z in (17,37)], UX, 1.0)
for y in (-28, 28): disque('Charniere', (36.8, y, 14.4), UY, 1.3, 14, 'fer_noir', 8)
plaque_id((37.6, 15, 27), UX, [('SIX CAISSES  1800 WH', 2.0), ('PRISE DEUX CRANS', 1.6)], 24, 8)
# évent d'hydrogène sous le châssis
tube('Event_hydrogene', [(22, 46, 14), (22, 62, 14), (22, 66, 20), (22, 66, 29)], 1.0, 'cuivre', 8)
disque('Chapeau_event', (22, 46, 14), UY, 1.6, 2.4, 'laiton', 8)

# ============================ 4. museau : rhéostat à échappement, deux optiques, came de conduite
def museau_flanc(s):
    X = s*27
    plaque('Joue_noire', [[(-156,22), (-112,22), (-112,ZN), (-159,ZN)]], 2.4, base3((X,0,0), UY, UX), 'peinture_noire', .4)
    plaque('Joue_blanche', [[(-159,ZN), (-112,ZN), (-112,78), (-128,82), (-146,80), (-157,70), (-160,54)], [(-148,49), (-122,49), (-122,69), (-130,74), (-142,73), (-148,66)]], 2.4, base3((X,0,0), UY, UX), 'email_blanc', .4)
    tube('Jonc_hublot', [(X+s*1.3, y, z) for y, z in ((-148,49), (-122,49), (-122,69), (-130,74), (-142,73), (-148,66), (-148,49))], .9, 'laiton', 8)
    tube('Jonc_museau', [(X+s*1.3, y, z) for y, z in ((-112,78), (-128,82), (-146,80), (-157,70), (-160,54), (-159,ZN))], .9, 'laiton', 8)
    carres([(X+s*1.22, y, z) for y, z in ((-116,45), (-116,73), (-154,45), (-154,64), (-135,44), (-135,77.5))], UX*s, .8)
for s in (-1, 1): museau_flanc(s)
boite('Sole_museau', (0, -134, 23), (52, 45, 2.4), 'fer_noir', .4)
boite('Bouclier_bas', (0, -157.4, 31), (52, 2.6, 18), 'peinture_noire', .7)
boite('Bouclier', (0, -157.6, 55.5), (52, 2.6, 31), 'email_blanc', .9)
for z in (40.4, 71): tube('Jonc_bouclier', [(-26.5, -159.2, z), (26.5, -159.2, z)], .8, 'laiton', 8)
boite('Cloison_museau', (0, -113, 50), (52, 2, 56), 'fer_noir', .4)
plaque('Capot_museau', [rectangle(52, 30, 3), rectangle(34, 18, 6)], 1.4, base3((0,-134,80.6), UX, UZ), 'email_blanc', .3)
tube('Jonc_capot', [(x, y, 81.6) for x, y in ((-17,-143), (17,-143), (17,-125), (-17,-125), (-17,-143))], .8, 'laiton', 8)
tetes(rang((-24,-147,81.4), (24,-147,81.4), 9)+rang((-24,-121,81.4), (24,-121,81.4), 9), UZ, .55)
# plaque d'avertissement, au bouclier
boite('Fond_plaque', (0, -159.3, 55.5), (45, 1.6, 17), 'laiton', .5)
boite('Email_plaque', (0, -160.3, 55.5), (41.6, .7, 13.8), 'email_blanc', .2)
texte('ARRÊT 10 M.', repere((0,-160.67,58.8), -UY), 4.4, 'encre')
texte('TRAVERSÉE : 40 TH.', repere((0,-160.67,51.6), -UY), 3.5, 'encre')
carres([(x, -160.2, z) for x in (-21.2, 21.2) for z in (48.5, 62.5)], -UY, .7)
# tambour d'ardoise Ø 180 x 300, 28 crans, spires de maillechort
ZT, YT = 60., -135.
disque('Tambour_ardoise', (0, YT, ZT), UX, 8.4, 30, 'pierre', 28, .6)
for i in range(8): tore('Spire', (-12.6+3.6*i, YT, ZT), 8.6, .45, 'acier_poli', 16, 3)
for q in (-16.4, 16.4):
    disque('Flasque_tambour', (q, YT, ZT), UX, 10, 2.4, 'laiton', 28)
    boite('Berceau', (q*1.18, YT, 42), (3, 9, 36), 'fonte', .8)
tube('Arbre_tambour', [(-26, YT, ZT), (26.5, YT, ZT)], 1.2, 'acier_poli', 8)
tube('Rail_frotteur', [(-20, YT-4, 73), (20, YT-4, 73)], .8, 'acier_poli', 8)
for q in (-20, 20): tube('Potence_frotteur', [(q, YT-4, 73), (q, YT, ZT)], 1.0, 'fonte', 6)
boite('Frotteur', (5, YT-4, 72), (4, 5, 4), 'cuivre', .6); tube('Doigt_frotteur', [(5, YT-4, 71), (5, YT-2, 68.6)], .7, 'cuivre', 6)
# rouage de l'échappement (flanc gauche, derrière le hublot) : 36 -> 14 dents, puis la roue de 30 dents et son ancre
G0 = base3((-22.5, YT, ZT), UY, -UX)
roue('Roue_rheostat', .4, 56, 1.4, G0, 'laiton', trou=1.2, bras=5, moyeu=2.6, k=2)
G1, ph = engrener(G0, .4, 56, 14, math.radians(35))
roue('Pignon_echappement', .4, 14, 1.8, G1@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.6)
c1 = G1.translation
tube('Arbre_echap', [(-28, c1.y, c1.z), (-16, c1.y, c1.z)], .6, 'acier_poli', 6); boite('Coq_echap', (-17, c1.y, c1.z-6), (3, 3, 14), 'fonte', .4)
ech = []
for i in range(30):
    a = 2*math.pi*i/30; ech += [(5.6*math.cos(a), 5.6*math.sin(a)), (4.3*math.cos(a+.035), 4.3*math.sin(a+.035)), (4.3*math.cos(a+.17), 4.3*math.sin(a+.17))]
plaque('Roue_echap_30', [ech]+[cercle(2.6*math.cos(q), 2.6*math.sin(q), 1.0, 8) for q in (0, 1.57, 3.14, 4.71)], .7, base3((-25.4, c1.y, c1.z), UY, -UX), 'laiton', .06)
anc = plaque('Ancre_echap', [[(-5.6,-3.8), (-4.4,-4.3), (-3.8,-1.6), (-1.2,.2), (1.2,.2), (3.8,-1.6), (4.4,-4.3), (5.6,-3.8), (5,.4), (1.4,2.2), (-1.4,2.2), (-5,.4)]], .9, base3((-26.4, c1.y, c1.z+7.4), UY, -UX), 'acier', .1)
oscillant(anc, .1, 1.0)
tube('Axe_ancre', [(-28.4, c1.y, c1.z+7.4), (-18, c1.y, c1.z+7.4)], .55, 'acier_poli', 6)
boite('Pont_ancre', (-18.5, c1.y, c1.z+3), (2, 2.4, 11), 'fonte', .4)
# came de conduite et son levier plombé
came = [((3.4+1.8*max(0, math.cos(a))**2)*math.cos(a), (3.4+1.8*max(0, math.cos(a))**2)*math.sin(a)) for a in np.arange(28)*2*math.pi/28]
plaque('Came_conduite', [came, cercle(0,0,1.1,8)], 1.6, base3((22, YT, ZT), UY, UX), 'acier', .2)
tube('Levier_came', [(22, YT, 65), (22, -124, 68), (19, -122, 47)], .9, 'fer_noir', 6)
disque('Plomb_scelle', (22, -130, 67.5), UX, 1.8, 1.4, 'zinc', 10)
H0 = base3((24.4, YT, ZT), UY, UX)
roue('Roue_came', .4, 44, 1.4, H0, 'laiton', trou=1.2, bras=5, moyeu=2.4, k=2)
H1, ph = engrener(H0, .4, 44, 14, math.radians(148))
roue('Pignon_came', .4, 14, 1.8, H1@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.6)
h1 = H1.translation
tube('Arbre_came', [(17, h1.y, h1.z), (26, h1.y, h1.z)], .7, 'acier_poli', 6); boite('Coq_came', (18, h1.y, h1.z-11), (3, 3, 24), 'fonte', .4)
# optiques
for s in (-1, 1):
    c = V((s*17.5, -156.5, 79.5)); r = 8.2 if s > 0 else 7.4
    tour('Corps_optique', [(0,-9), (3,-8.6), (r*.8,-5), (r,0), (r+1,1.2), (r+1,3), (r-.6,3.4), (r-1.4,1.4)], repere(c, -UY), 'laiton', 24)
    tour('Reflecteur', [(0,-1.5), (r*.6,-.6), (r-1.4,1.4)], repere(c, -UY), 'acier_poli', 24)
    tour('Verre_optique', [(r-1,2.4), (r*.6,3.8), (0,4.4)], repere(c, -UY), 'verre_ambre', 24)
    tube('Tige_filament', [(c.x, c.y+1.6, c.z), (c.x, c.y-1, c.z)], .4, 'laiton', 5)
    disque('Filament', (c.x, c.y-1, c.z), -UY, 1.6, 2, 'lampe', 8)
    tube('Col_optique', [(c.x, -150, 71), (c.x, -152, 75), (c.x, -154, 79)], 2.0, 'laiton_mat', 8)
    couronne_vis(repere(c+V((0,-3,0)), -UY), r+.1, 8, .5, .1)
    lampe((c.x, -163, c.z), 35, portee=8, d=(0,-1,-.12), angle=70, groupe='rue')
# barres de cuivre du coffre au rhéostat, puis gaines du rhéostat aux moteurs
for x in (-15, 15): tube('Cable_rheostat', [(x, -46, 40), (x, -70, 41), (x*.8, -96, 45), (x*.8, -112, 50), (x*.7, -126, 46), (x*.6, YT, 52)], 1.0, 'cuivre', 6, True)
for y in (-70, -96): boite('Isolateur', (0, y, 37), (38, 3, 6), 'porcelaine', .8)
boite('Poutrelle_isolateurs', (0, -84, 33), (8, 34, 6), 'fer_noir', .5)

# ============================ 5. moteurs lents : pignon z 12, roue z 120, module 2, entraxe 132, un par roue arrière
AXM = V((0, YR-13.2, ZA))
for s in (-1, 1):
    X = s*55
    W0 = base3((X, YR, ZA), UY, UX)
    cour = roue('Couronne_120', .2, 120, 2.0, W0, 'bronze', W, trou=3.4, moyeu=5.2, jante=8.8, k=2)
    with pris(cour):
        anneau('Voile_nervure', (X+s*1.15, YR, ZA), UX, 7.4, 8.6, .5, 'laiton', 24); anneau('Moyeu_couronne', (X+s*1.4, YR, ZA), UX, 2.6, 5, 1.2, 'acier', 22)
    P1, ph = engrener(W0, .2, 120, 12, math.pi)
    pm = roue('Pignon_moteur_12', .2, 12, 2.6, P1@Matrix.Rotation(ph, 4, 'Z'), 'acier', -10*W, trou=.55)
    tube('Arbre_moteur', [(s*40, AXM.y, ZA), (s*58.4, AXM.y, ZA)], .8, 'acier_poli', 8)
    with pris(pm): disque('Ecrou_pignon', (s*57.2, AXM.y, ZA), UX, 1.3, 1.4, 'laiton', 6)
    # induit Ø 220, carcasse à ailettes, balais sous capuchons
    disque('Carcasse_moteur', (s*45, AXM.y, ZA), UX, 10.4, 14, 'fonte', 24, 1.2)
    for q in (40.4, 43.4, 46.4, 49.4): anneau('Ailette_moteur', (s*q, AXM.y, ZA), UX, 9.8, 11.3, .9, 'fer_noir', 24)
    anneau('Flasque_moteur', (s*52.4, AXM.y, ZA), UX, 1.2, 7.6, 1.2, 'laiton', 20); couronne_vis(repere((s*53, AXM.y, ZA), UX*s), 5.8, 6, .55)
    for dz in (-1, 1): disque('Capuchon_balai', (s*45, AXM.y, ZA+dz*12), UZ, 1.8, 3.2, 'laiton_mat', 8)
    for y, z in ((AXM.y, 39), (AXM.y-10, 46), (AXM.y+4, 40)):
        tube('Silentbloc', [(s*33, y, 35), (s*42, y, z)], 1.6, 'fer_noir', 6); tore('Maille_silentbloc', (s*34.6, y, 35), 2.0, .9, 'mailles', 8, 4)
    # demi-carter d'huile sous la couronne, ouvert au-dessus
    a_ = np.linspace(math.radians(200), math.radians(340), 12)
    plaque('Carter_huile', [[(YR+14.2*math.cos(a), ZA+14.2*math.sin(a)) for a in a_]+[(YR+9*math.cos(a), ZA+9*math.sin(a)) for a in a_[::-1]]], 3.6, base3((X,0,0), UY, UX), 'peinture_noire', .5)
    tube('Patte_carter', [(s*33, YR-9, 37), (s*55, YR-12, 40)], .9, 'fer_noir', 6)
    graisseur((X, YR-13.6, ZA-5.5), -UY, .7)
    tube('Gaine_moteur', [(s*13, -48, 40), (s*26, -30, 45), (s*27, 30, 44), (s*26, 66, 46), (s*38, 76, 56), (s*45, AXM.y-6, 61), (s*45, AXM.y, 60)], 1.3, 'fer_noir', 6, True)
    for y in (-20, 10, 40): anneau('Collier_gaine', (s*27, y, 44.4), UY, 1.2, 2.2, 1.6, 'laiton_mat', 8); boite('Patte_gaine', (s*29, y, 40), (3, 1.6, 8), 'fonte', .3)
vapeur((-55, YR, 35), (0,0,-1), debit=.15, taille=.04, vitesse=.6, genre='goutte', rythme=.3)
for s in (-1, 1): vapeur((s*45, AXM.y, 63), debit=.15, taille=.12, vitesse=.25, genre='chaleur')

# ============================ 6. poupe : coffre de queue, prise de charge, feu
for s in (-1, 1):
    plaque('Joue_queue_noire', [[(112,22), (146,22), (152,ZN), (112,ZN)]], 2.2, base3((s*24,0,0), UY, UX), 'peinture_noire', .4)
    plaque('Joue_queue', [[(112,ZN), (152,ZN), (157,54), (150,68), (134,72), (112,66)]], 2.2, base3((s*24,0,0), UY, UX), 'email_blanc', .4)
    tube('Jonc_queue', [(s*25.2, y, z) for y, z in ((112,66), (134,72), (150,68), (157,54), (152,ZN))], .8, 'laiton', 8)
    carres([(s*25.12, y, z) for y, z in ((116,44), (116,62), (148,44), (146,64))], UX*s, .8)
boite('Sole_queue', (0, 129, 23), (48, 34, 2.4), 'fer_noir', .4)
boite('Dos_queue', (0, 154.6, 46), (46, 2.4, 22), 'email_blanc', .7)
boite('Dos_queue_noir', (0, 150.6, 31), (46, 2.4, 18), 'peinture_noire', .6, Matrix.Translation((0,150.6,31))@Matrix.Rotation(math.radians(18), 4, 'X')@Matrix.Translation((0,-150.6,-31)))
xq = np.linspace(-25.5, 25.5, 11)
voute = lambda x, k=0: 68+12*max(0, 1-(x/26)**2)**.55+k
plaque('Capot_queue', [[(x, voute(x)) for x in xq]+[(x, voute(x, -2.2)) for x in xq[::-1]]], 40, base3((0,136,0), UX, -UY), 'email_blanc', .5)
plaque('Tympan_queue', [[(-24,55.5)]+[(x, voute(x, -1.5)) for x in xq[1:-1]]+[(24,55.5)]], 2.2, base3((0,154.7,0), UX, -UY), 'email_blanc', .4)
for y in (117, 136, 155.6): tube('Cercle_capot_queue', [(x, y, voute(x, .3)) for x in xq], .9, 'laiton', 6)
for x in (-12, -6, 0, 6, 12): tube('Ouie_queue', [(x, 122, voute(x, .2)), (x, 148, voute(x, .2))], .9, 'fer_noir', 5)
for s_ in (-1, 1):
    tube('Jonc_dos_queue', [(s_*22, 156, 36), (s_*22, 156, 56)], .8, 'laiton', 6)
    tetes(rang((s_*19, 155.7, 36), (s_*19, 155.7, 57), 5), UY, .6)
tube('Jonc_dos_queue_h', [(-22.5, 156, 56.4), (22.5, 156, 56.4)], .9, 'laiton', 6)
disque('Feu_arriere_bague', (-15, 155.8, 50), UY, 5, 2.4, 'laiton', 16); disque('Feu_arriere', (-15, 157, 50), UY, 3.4, 2, 'signal_rouge', 16, 1)
lampe((-15, 168, 50), 1.2, (1,.12,.05), 3, groupe='signal')
disque('Prise_bague', (12, 156, 48), UY, 6, 2, 'bronze', 16); 
for q in (-2.4, 2.4): disque('Broche', (12+q, 157.4, 48), UY, 1.3, 2, 'cuivre', 8)
plaque_id((0, 155.8, 61), UY, [('PROPRIÉTÉ DE LA FONDERIE', 1.7), ('BR-07-0417', 2.4)], 30, 7.4)
ancre('prise_courant', (12, 160, 48), (0,1,0))
# burette de l'essuyeur et marchepied du côté de la porte
disque('Godet_burette', (30, 114, 37), UZ, 3, 2, 'fer_noir', 10); tour('Burette', [(0,0), (2.6,0), (2.6,6), (1,8.4), (.5,8.6), (.4,12), (0,12)], Matrix.Translation((30,114,37)), 'cuivre', 12)
for y in (-16, 16): tube('Bras_marche', [(32, y, 33), (48, y, 30), (56, y, 24), (68, y, 24)], 1.2, 'fer_noir', 6)
for x in (54, 60, 66): boite('Lame_marche', (x, 0, 25.4), (3.6, 40, 1.4), 'plaque_sol', .3)
tube('Nez_marche', [(68.6, -20, 25.6), (68.6, 20, 25.6)], 1.0, 'laiton', 8)

# ============================ 7. lames en C et freins à huile
LAMES = []
for sy in (-1, 1):
    for sx in (-1, 1):
        x = sx*42; lp = pivot(f'lame_{len(LAMES)}', (x, sy*80, 266)); LAMES.append((lp, sy, sx))
        with pris(lp):
            ch = [(80,266.5), (89,265), (97,258), (101,245), (99,232), (92,223.5), (82,221.5), (73,222), (68,222)]
            P = lissage([V((x, sy*y, z)) for y, z in ch], 22)
            for k, (i0, i1) in enumerate(((0,22), (0,17), (1,12))):
                Q = []
                for i in range(i0, i1):
                    t = (P[min(i+1, 21)]-P[max(i-1, 0)]).normalized(); n = V((0, -t.z, t.y))*(sy)
                    Q.append(P[i]+n*(1.05*k))
                balayage('Lame', Q, [(-.55,-3.4), (.55,-3.4), (.55,3.4), (-.55,3.4)], 'peinture_bleue' if k != 1 else 'acier_poli', haut=UX)
            disque('Oeil_lame', (x, sy*67.4, 222), UX, 2.2, 6.4, 'acier', 12, .4)
        boite('Bride_arceau', (x, sy*80, 265), (8.4, 6.6, 6.6), 'laiton', 1.0); carres([(x+q, sy*80, 268.4) for q in (-2.6, 2.6)], UZ, .8)
# freins à huile : du toit au sommet des arceaux
for sy in (-1, 1):
    a = V((0, sy*52, 259)); b = V((0, sy*78, 267))
    verin(a, b, 5.0, 1.6, .42, 'laiton', False, pivots=(CAB, None))
    with pris(CAB): boite('Chape_frein', (0, sy*52, 257.6), (6, 5, 3.4), 'laiton_mat', .6)

# ============================ 8. cabine pendue : 130 x 110, plancher 52, plafond 250
with pris(CAB):
    boite('Plancher_cabine', (0, 0, 52.4), (110, 130, 4), 'fer_noir', 1.0)
    for y in (-65.4, 65.4): tube('Ceinture_bas_t', [(-55, y, 53.5), (55, y, 53.5)], 2.0, 'laiton', 8)
    for x in (-55.2, 55.2): tube('Ceinture_bas_l', [(x, -65, 53.5), (x, 65, 53.5)], 2.0, 'laiton', 8)
    for x in (-54, 54):
        for y in (-64, 64):
            tube('Montant', [(x, y, 52), (x, y, 240)], 2.2, 'laiton', 8)
            for z in (56, 122, 228): disque('Bague_montant', (x, y, z), UZ, 3.1, 3, 'laiton_mat', 6, 0)
            disque('Sabot', (x, y, 51.4), UZ, 3.6, 4, 'bronze', 10, .8)
    # corniche, frise et toit bombé
    def cadre(z, dx, dy, r, mat, n=8):
        for y in (-dy, dy): tube('Corniche_t', [(-dx, y, z), (dx, y, z)], r, mat, n)
        for x in (-dx, dx): tube('Corniche_l', [(x, -dy, z), (x, dy, z)], r, mat, n)
    cadre(228, 55.4, 65.4, 1.4, 'laiton'); cadre(246, 57, 67, 2.4, 'laiton'); cadre(250, 56, 66, 1.4, 'laiton_mat', 6)
    for s in (-1, 1):
        boite('Frise_cote', (s*54.6, 0, 237), (2.4, 127, 17), 'email_blanc', .5)
        boite('Frise_bout', (0, s*64.6, 237), (107, 2.4, 17), 'email_blanc', .5)
        tetes(rang((s*56, -60, 237), (s*56, 60, 237), 15), UX*s, .7, 'laiton')
        tetes(rang((-50, s*66, 237), (50, s*66, 237), 13), UY*s, .7, 'laiton')
    xs = np.linspace(-56, 56, 17)
    toit = lambda x, k=0: 248+13.2*max(0, 1-(x/57.5)**2)**.6+k
    plaque('Toit', [[(x, toit(x)) for x in xs]+[(x, toit(x, -2.6)) for x in xs[::-1]]], 132, base3((0,0,0), UX, -UY), 'email_blanc', .6)
    for y in (-66, -33, 0, 33, 66): tube('Nervure_toit', [(x, y, toit(x, .3)) for x in xs], 1.1 if abs(y) == 66 else .8, 'laiton', 5)
    for x in (-20, 20): tube('Lisse_toit', [(x, -66, toit(x, .5)), (x, 66, toit(x, .5))], .7, 'laiton_mat', 6)
    for y in (-60, 60):
        for sx in (-1, 1):
            boite('Chape_lame', (sx*42, y*1.09, 224), (9, 6, 7), 'laiton', 1.0); tube('Axe_chape', [(sx*42-6, y*1.125, 222), (sx*42+6, y*1.125, 222)], 1.0, 'acier_poli', 8)
            carres([(sx*42+q, y*1.08, 227.8) for q in (-2.6, 2.6)], UZ, .8)
    # ----- face avant : glace gravée pleine hauteur, colonnettes de porcelaine
    for s in (-1, 1):
        boite('Colonne_porcelaine', (s*46.5, -64.4, 143), (13, 2.6, 170), 'porcelaine', .9)
        for z in (78, 143, 208): boite('Cartouche', (s*46.5, -66, z), (8, 1, 40 if z == 143 else 24), 'porcelaine', .5)
        tube('Jonc_glace', [(s*39.4, -66, 57), (s*39.4, -66, 228)], 1.3, 'laiton', 8)
        tetes(rang((s*52, -66, 60), (s*52, -66, 225), 12), -UY, .6, 'laiton')
    boite('Allege_avant', (0, -64.4, 62), (80, 2.8, 14), 'porcelaine', .7)
    tube('Jonc_allege', [(-39.4, -66, 69.5), (39.4, -66, 69.5)], 1.4, 'laiton', 8)
    boite('Glace_avant', (0, -64.6, 148), (78, .5, 158), 'verre', 0)
    def gravure(pts, r=.42): tube('Gravure', [(x, -64.95, z) for x, z in pts], r*1.25, 'email_blanc', 4)
    gravure([(-36,74), (36,74), (36,213), (24,224), (-24,224), (-36,213), (-36,74)], .35)
    for sx in (-1, 1):
        for z0, dz in ((74, 1), (213, -1)):
            gravure([(sx*(36-t*14), z0+dz*(14*math.sin(t*math.pi/2)**2+2)) for t in np.linspace(0, 1, 7)])
            gravure([(sx*(30+4*math.cos(a)*(1-a/9)), z0+dz*(14+4*math.sin(a)*(1-a/9))) for a in np.linspace(0, 6.5, 14)], .22)
    for i in range(12): a = math.pi*i/11; gravure([(8*math.cos(a), 213.5+8*math.sin(a)), (13*math.cos(a), 213.5+13*math.sin(a))], .24)
    # ----- flancs : panneaux de porcelaine sur cadre de laiton, glaces
    def flanc(s):
        X = s*54.8
        boite('Glace_cote', (X, 0, 174), (.5, 124, 106), 'verre', 0)
        tube('Appui_glace', [(s*56, -63, 121), (s*56, 63, 121)], 1.6, 'laiton', 8)
        for y in (-37, 37): tube('Meneau', [(s*55.4, y, 53), (s*55.4, y, 228)], 1.3, 'laiton', 8)
        for y in (-50.6, 50.6):
            boite('Panneau_porcelaine', (X, y, 87.5), (2.4, 26, 66), 'porcelaine', .8)
            tube('Moulure', [(s*56.4, y+a, 87.5+b) for a, b in ((-9,-27), (9,-27), (9,20), (0,28), (-9,20), (-9,-27))], .6, 'laiton', 6)
            tetes([(s*56.1, y+a, 87.5+b) for a in (-11, 11) for b in (-30, 30)], UX*s, .65, 'laiton')
    flanc(-1); flanc(1)
    # porte de 700, à droite : charnières, poignée, porcelaine recollée à l'agrafe
    boite('Porte_panneau', (55.6, 0, 88), (2.6, 68, 66), 'porcelaine', .9)
    tube('Cadre_porte', [(57.2, y, z) for y, z in ((-35.5,54), (-35.5,226), (-24,233), (24,233), (35.5,226), (35.5,54), (-35.5,54))], 1.1, 'laiton', 8)
    tube('Traverse_porte', [(57, -35, 121), (57, 35, 121)], 1.2, 'laiton', 8)
    tube('Moulure_porte', [(57.4, a, b) for a, b in ((-27,62), (27,62), (27,104), (14,114), (-14,114), (-27,104), (-27,62))], .7, 'laiton', 6)
    for z in (70, 150, 212): disque('Gond', (57.6, 35.5, z), UZ, 2.0, 10, 'laiton_mat', 10, .4)
    disque('Rosace_poignee', (57.0, -29, 116), UX, 3, 1.4, 'laiton', 12); tube('Poignee', [(57, -29, 116), (61.5, -29, 116), (61.5, -20, 116)], 1.0, 'acier_poli', 8)
    fel = [(-26,57), (-18,66), (-20,72), (-9,79), (-11,86), (-2,93), (4,91)]
    tube('Felure', [(56.92, y, z) for y, z in fel], .3, 'encre', 4); tube('Felure_b', [(56.92, y, z) for y, z in ((-9,79), (0,74), (5,66), (13,64))], .24, 'encre', 4)
    for y, z, a in ((-19,69, .4), (-10,82.5, .2), (2,71, 1.2), (-4,90, -.4)):
        d = V((0, math.cos(a), math.sin(a)))*3.2; c = V((56.5, y, z)); tube('Agrafe', [c-d, c-d+V((.9,0,0)), c+d+V((.9,0,0)), c+d], .42, 'laiton', 5)
    texte('PORTE  P2', repere((56.92, 0, 117.6), UX), 2.6, 'encre')
    # Émail-Bleu : un morceau de plaque de rue remplace la porcelaine du flanc gauche, de travers
    Mb = Matrix.Translation((-56.6, -49, 82))@Matrix.Rotation(math.radians(5), 4, 'X')
    boite('Plaque_de_rue', (0, 0, 0), (1.6, 25, 36), 'email_bleu', .5, Mb)
    texte('3e', repere(Mb@V((-.81, 1, 4)), Mb.to_3x3()@V((-1,0,0))), 11, 'email_blanc')
    texte('NDELIERS', repere(Mb@V((-.81, 0, -10)), Mb.to_3x3()@V((-1,0,0))), 3.4, 'email_blanc')
    carres([Mb@V((-.82, a, b)) for a in (-9.6, 9.6) for b in (-15, 15)], Mb.to_3x3()@V((-1,0,0)), .8, 'tole_rouillee')
    # tringle du store, sur le flanc gauche
    tube('Tringle_guide', [(-57.6, -63, 126), (-57.6, -63, 226)], .7, 'acier_poli', 6)
    for z in (128, 224): tube('Patte_tringle', [(-55, -63, z), (-57.6, -63, z)], .9, 'laiton_mat', 6)
    # ----- dos : porcelaine pleine et œil ovale
    plaque('Dos', [[(-53,54), (53,54), (53,229), (-53,229)], cercle(0, 150, 21, 28)], 2.4, base3((0,64.4,0), UX, -UY), 'porcelaine', .6)
    disque('Glace_dos', (0, 64.4, 150), UY, 21.4, .5, 'verre', 28, 0)
    anneau('Cercle_oeil', (0, 66.2, 150), UY, 20, 24, 1.8, 'laiton', 28); tetes([(22*math.cos(a), 67.1, 150+22*math.sin(a)) for a in np.arange(12)*math.pi/6], UY, .9)
    for x in (-34, 34): tube('Couvre_joint', [(x, 66, 56), (x, 66, 227)], 1.0, 'laiton', 8); tetes(rang((x*.88, 65.6, 60), (x*.88, 65.6, 224), 9), UY, .7)
    tube('Ceinture_dos', [(-53, 66, 121), (53, 66, 121)], 1.4, 'laiton', 8)
    for a in (math.pi/4, 3*math.pi/4): tube('Croisillon_oeil', [(-20*math.cos(a), 65.6, 150-20*math.sin(a)), (20*math.cos(a), 65.6, 150+20*math.sin(a))], .8, 'laiton', 6)
    anneau('Petit_oeil', (0, 65.6, 150), UY, 8, 9.4, 1.0, 'laiton', 24)
    # train du remontoir, à découvert sur le dos : moteur -> 12/24 -> 12/30 -> carré, à 1,4 m du plancher
    plaque('Platine_remontoir', [[(-25,184), (-17,178.5), (8,177.5), (27,188), (28,204), (14,208), (-4,211), (-22,206)]], 1.0, base3((0,66,0), UX, -UY), 'fer_noir', .25)
    A0 = base3((-9, 69.6, 195), UX, UY); ang = math.radians(-15)
    B0, phb = engrener(A0, .8, 30, 12, ang)
    roue('Roue_carre', .8, 30, 1.6, A0, 'laiton', .05, parent=CAB, trou=2.4, bras=5, moyeu=3.6, k=2)
    roue('Pignon_inter', .8, 12, 2.0, B0@Matrix.Rotation(phb, 4, 'Z'), 'acier', -.125, parent=CAB, trou=1.0)
    B1 = Matrix.Translation((0, -1.8, 0))@B0
    C0, phc = engrener(B1, .8, 24, 12, math.radians(22))
    roue('Roue_inter', .8, 24, 1.4, B1, 'bronze', -.125, parent=CAB, trou=1.0, bras=4, moyeu=2.6, k=2)
    roue('Pignon_remontoir', .8, 12, 1.8, C0@Matrix.Rotation(phc, 4, 'Z'), 'acier', .25, parent=CAB, trou=1.0)
    for Q, L in ((A0, 4.6), (B0, 4.8), (C0, 4.8)):
        q = Q.translation; tube('Arbre_remontoir', [(q.x, 65.6, q.z), (q.x, 66+L, q.z)], 1.0, 'acier_poli', 8)
        disque('Chapeau_arbre', (q.x, 66+L+.3, q.z), UY, 1.9, 1.0, 'laiton_mat', 8, .3)
    boite('Carre_dos', (-9, 72, 195), (2.4, 2.4, 2.4), 'acier', .2)
    a0_, b0_, c0_ = A0.translation, B0.translation, C0.translation
    tube('Pont_remontoir', [(-23, 65.6, 202), (-23, 71.4, 202), (-9, 71.4, 195), (b0_.x, 71.4, b0_.z), (c0_.x, 71.4, c0_.z), (25.5, 71.4, 200), (25.5, 65.6, 200)], .85, 'laiton', 6)
    carres([(x, 66.6, z) for x, z in ((-22,185), (-20,204), (22,187), (25,204), (0,208))], UY, .8)
    plaque_id((24, 66.2, 108), UY, [('MAISON AUX QUATRE HEURES', 1.5), ('COURSE PAYÉE À LA FONDERIE', 1.3)], 34, 9)

# ============================ 9. intérieur : lampe de logis, câble lâche, remontoir
    tube('Tige_lampe', [(30, -34, 259), (30, -34, 236)], .7, 'laiton_mat', 6)
    tour('Abat_jour', [(2,0), (4,-1.4), (8.4,-5.4), (8.8,-6.4), (7.6,-6), (3.4,-2.2), (1,-1.4)], Matrix.Translation((30,-34,237)), 'peinture_creme', 20)
    tube('Douille_lampe', [(30, -34, 238), (30, -34, 232)], 1.2, 'laiton', 8)
    disque('Ampoule', (30, -34, 230.5), UZ, 2.6, 5, 'lampe', 10, 1.6)
    lampe((22, -38, 222), 70, (1,.66,.32), 6, groupe='logis')
    boite('Veilleuse_socle', (0, -24, 59.4), (5, 4, 2), 'laiton', .3); disque('Veilleuse', (0, -24, 61.4), UZ, 1.4, 2.6, 'lampe', 8, .6); lampe((0, -24, 68), 14, (1,.66,.32), 2, groupe='logis')
    # petit moteur, bras à ressort et carré qui suit le dos de la dame
    tube('Traverse_oeil', [(-53, 63.6, 192), (53, 63.6, 192)], 1.2, 'laiton', 8)
    boite('Socle_remontoir', (0, 60, 192), (14, 7, 22), 'fonte', 1.0)
    disque('Moteur_remontoir', (0, 52, 192), UY, 6.4, 12, 'fer_noir', 16, 1); anneau('Bague_remontoir', (0, 49, 192), UY, 5.4, 7, 2, 'cuivre', 16)
    tube('Bras_remontoir', [(0, 47, 192), (0, 36, 190), (0, 27, 180), (0, 13.4, 179)], 1.1, 'acier_poli', 8)
    ressort((0, 46, 185), (0, 28, 180), 2.2, .35, 6); tube('Ancrage_ressort', [(0, 58, 185), (0, 46, 185)], .7, 'acier', 6)
    boite('Carre', (0, 11.6, 179), (3, 4, 3), 'acier', .3)
    tube('Fil_remontoir', [(0, 55, 197), (10, 60, 220), (30, 40, 248), (33, -10, 252), (30, -34, 250)], .5, 'fer_noir', 5, True)
tube('Cable_lache', [(32, 80, 265), (30, 92, 254), (22, 88, 236), (20, 76, 242), (18, 64, 244)], .9, 'fer_noir', 8, True)

# ============================ 10. store : 22 lamelles de 600 x 40 derrière la glace
LAM = []
for i in range(22):
    z = 134+4.15*i; p = pivot(f'lamelle_{i}', (0, -60.4, z), CAB); LAM.append(p)
    with pris(p):
        boite('Lamelle', (0, -60.4, z), (60, 4.0, .32), 'laiton' if i % 5 else 'laiton_mat', 0, Matrix.Translation((0,-60.4,z))@Matrix.Rotation(math.radians(4), 4, 'X')@Matrix.Translation((0,60.4,-z)))
with pris(CAB):
    for s in (-1, 1):
        tube('Echelle_store', [(s*30.3, -60.4, 131), (s*30.3, -60.4, 226)], .5, 'acier', 5)
        boite('Coulisse', (s*34, -61.6, 178), (2.4, 4, 100), 'laiton_mat', .4)
        for z in (134, 222): tube('Patte_coulisse', [(s*30.3, -60.4, z), (s*40, -65, z)], .6, 'laiton_mat', 5)
    boite('Coffre_store', (0, -59.6, 229), (72, 8, 6), 'laiton', 1.2)
    boite('Barre_basse', (0, -60.4, 130.4), (62, 3, 2), 'laiton', .5)
    tube('Renvoi_tringle', [(-35, -61, 229), (-50, -61, 229), (-57.6, -63, 222)], .7, 'acier', 6)
TRG = pivot('tringle', (-57.6, -63, 170), CAB)
with pris(TRG):
    disque('Coulisseau', (-57.6, -63, 170), UZ, 1.9, 7, 'laiton', 10, .4); tube('Bouton', [(-57.6, -63, 170), (-61.5, -63, 170)], .8, 'laiton_mat', 6)

# ============================ 11. la dame-pendule : cloche de verre, gril, disque qui bat la seconde
with pris(CAB):
    disque('Socle_cloche', (0, 0, 56.4), UZ, 37, 4.4, 'laiton', 32, 1.2)
    anneau('Jonc_socle', (0, 0, 59.4), UZ, 33.6, 35.8, 2, 'laiton_mat', 32)
    couronne_vis(Matrix.Translation((0,0,58.6)), 35.8, 12, .55)
    prof = [(34.5,58.6), (32.4,77), (27,101), (19.5,129), (15,148)]
    tour('Cloche_verre', prof, Matrix(), 'verre', 32)
    for k in range(6):
        a = math.radians(60*k+30); tube('Cote_cloche', [(r*1.015*math.cos(a), r*1.015*math.sin(a), z) for r, z in prof], .55, 'laiton', 5)
    for r, z in ((30.6,85), (22.8,116)): anneau('Cercle_cloche', (0, 0, z), UZ, r-.3, r+1.0, 1.4, 'laiton', 32)
    anneau('Col_cloche', (0, 0, 149), UZ, 7, 16.4, 4, 'laiton', 28); anneau('Col_porcelaine', (0, 0, 152.4), UZ, 8, 14.6, 3, 'porcelaine', 28)
    for x in (-9, 9): tube('Colonne_guide', [(x, 7, 58), (x, 7, 150)], .7, 'acier', 6)
    boite('Entretoise', (0, 7, 142), (20, 2, 2), 'laiton_mat', .4)
    avant_buste = set(bpy.data.objects); n_eng = len(ENGRENAGES)
    # taille et buste : flûte de porcelaine ouverte sur deux mobiles
    tour('Buste_dos', [(10,166), (8.4,180), (11.6,196), (13,204), (10,209), (3,211)], Matrix(), 'porcelaine', 24)
    boite('Platine', (0, -9.6, 184), (13, 1.4, 28), 'fer_noir', .5)
    for s in (-1, 1): tube('Lisere_buste', [(s*8, -10.6, 170), (s*6.4, -10.6, 182), (s*9.6, -10.6, 197), (s*5, -10.6, 204)], .8, 'laiton', 8)
    Q0 = base3((-1.6, -11.2, 180), UX, -UY)
    roue('Mobile_dame', .2, 30, .7, Q0, 'laiton', trou=.6, bras=5, moyeu=1.2)
    Q1, ph = engrener(Q0, .2, 30, 14, math.radians(58))
    roue('Pignon_dame', .2, 14, .9, Q1@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.4)
    for q in (Q0.translation, Q1.translation): disque('Pivot_dame', (q.x, -11.4, q.z), UY, .8, 3, 'acier_poli', 8, .2)
    for s in (-1, 1):                                                  # flancs ouverts : la came du bras et son pignon
        F0 = base3((s*11.8, .6, 186), UY, UX*s)
        roue('Roue_bras', .4, 30, .9, F0, 'laiton', trou=1.0, bras=5, moyeu=1.8, k=2)
        F1, ph = engrener(F0, .4, 30, 12, math.radians(90 if s > 0 else 90))
        roue('Pignon_bras', .4, 12, 1.2, F1@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.6)
        for q in (F0.translation, F1.translation): tube('Axe_flanc', [(s*7, q.y, q.z), (s*13, q.y, q.z)], .7, 'acier_poli', 6)
    for s in (-1, 1):
        disque('Epaule', (s*13.4, 0, 201), UX, 3.2, 4, 'laiton', 14)
        tube('Bras_dame', [(s*15, 0, 201), (s*18, -2, 188), (s*17.4, -4, 182)], 2.0, 'porcelaine', 8)
        disque('Coude', (s*17.4, -4.4, 181), UX, 2.4, 4.4, 'laiton', 10)
        tube('Avant_bras', [(s*17.4, -5, 180.4), (s*9, -13, 174), (s*3, -15, 172.6)], 1.4, 'porcelaine', 8)
        for k in range(3): tube('Doigt', [(s*3.4, -15, 171.4+1.3*k), (s*.2, -16, 171.4+1.3*k)], .42, 'laiton', 5)
    boite('Traite', (0, -16.3, 172.6), (7, .5, 9), 'fer_blanc', .2)
    tube('Col_dame', [(0, 0, 209), (0, 0, 218)], 3.0, 'laiton', 10)
    for z in (212, 215): anneau('Bague_col', (0, 0, z), UZ, 2.8, 4.4, 1.2, 'acier', 12)
    # tête : un cadran, couronné
    ZC = 228.
    disque('Boitier_cadran', (0, 0, ZC), UY, 12.4, 9, 'laiton', 32, 1.6)
    disque('Cadran_dame', (0, -4.8, ZC), UY, 10.2, 1.0, 'email_blanc', 32, .2)
    anneau('Lunette', (0, -5.2, ZC), UY, 10, 12, 1.8, 'laiton', 32)
    for k in range(12):
        a = math.radians(30*k); tube('Heure', [(r*math.sin(a), -5.36, ZC+r*math.cos(a)) for r in (7.4, 9.4 if k % 3 == 0 else 8.6)], .42 if k % 3 == 0 else .26, 'encre', 4)
    tube('Aiguille_h', [(0, -5.9, ZC), (-4.4, -5.9, ZC+2.6)], .6, 'peinture_bleue', 5); tube('Aiguille_m', [(0, -6.2, ZC), (4.4, -6.2, ZC+7)], .42, 'peinture_bleue', 5)
    disque('Canon_aiguilles', (0, -6, ZC), UY, 1.2, 1.6, 'laiton_mat', 10, .3)
    tour('Calotte_cadran', [(10.6,0), (10,3), (7,6), (3,7.4), (0,7.6)], repere((0,4.2,ZC), UY), 'laiton_mat', 24)
    anneau('Jonc_calotte', (0, 7.4, ZC), UY, 8.4, 9.8, 1.0, 'laiton', 24)
    for k in range(-4, 5):
        a = math.radians(19*k); d = V((math.sin(a), 0, math.cos(a))); c = V((0, 1.4, ZC))
        tube('Plume_laiton', [c+d*11.4, c+d*(17.6 if k % 2 == 0 else 15.4)], .9 if k % 2 == 0 else .65, 'laiton', 5); disque('Perle', c+d*(18.2 if k % 2 == 0 else 16), UY, 1.1, 1.6, 'acier_poli', 6, .4)
    boite('Pont_susp', (0, -3, 175.4), (8, 8, 2.4), 'laiton', .5)
    tube('Appui_susp', [(-9, 7, 175), (-3, -3, 175)], .8, 'acier', 6); tube('Appui_susp_b', [(9, 7, 175), (3, -3, 175)], .8, 'acier', 6)
    tube('Montant_susp', [(-9, 7, 156), (-9, 7, 175)], .7, 'acier', 6); tube('Montant_susp_b', [(9, 7, 156), (9, 7, 175)], .7, 'acier', 6)
    bpy.context.view_layer.update()
    for o_ in set(bpy.data.objects)-avant_buste: o_.matrix_world = Matrix.Translation((0, 0, -14))@o_.matrix_world
for e_ in ENGRENAGES[n_eng:]: e_['M'] = Matrix.Translation((0, 0, -14))@e_['M']
# le pendule : lame à 1,74 m, disque à 86 cm ; 1 aller par seconde, ±4°
ZS = 160.
lame_p = tour('Lame_pendule', [(0,-1.6), (1.1,-1.6), (1.1,1.6), (0,1.6)], repere((0,-2.4,ZS), UY), 'peinture_bleue', 8)
BAL = oscillant(lame_p, math.radians(4), .5, parent=CAB)
pend = [boite('Ressort_pendule', (0, -2.4, ZS-3), (1.4, .5, 6), 'peinture_bleue', 0)]
for i, x in enumerate((-4, -2, 0, 2, 4)): pend.append(tube('Tige_acier' if i % 2 == 0 else 'Tige_laiton', [(x, -2.4, ZS-5), (x, -2.4, 105)], .55, 'acier_poli' if i % 2 == 0 else 'laiton', 6))
for z in (ZS-6, 130, 106): pend.append(boite('Gril_traverse', (0, -2.4, z), (10.6, 2.2, 2), 'laiton', .4))
pend.append(tube('Tige_disque', [(0, -2.4, 106), (0, -2.4, 71)], .8, 'acier_poli', 6))
ZD = 87.
pend.append(tour('Disque_or', [(0,-3.4), (6,-3), (14,-1.2), (15.4,0), (14,1.2), (6,3), (0,3.4)], repere((0,-2.4,ZD), UY), 'laiton', 36))
pend.append(anneau('Cercle_disque', (0, -5.0, ZD), UY, 9.6, 10.8, .8, 'laiton_mat', 28))
pend.append(disque('Bossette', (0, -5.9, ZD), UY, 2.4, 1.4, 'acier_poli', 14, .6))
pend.append(disque('Ecrou_reglage', (0, -2.4, 71), UZ, 2.2, 2.4, 'acier', 8, .3))
attacher(pend, BAL)
with pris(CAB):
    tube('Limbe', [(22*math.sin(a), -2.4, ZD+1-22*math.cos(a)) for a in np.linspace(-.45, .45, 9)], .5, 'laiton_mat', 5)
    for a in (-.45, .45): tube('Pied_limbe', [(22*math.sin(a), -2.4, ZD+1-22*math.cos(a)), (30*math.sin(a), -2.4, 57)], .45, 'laiton_mat', 5)
    for a in np.linspace(-.4, .4, 9): tube('Trait', [(r*math.sin(a), -2.9, ZD+1-r*math.cos(a)) for r in (21.4, 23.4)], .2, 'encre', 4)

# ============================ 12. ancres
ancre('interaction', (0, -185, 100), (0,-1,0), action='barrer')
ancre('regard', (0, -8, 214), (0,-1,0), parent=CAB)
ancre('porte', (72, 0, 52), (1,0,0), classe='P2', largeur=70, vers='interieur')
ancre('poste', (-105, 0, 0), (1,0,0), metier='essuyeur')
ancre('accroche', (0, -80, 270), (0,0,1), sorte='lanterne')

# ============================ 13. cycles
def lames(phi):
    for lp, sy, sx in LAMES: tourner(lp, x=-.9*phi)
def store(o):
    """o = 1 : lamelles à plat (on voit à travers) ; o = 0 : store clos"""
    for i, p in enumerate(LAM):
        k = max(0., min(1., o*1.5-.5*(21-i)/21)); z = 134+4.15*i; placer(p, dz=(231-(21-i)*.2-z)*k, rx=80*(1-k))
    placer(TRG, dz=34*o-34)
def repos(t):
    phi = .25*onde(t, 1); tourner(CAB, x=phi, y=.08*onde(t, 2, .2)); lames(phi); store(1)
def marche(t):
    phi = 2.0*onde(t); tourner(CAB, x=phi, y=.35*onde(t, 1, .3)); lames(phi); store(1)
def ouvre(t):
    u = t*t*(3-2*t); store(u); tourner(CAB, x=.15*onde(t)*(1-t))
def froid(t):
    phi = .12*onde(t); tourner(CAB, x=phi, y=1.1); lames(phi); store(0)
cycle('repos', 2.8, repos)
cycle('marche', 1.4, marche, avance=1.0)
cycle('ouvre', 3.0, ouvre, boucle=False)
cycle('froid', 7.0, froid)

exporter(dict(titre='Berline de la Verrière', resume='Cabine pendue qui porte une dame-pendule sans la secouer.', fiche='docs/bestiaire/rouleurs/berline.md', metier='transport de dame-pendule'), taille=(150, 320, 270), tolerer=('Texte',))
