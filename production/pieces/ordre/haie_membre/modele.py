# La Haie, un membre du peloton de surveillance (BES-ORD-PELO). Posé six fois en ligne, en phase exacte.
# Parti : colonne noire droite de 1,95 m, tête en lame à fente ; volet-rempart de 1,9 x 1,1 m sur le flanc gauche (+X), gaffe de 2,2 m dressée à droite (-X) ;
# l'arbre cannelé traverse le bassin à 1,02 m et dépasse de chaque côté ; cuve de 14 kg et soupape dans le dos ; geste : le volet claque, la gaffe s'abaisse.
# HAIE_CHEF=1 ajoute la bobine des mandats et la lanterne à éclipses du chef de ligne (le jeu n'a qu'une pièce par nom : la version livrée est le rang).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, anim
from anim import _repos_monde
demarrer('haie_membre', 'creature', tol=.17)          # six dans le même cadre : budget de 38 000
_vis = vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    if tete != 'carree' or rondelle: return _vis(p, n, r*1.05, mat, tete, rondelle)
    r *= 1.05; tour('Vis', [(r*1.25, -r*.25), (r*1.1, r*1.2), (0, r*1.2)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4)
def tourillon(p, axe, r, L, mat, n=6, gr=True, vr=None):
    """articulation légère : tambour rainuré, deux chapeaux à quatre vis, graisseur"""
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0, -h), (r*.66, -h), (r, -h+r*.12), (r, -h*.4), (r*.86, -h*.3), (r*.86, h*.3), (r, h*.4), (r, h-r*.12), (r*.66, h), (0, h)], repere(p, ax), mat, 14 if r > 2.6 else 10)
    for q in (1, -1):
        F = repere(p+ax*q*h, ax*q); tour('Chapeau', [(r*.62, -.1), (r*.55, r*.1), (r*.24, r*.14), (0, r*.22)], F, 'acier', 8)
        for i in range(min(n, 4)): a = i*math.pi/2+.4; _vis(F@V3((r*.45*math.cos(a), r*.45*math.sin(a), .0)), ax*q, max(.22, r*.085), 'acier', 'carree', False) if r > 2.4 else None
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.9, d, max(.3, r*.12))
import meca; meca.vis = vis
_arr, _pl = arrondir, plaque
def arrondir(pts, b=.05, s=None, ferme=False): return pts if b < .5 else _arr(pts, b, s, ferme)          # petits chanfreins invisibles à six dans le cadre
def plaque(nom, contours, ep, Mx, mat, biseau=.05): return _pl(nom, contours, ep, Mx, mat, biseau if biseau >= .28 else 0.)
base.arrondir = meca.arrondir = arrondir; base.plaque = meca.plaque = plaque
_gr = meca.graisseur
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.2-r*.3), (r*.5, r*.6), (r*1.0, r*1.0), (r*1.0, r*2.2), (0, r*2.7)], repere(p, n), 'laiton', 8)
meca.graisseur = graisseur
def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
    """tête ronde à cinq pans : la pièce est posée six fois, chaque triangle compte"""
    a = np.arange(5)*2*math.pi/5; B = np.array([[q*r*math.cos(x), q*r*math.sin(x), z*r] for q, z in ((1.05, -.3), (.82, .42)) for x in a]+[[0, 0, .68*r]])
    F = [[i, (i+1) % 5, 5+(i+1) % 5, 5+i] for i in range(5)]+[[5+i, 5+(i+1) % 5, 10] for i in range(5)]; VV = []; FF = []
    for k, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); VV.append(B@Q.T+np.array(p)); FF += [[k*11+j for j in f] for f in F]
    if VV: return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
base.rivets = rivets
def texte(txt, Mx, h, mat='encre'):
    c = bpy.data.curves.new('Texte', 'FONT'); c.body = txt; c.size = h; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.resolution_u = 1; o = lies(bpy.data.objects.new('Texte', c), mat); o.matrix_world = Mx@Matrix.Translation((0, 0, .03)); return o
_flex = flexible
def flexible(pts, r=.38, mat='fer_noir'): return _flex(pts, r, mat, True, r*4.2)
CHEF = os.environ.get('HAIE_CHEF') == '1'
NOIR, OR, MAT, FER, TOLE, AC = 'peinture_noire', 'laiton', 'laiton_mat', 'fer_noir', 'tole', 'acier_poli'
TH0 = 68.                                   # ouverture du volet au repos de construction (degrés)
MARCHE = 4/3.; AV = 1.3
FA = lambda y: base3((0, y, 0), UX, -UY)    # plan de façade : x local = X, y local = Z
FLD = lambda x: base3((x, 0, 0), -UY, -UX)  # flanc droit : x local = -Y, y local = Z
FLG = lambda x: base3((x, 0, 0), UY, UX)    # flanc gauche : x local = +Y, y local = Z

TS = Matrix.Translation((0, 0, 174))@Matrix.Diagonal((1.2, 1.15, 1.28, 1))@Matrix.Translation((0, 0, -174))
# ---------------- pivots
T = pivot('tronc', (0, 0, 92))
ARB = pivot('arbre', (0, 0, 102), T)
CAM = pivot('came_de_marche', (-19.6, 0, 87.6), T)
TETE = pivot('tete', (0, 0, 171), T)
PH = pivot('paupiere_haute', (0, -12, 186), TETE); PL = pivot('paupiere_basse', (0, -12, 180.6), TETE)
H = {s: V3((s*9.5, 2, 86)) for s in (1, -1)}; K = {s: V3((s*10, -7, 47)) for s in (1, -1)}; A = {s: V3((s*10, 1, 9.5)) for s in (1, -1)}
CU, TI, PI = {}, {}, {}
for s in (1, -1):
    n = 'g' if s > 0 else 'd'; CU[s] = pivot('cuisse_'+n, H[s], T); TI[s] = pivot('tibia_'+n, K[s], CU[s]); PI[s] = pivot('pied_'+n, A[s], TI[s])
# volet : charnière verticale au flanc gauche
HG = V3((42, -24, 0))
VP = pivot('volet', (HG.x, HG.y, 100), T)
def VW(x, y, z): a = math.radians(TH0); return V3((HG.x+x*math.cos(a)-y*math.sin(a), HG.y+x*math.sin(a)+y*math.cos(a), z))   # repère du volet : -x vers le bord libre, -y face à la foule
def VM(x, y, z): a = math.radians(TH0); return base3(VW(x, y, z), (math.cos(a), math.sin(a), 0), (math.sin(a), -math.cos(a), 0))  # plan du volet : x, z montant ; normale vers la foule
RO = pivot('roulette_ressort', VW(-103, 0, 5.17), VP); ROU = pivot('roulette', VW(-103, 0, 5.17), RO, axe=(math.cos(math.radians(TH0)), math.sin(math.radians(TH0)), 0))
# gaffe
GP = V3((-31, -9, 162))
GA = pivot('gaffe', GP, T); GS = pivot('gaffe_coulisse', GP, GA); MN = pivot('manivelle', (GP.x, GP.y, 114), GS)
KN = V3((GP.x, GP.y-9.5, 117))                     # poignée de manivelle
S0, E0 = V3((-20, 3, 150)), V3((-37, 9, 127)); W0 = KN+V3((-3.6, 2.6, 0))
UA = pivot('epaule_d', S0, T); FB = pivot('coude_d', E0, UA); HA = pivot('poignet_d', W0, FB)
# bras court à peigne
P0, P1, P2 = V3((9, -14.6, 143)), V3((13, -17.6, 125)), V3((5.5, -16.4, 138))
BP = pivot('epaule_peigne', P0, T); BQ = pivot('coude_peigne', P1, BP); PG = pivot('peigne', P2, BQ)
SOU = pivot('levier_soupape', (-4.5, 26, 169), T)

# ================= tronc-fourreau
def arete(x, y, z0, z1, r, mat=NOIR): barre('Arete', (x, y, z0), (x, y, z1), r, mat, n=10)
with pris(T):
    # façade percée : fenêtre de la pompe, grille de voix
    fen = rectangle(19, 25, 3, 0, 111.5); voix = [rectangle(1.1, 8, .5, -9+i*2.3, 157) for i in range(4)]
    plaque('Facade', [rectangle(30, 84, 1.5, 0, 126), fen]+voix, .7, FA(-12.65), NOIR, .16)
    plaque('Dos', [rectangle(30, 84, 1.5, 0, 126)], .7, FA(12.65), NOIR, .16)
    for s, M_ in ((1, FLG(16.65)), (-1, FLD(-16.65))):
        plaque('Flanc', [rectangle(22, 84, 1.2, 0, 126), cercle(0, 102, 3.4)]+([rectangle(12, 16, 2, 0, 130)] if s > 0 else []), .7, M_, NOIR, .16)
        for y in (-11.4, 11.4): arete(s*15.6, y, 84.5, 167.5, 2.35)
    boite('Fond_noir', (0, -5.5, 111.5), (20.5, .5, 26.5), 'trou', .05)
    boite('Cuvelage', (0, 2, 126), (30, 19, 80), 'trou', .1)
    boite('Plafond', (0, 0, 168.4), (33.5, 25.8, 1.6), NOIR, .5); boite('Plancher', (0, 0, 84.2), (33.5, 25.8, 1.6), FER, .4)
    # basque du fourreau : tôle évasée sous les hanches, ouverte devant les genoux
    for s in (1, -1): plaque('Basque', [[(-11*s, 85), (11.5*s, 85), (13.5*s, 70), (6*s, 73), (-9*s, 78)][::s]], .5, base3((s*17.4, 0, 0), UY*s, UX*s), NOIR, .12); rivets_ligne((s*17.75, -9, 83), (s*17.75, 9, 83), UX*s, 3.4, .35, MAT)
    boite('Basque_dos', (0, 12.9, 79), (31, .6, 11), NOIR, .12)
    # cerclages de laiton rivetés
    for z, h in ((86.5, 2.2), (127.8, 1.6), (147, 1.6), (166.4, 2.4)):
        sec = [(-.5, -h/2), (.45, -h/2), (.65, 0), (.45, h/2), (-.5, h/2)]
        if z == 127.8:
            for s in (1, -1): balayage('Cercle', [V3((s*11, -13.1, z)), V3((s*16, -13.1, z)), V3((s*17.1, -11, z)), V3((s*17.1, 11, z)), V3((s*16, 13.1, z)), V3((s*6, 13.1, z))], sec if s > 0 else [(-c, q) for c, q in sec][::-1], MAT)
        else: balayage('Cercle', [V3(p) for p in ((15.4, -13.2, z), (17.2, -11.4, z), (17.2, 11.4, z), (15.4, 13.2, z), (-15.4, 13.2, z), (-17.2, 11.4, z), (-17.2, -11.4, z), (-15.4, -13.2, z))], sec, MAT, ferme=True)
        for x in ((-13, 13) if z == 127.8 else (-13, -6.5, 6.5, 13)): rivets((np.array([(x, -13.75, z)])), np.array([(0, -1, 0)]), .42, MAT)
        for s in (1, -1):
            for y in (-7, 7): rivets(np.array([(s*17.8, y, z)]), np.array([(s, 0, 0)]), .42, MAT)
    # cadre de la fenêtre et pompe à huile : 12 dents menant 30, perpétuel
    plaque('Cadre_fenetre', [rectangle(21.6, 27.6, 4, 0, 111.5), rectangle(18.4, 24.4, 3, 0, 111.5)], 1.1, FA(-13.4), OR, .3)
    for x, z in ((-9.9, 99), (9.9, 99), (-9.9, 124), (9.9, 124), (-10, 111.5), (10, 111.5)): vis((x, -14, z), -UY, .34, tete='fendue', rondelle=False)
    boite('Platine_pompe', (0, -7.4, 111.5), (19, .8, 25), 'fonte', .2)
train('Pompe', base3((-3.4, -9.4, 106), UX, -UY), [(.4, 12, 30, math.radians(52))], .55, mats=('laiton', 'laiton_mat'), ep=1.0)
with pris(T):
    tour('Corps_pompe', arrondir([(0, 0), (3.6, 0), (3.6, 2.4), (2.4, 3), (1, 3.2), (0, 3.2)], .2), repere((-4, -7.8, 118.5), -UY), MAT, 16); couronne_vis(repere((-4, -7.8, 118.5), -UY), 2.9, 5, .32, 2.5)
    conduite([(-4, -9, 121), (-6, -9.6, 123.5), (-9.6, -8, 124.5), (-10, -6, 124)], .55, 'cuivre')
    conduite([(-6.5, -9, 117.5), (-9.4, -10, 112), (-8.8, -9, 100), (-6, -7, 98)], .55, 'cuivre')
    for i in range(3): barre('Lisse_pompe', (-9.2, -13.2, 101+i*10.5), (9.2, -13.2, 101+i*10.5), .22, OR, n=6)
    # grille de voix : sommier et trois lèvres
    plaque('Cadre_voix', [rectangle(11, 11, 2, -5.55, 157), rectangle(9.6, 9.4, 1.4, -5.55, 157)], .6, FA(-13.25), MAT, .15)
    for x, z in ((-10.4, 162), (-.7, 162), (-10.4, 152), (-.7, 152)): vis((x, -13.6, z), -UY, .28, rondelle=False)
    # plaque de poitrine : la sienne aussi se lit au peigne
    Mp = FA(-13.2); plaque('Plaque_poitrine', [rectangle(11.5, 8, 1, 7.6, 157)], .5, Mp, MAT, .15)
    texte('2638', Mp@Matrix.Translation((7.6, 158.2, .27)), 3.2); texte('PROPRIÉTÉ DE LA FONDERIE', Mp@Matrix.Translation((7.6, 154.6, .27)), .72); texte('III', Mp@Matrix.Translation((7.6, 160.2, .27)), 1.1)
    for x in (2.9, 12.3): vis((x, -13.45, 160), -UY, .28, tete='fendue', rondelle=False)
    cadran(repere((-10.6, -12.95, 141), -UY), 3.4, 20, 16, 12, 20, animer=(.02, 1.1))
    conduite([(-10.6, -12.5, 137.4), (-10.6, -13.8, 134), (-13, -13.8, 131), (-13.4, -12, 128)], .4, 'cuivre')
    # tôle rapportée d'une autre main et couvre-joint
    plaque('Rapiece', [[(2.5, 133), (13.8, 131), (14.4, 141.5), (3.4, 142.6)]], .4, FA(-13.2), TOLE, .1)
    for a, b in (((3.3, 134), (13, 132.2)), ((4, 141.6), (13.5, 140.6))): rivets_ligne((a[0], -13.45, a[1]), (b[0], -13.45, b[1]), -UY, 2.4, .3, FER)
    for i in range(6): boite('Ouie', (-17.15, 0, 137+i*2.1), (.5, 14, 1.1), NOIR, .2)
    # flanc gauche : porte de visite à serrure carrée et graisseurs centralisés
    plaque('Porte_visite', [rectangle(11, 15, 2, 0, 130)], .4, FLG(17.15), TOLE, .1)
    for y, z in ((-4, 123.6), (4, 123.6), (-4, 136.4), (4, 136.4)): vis((17.4, y, z), UX, .32, rondelle=False)
    tour('Serrure', [(1.3, 0), (1.3, .6), (.5, .7), (.5, .2), (0, .2)], repere((17.3, 3, 130), UX), MAT, 8)
    for z in (113, 118): graisseur((17, -6, z), UX, .55)
    # goupille de rechange en pince, sous la porte de visite
    for y in (1.5, 6.5): boite('Pince_goupille', (17.3, y, 119), (1.0, 1.2, 2.2), MAT, .2)
    barre('Goupille_rechange', (17.8, .4, 119), (17.8, 7.6, 119), .4, OR, n=8); barre('Tete_rechange', (17.8, 7.4, 119), (17.8, 8.2, 119), .75, OR, n=8)
    # hanches : joues, traverse et moyeux
    boite('Sellette', (0, 2, 82), (12, 12, 5), 'fonte', .8)
    barre('Axe_hanches', (-14.5, 2, 86), (14.5, 2, 86), 1.5, 'acier', n=10)
    for s in (1, -1): boite('Palier_hanche', (s*3.5, 2, 84.6), (2.4, 6, 5), FER, .5)

with pris(T):
    for s in (1, -1):
        for y in (-13.15, 13.15): rivets_ligne((s*13.2, y, 90), (s*13.2, y, 164), UY if y > 0 else -UY, 9, .5, MAT)
    for y in (-11.8, 0, 11.8): tuyau('Jonc_mantelet', [V3((x, y, 168.6+3.6*math.sqrt(max(0, 1-(x/17.2)**2)))) for x in np.linspace(-17, 17, 9)], .55, OR, lisse=False, n=6)
    plaque('Mantelet', [[(x, 168.6+3.3*math.sqrt(max(0, 1-(x/17.4)**2))) for x in np.linspace(-17.4, 17.4, 13)]+[(17.4, 167), (-17.4, 167)]][:1], 23.5, FA(0), NOIR, .28)

# ================= arbre de pas : cannelures, goupille, doubles cardans, soufflets
def cardan(x, s, mat=OR):
    for dx, ax in ((-2.1, UY), (2.1, UZ)):
        c = V3((x+dx*.25, 0, 102))
        for q in (1, -1): plaque('Fourche', [capsule(3.9, 2.1, 1.25)], 1.0, base3(V3((x+s*dx*1.5, 0, 102))+ax*q*2.0, UX*(-s*dx/abs(dx)), ax*q), FER, .2)
    for ax in (UY, UZ): barre('Croisillon', V3((x, 0, 102))-ax*3.1, V3((x, 0, 102))+ax*3.1, .85, 'bronze', n=8)
    boite('Coeur', (x, 0, 102), (2.1, 2.1, 2.1), 'bronze', .5)
with pris(ARB):
    barre('Arbre_traversant', (-27, 0, 102), (27, 0, 102), 1.2, AC, n=10)
    for s in (1, -1):
        for xa, xb in ((21.5, 26.5), (33, 38), (44.5, 52)):
            barre('Manchon', (s*xa, 0, 102), (s*xb, 0, 102), 1.75, 'acier', n=10)
        for i in range(6): a = i*math.pi/3; q = V3((0, math.cos(a), math.sin(a))); barre('Cannelure', V3((s*46, 0, 102))+q*1.7, V3((s*58, 0, 102))+q*1.7, .48, AC, n=4)
        barre('Coulisse', (s*50, 0, 102), (s*60, 0, 102), 1.35, AC, n=10)
        tour('Demi_accouplement', arrondir([(0, -1.2), (2.9, -1.2), (2.9, .2), (2.1, 1.2), (0, 1.2)], .25), repere((s*58.8, 0, 102), UX*s), FER, 12); couronne_vis(repere((s*58.8, 0, 102), UX*s), 2.0, 4, .36, 1.15)
        cardan(s*29.6, s); cardan(s*41.2, s)
    # goupille de laiton à l'entrée du bassin, et un tronçon oublié collé dans la graisse
    barre('Goupille', (23.6, 0, 99.4), (23.6, 0, 104.8), .4, OR, n=8); barre('Tete_goupille', (23.6, 0, 104.6), (23.6, 0, 105.2), .75, OR, n=8)
    barre('Bout_oublie', (-22.6, -1.2, 103.3), (-22.6, -2.8, 104.2), .28, OR, n=6)
with pris(T):
    for s in (1, -1):
        tour('Palier_arbre', arrondir([(1.5, 0), (4.6, 0), (4.6, 1.0), (3, 1.4), (2.6, 2.6), (1.5, 2.6)], .2), repere((s*16.8, 0, 102), UX*s), 'fonte', 16); couronne_vis(repere((s*16.8, 0, 102), UX*s), 3.8, 6, .36, 1.05)
        # soufflet de toile goudronnée, deux colliers
        x0 = 24.5 if s > 0 else 24.; pr = [(1.9, 0)]+[(r, .7+i*1.0) for i, r in enumerate((4.3, 5.2, 3.9, 5.4, 4.0, 5.2, 3.9, 4.8, 3.6))]+[(1.9, 10.2)]
        tour('Soufflet', pr, repere((s*x0, 0, 102), UX*s), 'toile', 14)
        for dx, r in ((.55, 4.2), (9.2, 3.6)): tour('Collier_soufflet', [(r, -.45), (r+.55, -.45), (r+.55, .45), (r, .45)], repere((s*(x0+dx), 0, 102), UX*s), MAT, 14); vis((s*(x0+dx), 0, 102+r+.5), UZ, .34, rondelle=False)
    # flanc droit : pignon d'arbre et came de marche, à l'air sous leurs arceaux
    boite('Platine_came', (-17.2, 0, 94.8), (.8, 13, 23), 'fonte', .3)
    for y, z in ((-5.4, 84.6), (5.4, 84.6), (-5.4, 105), (5.4, 105)): vis((-17.6, y, z), -UX, .5)
    barre('Arbre_came', (-17, 0, 87.6), (-22, 0, 87.6), 1.1, AC)
    barre('Arbre_manivelle', (-17.2, 0, 87.6), (21.5, 0, 87.6), .75, AC, n=6)
    for y in (-10, 10): tuyau('Arceau', [V3(p) for p in ((-17, y*.6, 111), (-21.2, y, 109), (-22, y, 95), (-21.2, y, 81), (-17, y*.6, 79))], .6, FER, n=6)
Mg = base3((-19.6, 0, 102), UY, -UX)
with pris(ARB): roue('Pignon_arbre', .8, 18, 1.4, Mg, OR, trou=1.2, bras=5, moyeu=2.4)
_q = Mg.inverted()@V3((-19.6, 0, 87.6)); Mc, ph = engrener(Mg, .8, 18, 18, math.atan2(_q.y, _q.x))
with pris(CAM):
    roue('Roue_came', .8, 18, 1.4, Mc@Matrix.Rotation(ph, 4, 'Z'), OR, trou=1.0, bras=4, moyeu=2.2)
    plaque('Came', [[((2.4+1.3*max(0, math.cos(a-.6))**3)*math.cos(a), (2.4+1.3*max(0, math.cos(a-.6))**3)*math.sin(a)) for a in np.linspace(0, 2*math.pi, 20, endpoint=False)]], 1.0, base3((-21.0, 0, 87.6), UY, -UX), AC, .12)
# manivelles opposées : chacune pousse le levier de sa hanche (tringle à coulisse)
for sg in (1, -1):
    xm = sg*(22.6); pm = V3((xm, -sg*4.6, 87.6)); lv = V3((xm, 2, 70))
    with pris(CAM):
        plaque('Bras_maneton', [capsule(4.6, 2.0, 1.4)], .8, base3((sg*21.6, 0, 87.6), UY*(-sg), UX*sg), MAT, .2)
        barre('Maneton', (sg*21.2, -sg*4.6, 87.6), (sg*24.2, -sg*4.6, 87.6), .75, AC, n=8)
    with pris(CU[sg]):
        barre('Arbre_levier', (sg*13.5, 2, 86), (sg*23.6, 2, 86), 1.25, AC, n=8)
        plaque('Levier_hanche', [capsule(16, 3.0, 2.0), cercle(16, 0, .8)], 1.0, base3((sg*21.6, 2, 86), -UZ, UX*sg), OR, .25)
        barre('Axe_levier', (sg*21, 2, 70), (sg*24.2, 2, 70), .75, AC, n=8)
    verin(pm+UX*sg*.9, lv+UX*sg*.9, 2.7, 1.3, .5, MAT, prises=False, pivots=(CAM, CU[sg]))

# ================= jambes : deux colonnes
for s in (1, -1):
    with pris(CU[s]):
        tourillon(H[s], UX, 3.8, 10.4, MAT if s > 0 else TOLE, 6)
        d = K[s]-H[s]; F = repere(H[s], d); L = d.length
        tour('Fourreau_cuisse', arrondir([(0, 2.4), (3.6, 2.4), (5.0, 6), (4.6, 14), (3.7, L-5), (0, L-5)], .5), F, NOIR if s > 0 else TOLE, 14)
        for z, r in ((7, 5.0), (L-8, 4.4)): tour('Bague_cuisse', [(r-1.0, -1.0), (r+.3, -1.0), (r+.45, 0), (r+.3, 1.0), (r-1.0, 1.0)], F@Matrix.Translation((0, 0, z)), OR, 14)
        for q in (4.7, -4.7): longeron(H[s], K[s], UX, 3.5, 2.8, .9, q, FER, 3)
    with pris(TI[s]):
        tourillon(K[s], UX, 3.6, 11.4, OR, 6)
        d = (A[s]-K[s]); F = repere(K[s], d); L = d.length
        tour('Fourreau_jambe', arrondir([(0, 2.6), (3.2, 2.6), (4.3, 4), (3.9, 12), (5.2, L-9), (5.9, L-5.4), (5.4, L-4.4), (0, L-4.4)], .4), F, NOIR, 16)
        for z, r in ((8, 4.2), (L-8, 5.5), (L-5.2, 6.1)): tour('Bague_jambe', [(r-1.0, -.7), (r+.35, -.7), (r+.45, 0), (r+.35, .7), (r-1.0, .7)], F@Matrix.Translation((0, 0, z)), MAT, 16)
        for z in (8, L-5.2): vis(F@V3((0, -4.6 if z < 20 else -6.45, z)), -UY, .42)
        barre('Col_cheville', F@V3((0, 0, L-5)), A[s], 2.0, 'acier', n=10)
        boite('Genouillere', K[s]+V3((0, -3.6, -1)), (8, 1.6, 8.4), TOLE if s > 0 else MAT, .6)
        for z in (-3.4, 1.4): vis(K[s]+V3((0, -4.38, z)), -UY, .38, rondelle=False)
    with pris(PI[s]):
        a = A[s]; tourillon(a, UX, 2.6, 7.6, MAT, 5, False)
        for q in (3.0, -3.0): plaque('Chape_pied', [[(-5.6, 2.6), (5.6, 2.6), (2.8, 9.8), (0, 11.8), (-2.8, 9.8)]], .9, base3((a.x+q, a.y, 0), UY, UX), FER, .2)
        boite('Semelle', (a.x, a.y-2.6, 2.1), (11.6, 22, 3.0), 'fonte', 1.0); boite('Patin', (a.x, a.y-2.8, .45), (12, 22.8, .9), FER, .25)
        plaque('Bout_pied', [[(-5.4, 0), (5.4, 0), (4, 4.6), (-4, 4.6)]], .9, base3((a.x, a.y-12.4, 2.7), UX, (0, -1, .55)), MAT, .2)
        for q in (-4.4, 4.4):
            for y in (-9, -1, 6.4): vis((a.x+q, a.y+y, 3.6), UZ, .55, 'acier', rondelle=False)
    # vérin de cuisse (tronc vers cuisse) et vérin de jambe (cuisse vers tibia)
    p = V3((s*12.6, 9.5, 89)); q = H[s].lerp(K[s], .7)+V3((s*.6, 5.4, 0))
    with pris(T): tourillon(p, UX, 1.3, 3.0, FER, 4, False); boite('Chape_verin', p+V3((0, -2, .5)), (2.6, 4, 2.2), FER, .4)
    verin(p, q, 4.0, 1.7, .42, MAT, prises=False, pivots=(T, CU[s]))
    with pris(CU[s]): barre('Axe_verin', H[s].lerp(K[s], .7)+V3((-s*3.2, 0, 0)), q+V3((0, .2, 0)), .7, 'acier', n=8)
    b0 = H[s].lerp(K[s], .3)+V3((0, 6.0, 0)); b1 = K[s].lerp(A[s], .34)+V3((0, 5.0, 0))
    with pris(CU[s]): barre('Patte_haute', H[s].lerp(K[s], .3), b0, .8, FER, n=8)
    with pris(TI[s]): barre('Patte_basse', K[s].lerp(A[s], .34), b1, .9, FER, n=8)
    verin(b0, b1, 3.4, 1.4, .45, FER, prises=False, pivots=(CU[s], TI[s]))
    with pris(T): flexible([(s*7, 11, 95), (s*12, 15, 89), (s*13.6, 9, 81), (s*12.4, 6.6, 84)], .65, FER)

# ================= tête : lame étroite à fente
with pris(T):
    tour('Cou', arrondir([(7, 168.6-168.6), (7, 1), (5.4, 1.4), (5.4, 5.2)], .25), repere((0, 0, 168.6), UZ), MAT, 20); couronne_vis(repere((0, 0, 169.6), UZ), 6.2, 8, .34, 0)
    # hausse-col : deux tôles relevées qui gardent le cou
    for s in (1, -1):
        plaque('Hausse_col', [[(x*s, z) for x, z in ((-11.5, 168), (11, 168), (10.6, 178), (4, 175), (-9, 171))][::s]], .8, base3((s*11.6, 0, 0), UY*s, UX*s), NOIR, .2)
        tuyau('Jonc_col', [V3((s*12.1, y, z)) for y, z in ((-9, 171.2), (4, 175.2), (10.6, 178.2))], .45, OR, lisse=False, n=6)
with pris(TETE):
    prof = [(-10.5, 173), (7, 173), (10.5, 178), (10.8, 186), (8, 192), (1, 194.6), (-9, 193), (-12.6, 189.2), (-10.6, 187.8), (-10.6, 179)]
    for s in (1, -1):
        plaque('Joue_tete', [arrondir(prof, .8, ferme=True), cercle(2.5, 182.5, 3.6)], 1.2, base3((s*6.2, 0, 0), UY, UX), NOIR, .35)
        # oreille : tambour de rotation et câbles
        F = repere((s*6.6, 2.5, 182.5), UX*s); tour('Tambour_tete', arrondir([(0, 0), (4.3, 0), (4.3, .9), (3, 1.3), (2.8, 2.1), (0, 2.3)], .2), F, MAT if s > 0 else OR, 18); couronne_vis(F, 3.6, 6, .34, .9)
        tuyau('Cable_tete', [V3((s*7, 5.4, 180)), V3((s*7.6, 7.8, 175.5)), V3((s*6.2, 8.4, 170))], .3, FER, n=5)
    boite('Occiput', (0, 8.4, 182.5), (11.6, 2.6, 14), NOIR, .9); boite('Menton', (0, -9, 175.4), (11.4, 2.8, 5), NOIR, .7); boite('Front', (0, -9.6, 190), (11.4, 2.8, 5), NOIR, .7)
    boite('Calotte', (0, -1.5, 191.8), (11.4, 15, 2.6), NOIR, 1.0); boite('Base_tete', (0, -1, 174), (11.6, 17, 2), FER, .5)
    boite('Arrete_nez', (0, -10.6, 176.2), (1.4, 1.4, 6), MAT, .35)
    # crête : lame de laiton rivetée
    plaque('Crete', [[(-11.8, 189.5), (-8, 193.2), (1, 195), (8.6, 192), (10.8, 186), (8.6, 190.4), (1, 193), (-8, 191.4)]], 1.2, base3((0, 0, 0), UY, UX), OR, .3)
    # fente : fond noir, lentille unique, lueur
    boite('Chambre_oeil', (0, -6.6, 183.4), (11.6, 1, 11), 'trou', .05)
    Fo = repere((1.4, -7.1, 183.4), -UY); tour('Collet_oeil', arrondir([(1.7, 0), (2.6, 0), (2.6, 1.8), (2.1, 2.2), (1.7, 2), (1.7, 0)], .15), Fo, OR, 16); tour('Lentille', [(2.25, 1.9)]+[(1.95*math.sin(t), 1.9+.7*math.cos(t)) for t in np.linspace(1.57, 0, 5)], Fo, 'verre_ambre', 14); tour('Lueur_oeil', [(1.78, .5), (0, .5)], Fo, 'lampe', 12)
    for x in (-3.6, -2.4): barre('Fil_reticule', (x, -9.8, 179), (x, -9.8, 188), .16, AC, n=4)
    plaque('Cadre_fente', [rectangle(13.6, 10, 1.2, 0, 183.4), rectangle(11, 2.8, .8, 0, 183.4)], 1.0, FA(-11.2), FER, .28)
    plaque('Jonc_fente', [rectangle(11.9, 3.7, 1.2, 0, 183.4), rectangle(10.9, 2.7, .75, 0, 183.4)], .45, FA(-11.85), OR, 0.)
    plaque('Visiere', [[(7.4, 0), (-7.4, 0), (-5.6, -4.6), (0, -5.8), (5.6, -4.6)]], .7, base3((0, -10.9, 186.6), UX, (0, -.42, 1)), NOIR, .28)
    barre('Levre_visiere', (-5.4, -15.0, 184.9), (5.4, -15.0, 184.9), .32, OR, n=6); barre('Arete_visiere', (0, -16.0, 184.4), (0, -11.2, 186.9), .3, OR, n=6)
    for x in (-3.4, -1.7, 1.7, 3.4): barre('Ouie_menton', (x, -10.55, 173.6), (x, -10.55, 178.4), .34, 'trou', n=4)
    for x in (-5.9, 5.9):
        for z in (179.8, 187): vis((x, -11.75, z), -UY, .34, tete='fendue', rondelle=False)
    lampe(tuple(TS@V3((1.4, -13.5, 182.6))), 7., (1., .66, .24), 1.8, (0, -1, -.15), 70, parent=TETE, groupe='signal')
    ancre('regard', tuple(TS@V3((1.4, -11.5, 183.4))), -UY, parent=TETE)
    plaque('Plaque_tete', [rectangle(7, 3.2, .4, 0, 175.6)], .3, FA(-10.55), MAT, .08); texte('III', FA(-10.72)@Matrix.Translation((0, 175.6, 0)), 2.0)
for p, z, sg in ((PH, 186.4, 1), (PL, 180.4, -1)):
    with pris(p):
        boite('Paupiere', (0, -10.35, z+sg*.3), (11.6, .5, 2.6), OR if sg > 0 else MAT, .15); barre('Levre_paupiere', (-5.2, -10.7, z-sg*.9), (5.2, -10.7, z-sg*.9), .3, AC, n=6)

bpy.context.view_layer.update()
for o in list(TETE.children_recursive):
    if o.type == 'MESH': o.data.transform(o.matrix_world.inverted()@TS@o.matrix_world)
    elif o.type in ('CURVE', 'FONT'): o.matrix_world = TS@o.matrix_world       # tôle découpée : une courbe 2D ne se déforme pas dans son épaisseur

# ================= volet-rempart : 190 x 110 cm
with pris(VP):
    n0 = VM(0, 0, 0).to_3x3()@UZ
    # tôle : créneau en haut pour la fente, jour de crochet
    cont = [(-36, 9), (-2, 46), (-2, 190), (-30, 190), (-31.5, 172), (-52.5, 172), (-54, 190), (-112, 190), (-112, 9)]
    plaque('Volet', [cont[::-1]], .7, VM(0, 0, 0), TOLE, .12)
    def L(a, b, y=-.75, ep=1.0, larg=3.6, mat=FER):
        a, b = V3((a[0], 0, a[1])), V3((b[0], 0, b[1])); d = b-a; m = (a+b)/2
        M_ = base3(VW(m.x, y, m.z), VW(b.x, y, b.z)-VW(a.x, y, a.z), n0); boite('Corniere', (0, 0, 0), (d.length+larg*.5, larg, ep), mat, .25, M_)
    bords = [((-2, 46), (-2, 188.4)), ((-36.5, 10.8), (-2.6, 47)), ((-2, 188.4), (-30, 188.4)), ((-31.5, 172), (-52.5, 172)), ((-54, 188.4), (-112, 188.4)), ((-112, 188.4), (-112, 10.8)), ((-112, 10.8), (-36.5, 10.8))]
    for a, b in bords:
        L(a, b); L(a, b, .75)
        d = V3((b[0]-a[0], 0, b[1]-a[1])); k = max(2, int(d.length/10.5))
        for i in range(k+1):
            t = (i+.0)/k; rivets(np.array([VW(a[0]+d.x*t, -1.25, a[1]+d.z*t)]), np.array([n0]), .52, MAT if i % 5 else OR)
    for s in (-1, 1):   # montants du créneau et jonc poli
        xa = -30 if s < 0 else -54; xb = -31.5 if s < 0 else -52.5
        L((xa, 188.4), (xb, 172), -.9, 1.1, 3.0); L((xa, 188.4), (xb, 172), .75, .8, 3.0)
    tuyau('Jonc_creneau', [VW(x, -1.6, z) for x, z in ((-29.8, 190), (-31.4, 172.6), (-52.6, 172.6), (-54.2, 190))], .7, OR, lisse=False, n=6)
    # bas : tôle de pied renforcée et peinte, pas d'un coup sur deux
    plaque('Tole_pied', [[(-109, 13), (-37.5, 13), (-13.5, 39), (-109, 39)]], .5, VM(0, -.55, 0), NOIR, .12)
    for x in np.arange(-105, -16, 12.0):
        for z in ((37, 15) if x < -40 else (37,)): rivets(np.array([VW(x, -.9, z)]), np.array([n0]), .5, FER)
    # bandes obliques rouges : peinture refaite au pochoir
    for i in range(4):
        x = -100+i*16; plaque('Bande', [[(x, 15), (x+7, 15), (x+17, 37), (x+10, 37)]], .12, VM(0, -.87, 0), 'peinture_rouge' if i != 3 else 'tole_rouillee', .02)
    # affiche émaillée vissée
    plaque('Affiche', [rectangle(74, 38, 1.5, -57, 138)], .6, VM(0, -.6, 0), 'email_bleu', .15)
    plaque('Cadre_affiche', [rectangle(76.4, 40.4, 2.2, -57, 138), rectangle(72.6, 36.6, 1.2, -57, 138)], .7, VM(0, -1.05, 0), MAT, .2)
    for x in (-94.2, -57, -19.8):
        for z in (118.8, 157.2): vis(VW(x, -1.38, z), n0, .55, tete='fendue', rondelle=False)
    # rayures à hauteur de mains, l'acier à nu
    rg = np.random.default_rng(3)
    for i in range(22):
        x = rg.uniform(-108, -20) if i % 3 else rg.uniform(-110, -88); z = rg.uniform(92, 114); l = rg.uniform(4, 15); dz = rg.uniform(-2.5, 3.5)
        maillage('Rayure', [VW(x, -.33, z-.12), VW(x+l, -.33, z+dz-.02), VW(x+l, -.39, z+dz+.02), VW(x, -.39, z+.12)], [(0, 1, 2, 3)], AC if i % 4 else 'acier')
    plaque('Piece_volet', [[(-104, 46), (-86, 44), (-85, 60), (-103, 62)]], .5, VM(0, -.6, 0), 'tole_rouillee', .1)
    for x, z in ((-101.5, 48.5), (-88, 47), (-101, 59), (-87.5, 57.5)): vis(VW(x, -.8, z), n0, .45, rondelle=False)
    # plaque d'atelier rivetée, matricule
    plaque('Plaque_volet', [rectangle(20, 8.4, .8, -85, 70)], .4, VM(0, -.5, 0), MAT, .1)
    texte('HAIE  III', VM(0, -.68, 0)@Matrix.Translation((-85, 71.4, 0)), 3.0); texte('PROPRIÉTÉ DE LA FONDERIE', VM(0, -.68, 0)@Matrix.Translation((-85, 67.7, 0)), 1.25)
    for x in (-93.6, -76.4): vis(VW(x, -.7, 70), n0, .45, rondelle=False)
    # numéro de file peint au pochoir, plus haut que la main
    Mch = VM(0, -.4, 0); texte('III', Mch@Matrix.Translation((-62, 72, 0)), 34, 'email_blanc'); texte('2638', Mch@Matrix.Translation((-62, 49, 0)), 9, 'email_blanc')
    # revers : deux traverses, une diagonale, poignée, verrou
    for z in (55, 150): L((-111, z), (-3, z), 1.1, 1.2, 5.0)
    L((-110, 57), (-20, 148), 1.0, .8, 3.6)
    for x in np.arange(-104, -5, 14.0): rivets(np.array([VW(x, 1.8, 55), VW(x, 1.8, 150)]), np.array([-n0, -n0]), .55, FER)
    tuyau('Poignee_volet', [VW(x, y, z) for x, y, z in ((-92, .5, 96), (-92, 3.2, 98), (-92, 3.2, 114), (-92, .5, 116))], .9, AC, n=8)
    # crochets de jonction au bord libre, gâches au bord charnière
    for z in (72, 158):
        boite('Embase_crochet', (0, 0, 0), (6, 9, 3), FER, .5, VM(-110, -.2, z))
        tuyau('Crochet', [VW(x, y, q) for x, y, q in ((-110, -1.4, z), (-116, -1.4, z), (-118.4, -1.4, z-1.4), (-118.4, -1.4, z-4.6), (-116.4, -1.4, z-5.6))], 1.05, 'acier', lisse=False, n=8)
        for q in (z-3, z+3): vis(VW(-108.6, -1.7, q), n0, .5)
        boite('Embase_gache', (0, 0, 0), (5, 9, 3), FER, .5, VM(-5.5, -.2, z-4)); tour('Gache', [(2.2, -.6), (2.2, .6), (1.3, .6), (1.3, -.6), (2.2, -.6)], repere(VW(-5.5, -3.4, z-4), UZ), AC, 12)
    # gonds : deux nœuds mobiles et leurs pattes
    for z in (90, 160):
        tour('Noeud_volet', arrondir([(0, -4.6), (2.4, -4.6), (2.4, 4.6), (0, 4.6)], .3), repere(VW(0, 0, z), UZ), MAT, 12)
        plaque('Patte_gond', [[(-.5, z-3.6), (-12, z-2.4), (-12, z+2.4), (-.5, z+3.6)]], 1.2, VM(0, -.8, 0), FER, .25)
        for x in (-9.5, -4.5): vis(VW(x, -1.5, z), n0, .55)
    # corne du vérin
    for q in (146, 150.4): plaque('Corne', [capsule(16.8, 2.6, 1.8)], .9, base3(VW(-4, .4, q), VW(-16, 5, q)-VW(-4, .4, q), UZ), FER, .2)
    barre('Axe_corne', VW(-16, 5, 144.5), VW(-16, 5, 152), 1.0, AC, n=8)
with pris(VP):
    boite('Palier_marteau', (0, 0, 0), (5, 5, 2.6), FER, .5, VM(-20, 1.2, 124))
    for q in (-1.6, 1.6): vis(VW(-20+q, 2.5, 122.6), -n0, .5)
    boite('Tas_marteau', (0, 0, 0), (6, 3.4, 3.4), AC, .5, VM(-34, 2.0, 116.6))
    tuyau('Cable_marteau', [VW(x, y, z) for x, y, z in ((0, 0, 134), (-9, 2.0, 135), (-17, 2.4, 131), (-19.4, 2.6, 126))], .45, FER, n=5)
    for x, z in ((-9, 135), ): boite('Bride_cable', (0, 0, 0), (1.6, 2.2, 2.6), MAT, .2, VM(x, 1.2, z))
# train de verrouillage : quand le volet pivote, trois roues de laiton (module 0,8) poussent la tringle des crochets
NV = tuple(VM(0, 0, 0).to_3x3()@UZ); EC = [(-11.5, 70), (-27.5, 70), (-27.5, 86)]
with pris(VP):
    plaque('Platine_train', [[(-44, 62), (-36, 56), (-6, 60), (-4, 80), (-18, 82), (-19, 95), (-36, 95), (-44, 76)]], .6, VM(0, -.55, 0), FER, .2)
    for x, z in ((-41, 62), (-7, 62.5), (-7, 78), (-34.5, 93), (-20.5, 93), (-41.5, 76)): vis(VW(x, -.82, z), n0, .5, rondelle=False)
    for x, z in EC: barre('Axe_train', VW(x, -.6, z), VW(x, -3.0, z), 1.0, AC, n=8)
EA, EB, EC_ = (pivot('roue_verrou_%d' % i, VW(x, -1.7, z), VP, axe=NV) for i, (x, z) in enumerate(EC))
Ma = VM(EC[0][0], -1.7, EC[0][1])
Mb, phb = engrener(Ma, .8, 14, 26, math.pi)
Mc3, phc = engrener(Mb, .8, 26, 14, math.pi/2, phb)
for piv, M_, z, nom, mat in ((EA, Ma, 14, 'Pignon_gond', MAT), (EB, Mb@Matrix.Rotation(phb, 4, 'Z'), 26, 'Roue_renvoi', OR), (EC_, Mc3@Matrix.Rotation(phc, 4, 'Z'), 14, 'Pignon_tringle', MAT)):
    with pris(piv):
        roue(nom, .8, z, 1.2, M_, mat, trou=.9, bras=5 if z > 20 else 0, moyeu=2.4)
        c = M_.translation; tour('Chapeau_train', [(2.0, .4), (1.8, 1.4), (.8, 1.8), (0, 1.8)], repere(c, NV), OR if mat != OR else AC, 10)
with pris(EC_): barre('Maneton_verrou', VW(-27.5, -1.7, 91), VW(-27.5, -4.0, 91), .7, AC, n=8)
TRG = pivot('tringle_verrou', VW(-60, -3.2, 91), VP)
with pris(TRG):
    plaque('Coulisse_tringle', [rectangle(4.2, 10, 1.6, -27.5, 89.5), rectangle(1.8, 6.6, .8, -27.5, 89.5)], .8, VM(0, -3.3, 0), AC, .15)
    barre('Tringle_verrou', VW(-29, -3.3, 92), VW(-106.5, -3.3, 92), .85, AC, n=8)
    boite('Chape_tringle', (0, 0, 0), (4, 2.4, 4), MAT, .4, VM(-106.5, -3.0, 92))
with pris(VP):
    barre('Tige_crochets', VW(-107, -2.2, 72), VW(-107, -2.2, 158), .8, AC, n=8)
    for z in (72, 158): barre('Renvoi_crochet', VW(-107, -2.2, z), VW(-112, -1.4, z), .8, AC, n=8)
    for x, z in ((-107, 80), (-107, 112), (-107, 146), (-50, 92), (-90, 92)):
        yv = -2.2 if x == -107 else -3.3
        boite('Guide_tringle', (0, 0, 0), (3, -yv+.6, 2.6), MAT, .3, VM(x, yv/2, z))
MAR = pivot('marteau', VW(-20, 3.0, 124), VP, axe=tuple(VM(0, 0, 0).to_3x3()@UZ))
with pris(MAR):
    barre('Axe_marteau', VW(-20, 1.0, 124), VW(-20, 4.4, 124), 1.0, 'bronze', n=8)
    barre('Manche_marteau', VW(-20, 3.2, 124), VW(-33, 3.0, 122.6), .7, AC, n=8)
    barre('Tete_marteau', VW(-34, 3.0, 125.4), VW(-34, 3.0, 120.6), 2.1, 'acier', n=10)
with pris(T):
    flexible([(16.5, 6, 141), (28, 0, 145), (39, -18, 140), (HG.x, HG.y, 134)], .45, FER)
panneau('cons_controle', tuple(VW(-57, -1.35, 138)), tuple(VM(0, 0, 0).to_3x3()@UZ), 70, parent=VP)
# roulette sur sa fourche à ressort
with pris(RO):
    for x in (-106.6, -99.4):
        plaque('Fourche_roulette', [capsule(11, 2.4, 3.0)], 1.0, base3(VW(x, 0, 5.17), UZ, VM(0, 0, 0).to_3x3()@UX), FER, .25)
    boite('Tete_roulette', (0, 0, 0), (9.6, 3.6, 3), FER, .6, VM(-103, 0, 16))
    ressort(VW(-103, 1.4, 16.5), VW(-103, 1.4, 27), 1.9, .42, 6, 'acier'); barre('Tige_roulette', VW(-103, 1.4, 16), VW(-103, 1.4, 30), .8, AC, n=8)
with pris(VP):
    boite('Butee_ressort', (0, 0, 0), (7, 4, 3), FER, .6, VM(-103, 1.4, 28.6))
with pris(ROU):
    Mr = base3(VW(-103, 0, 5.17), VW(-103, 1, 5.17)-VW(-103, 0, 5.17), VM(0, 0, 0).to_3x3()@UX)
    tour('Galet', arrondir([(.9, -2.4), (4.6, -2.4), (5.17, -1.6), (5.17, 1.6), (4.6, 2.4), (.9, 2.4)], .35), Mr, 'fonte', 18)
    for s in (1, -1): couronne_vis(Mr if s > 0 else Mr@Matrix.Rotation(math.pi, 4, 'X'), 2.9, 3, .5, 2.4)
    barre('Axe_galet', VW(-108, 0, 5.17), VW(-98, 0, 5.17), .9, AC, n=8)
# gonds fixes : potences sur le flanc gauche du tronc
with pris(T):
    for z in (90, 160):
        for dz, y in ((-6.6, -7), (6.6, -7)):
            tour('Noeud_fixe', arrondir([(0, -1.9), (2.6, -1.9), (2.6, 1.9), (0, 1.9)], .3), repere((HG.x, HG.y, z+dz), UZ), FER, 12)
            a = V3((17, y, z+dz)); b = V3((HG.x, HG.y, z+dz)); plaque('Potence', [capsule((b-a).length, 2.6, 2.0)], 1.8, base3(a, b-a, UZ), FER, .35)
            vis(b+UZ*(2 if dz > 0 else -2), UZ*(1 if dz > 0 else -1), .7)
        barre('Axe_gond', (HG.x, HG.y, z-9), (HG.x, HG.y, z+9), 1.1, AC, n=10)
        boite('Semelle_gond', (17.3, -7, z), (1.2, 7, 17), 'fonte', .3)
        for q in (z-4, z+4): vis((18, -9.4, q), UX, .55); vis((18, -4.6, q), UX, .55)
    for z, z2 in ((90, 112), (160, 136)): a = V3((17, -9, z2)); b = V3((36, -20.6, z)); barre('Contrefiche', a, b, 1.0, FER, n=6); vis(a+V3((.6, 0, 0)), UX, .55)
    boite('Chape_volet', (19.6, 6, 148.2), (6, 5, 2.4), FER, .5); barre('Axe_chape', (21.5, 6, 144), (21.5, 6, 152), .9, AC, n=8)
verin((21.5, 6, 148.2), VW(-16, 5, 148.2), 5.0, 2.1, .48, MAT, pivots=(T, VP))
with pris(T): flexible([(14, 12.8, 134), (21, 14, 138), (23, 9, 145), (22, 7.4, 150)], .7, FER)

# ================= gaffe à volant : 220 cm
with pris(GS):
    x, y = GP.x, GP.y
    barre('Hampe', (x, y, 46), (x, y, 259), 2.15, 'acier', n=10)
    tour('Talon', arrondir([(0, -3), (1.6, -3), (2.7, -1.6), (2.7, 1.8), (1.6, 2.6)], .3), repere((x, y, 47), UZ), FER, 12)
    for z in (60, 92, 141, 190, 228): tour('Virole', arrondir([(1.7, -1.4), (2.45, -1.2), (2.45, 1.2), (1.7, 1.4)], .2), repere((x, y, z), UZ), MAT, 12); vis((x, y-2.4, z), -UY, .38, rondelle=False)
    for z in np.arange(96, 108, 1.7): tour('Grip', [(1.75, -.55), (2.2, -.4), (2.2, .4), (1.75, .55)], repere((x, y, float(z)), UZ), FER, 10)
    tour('Palier_manivelle', arrondir([(1.7, -3.2), (3.2, -2.8), (3.2, 2.2), (2.2, 3)], .3), repere((x, y, 110), UZ), 'fonte', 14); graisseur((x-3.1, y, 110), -UX, .55)
    tour('Tete_hampe', arrondir([(1.7, -3), (2.8, -2), (2.8, 2), (1.4, 3)], .3), repere((x, y, 257), UZ), OR, 14)
    for a in (0, math.pi): barre('Collet_butee', (x+2.0*math.cos(a), y+2*math.sin(a), 152), (x+2.0*math.cos(a), y+2*math.sin(a), 156), .8, OR, n=6)
with pris(MN):
    x, y = GP.x, GP.y
    tour('Moyeu_manivelle', arrondir([(1.7, -2), (2.9, -1.8), (2.9, 1.8), (1.7, 2)], .3), repere((x, y, 115), UZ), MAT, 12)
    plaque('Bras_manivelle', [capsule(9.5, 2.3, 1.6)], 1.3, base3((x, y, 115), -UY, UZ), AC, .25)
    barre('Poignee_manivelle', (x, y-9.5, 114), (x, y-9.5, 121.5), 1.25, AC, n=10); barre('Bout_poignee', (x, y-9.5, 121), (x, y-9.5, 122), 1.6, OR, n=10); vis((x, y-9.5, 114.2), -UZ, .6)
    # arbre intérieur et couronne à quatre fentes, ébréchée
    barre('Arbre_gaffe', (x, y, 258), (x, y, 265), 1.0, AC, n=8)
    tour('Fond_couronne', arrondir([(0, -1), (2.6, -1), (6.2, 1), (6.2, 3.2), (0, 3.2)], .25), repere((x, y, 263.5), UZ), FER, 16)
    for i in range(4):
        h = 7.6 if i != 2 else 5.2; a0 = i*math.pi/2+.28
        pts = [(6.3*math.cos(a), 6.3*math.sin(a)) for a in np.linspace(a0, a0+1.02, 4)]+[(4.3*math.cos(a), 4.3*math.sin(a)) for a in np.linspace(a0+1.02, a0, 4)]
        plaque('Dent_couronne', [pts], h, Matrix.Translation((x, y, 266+h/2)), AC if i != 2 else 'acier', .2)
# fourche d'épaule
with pris(T):
    barre('Bras_fourche', (-15.5, -5, 160), (GP.x+3.6, GP.y, 162), 1.7, FER, n=8); barre('Jambe_fourche', (-16.5, -7, 150), (GP.x+3.8, GP.y, 160), 1.1, FER, n=8)
    boite('Semelle_fourche', (-17.3, -5.6, 155), (1.4, 7, 16), 'fonte', .4)
    for z in (149.5, 160.5): vis((-18.1, -7.6, z), -UX, .55); vis((-18.1, -3.6, z), -UX, .55)
with pris(GA):
    for s in (1, -1):
        plaque('Joue_fourche', [[(-3.4, -3), (3.4, -3), (3.4, 2), (2.2, 5.6), (1.0, 5.6), (1.0, 1), (-1.0, 1), (-1.0, 5.6), (-2.2, 5.6), (-3.4, 2)]], 1.0, base3((GP.x, GP.y+s*2.7, GP.z), UX, -UY*s), OR, .2)
        vis((GP.x, GP.y+s*3.2, GP.z-1), UY*s, .7)
    tour('Pivot_fourche', arrondir([(0, -2.6), (1.9, -2.6), (1.9, 2.6), (0, 2.6)], .3), repere((GP.x+3.4, GP.y, GP.z), UX), MAT, 12)
    boite('Berceau_fourche', (GP.x, GP.y, 158.6), (7, 6.4, 1.4), OR, .4)

# ================= bras de gaffe (droit) et main
def ortho(a, b): d = b-a; return V3((d.y, -d.x, 0)).normalized()
def segment(a, b, piv, mat, r0, r1):
    with pris(piv):
        for s in (1, -1): longeron(a, b, ortho(a, b), r0, r1, .8, s*1.9, mat, 2)
segment(S0, E0, UA, FER, 3.0, 2.4); segment(E0, W0, FB, NOIR, 2.4, 1.9)
with pris(T):
    tourillon(S0, ortho(S0, E0), 3.6, 6.6, MAT, 6); boite('Palier_epaule', (-17.6, 3, 150), (3, 8, 9), 'fonte', .8)
    plaque('Epauliere', [[(-10, 152), (-8, 161), (0, 163.5), (8, 161), (10, 152), (6, 156), (0, 158), (-6, 156)]], 1.0, base3((-23.5, 3, 0), -UY, -UX), TOLE, .25)
    barre('Patte_epauliere', (-17, 3, 158), (-23.5, 3, 159.5), .9, FER, n=8)
    for y, z in ((-4, 159), (3, 161), (10, 159)): vis((-24.1, y, z), -UX, .42, rondelle=False)
with pris(UA):
    tour('Manchon_bras', arrondir([(0, -6), (2.3, -6), (2.7, -4.6), (2.7, 4.6), (2.3, 6), (0, 6)], .3), repere(S0.lerp(E0, .52), E0-S0), NOIR, 12)
    for z in (-3.8, 3.8): collier(S0.lerp(E0, .52)+(E0-S0).normalized()*z, E0-S0, 1.85, MAT)
    flexible([tuple(S0+V3((0, 2.4, 0))), tuple(S0.lerp(E0, .5)+V3((-1, 5.4, 1))), tuple(E0+V3((0, 2.2, 0)))], .6, FER)
with pris(FB):
    tourillon(E0, ortho(S0, E0), 2.9, 6.6, OR, 6)
    tour('Manchon_avant', arrondir([(0, -7), (1.9, -7), (2.4, -5), (2.4, 5.4), (1.5, 7), (0, 7)], .3), repere(E0.lerp(W0, .5), W0-E0), 'peinture_noire', 12)
    collier(E0.lerp(W0, .68), W0-E0, 1.7, MAT)
verin(S0.lerp(E0, .3)+V3((0, 4.2, 0)), E0.lerp(W0, .5)+V3((0, 4.4, 0)), 2.8, 1.2, .45, MAT, prises=False, pivots=(UA, FB))
for p, piv, c in ((S0.lerp(E0, .3), UA, S0.lerp(E0, .3)+V3((0, 4.2, 0))), (E0.lerp(W0, .5), FB, E0.lerp(W0, .5)+V3((0, 4.4, 0)))):
    with pris(piv): barre('Ergot', p, c, .7, FER, n=8)
with pris(HA):
    d = (KN-W0); d.z = 0; u = d.normalized(); v = V3((-u.y, u.x, 0))
    tourillon(W0, UZ, 2.1, 5.2, MAT, 4, False)
    boite('Paume', (0, 0, 0), (3.2, 4.4, 6), FER, .7, base3(W0+u*1.7, u, UZ))
    # deux mors refermés sur la poignée, trois phalanges chacun
    for q, dz in ((1, 1.7), (-1, 1.7), (1, -1.2)):
        P = [W0+u*2.4+v*q*1.9+UZ*dz, KN+v*q*2.3+UZ*(dz+.6), KN+u*2.1+v*q*.7+UZ*(dz+.6)]
        for a, b in zip(P, P[1:]): barre('Phalange', a, b, .75, AC, n=6)
        for a in P[:-1]: tour('Noeud_doigt', [(0, -.95), (.95, -.95), (.95, .95), (0, .95)], repere(a, UZ), OR, 8)

# ================= bras court et peigne à 28 palpeurs
for a, b, piv in ((P0, P1, BP), (P1, P2, BQ)):
    with pris(piv):
        for s in (1, -1): longeron(a, b, UY, 1.7, 1.45, .6, s*(.75 if piv == BP else 1.45), MAT if piv == BP else OR, 2)
with pris(T): tourillon(P0, UY, 2.3, 4.6, FER, 5, False); boite('Semelle_peigne', (9, -13.3, 143), (8, 1.2, 8), 'fonte', .4); [vis((x, -14, z), -UY, .45) for x in (6, 12) for z in (140, 146)]
with pris(BP): tourillon(P1, UY, 1.8, 4.2, OR, 4, False); tuyau('Cable_peigne', [V3((9, -17, 145)), V3((16, -18.6, 136)), V3((15, -20, 124))], .28, FER, n=5)
with pris(PG):
    c = P2; tourillon(c, UY, 1.5, 3.6, FER, 4, False)
    boite('Gaine_peigne', c+V3((0, -2.0, 0)), (14, 3, 6.4), OR, .5); boite('Dos_peigne', c+V3((0, -.4, 0)), (9, 1.2, 3.4), FER, .3)
    for i in range(14):
        for j in range(2):
            x = -6.2+i*.91+(i//4)*.24; z = -1.3+2.6*j; l = 1.5+((i*7+j*5) % 4)*.22 if (i, j) != (9, 1) else .5
            barre('Palpeur', c+V3((x, -3.4, z)), c+V3((x, -3.4-l*1.4, z)), .32, AC, n=5)
    for x in (-5.4, 5.4): vis(c+V3((x*1.15, -3.5, 0)), -UY, .34, tete='fendue', rondelle=False)
    barre('Tringle_peigne', c+V3((5.6, -1.6, 2)), c+V3((5.6, -1.6, 5.4)), .3, 'acier', n=6)

# ================= dos : cuve de 14 kg à 16 bar, soupape haute, distribution
with pris(T):
    Mc_ = repere((0, 26, 137), UZ)
    tour('Cuve', arrondir([(0, -26), (6, -25.4), (10.5, -23), (11.6, -20), (11.6, 20), (10.5, 23), (6, 25.4), (0, 26)], .6), Mc_, 'cuivre', 24)
    for z in (-16, -1, 15):
        tour('Frette', [(11.5, -1.4), (12.2, -1.2), (12.2, 1.2), (11.5, 1.4)], Mc_@Matrix.Translation((0, 0, z)), FER, 24)
        for a in np.arange(9)*2*math.pi/9+.3: rivets(np.array([Mc_@V3((12.2*math.cos(a), 12.2*math.sin(a), z))]), np.array([(math.cos(a), math.sin(a), 0)]), .5, MAT)
        boite('Ferrure_cuve', (0, 14.2, 137+z), (20, 3.6, 2.4), FER, .4)
    plaque('Rustine', [rectangle(9, 11, 1)], .5, base3((3.6, 37.2, 129), (1, -.33, 0), (.33, 1, 0)), TOLE, .15)
    for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)): vis((3.6+sx*3.2, 37.45-sx*1.05, 129+sz*4.2), (.33, 1, 0), .45)
    plaque_id((-1.5, 37.75, 146), UY, [('14 KG  16 BAR', 1.5), ('ÉPREUVE 24', 1.0)], 12, 5.4)
    # soupape haute à levier et contrepoids
    tour('Siege_soupape', arrondir([(3, 0), (3, 1.6), (1.9, 2.2), (1.9, 4.4), (2.5, 4.8), (2.5, 6), (0, 6.2)], .2), repere((0, 26, 162.4), UZ), OR, 14); couronne_vis(repere((0, 26, 164), UZ), 2.45, 6, .36, 0)
    barre('Chevalet', (-4.5, 26, 162), (-4.5, 26, 169), .8, FER, n=8)
    cadran(repere((-10.9, 33.6, 156), (-.75, 1, 0)), 3.2, 25, 17, 15, 20, animer=(.015, .9)); conduite([(-7, 30, 156), (-11.6, 34.6, 156)], .5, 'cuivre', False)
    # purge basse et robinet
    conduite([(0, 26, 111.6), (0, 26, 106), (0, 31, 104), (0, 33, 100)], .9, 'cuivre'); robinet((0, 28.6, 105), (0, 1, -.4), (-1, 0, 0), .9)
    # prise de vapeur : col de remplissage à clapet
    F = repere((5.5, 36, 118), (.35, 1, 0)); tour('Prise', arrondir([(2.2, -1), (2.2, 2.4), (3.2, 2.8), (3.2, 4.4), (1.6, 4.4), (1.4, 3.6), (0, 3.6)], .25), F, OR, 14); couronne_vis(F, 2.5, 4, .34, 4.4)
    ancre('prise_vapeur', F@V3((0, 0, 4.6)), (.35, 1, 0), parent=T)
    # vapeur vers le moteur central, huile vers les membres
    conduite([(-3, 26, 162.6), (-9, 24, 165), (-12.5, 19, 162), (-12.5, 13, 152)], 1.1, 'cuivre', coude=3); robinet((-12.5, 14.6, 154.5), (0, -.55, -.83), (-1, 0, 0), 1.1)
    boite('Distributeur', (0, 14.6, 103), (17, 4, 9), 'fonte', 1.0)
    for x in (-6, -2, 2, 6): tour('Raccord_huile', [(1.1, 0), (1.1, 1.2), (.75, 1.4), (.75, 2.4), (0, 2.4)], repere((x, 16.4, 103), UY), OR, 6)
    for x, p in ((-6, [(-12, 20, 110), (-17.4, 8, 122), (-18.5, 4, 144), (-19, 7, 149)]), (6, [(11, 20, 108), (17.6, 14, 113), (14, 12.8, 134)])): flexible([(x, 18.4, 103)]+p, .7, FER)
with pris(SOU):
    barre('Levier_soupape', (-4.5, 26, 169), (9.5, 26, 169.3), .65, AC, n=8); barre('Poussoir', (0, 26, 168), (0, 26, 169.2), .7, OR, n=8)
    tour('Contrepoids', arrondir([(0, -1.6), (2.2, -1.6), (2.2, 1.6), (0, 1.6)], .5), repere((8.4, 26, 169.3), UX), FER, 12)
vapeur((0, 26, 170.5), (0, .25, 1), .5, .1, 1.1, 'vapeur', .25, T)
vapeur((0, 33, 99), (0, .2, -1), .2, .04, .3, 'goutte', .4, T)
ancre('arbre_g', (60, 0, 102), (1, 0, 0), parent=T); ancre('arbre_d', (-60, 0, 102), (-1, 0, 0), parent=T)
ancre('interaction', (23.6, -4, 102), -UY, parent=T, action='goupille')

# ================= variante du chef de ligne
if CHEF:
    BOB = []
    with pris(T):
        for z, r in ((150, 11.5), (122, 11.5)):
            F = repere((0, 41.5, z), UY)
            barre('Axe_bobine', (0, 36, z), (0, 46, z), 1.0, AC)
            o = plaque('Flasque_bobine', [cercle(0, 0, r)]+[cercle(.55*r*math.cos(a), .55*r*math.sin(a), r*.24) for a in np.arange(4)*math.pi/2], .6, F@Matrix.Translation((0, 0, 2.4)), MAT, .15); BOB.append((o, F, r))
            tour('Ruban', [(1.2, -2), (r*.82, -2), (r*.82, 2), (1.2, 2)], F, 'cuivre', 24)
        for x in (-9.4, 9.4): boite('Ruban_tendu', (x, 41.5, 136), (.25, 4, 28), 'cuivre', .05)
        boite('Grille_tombante', (9.4, 41.5, 136), (3, 6, 7), 'fonte', .5); boite('Timbre', (9.4, 41.5, 143), (2, 3, 6), AC, .5); barre('Bras_grille', (0, 37, 136), (9.4, 40, 136), 1.0, FER, n=6); boite('Support_bobine', (0, 37, 136), (6, 2, 34), FER, .4)
        barre('Mat_lanterne', (13, 9, 162), (15, 11, 213), 1.3, FER, n=8); boite('Pied_mat', (13, 10, 165), (5, 6, 6), 'fonte', .6)
        Fl = repere((15, 9.5, 217), -UY); tour('Caisse_lanterne', arrondir([(0, -6), (5.5, -6), (7, -4), (7, 4), (6, 5)], .5), Fl, NOIR, 20); tour('Lentille_lanterne', [(6.8*math.sin(t), 4.2+2.2*math.cos(t)) for t in np.linspace(1.57, 0, 6)], Fl, 'verre', 20); tour('Foyer', [(1.6, -6.2), (1.6, 2), (0, 2.6)], Fl, 'lampe', 10); couronne_vis(Fl, 6.4, 8, .4, 4.6)
    for x in (9.0, 21.0): barre('Montant_eclipse', (x, 3, 211), (x, 3, 223), .6, FER, n=6); barre('Patte_eclipse', (x, 3, 217), (x, 7.4, 217), .6, FER, n=6)
    for i in range(3):
        z = 213+i*3.8; barre('Axe_eclipse', (9, 3, z), (21, 3, z), .3, AC, n=6)     # lames sur axe horizontal, battues par la came
        oscillant(boite('Lame_eclipse', (0, 0, 0), (3.4, .5, 11), MAT, .1, base3((15, 3, z), UZ, UX)), .9, 1.5, parent=T)
    lampe((15, 2, 217), 25., (1., .7, .3), 8., (0, -1, -.1), 60, parent=T, groupe='signal')

# ================= cycles
def pose_bras(cible=None):
    bpy.context.view_layer.update()
    Mt = T.matrix_world@_repos_monde(T).inverted()
    S = Mt@S0
    k = cible if cible is not None else MN.matrix_world@_repos_monde(MN).inverted()@KN
    R_ = MN.matrix_world@_repos_monde(MN).inverted()
    w = k+Mt.to_3x3()@(W0-KN)
    E = cinematique2(S, w, (E0-S0).length, (W0-E0).length, (-1, .7, -.4))
    orienter(UA, S0, E0, S, E); orienter(FB, E0, W0, E, w)
    HA.matrix_world = Matrix.Translation(w-W0)@_repos_monde(HA); bpy.context.view_layer.update()
def pose_peigne(e):
    """e de 0 (replié) à 1 (posé sur la plaque d'en face)"""
    bpy.context.view_layer.update(); Mt = T.matrix_world@_repos_monde(T).inverted()
    S = Mt@P0; w = Mt@P2.lerp(V3((2, -45, 131)), e)
    E = cinematique2(S, w, (P1-P0).length, (P2-P1).length, (1, .1, -.6))
    orienter(BP, P0, P1, S, E); orienter(BQ, P1, P2, E, w); PG.matrix_world = Matrix.Translation(w-P2)@_repos_monde(PG); bpy.context.view_layer.update()
def pose(volet=TH0, dz=0., rx=0., gaffe=0., glisse=0., tours=0., tete=(0., 0.), paup=(0., 0.), peigne=0., soupape=0., marche_t=None, arbre=0., coup=0.):
    placer(T, dz=dz, rx=rx); tourner(VP, z=volet-TH0); tourner(TETE, z=tete[0], x=tete[1])
    placer(PH, dz=-paup[0]*2.0); placer(PL, dz=paup[1]*2.0); tourner(SOU, y=-soupape*9)
    tourner(MAR, z=coup*16.5); placer(RO, dz=-dz); tourner(ARB, x=arbre); tourner(CAM, x=-arbre)
    tourner(GA, x=gaffe); placer(GS, dz=glisse); tourner(MN, z=tours*360)
    dv = volet-TH0; tourner(EA, z=dv); tourner(EB, z=-dv*14/26); tourner(EC_, z=dv)
    dx = -5*math.sin(math.radians(dv)); placer(TRG, dx=dx*math.cos(math.radians(TH0)), dy=dx*math.sin(math.radians(TH0)))
    bpy.context.view_layer.update()
    for s in (1, -1):
        if marche_t is None:
            if dz or rx:
                Mt = T.matrix_world@_repos_monde(T).inverted(); H1 = Mt@H[s]; K1 = cinematique2(H1, A[s], (K[s]-H[s]).length, (A[s]-K[s]).length, (0, -1, 0))
                orienter(CU[s], H[s], K[s], H1, K1); orienter(TI[s], K[s], A[s], K1, A[s]); PI[s].matrix_world = _repos_monde(PI[s]); bpy.context.view_layer.update()
        else:
            patte(CU[s], TI[s], PI[s], H[s], K[s], A[s], marche_t+(0 if s > 0 else .5), AV*100*.5, 11., .5, bassin=(0, 0, dz))
    pose_bras(); pose_peigne(peigne)
bosse = lambda t, a, b, c, d: lisse01(a, b, t)*(1-lisse01(c, d, t))        # montée de a à b, tenue, descente de c à d
def repos(t):
    r = float(bosse(t, .3, .36, .6, .68)); cl = float(bosse(t, .8, .815, .83, .85))
    pose(volet=76+6*onde(t)+6*r, dz=-.5+.4*onde(t, 2), tete=(-22*r+14*float(bosse(t, .68, .74, .86, .95)), 1.5*onde(t)), paup=(.1+.9*cl, .1+.9*cl), soupape=float(bosse(t, .5, .52, .57, .62)), gaffe=1.2*onde(t, 1, .2), coup=float(bosse(t, .9, .93, .935, .97)))
def marche(t):
    pose(volet=1.5+1.2*onde(t, 2, .1), dz=-3.4-3.0*math.cos(4*math.pi*t), rx=1.0+.8*onde(t, 2, .2), gaffe=2.2*onde(t, 2, -.1), paup=(.25, .25), soupape=max(0., onde(t, 2)), marche_t=t, arbre=360*t)
    tourner(ROU, z=-360*4*t)
def controle(t):
    # 9,6 s : le volet s'efface, le peigne avance, appuie, reste le temps que le ruban défile
    e = float(bosse(t, .06, .2, .86, .95)); appui = float(bosse(t, .2, .23, .84, .86))
    pose(volet=76+24*float(bosse(t, 0, .09, .93, 1.)), dz=-1.6*appui, rx=2.5*e, peigne=e*(.96+.04*appui), tete=(8*e, 9*e), paup=(.55*appui, .15*appui), soupape=float(bosse(t, .9, .91, .94, .98)))
def ferme(t):
    a = min(1., t/.55); th = 100*(1-a*a)
    if t > .55: s = (t-.55)/.45; th = 9*abs(math.sin(math.pi*2*s))*(1-s)**2
    choc = math.sin(math.pi*min(1, max(0, (t-.55)/.25))) if t > .55 else 0.
    pose(volet=th, dz=-1.2*choc, rx=-1.8*choc, paup=(.7*float(lisse01(.4, .6, t)), .7*float(lisse01(.4, .6, t))), gaffe=-3*choc, soupape=choc, coup=float(bosse(t, .62, .68, .69, .76)+bosse(t, .78, .84, .85, .92)))
def travail(t):
    # la gaffe bascule, coulisse jusqu'à 2 m, coiffe le volant, trois tours, choc au siège, retour
    b = float(bosse(t, .02, .2, .84, .98)); g = float(bosse(t, .14, .27, .8, .9)); k = float(lisse01(.3, .76, t))*3
    ser = float(bosse(t, .74, .76, .78, .8))
    pose(volet=76+28*float(bosse(t, 0, .1, .92, 1.)), dz=-3.5*g-.8*ser, rx=4*g+1.5*ser, gaffe=88*b, glisse=72*g, tours=k if k < 3 else 0., tete=(-14*b, 5*b), paup=(.45*b, .2*b), soupape=ser)
def froid(t):
    pose(volet=5+1.0*onde(t), dz=-5.5+.25*onde(t), rx=3.5, tete=(0, 16+1.2*onde(t)), paup=(.8+.1*onde(t), .8+.1*onde(t)), gaffe=4+.4*onde(t))
cycle('repos', 4.8, repos)
cycle('marche', MARCHE, marche, avance=AV)
cycle('controle', 9.6, controle)
cycle('ferme', 1.0, ferme, boucle=False)
cycle('travail', 6.0, travail)
cycle('froid', 7.0, froid)

exporter(dict(titre='La Haie' + (', chef de ligne' if CHEF else ''), resume='un membre du peloton de surveillance : volet-rempart, gaffe à volant, peigne à matricule, lié aux cinq autres par son arbre de pas',
              fiche='docs/bestiaire/ordre-et-police/peloton-de-surveillance.md', espece='Peloton de surveillance', metier='contrôle des plaques et fermeture de rue'), taille=(120, 0, 273), tolerer=('Texte', 'Graduation', 'Aiguille'))
